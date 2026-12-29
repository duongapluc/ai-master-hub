"""Run Blender on the source Lavaheart.blend, then pass -- OUTPUT_DIR [--save] [--preview] [--build-only]."""
import bpy
from mathutils import Vector
import sys, math, random, json, hashlib
from pathlib import Path

args=sys.argv[sys.argv.index("--")+1:]
out=Path(args[0])
preview="--preview" in args
scene=bpy.context.scene
rng=random.Random(39257)
raw_source=Path(bpy.data.filepath)
version=hashlib.sha256(raw_source.read_bytes()).hexdigest()
warm=(1,.29,.073)
rock=(.028,.024,.029)

def collection(name,parent=None):
    c=bpy.data.collections.new(name)
    (parent or scene.collection).children.link(c)
    return c

root=collection("LAVAHEART P1 | Kīlauea river")
channel=collection("01 | Molten channel",root)
crustcol=collection("02 | Basalt and crust rafts",root)
fallcol=collection("03 | Lava curtains",root)
effectcol=collection("04 | Bubbles, embers and vent haze",root)
illum=collection("05 | Warm light bounce",root)
cameras=collection("06 | Art review cameras",root)
base_caldera=bpy.data.collections["Caldera"]
base_boil=bpy.data.collections["Boil"]
for obj in list(base_caldera.objects)+list(base_boil.objects):
    obj.hide_render=True
    obj.hide_set(True)
for obj in bpy.data.collections["Falls"].objects:
    if obj.name.split(".")[0] in {"Curtain","Foam","Splash"}:
        obj.hide_render=True
        obj.hide_set(True)

def mesh(name,verts,faces,col,mat=None):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.update()
    obj=bpy.data.objects.new(name,data)
    col.objects.link(obj)
    if mat: data.materials.append(mat)
    return obj

def set_smooth(obj):
    for f in obj.data.polygons: f.use_smooth=True

def add_driver(socket,expression):
    d=socket.driver_add("default_value").driver
    d.type="SCRIPTED"
    d.expression=expression
    return d

def material(name):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    n=m.node_tree.nodes;n.clear()
    return m,n,m.node_tree.links

def node(n,typ,title,x,y):
    n1=n.new(typ);n1.label=title;n1.location=(x,y)
    return n1

def input_to(l,target,value):
    if isinstance(value,bpy.types.NodeSocket):l.new(value,target)
    else:target.default_value=value

def scalar(n,l,operation,a,b=0,x=0,y=0,label=""):
    f=node(n,"ShaderNodeMath",label,x,y);f.operation=operation
    input_to(l,f.inputs[0],a);input_to(l,f.inputs[1],b)
    return f.outputs[0]

def vector(n,l,operation,a,b,x,y,label=""):
    f=node(n,"ShaderNodeVectorMath",label,x,y);f.operation=operation
    input_to(l,f.inputs[0],a);input_to(l,f.inputs[1],b)
    return f.outputs["Vector"]

def ramp(n,l,f,stops,x,y,label):
    obj=node(n,"ShaderNodeValToRGB",label,x,y)
    r=obj.color_ramp;r.interpolation="EASE"
    for j,(pos,c) in enumerate(stops):
        color=(*((c,)*3 if isinstance(c,(int,float)) else c),1)
        if j<2:e=r.elements[j];e.position=pos
        else:e=r.elements.new(pos)
        e.color=color
    l.new(f,obj.inputs[0])
    return obj.outputs[0]

def noise(n,l,v,scale,detail,x,y,label):
    f=node(n,"ShaderNodeTexNoise",label,x,y)
    f.inputs["Scale"].default_value=scale
    f.inputs["Detail"].default_value=detail
    f.inputs["Roughness"].default_value=.67
    l.new(v,f.inputs["Vector"])
    return f

axis=bpy.data.objects.new("World-space lava coordinates",None)
channel.objects.link(axis);axis.hide_render=True
axis.empty_display_size=.4

def lava_material(name,vertical=False):
    m,n,l=material(name)
    m.diffuse_color=(.66,.078,.008,1)
    tex=node(n,"ShaderNodeTexCoord","Stud-space coordinates",-1120,120)
    tex.object=axis
    combo=node(n,"ShaderNodeCombineXYZ","Animated advection",-1120,-120)
    add_driver(combo.inputs["Z" if vertical else "X"],"(frame - 1) * "+(".095" if vertical else "-.071"))
    flow=vector(n,l,"ADD",tex.outputs["Object"],combo.outputs[0],-902,120,"Flow direction")
    domain=vector(n,l,"MULTIPLY",flow,(.34,.52,.083) if vertical else (.157,.52,.75),-710,120,"Stretch with the current")
    warp=noise(n,l,domain,1.04,4,-690,-110,"Turbulent shear")
    bend=vector(n,l,"MULTIPLY",warp.outputs["Color"],(1.4,.86,.75),-468,-164,"Uneven crust edges")
    warped=vector(n,l,"ADD",domain,bend,-240,110,"Fractured flow coordinates")
    edge=node(n,"ShaderNodeTexVoronoi","Gaps between cooling crust",-10,170)
    edge.feature="DISTANCE_TO_EDGE"
    edge.inputs["Scale"].default_value=1.25
    l.new(warped,edge.inputs["Vector"])
    streak=noise(n,l,warped,1.35,2.3,-15,-95,"Temperature ribbons")
    detail=noise(n,l,flow,3.7,3,35,-490,"Scoria grain")
    if vertical:
        heat=scalar(n,l,"MULTIPLY_ADD",streak.outputs["Fac"],.65,230,-143,"Exposed falling melt")
        heat.node.inputs[2].default_value=.28
    else:
        attr=node(n,"ShaderNodeAttribute","Deep channel vs. cooler banks",-215,-292);attr.attribute_name="channel_heat"
        shear=scalar(n,l,"MULTIPLY",streak.outputs["Fac"],.53,215,-115)
        heat=scalar(n,l,"ADD",attr.outputs["Fac"],shear,404,-110,"Melt fraction")
    breadth=scalar(n,l,"MULTIPLY",heat,.168 if vertical else .131,405,132,"Crack opening")
    offset=scalar(n,l,"SUBTRACT",edge.outputs["Distance"],breadth,594,130)
    mask=ramp(n,l,offset,[(.002,1),(.082 if vertical else .063,.0)],790,160,"Exposed melt")
    temp=ramp(n,l,streak.outputs["Fac"],[(.12,(.25,.008,.001)),(.36,(.79,.033,.001)),
            (.52,(1,.080,.002)),(.68,(1,.222,.008)),(.85,(1,.61,.059))],559,-240,"Incandescent temperature")
    emission=scalar(n,l,"MULTIPLY",mask,2.7 if vertical else 2.04,1060,50)
    ash=ramp(n,l,detail.outputs["Fac"],[(.17,(.014,.011,.014)),(.50,(.043,.035,.04)),(.82,(.12,.085,.077))],
             564,-552,"Low-reflectance basalt")
    bump=node(n,"ShaderNodeBump","Cooling crust relief",820,-395)
    bump.inputs["Strength"].default_value=.44
    bump.inputs["Distance"].default_value=.19
    l.new(detail.outputs["Fac"],bump.inputs["Height"])
    bs=node(n,"ShaderNodeBsdfPrincipled","Basalt and molten seams",1260,134)
    if not vertical:
        hot_area=ramp(n,l,heat,[(.16,.04),(.43,.62),(.62,1)],784,-110,"Cool banks and hot core")
        emission=scalar(n,l,"MULTIPLY",emission,hot_area,1080,-259)
    l.new(ash,bs.inputs["Base Color"])
    l.new(temp,bs.inputs["Emission Color"])
    l.new(emission,bs.inputs["Emission Strength"])
    l.new(bump.outputs[0],bs.inputs["Normal"])
    bs.inputs["Roughness"].default_value=.71
    output=node(n,"ShaderNodeOutputMaterial","",1580,135)
    l.new(bs.outputs[0],output.inputs[0])
    return m

surface=lava_material("Kīlauea | fractured orange melt and cooling basalt")
fallmat=lava_material("Kīlauea | cascading molten surface",True)

def meander(x,k):
    return ((15 if k==0 else 61)
        +3.5*math.sin(x*.080+k*.9)+1.25*math.sin(x*.23+k))
def melt(x,y):
    d0=abs(y-meander(x,0)) / (7.1+1.7*math.cos(x*.11))
    d1=abs(y-meander(x,1)) / (8.6+1.3*math.cos(x*.08+.4))
    bank=.07+.055*math.cos(.12*x+.13*y)
    branch=0
    for cx,cy,r in [(-36,24,10),(39,43,9),(-41,88,11),(34,101,8),(-26,113,5),(28,-15,6)]:
        branch=max(branch,.42*math.exp(-((x-cx)**2+(y-cy)**2)/(r*r)))
    return bank+.71*math.exp(-min(d0,d1)**2*1.45)+branch

verts=[]
heat=[]
nx,ny=156,160
for j in range(ny+1):
    y=-49+j*178/ny
    for i in range(nx+1):
        x=-72+i*144/nx
        t=melt(x,y)
        z=-5.23+(.087+.048*t)*math.sin(.45*x+.42*y)+.045*math.sin(.81*x-.89*y)+.042*math.sin(y*.2+x*.13)
        verts.append((x,y,z));heat.append(t)
faces=[]
for j in range(ny):
    for i in range(nx):
        k=j*(nx+1)+i;faces.append((k,k+1,k+nx+2,k+nx+1))
river=mesh("Central river | two flows under the bridge spans",verts,faces,channel,surface)
attr=river.data.attributes.new("channel_heat","FLOAT","POINT")
attr.data.foreach_set("value",heat)
set_smooth(river)
river["flow"]="Across the bridge (X), exposed melt in both crossings"
wave=river.modifiers.new("Low-amplitude molten ripples","WAVE")
wave.height=.085;wave.width=2.1;wave.narrowness=1.8;wave.speed=.19
wave.use_x=True;wave.use_y=False
wave.start_position_x=-64

def rockmat(name,base,heat_top=0):
    m,n,l=material(name)
    m.diffuse_color=(*base,1)
    tex=node(n,"ShaderNodeTexCoord","",-650,50)
    grain=noise(n,l,tex.outputs["Object"],3.45,3,-465,50,"Basalt roughness")
    ash=ramp(n,l,grain.outputs["Fac"],[(.18,tuple(v*.46 for v in base)),(.79,tuple(v*1.83 for v in base))],-217,208,"Basalt tones")
    bump=node(n,"ShaderNodeBump","",16,-64)
    bump.inputs["Strength"].default_value=.48
    bump.inputs["Distance"].default_value=.18
    l.new(grain.outputs["Fac"],bump.inputs["Height"])
    bs=node(n,"ShaderNodeBsdfPrincipled","",235,115)
    l.new(ash,bs.inputs["Base Color"]);l.new(bump.outputs[0],bs.inputs["Normal"])
    bs.inputs["Roughness"].default_value=.82
    bs.inputs["Emission Color"].default_value=(.57,.025,.002,1)
    bs.inputs["Emission Strength"].default_value=heat_top
    output=node(n,"ShaderNodeOutputMaterial","",520,90);l.new(bs.outputs[0],output.inputs[0])
    return m

basalt=rockmat("Basalt | graphite crust",(.044,.036,.039))
char=rockmat("Basalt | red-hot underside",(.10,.024,.018),.63)
bank_mat=rockmat("Basalt | fractured channel banks",(.045,.032,.036))
for sign in (-1,1):
    for j in range(26):
        x=sign*rng.uniform(30,40)
        y=-3+j*3.26+rng.uniform(-.9,.9)
        width=rng.uniform(1.7,4.7);length=rng.uniform(1.5,4.0)
        v=[]
        for edge in range(8):
            a=math.tau*edge/8;rough=rng.uniform(.67,1.19)
            v.append((width*math.cos(a)*rough,length*math.sin(a)*rough,-.42))
        v.extend([(a*.77,b*.79,rng.uniform(.021,.55)) for a,b,c in v[:]])
        o=mesh(f"Black bank {'W' if sign<0 else 'E'} {j+1:02d}",v,
            [tuple(range(8,16))]+[(i,(i+1)%8,(i+1)%8+8,i+8) for i in range(8)],
            crustcol,bank_mat)
        o.location=(x,y,-5.13)
    bevel=o.modifiers.new("Eroded basalt edges","BEVEL")
    bevel.width=.16
    bevel.segments=2
for k in range(64):
    x=rng.uniform(-47,47)
    mid=k%2
    y=meander(x,mid)+rng.choice((-1,1))*rng.uniform(6,12.5)
    r=rng.uniform(.62,3.6)
    width=r*rng.uniform(.62,1.3)
    a=rng.uniform(0,math.tau)
    n=rng.randrange(5,11)
    xy=[]
    for i in range(n):
        t=i*math.tau/n;u=rng.uniform(.7,1.19)
        dx=math.cos(t)*r*u;dy=math.sin(t)*width*u
        xy.append((dx*math.cos(a)-dy*math.sin(a),dx*math.sin(a)+dy*math.cos(a)))
    v=[(u,v,rng.uniform(-.08,.035)) for u,v in xy]+[(u*.94,v*.94,rng.uniform(.08,.18)) for u,v in xy]
    f=[tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    sid=mesh(f"Raft {k+1:02d} | drifting crust",v,f,crustcol,basalt)
    sid.data.materials.append(char)
    for face in list(sid.data.polygons)[1:]:face.material_index=1
    sid.location=(x,y,-5.19)
    shift=rng.uniform(.85,2.5)
    side=rng.uniform(-.56,.42)
    for index,value in [(1,-1),(145,0),(289,1),(433,2),(576,3)]:
        sid.location.x=x+shift*value;sid.location.y=y+side*value
        sid.keyframe_insert(data_path="location",frame=index)

def dripping_sheet(i,x,y,w,h):
    angle=(-.91 if x>0 else .91)
    c,s=math.cos(angle),math.sin(angle)
    nx,nz=25,61
    verts=[]
    for iz in range(nz+1):
        a=iz/nz;z=-5.23+a*h
        for ix in range(nx+1):
            t=ix/nx-.5
            u=t*w*(1+.11*math.sin(a*10.5)+.16*(1-a)**5)
            v=-.30-.29*math.sin(t*38+a*13)-.30*math.sin(t*73-a*7)-.35*(1-a)**7
            verts.append((x+u*c-v*s,y+u*s+v*c,z+.19*math.sin(t*24)*a))
    faces=[]
    for iz in range(nz):
        for ix in range(nx):
            k=iz*(nx+1)+ix;faces.append((k,k+1,k+nx+2,k+nx+1))
    o=mesh(f"Cascade {i} | flowing crust and ember strands",verts,faces,fallcol,fallmat)
    set_smooth(o)
    solid=o.modifiers.new("Curtain thickness","SOLIDIFY")
    solid.thickness=.18
    o["motion"]="Procedural shader advection moves down +Z in sampling space"
    return o

falls=[(-36,24,7,37),(39,43,6,48),(-41,88,10,58),(34,101,5,40),(-26,113,3.6,61),(28,-15,5,55)]
for i,data in enumerate(falls,1):dripping_sheet(i,*data)

def ember_material(name,c,power):
    m,n,l=material(name)
    m.diffuse_color=(*c,1)
    out=node(n,"ShaderNodeOutputMaterial","",245,0)
    sh=node(n,"ShaderNodeEmission","",0,0)
    sh.inputs[0].default_value=(*c,1);sh.inputs[1].default_value=power
    l.new(sh.outputs[0],out.inputs[0])
    return m

ember=ember_material("Incandescent spatter | orange gold",(1,.32,.043),5.7)
rim=ember_material("Lava bubble | thin glowing rim",(1,.21,.022),2.7)
shadow=rockmat("Lava bubble | thin skin",(.117,.039,.022),.10)
def redirect(obj,col):
    for a in list(obj.users_collection):a.objects.unlink(obj)
    col.objects.link(obj)

bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1)
proto=bpy.context.object
proto.name="Ember geometry master"
proto.data.materials.append(ember)
redirect(proto,effectcol)
proto.hide_render=True;proto.hide_set(True)

def shape_instance(name,sample,col):
    obj=bpy.data.objects.new(name,sample.data)
    col.objects.link(obj)
    return obj
for i in range(57):
    if i<19:
        x,y,w,_=falls[i%len(falls)]
        x+=rng.uniform(-w,w);y+=rng.uniform(-w,w)
    else:
        x=rng.uniform(-37,39); y=meander(x,i%2)+rng.uniform(-6,6)
    z=-5.16
    obj=shape_instance(f"Hot spatter {i+1:02d}",proto,effectcol)
    obj.rotation_euler=(rng.uniform(-1,1),rng.uniform(-1,1),rng.uniform(-1,1))
    phase=rng.randrange(87,166)
    length=rng.randrange(20,44)
    height=rng.uniform(.65,5.4)
    radius=rng.uniform(.04,.145)
    dx=rng.uniform(-1.7,2.45)
    dy=rng.uniform(-.59,1.1)
    if 19 <= i < 22:
        x,y=(32.7+(i-19)*.67,11.8+(i-19)*.73)
        phase,length,height=(128+(i-19)*3,31,1.8+.17*(i-19))
    for offset,t,size in [(-1,0,0),(0,0,1),(length//2,.5,.77),(length,1,0)]:
        h=4*t*(1-t)*height
        obj.location=(x+dx*t,y+dy*t,z+h)
        obj.scale=(radius*size,radius*.7*size,radius*(1.10+.2*t)*size)
        for prop in ("location","scale"):obj.keyframe_insert(data_path=prop,frame=phase+offset)
    for f in obj.animation_data.action.layers[0].strips[0].channelbag(obj.animation_data.action_slot).fcurves:
        f.modifiers.new("CYCLES")
bpy.ops.mesh.primitive_torus_add(major_segments=24,minor_segments=8,major_radius=1,minor_radius=.066)
ring=bpy.context.object;ring.name="Bubble ring master";ring.data.materials.append(rim);redirect(ring,effectcol)
ring.hide_render=True;ring.hide_set(True)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1)
shell=bpy.context.object;shell.name="Bubble dome master";shell.data.materials.append(shadow);redirect(shell,effectcol)
shell.hide_render=True;shell.hide_set(True);set_smooth(shell)
for j in range(26):
    x=rng.uniform(-34,34);y=meander(x,j%2)+rng.uniform(-6,6)
    rad=rng.uniform(.22,.93);phase=rng.randrange(84,161)
    life=rng.randrange(23,43)
    if j==0:
        x,y,rad,phase,life=(29.2,13.6,.54,131,28)
    for template in (ring,shell):
        o=shape_instance(f"Bubble {j+1:02d} | "+("rim" if template==ring else "dome"),template,effectcol)
        for frame,t,scl in [(phase-2,0,0),(phase,0,.38),(phase+life//2,.5,1),
                           (phase+life-5,.86,1.13),(phase+life,1,0)]:
            o.location=(x+t*1.2,y,-5.16+(0 if template==ring else -.06))
            o.scale=(rad*scl,rad*scl*.78,rad*scl*(.14 if template==ring else .51*(1-t*.36)))
            for prop in ("location","scale"):o.keyframe_insert(data_path=prop,frame=frame)
        for f in o.animation_data.action.layers[0].strips[0].channelbag(o.animation_data.action_slot).fcurves:
            f.modifiers.new("CYCLES")

def haze_mat():
    m,n,l=material("Volcanic haze | low density, no external volume")
    tex=node(n,"ShaderNodeTexCoord","Local bounds",-670,30)
    dist=node(n,"ShaderNodeVectorMath","Feathering",-477,73);dist.operation="DISTANCE"
    l.new(tex.outputs["Generated"],dist.inputs[0]);dist.inputs[1].default_value=(.5,.5,.5)
    shape=ramp(n,l,dist.outputs["Value"],[(.12,1),(.50,0)],-225,200,"Soft edges")
    tex2=noise(n,l,tex.outputs["Generated"],3.1,3,-460,-134,"Rolling hot vapor")
    value=scalar(n,l,"MULTIPLY",shape,tex2.outputs["Fac"],63,140)
    density=scalar(n,l,"MULTIPLY",value,.15,252,140)
    v=node(n,"ShaderNodeVolumePrincipled","Low hot-air haze",440,140)
    v.inputs["Color"].default_value=(.32,.20,.16,1)
    v.inputs["Anisotropy"].default_value=.20
    v.inputs["Emission Color"].default_value=(.31,.095,.027,1)
    l.new(density,v.inputs["Density"])
    emission=scalar(n,l,"MULTIPLY",density,.18,472,-155)
    l.new(emission,v.inputs["Emission Strength"])
    o=node(n,"ShaderNodeOutputMaterial","",675,140);l.new(v.outputs[0],o.inputs["Volume"])
    return m
smoke=haze_mat()
for i,(x,y,w,h) in enumerate(falls[:4]):
    bpy.ops.mesh.primitive_cube_add(size=2,location=(x,y,1.0))
    v=bpy.context.object;v.name=f"Heat haze at cascade {i+1}";redirect(v,effectcol)
    v.dimensions=(w*2.5,11+i,13+i*.75);v.data.materials.append(smoke);v.display_type="WIRE"

def area(name,loc,target,color,energy,size,size_y):
    l=bpy.data.lights.new(name,"AREA");l.energy=energy;l.color=color;l.shape="RECTANGLE";l.size=size;l.size_y=size_y
    o=bpy.data.objects.new(name,l);illum.objects.link(o);o.location=loc
    o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()
    return l
for k,y in enumerate([12,60]):
    for x in (-22,18):
        l=area(f"Lava bounce {k+1} / {x}",(x,y,-3.7),(x*.46,y+4,8),(1,.22,.055),2250,21,12)
        driver=l.driver_add("energy").driver;driver.type="SCRIPTED"
        driver.expression=f"2250 + 125*sin(frame*0.067 + {k+abs(x)*.01:.2f})"
for item in bpy.data.collections["Light Rig"].objects:
    if item.type=="LIGHT": item.data.energy*=.58
for material_old in bpy.data.materials:
    if not material_old.name.startswith("Neon ") or not material_old.node_tree:
        continue
    for emitter in material_old.node_tree.nodes:
        if emitter.type=="EMISSION":
            emitter.inputs["Strength"].default_value*=.60
        elif emitter.type=="BSDF_PRINCIPLED":
            emitter.inputs["Emission Strength"].default_value*=.60
area("Blue cave fill",(-10,48,42),(0,35,0),(.14,.33,1),2200,34,25)
area("Cool vault silhouette",(15,94,41),(0,49,1),(.20,.49,1),2600,32,19)

def camera(name,position,look,lens):
    data=bpy.data.cameras.new(name);data.lens=lens;data.clip_start=.09;data.clip_end=300
    cam=bpy.data.objects.new(name,data);cameras.objects.link(cam)
    cam.location=position;cam.rotation_euler=(Vector(look)-cam.location).to_track_quat("-Z","Y").to_euler()
    return cam
hero=camera("05 | Obsidian Gate to CP1",(0,16,37),(0,50,3),32)
detail=camera("06 | River surface and basalt",(27,14,4),(35,13,-5),29)
overview=camera("07 | The two bridge spans",(0,-6,10),(0,52,6.6),28)

scene.name="PHASE SHIFT | Lavaheart P1 · River"
scene["source_blend_sha256"]=version
scene["reference"]="USGS Hawaiian Volcano Observatory | Kilauea Fissure 8 | 2018"
scene["scope"]="Blender art pass on the original Obsidian Gate to CP1 map"
scene["source_note"]="Existing map collections, named bridge lifts, Relay and CP1 retained."
scene.render.engine="BLENDER_EEVEE"
scene.view_settings.view_transform="AgX"
scene.view_settings.look="AgX - Medium High Contrast"
scene.view_settings.exposure=-.46
scene.render.resolution_x=1350
scene.render.resolution_y=810
scene.render.resolution_percentage=51 if preview else 100
scene.render.image_settings.file_format="PNG"
scene.render.image_settings.color_mode="RGB"
scene.render.use_file_extension=True
scene.render.film_transparent=False
if hasattr(scene,"eevee") and hasattr(scene.eevee,"taa_render_samples"):
    scene.eevee.taa_render_samples=24 if preview else 48
scene.camera=hero
scene.frame_set(145)
for screen in bpy.data.screens:
    for a in screen.areas:
        if a.type=="VIEW_3D":
            region=a.spaces.active.region_3d
            if region: region.view_perspective="CAMERA"

for img in bpy.data.images:
    if img.source=="FILE":
        assert img.packed_file or not img.filepath
assert not bpy.data.libraries
base_sections={"ObsidianGate","Pier11","Pier12","Pier13","Relay","Pier21","Pier22","Pier23","Temple","Astrarium"}
assert base_sections.issubset(bpy.data.collections.keys())
assert all(len(bpy.data.collections[n].objects)>0 for n in base_sections)
assert len(fallcol.objects)==6
assert len(river.data.polygons)==24960

if "--save" in args:
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(out/"Lavaheart-P1-Kilauea.blend"),compress=True)
if "--build-only" in args:
    print("LAVA_BUILD_COMPLETE",list(base_sections),len(river.data.polygons),version,flush=True)
    raise SystemExit(0)
for shot,filename in [(hero,"Lavaheart-Overview"),(detail,"Lavaheart-River-Detail"),(overview,"Lavaheart-Bridge-Layout")]:
    scene.camera=shot
    if preview and shot==overview: continue
    scene.frame_set(145)
    scene.render.filepath=str(out/(filename+("-draft-b" if preview else "")+".png"))
    bpy.ops.render.render(write_still=True)
print("LAVA_BUILD_COMPLETE",list(base_sections),len(river.data.polygons),version)
