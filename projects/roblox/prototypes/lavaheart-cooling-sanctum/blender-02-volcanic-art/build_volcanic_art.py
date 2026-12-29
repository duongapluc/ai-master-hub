"""Art pass on the verified Cooling Sanctum Blender scene."""
import bpy
from mathutils import Vector
import hashlib
import math
import random
import sys
from pathlib import Path

scene=bpy.context.scene
base=Path(bpy.data.filepath)
sha=hashlib.sha256(base.read_bytes()).hexdigest()
assert sha=="c79a3be778633dec343dd021c08cb535ffcbc9edd5970e1711fc37854685d1d6",sha
args=sys.argv[sys.argv.index("--")+1:]
out=Path(args[0])
rng=random.Random(872901)
base_collection=bpy.data.collections["LAVAHEART | 02 Cooling Sanctum"]

def collection(name,parent=None):
    c=bpy.data.collections.new(name)
    (parent or scene.collection).children.link(c)
    return c

art=collection("LAVAHEART | Cooling Sanctum art pass")
geology=collection("01 Fractured basalt and vaulted cave",art)
magma=collection("02 Molten cascades and cooling basin",art)
craft=collection("03 Weathered sanctuary detail",art)
air=collection("04 Local heat haze and spatter",art)
lighting=collection("05 Art lights and cameras",art)

def w(u,v,z):
    return (91+v,92+u,z)

def mesh(name,vertices,faces,material,where):
    data=bpy.data.meshes.new(name)
    data.from_pydata(vertices,[],faces)
    data.update()
    obj=bpy.data.objects.new(name,data)
    where.objects.link(obj)
    if material is not None:
        data.materials.append(material)
    return obj

def node(nodes,kind,label,x,y):
    n=nodes.new(kind)
    n.label=label
    n.location=(x,y)
    return n

def material(name,diffuse):
    m=bpy.data.materials.new(name)
    m.use_nodes=True
    m.diffuse_color=(*diffuse,1)
    nt=m.node_tree
    return m,nt.nodes,nt.links

def blend_ramp(nodes,links,socket,stops,x,y):
    n=node(nodes,"ShaderNodeValToRGB","",x,y)
    links.new(socket,n.inputs[0])
    for i,(pos,col) in enumerate(stops):
        e=n.color_ramp.elements[i] if i<2 else n.color_ramp.elements.new(pos)
        e.position=pos
        e.color=(*col,1)
    return n.outputs[0]

def noise(nodes,links,socket,scale,detail,x,y):
    n=node(nodes,"ShaderNodeTexNoise","",x,y)
    n.inputs["Scale"].default_value=scale
    n.inputs["Detail"].default_value=detail
    n.inputs["Roughness"].default_value=.70
    links.new(socket,n.inputs["Vector"])
    return n.outputs["Fac"]

def rock_material(name,surface):
    m,n,l=material(name,surface)
    bs=next(o for o in n if o.type=="BSDF_PRINCIPLED")
    bs.inputs["Roughness"].default_value=.82
    bs.location=(630,60)
    coords=node(n,"ShaderNodeTexCoord","",-810,60).outputs["Object"]
    shear=node(n,"ShaderNodeVectorMath","Layered cooling",-630,190)
    shear.operation="MULTIPLY"
    shear.inputs[1].default_value=(.33,.33,2.85)
    l.new(coords,shear.inputs[0])
    layers=noise(n,l,shear.outputs[0],.79,3,-406,160)
    cu=noise(n,l,coords,5.7,3,-420,-228)
    color=blend_ramp(n,l,layers,[(.15,tuple(k*.40 for k in surface)),
            (.48,surface),(.89,tuple(k*1.88 for k in surface))],-120,180)
    l.new(color,bs.inputs["Base Color"])
    a=node(n,"ShaderNodeBump","Fractured layers",155,-170)
    a.inputs["Strength"].default_value=.48
    a.inputs["Distance"].default_value=.21
    l.new(layers,a.inputs["Height"])
    b=node(n,"ShaderNodeBump","Pitted volcanic rock",390,-168)
    b.inputs["Strength"].default_value=.32
    b.inputs["Distance"].default_value=.075
    l.new(cu,b.inputs["Height"])
    l.new(a.outputs[0],b.inputs["Normal"])
    l.new(b.outputs[0],bs.inputs["Normal"])
    return m

rocks=[rock_material("Caldera | basalt strata "+str(i),rgb) for i,rgb in enumerate(
    [(.058,.053,.052),(.074,.072,.074),(.082,.061,.048),(.047,.051,.056)])]
cooled=rock_material("Caldera | chilled slab rinds",(.064,.073,.079))
oxide=rock_material("Caldera | copper oxide in the relief",(.17,.090,.045))

def glow(name,col,power):
    m,n,l=material(name,col)
    b=next(o for o in n if o.type=="BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value=(*col,1)
    b.inputs["Emission Color"].default_value=(*col,1)
    b.inputs["Emission Strength"].default_value=power
    return m

cinder=glow("Caldera | glowing cinder",(1,.17,.016),5)
copper_line=glow("Sanctuary | worn copper relief",(.26,.129,.053),.07)
fern_light=glow("Sanctuary | cyan etching",(.018,.47,.36),1.15)

def irregular_column(name,u,v,bottom,height,r,mat,where,lean=(0,0),hung=False):
    n=rng.choice((7,8,9))
    factors=[rng.uniform(.79,1.23) for _ in range(n)]
    rotation=rng.uniform(0,math.tau)
    verts=[]
    rings=((0,.17),(.26,.46),(.55,.73),(.81,.97),(1,1.20)) if hung else (
        (0,1.04),(.22,.99),(.48,.85),(.76,.82),(1,.62))
    for k,(amount,profile) in enumerate(rings):
        bend=amount*amount
        for i in range(n):
            a=rotation+math.tau*i/n+.045*k
            rad=r*profile*factors[i]*rng.uniform(.89,1.12)
            x=u+math.cos(a)*rad+lean[0]*bend
            y=v+math.sin(a)*rad+lean[1]*bend
            z=bottom+height*amount+height*rng.uniform(-.041,.041)
            verts.append(w(x,y,z))
    faces=[tuple(reversed(range(n))),tuple(range(4*n,5*n))]
    for row in range(4):
        for i in range(n):
            j=(i+1)%n
            if (i+row)%3==0:
                faces.extend(((row*n+i,row*n+j,(row+1)*n+i),
                        (row*n+j,(row+1)*n+j,(row+1)*n+i)))
            else:
                faces.append((row*n+i,row*n+j,(row+1)*n+j,(row+1)*n+i))
    return mesh(name,verts,faces,mat,where)

def polyline(name,points,radius,mat,col,closed=False):
    cu=bpy.data.curves.new(name,"CURVE")
    cu.dimensions="3D"
    cu.resolution_u=1
    cu.bevel_depth=radius
    cu.bevel_resolution=2
    cu.use_fill_caps=True
    s=cu.splines.new("POLY")
    s.points.add(len(points)-1)
    for p,q in zip(s.points,points):
        p.co=(*w(*q),1)
    s.use_cyclic_u=closed
    o=bpy.data.objects.new(name,cu)
    col.objects.link(o)
    cu.materials.append(mat)
    return o

# Irregular inner rock faces leave the central sightline and traversal envelope clear.
for side in (-1,1):
    for j in range(15):
        v=48.4+j*4.7+rng.uniform(-.73,.73)
        u=side*rng.uniform(23.9,27.3)
        irregular_column(f"Layered basalt wall {side} {j:02d}",u,v,-4.0,rng.uniform(17.,27.),
             rng.uniform(2.15,3.7),rng.choice(rocks),geology,(side*rng.uniform(-2.8,-.7),rng.uniform(-2,2)))
    for j in range(12):
        v=50+j*5.88+rng.uniform(-1,1)
        u=side*rng.uniform(12.7,20.5)
        top=rng.uniform(22.0,28.8)
        bottom=rng.uniform(10.5,17.1)
        irregular_column("Stalactite over sanctuary flank",u,v,bottom,top-bottom,
             rng.uniform(1.46,3.53),rng.choice(rocks),geology,(rng.uniform(-1.6,1.7),rng.uniform(-1.6,1.6)),True)
    for j in range(11):
        u=side*rng.uniform(20.5,23.5)
        v=rng.uniform(87,103)
        irregular_column("Basalt talus around end wall",u,v,rng.uniform(-.13,.03),
             rng.uniform(.56,2.62),rng.uniform(.42,1.50),rng.choice(rocks),geology,
             (rng.uniform(-.22,.31),rng.uniform(-.3,.3)))
    for j in range(12):
        v=rng.uniform(65.0,85.2)
        u=side*rng.uniform(10.7,14.4)
        irregular_column("Broken basalt at the thermal bank",u,v,-4.6,rng.uniform(.8,2.5),
             rng.uniform(.64,1.67),rng.choice(rocks),geology,(rng.uniform(-.2,.4),rng.uniform(-.2,.4)))
for i in range(11):
    u=-20+i*4.2
    v=111+rng.uniform(-1.5,1.20)
    bottom=rng.uniform(13,18)
    irregular_column("Hanging fractured roof over CP2",u,v,bottom,rng.uniform(8.0,14.0),
         rng.uniform(1.4,3.6),rng.choice(rocks),geology,(rng.uniform(-.9,.9),rng.uniform(-.8,.8)),True)

# The open chamber becomes a cavern, with warped rock arches in front of the old ceiling.
for j,v in enumerate((56,71,89,105)):
    for side in (-1,1):
        centers=[]
        for k in range(7):
            t=k/6
            centers.append((side*(24-11*t),v+math.sin(t*math.pi)*1.45,12.4+13.7*t+1.35*math.sin(t*2.4)))
        vertices=[]
        for k,(u,y,z) in enumerate(centers):
            radius=1.65+1.1*math.sin((k+1)*.63)**2
            for n in range(7):
                a=math.tau*n/7
                h=radius*rng.uniform(.82,1.21)
                vertices.append(w(u+h*math.cos(a),y+h*math.sin(a)*.73,z+h*math.cos(a+.8)*.65))
        faces=[]
        for k in range(6):
            for i in range(7):
                a,b=k*7+i,k*7+(i+1)%7
                faces.extend(((a,b,b+7),(a,b+7,a+7)))
        mesh("Fractured cave shoulder",vertices,faces,rocks[j%4],geology)

# The basin retaining faces fill the previous gap under the daylighted decking.
for end in (64.91,85.09):
    for side in (-1,1):
        for j in range(6):
            u=side*(4.96+1.78*j)
            irregular_column("Layered sill below the lava terrace",u,end,-4.82,3.12,1.15,
                rng.choice(rocks),geology,(rng.uniform(-.16,.16),0))

# Compact edge weathering and relief. All added basalt sits outside the walk path.
for side in (-1,1):
    for k,v in enumerate((52.8,58.8,62.4,89.5,99.4,105.5)):
        u=side*(19.9+rng.uniform(-.48,.45))
        irregular_column("Hewn basalt buttress foot",u,v,-.01,rng.uniform(.5,.95),
              rng.uniform(.63,.97),cooled,geology)
    for n,v in enumerate((59.0,91.0,103.0)):
        u=side*20.16
        z0=1.5
        polyline("Oxidized terrace edge",
           [(u,v-.75,z0),(u,v-.87,3.11),(u,v-.69,4.22),(u,v-.53,6.5)],.064,oxide,craft)
        for level in (2.15,2.65,3.18,8.6):
            polyline("Etched counterfort seam",[(u-.35,v-.9,level),(u+.31,v-.9,level+.09)],
                 .040,copper_line,craft)
for side in (-1,1):
    for i in range(5):
        a=side*(6.9+i*1.6)
        top=10.2-.22*i
        polyline("Inset geothermal seal around CP2",[(a,109.62,1.1),(a,109.62,top-1.15),
          (a-.19*side,109.60,top),(a-1.0*side,109.60,top+.4)],.046,copper_line,craft)
        if i%2==0:
            polyline("Sealed seam illuminated by CP2",
               [(a,109.6,5.4),(a,109.6,5.82),(a-.37*side,109.6,6.17)],
               .047,fern_light,craft)
for u in (-9.0,9.0):
    for v in (61.7,87.2):
        base_circ=[(u+.86*math.cos(i*math.tau/8),v+.86*math.sin(i*math.tau/8),.12) for i in range(8)]
        polyline("Carved vents above the lava channel",base_circ,.04,oxide,craft,True)

# A new lava shader is scoped to the Cooling Sanctum art layer.
def lava_material(name,vertical):
    m,n,l=material(name,(.8,.075,.009))
    bs=next(o for o in n if o.type=="BSDF_PRINCIPLED")
    bs.inputs["Roughness"].default_value=.52
    tex=node(n,"ShaderNodeTexCoord","Melt coordinates",-1030,120)
    anim=node(n,"ShaderNodeCombineXYZ","Animated lava advection",-980,-130)
    ch=anim.inputs["Z" if vertical else "X"]
    d=ch.driver_add("default_value").driver
    d.type="SCRIPTED"
    d.expression="(frame-1)*"+(".075" if vertical else ".043")
    add=node(n,"ShaderNodeVectorMath","",-800,135)
    add.operation="ADD"
    l.new(anim.outputs[0],add.inputs[0])
    l.new(tex.outputs["Object"],add.inputs[1])
    scale=node(n,"ShaderNodeVectorMath","Stretched ribbons",-600,150)
    scale.operation="MULTIPLY"
    scale.inputs[1].default_value=(1.2,1.5,.24) if vertical else (.95,.26,1.2)
    l.new(add.outputs[0],scale.inputs[0])
    f=noise(n,l,scale.outputs[0],1.67,4,-400,172)
    l.new(blend_ramp(n,l,f,[(.22,(.19,.007,.001)),(.46,(.71,.043,.002)),
          (.66,(1,.23,.008)),(.85,(1,.59,.072))],-120,210),bs.inputs["Emission Color"])
    noise2=noise(n,l,add.outputs[0],4.28,3,-360,-140)
    multiplier=node(n,"ShaderNodeMath","Break up hottest edges",133,18)
    multiplier.operation="MULTIPLY"
    multiplier.inputs[1].default_value=2.10 if vertical else 1.90
    mask=blend_ramp(n,l,f,[(.21,(0,0,0)),(.43,(.07,.07,.07)),
          (.54,(.8,.8,.8)),(.73,(1,1,1))],-106,0)
    l.new(mask,multiplier.inputs[0])
    l.new(multiplier.outputs[0],bs.inputs["Emission Strength"])
    bump=node(n,"ShaderNodeBump","Wrinkled surface",125,-230)
    bump.inputs["Strength"].default_value=.39
    bump.inputs["Distance"].default_value=.13
    l.new(noise2,bump.inputs["Height"])
    l.new(bump.outputs[0],bs.inputs["Normal"])
    bs.inputs["Base Color"].default_value=(.053,.024,.018,1)
    bs.location=(390,160)
    return m

fall_mat=lava_material("Caldera | ribbon lava over broken rock",True)
surface_mat=lava_material("Caldera | cooling basin with flowing crust",False)
basin=bpy.data.objects["Active lava blocking the crossing"]
basin.data.materials[0]=surface_mat

# Two curtains feed the existing trench well outside the crossing.
for side,v0,peak,width in [(-1,77.9,16.4,5.7),(1,72.4,13.0,4.8)]:
    nu,nz=33,63
    verts=[]
    for iz in range(nz+1):
        t=iz/nz
        z=-3.61+t*peak
        for ix in range(nu+1):
            q=ix/nu-.5
            y=v0+q*width*(1+.26*(1-t)**2)+.45*math.sin(2.7*t+2*q)
            u=side*(10.78+9.8*t**2.9+.36*math.sin(26*q+9*t)+.20*math.sin(49*q-19*t))
            verts.append(w(u,y,z+.19*math.sin(15*q)))
    faces=[]
    for iz in range(nz):
        for ix in range(nu):
            k=iz*(nu+1)+ix
            faces.append((k,k+1,k+nu+2,k+nu+1))
    stream=mesh("Lava curtain | recessed natural feeder",verts,faces,fall_mat,magma)
    stream["purpose"]="Visual lava outside the intended traversal envelope"
    for f in stream.data.polygons:
        f.use_smooth=True
    mod=stream.modifiers.new("Folded sheet thickness","SOLIDIFY")
    mod.thickness=.13
    for i in range(6):
        v=v0+(i-2.5)*.79
        irregular_column("Lava lip basalt",side*(20.5+rng.uniform(.26,1.15)),v,peak-4.2,
           rng.uniform(1.0,2.9),rng.uniform(.73,1.42),rng.choice(rocks),magma,
           (side*.21,rng.uniform(-.2,.2)))
    for i in range(4):
        center=v0+(i-1.5)*1.02
        polyline("Molten runoff vein",[(side*11.15,center,-3.11),(side*9.93,center+.24,-3.06),
          (side*8.54,center-.45,-3.1),(side*7.45,center-.62,-3.12)],.075+i*.008,fall_mat,magma)

def mist_material():
    m,n,l=material("Caldera | thin warm vent vapor",(.35,.25,.20))
    n.clear()
    t=node(n,"ShaderNodeTexCoord","",-800,100)
    dist=node(n,"ShaderNodeVectorMath","Falloff",-650,160)
    dist.operation="DISTANCE"
    dist.inputs[1].default_value=(.5,.5,.45)
    l.new(t.outputs["Generated"],dist.inputs[0])
    d=blend_ramp(n,l,dist.outputs["Value"],[(.10,(.08,.08,.08)),(.50,(0,0,0))],-390,140)
    turbulence=noise(n,l,t.outputs["Generated"],3.6,3,-440,-120)
    mult=node(n,"ShaderNodeMath","Feathered turbulence",-100,120)
    mult.operation="MULTIPLY"
    l.new(d,mult.inputs[0])
    l.new(turbulence,mult.inputs[1])
    volume=node(n,"ShaderNodeVolumePrincipled","Local vapor",140,100)
    volume.inputs["Color"].default_value=(.59,.36,.22,1)
    volume.inputs["Anisotropy"].default_value=.20
    l.new(mult.outputs[0],volume.inputs["Density"])
    output=node(n,"ShaderNodeOutputMaterial","",380,100)
    l.new(volume.outputs[0],output.inputs["Volume"])
    return m

haze=mist_material()
for side,v in [(-1,77.8),(1,73.9)]:
    verts=[w(u,y,z) for z in (-3.8,5.3) for u,y in (
        (side*10.7-4.,v-5),(side*10.7+4.,v-5),(side*10.7+4.,v+5),(side*10.7-4.,v+5))]
    mesh("Warm vapor off the circuit",verts,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),
        (2,3,7,6),(3,0,4,7)],haze,air)
    for i in range(24):
        u=side*rng.uniform(8.2,14.7)
        v2=v+rng.uniform(-3.6,3.7)
        size=rng.uniform(.037,.10)
        h=rng.uniform(.95,5.4)
        when=rng.randrange(141,222)
        length=rng.randrange(23,53)
        obj=mesh("Incandescent speck",[(0,0,.80),(0,0,-.8),(.5,0,0),(0,.5,0),
             (-.5,0,0),(0,-.5,0)],[(0,2,3),(0,3,4),(0,4,5),(0,5,2),(1,3,2),(1,4,3),(1,5,4),(1,2,5)],cinder,air)
        for j,t in enumerate((0,.48,1)):
            obj.location=w(u-side*t*.85,v2+t*.42,-2.91+4*h*t*(1-t))
            factor=(0,1,0)[j]*size
            obj.scale=(factor,factor,factor*2.0)
            for prop in ("location","scale"):
                obj.keyframe_insert(prop,frame=when+round(length*t))
        for layer in obj.animation_data.action.layers:
            for strip in layer.strips:
                for f in strip.channelbag(obj.animation_data.action_slot).fcurves:
                    f.modifiers.new("CYCLES")

def light(name,pos,target,color,power,size,kind="AREA"):
    d=bpy.data.lights.new(name,kind)
    d.color=color
    d.energy=power
    # Fill contributes soft bounce. The falls and end wall keep their key-light shadows.
    if hasattr(d,"use_shadow") and (kind=="POINT" or name in {
        "Through the cool reaches","High rim from the cave mouth","Warm pickup on the sanctuary facing"
    }):
        d.use_shadow=False
    o=bpy.data.objects.new(name,d)
    lighting.objects.link(o)
    o.location=w(*pos)
    if kind=="AREA":
        d.shape="DISK"
        d.size=size
        o.rotation_euler=(Vector(w(*target))-o.location).to_track_quat("-Z","Y").to_euler()
    else:
        d.shadow_soft_size=size
    return d

for u,v in ((-13.8,76.0),(14.5,72.8)):
    light("Warm reflection from lava curtain",(u,v,1.4),(u*.86,v+2,9),(1,.23,.058),3180,8)
    light("Low spill at the basin",(u*.70,v+.9,-.16),(0,0,0),(1,.25,.065),395,2.0,"POINT")
light("Through the cool reaches",(-4,81,18),(1,103,1),(.23,.64,1),3720,14)
light("CP2 stone relief",(6,104,10.8),(0,110,5),(.19,.85,.79),2050,7)
light("High rim from the cave mouth",(-7,61,16),(0,76,1),(.52,.51,1),1000,12)
light("Warm pickup on the sanctuary facing",(-6,70,6),(-3,56,1),(1,.36,.13),1100,11)

def camera(name,pos,target,lens):
    data=bpy.data.cameras.new(name)
    data.lens=lens
    data.clip_start=.09
    data.clip_end=365
    obj=bpy.data.objects.new(name,data)
    lighting.objects.link(obj)
    obj.location=w(*pos)
    obj.rotation_euler=(Vector(w(*target))-obj.location).to_track_quat("-Z","Y").to_euler()
    return obj

hero=camera("13 | Magma chamber and split basalt banks",(-3.4,49.5,11.65),(0,82.6,4.6),22.5)
cp2=camera("14 | Cooling causeway and subterranean altar",(2.2,61.1,6.15),(0,93.3,3.8),25)
scene.camera=hero
scene.frame_set(204)
scene["art_pass_source_sha256"]=sha
scene["art_pass_focus"]="Cooling basin and atrium from the convergence terrace to CP2"
scene.render.resolution_x=1536
scene.render.resolution_y=960
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.view_settings.exposure=-.20
if hasattr(scene,"eevee") and hasattr(scene.eevee,"taa_render_samples"):
    scene.eevee.taa_render_samples=48
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/"Lavaheart-Cooling-Sanctum-Art.blend"),compress=True)
print("ART_PASS_SAVED",len(art.all_objects),"art objects",flush=True)
if "--render" in args:
    for cam,frame,name in [(hero,204,"Cooling-Magma-Chamber.png"),(cp2,280,"Cooling-Causeway-CP2.png")]:
        scene.camera=cam
        scene.frame_set(frame)
        scene.render.filepath=str(out/name)
        bpy.ops.render.render(write_still=True)
