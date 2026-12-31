"""Build an editable concept scene from the Forge route manifest."""
from pathlib import Path
import json
import math
import random
import sys
import bpy
from mathutils import Vector, Euler, Matrix

DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR))
from polish_impact import polish
rng=random.Random(2918)
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.render.engine="BLENDER_EEVEE"
scene.render.resolution_x=1300
scene.render.resolution_y=820
scene.render.resolution_percentage=100
scene.render.fps=30
scene.view_settings.view_transform="AgX"
scene.view_settings.exposure=.46
scene.view_settings.look="AgX - Medium High Contrast"
scene.render.image_settings.file_format="PNG"
scene.frame_start=1
scene.frame_end=180
scene.world.use_nodes=True
bg=scene.world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value=(.048,.028,.016,1)
bg.inputs["Strength"].default_value=.21

def collection(name):
    c=bpy.data.collections.new(name)
    scene.collection.children.link(c)
    return c

route=collection("01 · Bề mặt và cấu kiện")
terrain=collection("02 · Vách và cột basalt")
fx=collection("03 · Dung nham và va chạm")
lighting=collection("04 · Đèn và camera")

def world(pt):
    x,y,z=pt
    return Vector((x,z-162,y))

def move_to(obj, col):
    for cc in list(obj.users_collection):
        cc.objects.unlink(obj)
    col.objects.link(obj)

def srgb(x):
    return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4

def color(hex_code):
    return tuple(srgb(int(hex_code[n:n+2],16)/255) for n in (0,2,4))+(1,)

cache={}
def mineral(name, hex_code, glow=False):
    key=(hex_code,glow)
    if key in cache:
        return cache[key]
    m=bpy.data.materials.new(name+" "+hex_code)
    m.diffuse_color=color(hex_code)
    m.use_nodes=True
    n=m.node_tree.nodes
    link=m.node_tree.links.new
    bs=n.get("Principled BSDF")
    if glow:
        bs.inputs["Base Color"].default_value=color(hex_code)
        bs.inputs["Emission Color"].default_value=color(hex_code)
        bs.inputs["Emission Strength"].default_value=3.8
        bs.inputs["Roughness"].default_value=.35
    else:
        rgb=color(hex_code)
        noise=n.new("ShaderNodeTexNoise")
        noise.inputs["Scale"].default_value=3.8
        noise.inputs["Detail"].default_value=3.3
        noise.inputs["Roughness"].default_value=.72
        noise2=n.new("ShaderNodeTexNoise")
        noise2.inputs["Scale"].default_value=19
        noise2.inputs["Detail"].default_value=2.4
        tex=n.new("ShaderNodeTexCoord")
        link(tex.outputs["Object"],noise.inputs["Vector"])
        link(tex.outputs["Object"],noise2.inputs["Vector"])
        ramp=n.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position=.22
        ramp.color_ramp.elements[0].color=tuple(c*.49 for c in rgb[:3])+(1,)
        ramp.color_ramp.elements[1].position=.82
        ramp.color_ramp.elements[1].color=tuple(min(1,c*1.62) for c in rgb[:3])+(1,)
        link(noise.outputs["Fac"],ramp.inputs[0])
        link(ramp.outputs["Color"],bs.inputs["Base Color"])
        bump=n.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value=.38
        bump.inputs["Distance"].default_value=.16
        link(noise2.outputs["Fac"],bump.inputs["Height"])
        link(bump.outputs["Normal"],bs.inputs["Normal"])
        bs.inputs["Roughness"].default_value=.65
        if "rail" in name or "Vent" in name:
            bs.inputs["Metallic"].default_value=.55
    cache[key]=m
    return m

def fill(obj, label, material, col):
    obj.name=label
    obj.data.materials.append(material)
    move_to(obj,col)
    return obj

def rockmesh(label, point, size, seed, col, mat, column=False, tooth=False):
    rr=random.Random(seed)
    verts=[]
    n=6 if column else 8
    layers=[(-.5,.73),(-.30,1.0),(.24,.92),(.50,.78)] if not tooth else [(-.5,.12),(-.2,.48),(.17,.84),(.5,1.0)]
    for j,(z,r) in enumerate(layers):
        for i in range(n):
            angle=i*math.tau/n+j*.11
            d=r*rr.uniform(.74,1.1)
            verts.append((math.cos(angle)*d*size[0]/2,math.sin(angle)*d*size[1]/2,
                          (z+rr.uniform(-.04,.04))*size[2]))
    faces=[tuple(reversed(range(n))),tuple(range(n*3,n*4))]
    for j in range(3):
        for i in range(n):
            a=j*n+i
            b=j*n+(i+1)%n
            faces += [(a,b,b+n),(a,b+n,a+n)]
    mesh=bpy.data.meshes.new(label)
    mesh.from_pydata(verts,[],faces)
    mesh.update()
    obj=bpy.data.objects.new(label,mesh)
    col.objects.link(obj)
    obj.location=point
    mesh.materials.append(mat)
    return obj

def cube(label, pos, size, mat, col, bevel=.08):
    bpy.ops.mesh.primitive_cube_add(size=1,location=pos)
    obj=fill(bpy.context.object,label,mat,col)
    obj.scale=size
    if bevel>0:
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        mod=obj.modifiers.new("Worn edges","BEVEL")
        mod.width=min(bevel,min(size)*.15)
        mod.segments=2
        mod.affect="EDGES"
    return obj

def light(label,pos,energy,rgb,size,kind="POINT",target=None):
    d=bpy.data.lights.new(label,kind)
    d.color=rgb
    d.energy=energy
    if kind=="POINT":
        d.use_shadow=False
    if kind=="AREA":
        d.shape="DISK"
        d.size=size
    else:
        d.shadow_soft_size=size
    obj=bpy.data.objects.new(label,d)
    lighting.objects.link(obj)
    obj.location=pos
    if target is not None:
        obj.rotation_euler=(Vector(target)-obj.location).to_track_quat("-Z","Y").to_euler()
    return obj

for i,p in enumerate(json.loads((DIR/"forge-layout.json").read_text(encoding="utf-8"))):
    label=p["name"]
    if p["fixture"]=="marker":
        continue
    if p["fixture"]=="light":
        light(label,world(p["pos"]),1750,(1,.205,.078),2.5)
        continue
    sx,sy,sz=p["size"]
    mat=mineral(label,p["hex"],p["glow"])
    if p["kind"]=="Column":
        obj=rockmesh(label,world(p["pos"]),(sx,sz,sy),i,terrain,mat,column=True)
        obj.rotation_euler.y=-(p["az"]-math.pi/2)
    elif p["kind"] in ("Obsidian","Tooth"):
        obj=rockmesh(label,world(p["pos"]),(sx,sz,sy),i,terrain,mat,tooth=p["kind"]=="Tooth")
        obj.rotation_euler=Euler((-p["ax"],p["az"],-p["ay"]))
    else:
        obj=cube(label,world(p["pos"]),(sx,sz,sy),mat,route,.06 if p["solid"] else 0)
        swap=Matrix(((1,0,0),(0,0,1),(0,1,0)))
        rx=Matrix.Rotation(p["ax"],3,"X")
        ry=Matrix.Rotation(p["ay"],3,"Y")
        rz=Matrix.Rotation(p["az"],3,"Z")
        obj.rotation_euler=(swap @ ry @ rx @ rz @ swap).to_euler()
        if label=="ShutterA":
            obj.hide_render=True
            obj.hide_set(True)

for label, where, scale in (
    ("CP2 exit terrace",(0,.94,133),(16.5,15,2.1)),
    ("First refuge",(0,7.2,160.6),(22,15.4,2.4)),
    ("Second refuge",(0,24.2,222.6),(31.9,16,2.4)),
    ("Lower cabin dock",(15,7.4,173.93),(9.45,5.87,2.0)),
    ("Upper cabin dock",(18.55,19.75,210.89),(10.2,3.82,2.1)),
    ("Lift cabin",(15,8.07,181.15),(6.6,8.4,.66)),
    ("Final gate landing",(0,31.15,251.8),(18.2,21.1,2.7)),
):
    cube(label,world(where),scale,mineral(label,"423e49"),route,.17)
def span(label,a,b,width):
    a,b=world(a),world(b)
    edge=cube(label,(a+b)*.5,(width,(b-a).length+1,.94),mineral(label,"51464c"),route,.10)
    edge.rotation_euler=(b-a).to_track_quat("Y","Z").to_euler()
span("Shared access from CP2",(0,1.6,140),(0,8,153),8)
span("Shared final ascent",(0,24.95,230),(0,31.8,242),8)
span("Ascent from upper cabin",(18.5,20.37,210.2),(13.5,24.95,216.4),6)
for x in (-8,8):
    cube("Gate basalt pillar",world((x,37,253)),(3.2,3.8,10),mineral("Gate basalt","584658"),route,.23)
    cube("Gate amber reveal",world((x*.83,37,252)),(.34,.19,7.8),mineral("Amber","ef6a32",True),route,0)
cube("Gate upper beam",world((0,42,253)),(18,4,2),mineral("Gate lintel","44323a"),route,.3)

lava=bpy.data.materials.new("Basalt crust over incandescent lava")
lava.use_nodes=True
nodes=lava.node_tree.nodes
link=lava.node_tree.links.new
n=nodes.new("ShaderNodeTexNoise")
n.inputs["Scale"].default_value=1.68
n.inputs["Detail"].default_value=4.1
n.inputs["Roughness"].default_value=.72
uv=nodes.new("ShaderNodeTexCoord")
link(uv.outputs["Object"],n.inputs["Vector"])
v=nodes.new("ShaderNodeTexVoronoi")
v.feature="DISTANCE_TO_EDGE"
v.inputs["Scale"].default_value=.43
link(uv.outputs["Object"],v.inputs["Vector"])
mix=nodes.new("ShaderNodeMath")
mix.operation="ADD"
mul=nodes.new("ShaderNodeMath")
mul.operation="MULTIPLY"
mul.inputs[1].default_value=.16
link(n.outputs["Fac"],mul.inputs[0])
link(mul.outputs[0],mix.inputs[0])
link(v.outputs["Distance"],mix.inputs[1])
plates=nodes.new("ShaderNodeTexNoise")
plates.inputs["Scale"].default_value=.19
plates.inputs["Detail"].default_value=2.6
link(uv.outputs["Object"],plates.inputs["Vector"])
disperse=nodes.new("ShaderNodeMapRange")
disperse.inputs["From Min"].default_value=.22
disperse.inputs["From Max"].default_value=.71
disperse.inputs["To Min"].default_value=-.12
disperse.inputs["To Max"].default_value=.25
link(plates.outputs["Fac"],disperse.inputs["Value"])
patch=nodes.new("ShaderNodeMath")
patch.operation="ADD"
link(mix.outputs[0],patch.inputs[0])
link(disperse.outputs["Result"],patch.inputs[1])
r=nodes.new("ShaderNodeValToRGB")
r.color_ramp.elements.remove(r.color_ramp.elements[1])
for i,(pos,hex_code) in enumerate(((.08,"fffac1"),(.125,"ffb92d"),(.172,"fa5816"),(.215,"ca2711"),(.27,"451d1b"),(.39,"241e25"),(.63,"17141a"))):
    e=r.color_ramp.elements[0] if i==0 else r.color_ramp.elements.new(pos)
    e.position=pos
    e.color=color(hex_code)
link(patch.outputs[0],r.inputs[0])
bs=nodes.get("Principled BSDF")
link(r.outputs["Color"],bs.inputs["Base Color"])
link(r.outputs["Color"],bs.inputs["Emission Color"])
mask=nodes.new("ShaderNodeMapRange")
mask.inputs["From Min"].default_value=.10
mask.inputs["From Max"].default_value=.29
mask.inputs["To Min"].default_value=5.6
mask.inputs["To Max"].default_value=.06
link(patch.outputs[0],mask.inputs["Value"])
link(mask.outputs[0],bs.inputs["Emission Strength"])
bs.inputs["Roughness"].default_value=.49
b=nodes.new("ShaderNodeBump")
b.inputs["Strength"].default_value=.37
b.inputs["Distance"].default_value=.19
link(n.outputs["Fac"],b.inputs["Height"])
link(b.outputs["Normal"],bs.inputs["Normal"])
# Apply scale so the noise coordinates are measured in route units.
lake=cube("Lava lake",world((0,-.1,202)),(91,149,.36),lava,fx,0)
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)

for i,(x,z,w,h) in enumerate(((-39,186,2.4,27),(39,204,2.1,34),(-40,229,3.1,28),(39,159,1.45,19))):
    cube("Lava spill basalt backing",world((x+.2,h*.5,z)),(2.3,w*1.4,h),mineral("Basalt","35272a"),terrain,.2)
    fall=cube("Lava fall",world((x-math.copysign(1.02,x),h*.5,z)),(.26,w,h),lava,fx,.03)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    for j in range(4):
        cube("Lava narrow strand",world((x-math.copysign(1.23,x),h*.5,z-w*.42+j*w*.27)),
             (.12,.08+rng.random()*.20,h*(.93+rng.random()*.07)),mineral("Falling lava",("e94c0f","ff851f","f9ac49","d43b10")[j],True),fx,0)
    light("Lavafall bounce",world((x*.87,h*.44,z)),2300,(1,.21,.09),4.8)
for x,z,h in ((-30,169,10),(-33,196,16),(-34,216,21),(33,161,9),(33,174,8),(17,200,14)):
    light("Orange bounce",world((x,h-3,z)),1450,(1,.236,.084),3.5)
light("Sky slit",world((0,53,193)),27000,(.46,.63,.89),28,"AREA",world((0,6,195)))
light("West wall skim",world((-20,21,176)),3900,(.61,.72,1),17,"AREA",world((-32,16,187)))
light("Broader warm rock fill",world((0,13,164)),9600,(1,.46,.23),17,"AREA",world((0,10,183)))
light("Far wall rim",world((0,39,233)),8250,(1,.42,.26),19,"AREA",world((0,25,261)))
for j in range(22):
    x=rng.uniform(-10.5,10.5)
    z=rng.uniform(154,167)
    if abs(x)<2 and z<155.2: continue
    slab=cube("Refuge crust tile",world((x,8.43,z)),(rng.uniform(.5,2.3),rng.uniform(.65,1.8),.10),
              mineral("Weathered basalt",rng.choice(("37323a","4a4149","5b4d49"))),route,.035)
    slab.rotation_euler.z=rng.uniform(-.13,.13)
for j in range(9):
    x=-24 if j%2==0 else 27
    z=162+j*7.5
    p=rockmesh("Terraced remnant",world((x,-.4,z)),(rng.uniform(4,7),rng.uniform(3,7),rng.uniform(.6,2.2)),
               j+1200,terrain,mineral("Lava crust shelves","3e2d30"))
light("Forge cyan edge",world((18,19,170)),2200,(.43,.87,1),11,"AREA",world((28,8,166)))

rock=rockmesh("Rolling block from basalt seam",world((-26,27.65,214)),(4.10,4.08,4.17),52,fx,mineral("Hot obsidian","493135"))
for f,where,ang in [(1,(-26,27.65,214),0),(66,(-26,10.48,162),-27.4*2.18/2.04),
                    (84,(-26,-.10,149),-27.4*2.78/2.04),(90,(-26,-6,146),-39),(91,(-26,27.65,214),0),
                    (156,(-26,10.48,162),-27.4*2.18/2.04),(174,(-26,-.10,149),-27.4*2.78/2.04)]:
    rock.location=world(where)
    rock.rotation_euler.x=ang
    rock.keyframe_insert("location",frame=f)
    rock.keyframe_insert("rotation_euler",frame=f)
for i in range(18):
    theta=i*math.tau/18
    radius=rng.uniform(.9,7.1)
    peak=rng.uniform(1.1,4.6)
    obj=rockmesh("Molten ejecta",world((-26,0,149)),(.22,.27,.39),i,fx,mineral("Ignited droplets","ff8b22",True))
    for start in (84,174):
        for step,dist,height,scale in ((-1,0,-.5,.01),(0,.45,.08,.48),(7,.55*radius,peak,1),(18,radius,.04,.25),(22,radius,-.55,.01)):
            obj.location=world((-26+dist*math.cos(theta),height,149+dist*math.sin(theta)))
            obj.scale=(scale,scale,scale)
            obj.keyframe_insert("location",frame=start+step)
            obj.keyframe_insert("scale",frame=start+step)
for j in range(2):
    bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.027,major_segments=64,minor_segments=5)
    ring=fill(bpy.context.object,"Lava impact ring",mineral("Impact crest",("fa6a17","ffae48")[j],True),fx)
    ring.location=world((-26,.18+j*.023,149))
    for start in (84,174):
        for step,scale in ((-1,.001),(j*3,1.2),(10+j*3,4.7+j),(22+j*3,.001)):
            ring.scale=(scale,scale,.4)
            ring.keyframe_insert("scale",frame=start+step)

def camera(label, at, target, lens):
    d=bpy.data.cameras.new(label)
    d.lens=lens
    obj=bpy.data.objects.new(label,d)
    lighting.objects.link(obj)
    obj.location=world(at)
    obj.rotation_euler=(world(target)-obj.location).to_track_quat("-Z","Y").to_euler()
    return obj

wide=camera("01 · Hai lối The Awakening",(5,21,121),(-1,11,186),22)
close=camera("02 · Dốc đá và hốc né",(-13,19,153),(-28,12,187),28)
forge=camera("03 · Đối trọng và buồng xả",(15.5,17,149),(28,7,171),32)
impact=camera("04 · Đá chạm hồ lava",(-16,7,139),(-26,1.1,150),42)
if hasattr(scene,"compositing_node_group"):
    tree=bpy.data.node_groups.new("Volcanic bloom","CompositorNodeTree")
    scene.compositing_node_group=tree
    tree.interface.new_socket(name="Image",in_out="OUTPUT",socket_type="NodeSocketColor")
    output=tree.nodes.new("NodeGroupOutput")
else:
    scene.use_nodes=True
    tree=scene.node_tree
    tree.nodes.clear()
    output=tree.nodes.new("CompositorNodeComposite")
source=tree.nodes.new("CompositorNodeRLayers")
glare=tree.nodes.new("CompositorNodeGlare")
if hasattr(glare,"glare_type"):
    glare.glare_type="FOG_GLOW"
    glare.quality="HIGH"
elif glare.inputs.get("Type"):
    glare.inputs["Type"].default_value="Fog Glow"
if glare.inputs.get("Threshold"):
    glare.inputs["Threshold"].default_value=1.8
tree.links.new(source.outputs["Image"],glare.inputs["Image"])
tree.links.new(glare.outputs["Image"],output.inputs["Image"])
polish(scene)
scene.camera=wide
scene.frame_set(91)
for area in bpy.context.screen.areas if bpy.context.screen else ():
    if area.type=="VIEW_3D":
        area.spaces.active.region_3d.view_perspective="CAMERA"
bpy.ops.wm.save_as_mainfile(filepath=str(DIR/"Lavaheart-The-Awakening-Forge-R1.blend"))
for camera_to_render,file,frame in [(wide,"Awakening-Forge-Overview.png",91),(close,"Awakening-Forge-Boulder.png",49),(forge,"Awakening-Forge-Shortcut.png",91),(impact,"Awakening-Forge-Impact.png",94)]:
    scene.camera=camera_to_render
    scene.frame_set(frame)
    scene.render.filepath=str(DIR/file)
    bpy.ops.render.render(write_still=True)
