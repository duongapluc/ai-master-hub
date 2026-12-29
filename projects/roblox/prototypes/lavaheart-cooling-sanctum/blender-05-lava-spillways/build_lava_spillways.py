"""Rebuild the two Cooling Sanctum lava falls from supported basalt outlets."""
import bpy
from mathutils import Vector
from pathlib import Path
import hashlib
import math
import random
import sys

out=Path(sys.argv[sys.argv.index("--")+1])
source=Path(bpy.data.filepath)
assert hashlib.sha256(source.read_bytes()).hexdigest()=="67ad6fdfc93c94333374c9d669ce09ee5732ed66b18e2b138ea3361cae4920fb"
scene=bpy.context.scene
rng=random.Random(18023)

def collection(name,parent):
    c=bpy.data.collections.new(name)
    parent.children.link(c)
    return c

root=collection("LAVAHEART | Supported lava flows",scene.collection)
stone=collection("01 Basalt spillways and lake banks",root)
liquid=collection("02 Vertical falls and molten lake",root)
crust=collection("03 Cooling plates on the lake",root)
sparks=collection("04 Impact spatter and glow",root)
views=collection("05 Lava review cameras",root)

def world(u,v,z):
    return Vector((91+v,92+u,z))

def mesh(name,vertices,faces,material,col):
    data=bpy.data.meshes.new(name)
    data.from_pydata(vertices,[],faces)
    data.update()
    obj=bpy.data.objects.new(name,data)
    col.objects.link(obj)
    data.materials.append(material)
    return obj

def mat(name,color,rough=.65,emission=0,metal=.0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=(*color,1)
    m.use_nodes=True
    nt=m.node_tree
    bs=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
    bs.inputs["Base Color"].default_value=(*color,1)
    bs.inputs["Roughness"].default_value=rough
    bs.inputs["Metallic"].default_value=metal
    bs.inputs["Emission Color"].default_value=(*color,1)
    bs.inputs["Emission Strength"].default_value=emission
    return m,bs,nt

def node(nt,kind,label,x,y):
    n=nt.nodes.new(kind)
    n.label=label
    n.location=(x,y)
    return n

def math_node(nt,op,a,b,x,y,label=""):
    n=node(nt,"ShaderNodeMath",label,x,y)
    n.operation=op
    for i,value in enumerate((a,b)):
        if isinstance(value,bpy.types.NodeSocket):
            nt.links.new(value,n.inputs[i])
        else:
            n.inputs[i].default_value=value
    return n.outputs[0]

def vector_node(nt,op,a,b,x,y,label=""):
    n=node(nt,"ShaderNodeVectorMath",label,x,y)
    n.operation=op
    for i,value in enumerate((a,b)):
        if isinstance(value,bpy.types.NodeSocket):
            nt.links.new(value,n.inputs[i])
        else:
            n.inputs[i].default_value=value
    return n.outputs[0]

def ramps(nt,source,colors,x,y,label):
    n=node(nt,"ShaderNodeValToRGB",label,x,y)
    n.color_ramp.interpolation="EASE"
    for i,(p,color) in enumerate(colors):
        e=n.color_ramp.elements[i] if i<2 else n.color_ramp.elements.new(p)
        e.position=p
        e.color=(*((color,)*3 if isinstance(color,(float,int)) else color),1)
    nt.links.new(source,n.inputs[0])
    return n.outputs[0]

def noise(nt,coord,scale,detail,x,y,label):
    n=node(nt,"ShaderNodeTexNoise",label,x,y)
    n.inputs["Scale"].default_value=scale
    n.inputs["Detail"].default_value=detail
    n.inputs["Roughness"].default_value=.68
    nt.links.new(coord,n.inputs["Vector"])
    return n

axis=bpy.data.objects.new("Lava shader world anchor",None)
liquid.objects.link(axis)
axis.hide_render=True
axis.empty_display_size=.32

def lava(name,mode):
    m,bs,nt=mat(name,(.43,.045,.006),.62)
    tex=node(nt,"ShaderNodeTexCoord","World alignment",-1240,220)
    tex.object=axis
    time=node(nt,"ShaderNodeCombineXYZ","Flow direction over time",-1240,-32)
    for channel,speed in (("X",.026),("Y",-.013)) if mode=="lake" else (("Z",.125),("Y",.017)):
        d=time.inputs[channel].driver_add("default_value").driver
        d.type="SCRIPTED"
        d.expression=f"(frame - 1) * {speed}"
    move=vector_node(nt,"ADD",tex.outputs["Object"],time.outputs[0],-1040,200)
    domains={"lake":(.37,.52,.65),"fall":(2.22,1.48,.385),"lip":(.82,.38,1.11)}
    domain=vector_node(nt,"MULTIPLY",move,domains[mode],-840,200,"Stretch along the flow")
    warp=noise(nt,domain,1.32,3,-825,-70,"Crust shear")
    curl=vector_node(nt,"MULTIPLY",warp.outputs["Color"],(.68,.69,.46),-603,-90)
    b=vector_node(nt,"ADD",domain,curl,-425,214)
    edge=node(nt,"ShaderNodeTexVoronoi","Open fissures",-210,270)
    edge.feature="DISTANCE_TO_EDGE"
    edge.inputs["Scale"].default_value=1.32 if mode=="lake" else 1.17
    nt.links.new(b,edge.inputs["Vector"])
    ribbon=noise(nt,b,1.68,3,-214,-44,"Temperature and flow streaks").outputs["Fac"]
    grain=noise(nt,tex.outputs["Object"],5.3,3,-200,-430,"Charred roughness").outputs["Fac"]
    shear=math_node(nt,"MULTIPLY",ribbon,.096 if mode=="lake" else .118,0,22)
    distance=math_node(nt,"SUBTRACT",edge.outputs["Distance"],shear,173,250)
    if mode=="lake":
        hot=ramps(nt,distance,[(-.025,1),(.049,.55),(.082,.066),(.135,0)],380,268,"Bright core, red fringe")
        attr=node(nt,"ShaderNodeAttribute","Hot contact below the two falls",130,-160)
        attr.attribute_name="impact_heat"
        impact=math_node(nt,"MULTIPLY",attr.outputs["Fac"],.73,401,-178)
        hot=math_node(nt,"MAXIMUM",hot,impact,671,160)
    else:
        hot=ramps(nt,distance,[(-.061,1),(.052,.62),(.087,.12),(.129,.018)],390,242,"Lava strand breaks")
    temp=ramps(nt,ribbon,[(.20,(.19,.007,.001)),(.37,(.59,.057,.001)),
        (.51,(.91,.198,.003)),(.67,(1,.47,.015)),(.80,(1,.72,.081)),(.94,(1,.90,.31))],
        250,-42,"Orange, yellow and ivory temperature tones")
    glow=math_node(nt,"MULTIPLY",hot,2.04 if mode=="lake" else 1.85,911,230,"Incandescence")
    rock=ramps(nt,grain,[(.21,(.023,.012,.011)),(.48,(.052,.032,.027)),(.78,(.107,.061,.040))],
               215,-440,"Brown-black cooled skin")
    bump=node(nt,"ShaderNodeBump","Raised crust relief",740,-393)
    bump.inputs["Strength"].default_value=.45
    bump.inputs["Distance"].default_value=.14
    nt.links.new(grain,bump.inputs["Height"])
    nt.links.new(rock,bs.inputs["Base Color"])
    nt.links.new(temp,bs.inputs["Emission Color"])
    nt.links.new(glow,bs.inputs["Emission Strength"])
    nt.links.new(bump.outputs[0],bs.inputs["Normal"])
    bs.location=(1140,140)
    return m

lake_mat=lava("Lavaheart | fractured black crust and hot channels","lake")
fall_mat=lava("Lavaheart | falling orange and ivory strands","fall")
lip_mat=lava("Lavaheart | spill over basalt","lip")
basalt=[bpy.data.materials[f"Caldera | basalt strata {i}"] for i in range(4)]
black=bpy.data.materials["Caldera | chilled slab rinds"]
crack=mat("Lavaheart | dull red cooling plate edge",(.18,.037,.012),.79,.27)[0]
spatter_mat=mat("Lavaheart | incandescent drops",(1,.26,.027),.44,5)[0]
coal,coal_shader,coal_tree=mat("Lavaheart | dark wrinkled crust",(.039,.024,.017),.85)
coal_uv=node(coal_tree,"ShaderNodeTexCoord","Crust coordinates",-700,140)
coal_uv.object=axis
coal_pattern=noise(coal_tree,coal_uv.outputs["Object"],5.55,4,-475,140,"Ropy basalt wrinkles")
coal_tree.links.new(ramps(coal_tree,coal_pattern.outputs["Fac"],[(.21,(.012,.008,.006)),
   (.52,(.039,.023,.017)),(.82,(.081,.042,.026))],-230,220,"Cooled graphite and russet"),
   coal_shader.inputs["Base Color"])
coal_bump=node(coal_tree,"ShaderNodeBump","Grain on cooling plates",-170,-90)
coal_bump.inputs["Strength"].default_value=.61
coal_bump.inputs["Distance"].default_value=.115
coal_tree.links.new(coal_pattern.outputs["Fac"],coal_bump.inputs["Height"])
coal_tree.links.new(coal_bump.outputs[0],coal_shader.inputs["Normal"])

# Hide the previous unsupported curtains and static rocks. The original map stays available in earlier commits.
hidden=[]
for o in scene.objects:
    if o.name.startswith(("Lava curtain | recessed natural feeder","Lava lip basalt","Molten runoff vein","Cooling crust island")):
        o.hide_render=True
        o.hide_set(True)
        hidden.append(o.name)

basin=scene.objects["Active lava blocking the crossing"]
basin.data.materials[0]=lake_mat
attr=basin.data.attributes.new("impact_heat","FLOAT","POINT")
reference_falls=[(-1,76.8,13.90,3.6),(1,73.95,10.96,3.05)]
landing_u=11.43
local=basin.matrix_world
heat=[]
for vert in basin.data.vertices:
    q=local@vert.co
    u,v=q.y-92,q.x-91
    hot=0
    for sign,center,_,_ in reference_falls:
        d=((u-sign*landing_u)/2.24)**2+((v-center)/2.74)**2
        hot=max(hot,math.exp(-d))
    heat.append(hot)
attr.data.foreach_set("value",heat)

def column(name,u,v,z,height,base,material,col):
    n=rng.choice((7,8,9))
    phase=rng.uniform(0,math.tau)
    factors=[rng.uniform(.84,1.19) for _ in range(n)]
    vertices=[]
    for j,(t,scale) in enumerate(((0,1.14),(.30,.94),(.61,.99),(.80,.96),(1,.85))):
        for i,f in enumerate(factors):
            a=phase+math.tau*i/n
            r=base*f*scale*rng.uniform(.92,1.13)
            vertices.append(world(u+r*math.cos(a)+.16*j,v+r*math.sin(a)*.85,z+t*height+rng.uniform(-.16,.16)))
    faces=[tuple(reversed(range(n))),tuple(range(4*n,5*n))]
    for j in range(4):
        for i in range(n):
            a=j*n+i
            b=j*n+(i+1)%n
            faces.extend(((a,b,a+n),(a+n,b,b+n)))
    return mesh(name,vertices,faces,material,col)

def profile(sign,center,row,q,top):
    return world(sign*(11.48+row*5.64),center+q*1.0+.10*math.sin(row*7.8+q*2.2),
                 top+.12*math.sin(q*2.66)+.49*row+.065*math.sin(row*7+q*3.4))

def surface(name,rows,material,col):
    vertices=[v for row in rows for v in row]
    nx=len(rows[0])
    faces=[]
    for j in range(len(rows)-1):
        for i in range(nx-1):
            k=j*nx+i
            faces.append((k,k+1,k+1+nx,k+nx))
    return mesh(name,vertices,faces,material,col)

for index,(sign,center,top,width) in enumerate(reference_falls,1):
    for i in range(5):
        v=center+(i-2)*1.22
        u=sign*(14.54+rng.uniform(-.29,.73))
        column("Jointed basalt pier behind fall",u,v,-4.84,top+4.36+rng.uniform(-.22,.34),
               rng.uniform(1.21,1.67),basalt[i%4],stone)
    for i in range(5):
        v=center+(i-2)*1.64
        column("Basalt rim extending into the chamber",sign*17.74,v,-4.7,top+4.7+rng.uniform(.80,2.37),
               rng.uniform(1.65,2.34),basalt[(i+1)%4],stone)
    slab_rows=[]
    flow_rows=[]
    for j in range(25):
        t=j/24
        slab_rows.append([profile(sign,center,t,q,top) for q in [
                          -width*.77,*((i/26-.5)*width for i in range(27)),width*.77]])
        flow_rows.append([profile(sign,center,t,q,top)+Vector((0,0,.115))
                          for q in ((i/26-.5)*width for i in range(27))])
    # The slab top faces upwards on both banks, so thickness extends below the liquid.
    if sign<0:
        slab_rows=[row[::-1] for row in slab_rows]
    shelf=surface(f"Supporting basalt ledge {index}",slab_rows,black,stone)
    depth=shelf.modifiers.new("Ledge thickness","SOLIDIFY")
    depth.thickness=.78
    surface(f"Lava sheet in contact with basalt {index}",flow_rows,lip_mat,liquid)

    # The free fall begins at the ledge edge and follows gravity. A slightly wider toe breaks on the lake.
    rows=[]
    for j in range(83):
        t=j/82
        base_z=top+.11-(top+3.77)*t
        row=[]
        for k in range(41):
            q=k/40-.5
            flare=1+.23*t**11-.13*math.sin(math.pi*t)
            q_width=q*width
            y=center+q_width*flare+.10*math.sin(q_width*2.2)*(1-t)+.105*math.sin(2.6*t+q*7)*t
            u=sign*(11.48-.10*(t**2)+.115*t*math.sin(16*q+4*t))
            z=base_z+.12*math.sin(q_width*2.66)+t*.051*math.sin(q*21)
            row.append(world(u,y,z))
        rows.append(row)
    waterfall=surface(f"Gravity-led vertical fall {index}",rows,fall_mat,liquid)
    waterfall["row_size"]=41
    waterfall["support"]=shelf.name
    for poly in waterfall.data.polygons:
        poly.use_smooth=True
    waterfall.modifiers.new("Fold thickness","SOLIDIFY").thickness=.07

    # Narrow adjacent rivulets thread short grooves in the same supporting rock.
    for offset in (-.84,.83):
        s_rows=[]
        for j in range(37):
            t=j/36
            z=top-.04-(top+3.63)*t
            s_rows.append([world(sign*(11.72+.046*math.sin(15*t+k*.7)),center+width*.69*offset+k*.13,z)
                           for k in (-1,0,1)])
        surface("Thin rivulet alongside the main fall",s_rows,fall_mat,liquid)

    for j in range(10):
        v=center+rng.uniform(-4.2,4.2)
        u=sign*rng.uniform(14.8,17.9)
        column("Rough warm fragments beneath the spillway",u,v,-4.42,rng.uniform(1.08,2.3),
               rng.uniform(.54,1.32),rng.choice(basalt),stone)
    # Mount the bright spatter directly at the animated pool height.
    for k in range(19):
        x=sign*(landing_u+rng.uniform(-2.3,2.15))
        v=center+rng.uniform(-1.35,1.51)
        start=165+4*k+index
        duration=rng.randrange(18,28)
        apex=rng.uniform(.35,2.35)
        ball=mesh("Glowing lava spatter",[(0,0,-.83),(0,0,.89),(.51,0,0),(0,.54,0),(-.51,0,0),(0,-.54,0)],
                  ((0,3,2),(0,4,3),(0,5,4),(0,2,5),(1,2,3),(1,3,4),(1,4,5),(1,5,2)),spatter_mat,sparks)
        size=rng.uniform(.065,.125)
        for t,m in ((0,0),(.26,1),(.55,.74),(1,0)):
            ball.location=world(x-sign*1.22*t,v+.54*t,-3.45+4*apex*t*(1-t))
            ball.scale=(size*m,size*m,size*m*1.55)
            for prop in ("location","scale"):
                ball.keyframe_insert(prop,frame=start+round(duration*t))
        for fc in ball.animation_data.action.layers[0].strips[0].channelbag(ball.animation_data.action_slot).fcurves:
            fc.modifiers.new("CYCLES")

def follow_depth(obj,offset):
    # The water-level animation remains on the original basin.
    f=obj.driver_add("location",2)
    d=f.driver
    var=d.variables.new()
    var.name="depth"
    var.type="SINGLE_PROP"
    var.targets[0].id=basin
    var.targets[0].data_path="location[2]"
    d.expression=f"depth+{offset:.5f}"

for sign in (-1,1):
    for j in range(25):
        u=sign*rng.uniform(5.65,15.0)
        v=rng.uniform(65.72,84.4)
        if any(s==sign and abs(v-b)<1.55 and abs(u-s*landing_u)<1.72 for s,b,_,_ in reference_falls):
            continue
        a=rng.uniform(0,math.tau)
        n=rng.randrange(6,10)
        r=rng.uniform(.49,1.44)
        if abs(u)<6.4:
            r*=.66
        outline=[]
        for i in range(n):
            angle=math.tau*i/n
            q=r*rng.uniform(.68,1.18)
            x=math.cos(angle)*q*1.35
            y=math.sin(angle)*q*.79
            outline.append((u+x*math.cos(a)-y*math.sin(a),v+x*math.sin(a)+y*math.cos(a)))
        vertices=([world(x,y,-.085) for x,y in outline]+
                  [world(u+(x-u)*.88,v+(y-v)*.90,rng.uniform(.022,.12)) for x,y in outline])
        faces=[tuple(range(n,2*n))]
        faces.extend((i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n))
        ob=mesh("Cooling scab at the lava level",vertices,faces,coal,crust)
        ob.data.materials.append(crack)
        for f in list(ob.data.polygons)[1:]:
            f.material_index=1
        follow_depth(ob,-2.09)

def light(name,pos,target,color,power,size,kind="AREA"):
    d=bpy.data.lights.new(name,kind)
    d.energy=power
    d.color=color
    d.use_shadow=False
    o=bpy.data.objects.new(name,d)
    views.objects.link(o)
    o.location=world(*pos)
    if kind=="AREA":
        d.shape="DISK"
        d.size=size
        o.rotation_euler=(world(*target)-o.location).to_track_quat("-Z","Y").to_euler()
    else:
        d.shadow_soft_size=size

for sign,center,top,_ in reference_falls:
    light("Fall's orange spill over basalt",(sign*9.0,center,4.5),(sign*14,center,9.0),(1,.232,.043),1600,5)
    light("Yellow reflection near the impact",(sign*landing_u,center,-.70),(0,0,0),(1,.38,.071),285,1.1,"POINT")
    light("Warm bounce beyond the fall",(sign*13.5,center+3.8,5.1),(sign*16.8,center+4.4,10),(1,.20,.06),870,5.5)
light("Warm rock color above the bridge",(0,70,6.8),(0,78,16),(1,.34,.13),490,12)

# Restrained bloom is driven by highlights, leaving most of the cave and the route crisp.
if scene.compositing_node_group is None:
    graph=bpy.data.node_groups.new("Lavaheart | bloom on bright lava","CompositorNodeTree")
    graph.interface.new_socket(name="Image",in_out="OUTPUT",socket_type="NodeSocketColor")
    layer=graph.nodes.new("CompositorNodeRLayers")
    glare=graph.nodes.new("CompositorNodeGlare")
    glare.inputs["Type"].default_value="Fog Glow"
    glare.inputs["Threshold"].default_value=1.13
    glare.inputs["Strength"].default_value=.34
    glare.inputs["Size"].default_value=.33
    output=graph.nodes.new("NodeGroupOutput")
    graph.links.new(layer.outputs["Image"],glare.inputs["Image"])
    graph.links.new(glare.outputs["Image"],output.inputs["Image"])
    scene.compositing_node_group=graph

def camera(name,pos,target,lens):
    d=bpy.data.cameras.new(name)
    d.lens=lens
    d.clip_start=.08
    ob=bpy.data.objects.new(name,d)
    views.objects.link(ob)
    ob.location=world(*pos)
    ob.rotation_euler=(world(*target)-ob.location).to_track_quat("-Z","Y").to_euler()
    return ob

hero=camera("21 | Basalt spillways and both lava falls",(-2.4,55.6,10.2),(0,81.0,6.15),20.5)
detail=camera("22 | Hot fissures and cooling plate edge",(1.8,65.5,3.6),(10.15,76.6,-2.9),27)
lip=camera("23 | Lava leaving the supporting ledge",(4.2,68.5,10.4),(11.8,74.05,9.26),26)
scene.camera=hero
scene.frame_set(204)
scene["Lava art change"]="Two rocky overflow lips with gravity-led falls and animated crust-rich lava"
scene["Lava objects replaced"]=str(sorted(hidden))
scene.render.resolution_x=1536
scene.render.resolution_y=960
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            area.spaces.active.region_3d.view_perspective="CAMERA"
            area.spaces.active.overlay.show_overlays=False
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/"Lavaheart-Cooling-Sanctum-Lava-Flow.blend"),compress=True)
print("LAVA_SPILLWAYS_SAVED",len(root.all_objects),"objects",flush=True)
if "--build-only" in sys.argv:
    raise SystemExit(0)
for c,frame,name in [(hero,204,"Cooling-Lava-Spillways.png"),(detail,208,"Cooling-Hot-Fissures.png"),
                     (lip,205,"Cooling-Rock-Ledge.png")]:
    scene.camera=c
    scene.frame_set(frame)
    scene.render.filepath=str(out/name)
    bpy.ops.render.render(write_still=True)
