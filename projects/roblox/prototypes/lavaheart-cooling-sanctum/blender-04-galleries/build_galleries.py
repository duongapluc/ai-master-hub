"""Animate the Cooling Sanctum valve gallery and wet Phase corridor."""
import bpy
from mathutils import Vector
from pathlib import Path
import hashlib
import math
import random
import sys

out = Path(sys.argv[sys.argv.index("--")+1])
scene = bpy.context.scene
source_hash = hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest()
assert source_hash == "23ab43d91c0adf490750a5cdd0681ba3a428dbabd10df87c8845b43a7b8ad505"
assert bpy.data.collections.get("LAVAHEART | Cave seepage")
rng = random.Random(81241)

def collect(name, parent):
    col = bpy.data.collections.new(name)
    parent.children.link(col)
    return col

root = collect("LAVAHEART | Valve and Phase galleries", scene.collection)
rig = collect("01 Anchor valve movement and gauges", root)
pipe = collect("02 Coolant pipes and sight glasses", root)
vent = collect("03 Pressure venting", root)
rocks = collect("04 Wet basalt in both galleries", root)
lighting = collect("05 Review lights and cameras", root)

def point(u,v,z):
    return Vector((91+v,92+u,z))

def material(name,color,rough=.63,metal=0,glow=0,coat=0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=(*color,1)
    m.use_nodes=True
    shader=next(n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
    for name,value in [("Base Color",(*color,1)),("Roughness",rough),("Metallic",metal),
                       ("Emission Color",(*color,1)),("Emission Strength",glow),("Coat Weight",coat)]:
        shader.inputs[name].default_value=value
    return m

copper=material("Gallery | warm patinated pipe",(.28,.124,.050),.44,.72,coat=.18)
bronze=material("Gallery | dark oxidized fittings",(.122,.072,.044),.62,.63)
steel=material("Gallery | brushed gunmetal",(.116,.155,.179),.43,.74)
edge=material("Gallery | worn valve rim",(.60,.319,.12),.39,.63)
teal=material("Gallery | moving cold water",(.016,.37,.47),.27,.22,.54,.55)
water_crest=material("Gallery | moving coolant tracer",(.23,.78,.92),.27,.22,.87)
ember=material("Gallery | amber needle",(.92,.37,.055),.48,.20,1.0)
ice=material("Gallery | damp white calcite",(.26,.40,.40),.52,.25,.09)
cyan=material("Gallery | dim blue guiding vein",(.055,.36,.47),.54,.13,.48)
wet=bpy.data.materials["Seepage | wet basalt"]
basalt=[bpy.data.materials[f"Caldera | basalt strata {i}"] for i in range(4)]

def mesh(name,vert,faces,mat,col):
    data=bpy.data.meshes.new(name)
    data.from_pydata(vert,[],faces)
    data.update()
    ob=bpy.data.objects.new(name,data)
    col.objects.link(ob)
    data.materials.append(mat)
    return ob

def tube(name,points,r,mat,col,closed=False):
    data=bpy.data.curves.new(name,"CURVE")
    data.dimensions="3D"
    data.bevel_depth=r
    data.bevel_resolution=3
    data.use_fill_caps=True
    spl=data.splines.new("POLY")
    spl.points.add(len(points)-1)
    for p,co in zip(spl.points,points):
        p.co=(*co,1)
    spl.use_cyclic_u=closed
    ob=bpy.data.objects.new(name,data)
    col.objects.link(ob)
    data.materials.append(mat)
    return ob

def line(name,u_v_z,r,mat,col):
    return tube(name,[point(*p) for p in u_v_z],r,mat,col)

def cylinder(name,a,b,r,mat,col,sides=14):
    axis=(b-a).normalized()
    basis=axis.cross(Vector((0,1,0)))
    if basis.length<.05:
        basis=axis.cross(Vector((0,0,1)))
    basis.normalize()
    cross=axis.cross(basis)
    vert=[p+r*(basis*math.cos(i*math.tau/sides)+cross*math.sin(i*math.tau/sides))
          for p in (a,b) for i in range(sides)]
    faces=[tuple(reversed(range(sides))),tuple(range(sides,2*sides))]
    faces.extend((i,(i+1)%sides,(i+1)%sides+sides,i+sides) for i in range(sides))
    return mesh(name,vert,faces,mat,col)

def ring_at(name,center,axis,r,thickness,mat,col):
    axis=Vector(axis).normalized()
    right=axis.cross(Vector((0,0,1))).normalized()
    up=axis.cross(right)
    return tube(name,[center+r*(right*math.cos(i*math.tau/32)+up*math.sin(i*math.tau/32))
                      for i in range(32)],thickness,mat,col,True)

def set_parent(obj,parent):
    transform=obj.matrix_world.copy()
    obj.parent=parent
    obj.matrix_world=transform

def set_keys(obj,prop,key,track=None):
    for frame,val in key:
        if track is None:
            setattr(obj,prop,val)
            obj.keyframe_insert(prop,frame=frame)
        else:
            getattr(obj,prop)[track]=val
            obj.keyframe_insert(prop,index=track,frame=frame)

scene.frame_set(1)
anchor=bpy.data.collections["04 Anchor pressure gallery"]
wheels=[anchor.objects[f"Valve {c} wheel"] for c in "ABC"]
grips=sorted((o for o in anchor.objects if o.name.startswith("Valve hand grip")),key=lambda o:o.name)
spokes=[o for o in anchor.objects if o.name.startswith("Wheel rim spoke")]

for index,(name,wheel,grip) in enumerate(zip("ABC",wheels,grips)):
    center=wheel.matrix_world.translation.copy()
    center.x-=.18
    pivot=bpy.data.objects.new(f"Valve {name} wheel spindle",None)
    rig.objects.link(pivot)
    pivot.location=center
    pivot.empty_display_size=.25
    bpy.context.view_layer.update()
    for spoke in spokes:
        x=(spoke.matrix_world @ Vector(spoke.bound_box[0])).x
        if abs(x-center.x)<.43:
            set_parent(spoke,pivot)
    set_parent(wheel,pivot)
    rim=ring_at(f"Valve {name} handwheel rim",center,(1,0,0),1.25,.083,edge,rig)
    set_parent(rim,pivot)
    for i in range(12):
        a=i*math.tau/12
        cap=center+Vector((-.09,1.21*math.cos(a),1.21*math.sin(a)))
        bolt=cylinder("Knurled lip on the handwheel",cap,cap+Vector((-.09,0,0)),.062,steel,rig,8)
        set_parent(bolt,pivot)
    driver=pivot.driver_add("rotation_euler",0).driver
    driver.type="AVERAGE"
    follow=driver.variables.new()
    follow.name="lever_angle"
    follow.type="SINGLE_PROP"
    follow.targets[0].id=grip
    follow.targets[0].data_path="rotation_euler[0]"
    # The station letter and fixed symbol remain readable while the hardware rotates.
    meter=anchor.objects[f"Pressure meter {name}"]
    dial=meter.matrix_world.translation.copy()
    dial.x-=.27
    dial.z-=.095
    needle=bpy.data.objects.new(f"Pressure needle {name}",None)
    rig.objects.link(needle)
    needle.location=dial
    bpy.context.view_layer.update()
    pointer=tube("Small pressure pointer",[dial+Vector((-.018,0,-.16)),
                  dial+Vector((-.028,.045,-.43))],.032,ember if name=="B" else water_crest,rig)
    set_parent(pointer,needle)
    values=[
        [(1,-.45),(300,-.45)],
        [(1,.66),(75,.66),(84,1.33),(97,1.52),(112,.07),(126,.66),(300,.66)],
        [(1,-.48),(147,-.48),(157,.38),(197,-.48),(300,-.48)],
    ][index]
    set_keys(needle,"rotation_euler",values,0)

# Wet flanges and saddles connect the existing outlet branches to the return manifold.
stations=[20.1,31.4,42.5]
for v in stations:
    loc=point(8.62,v+3.6,.83)
    cylinder("Valve branch collar",loc-Vector((0,.23,0)),loc+Vector((0,.23,0)),.42,bronze,pipe)
    for d in (-.26,.26):
        ring_at("Branch sealing seam",loc+Vector((0,d,0)),(0,1,0),.39,.034,edge,pipe)
for v in (23.7,31.8,39.5,46.1):
    center=point(8.65,v,.36)
    cylinder("Pipe stand anchored to basalt",point(8.65,v,-.02),center,.37,bronze,pipe,10)
    cylinder("Pipe saddle yoke",center,point(8.65,v,.83),.22,steel,pipe,10)
# A clear sleeve exposes the moving water in a protected span of the pipe.
glass=material("Gallery | glass sight sleeves",(.21,.50,.59),.22,.13,coat=.54)
nt=glass.node_tree
shade=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
transparent=nt.nodes.new("ShaderNodeBsdfTransparent")
mix=nt.nodes.new("ShaderNodeMixShader")
mix.inputs[0].default_value=.26
nt.links.new(transparent.outputs[0],mix.inputs[1])
nt.links.new(shade.outputs[0],mix.inputs[2])
nt.links.new(mix.outputs[0],next(n for n in nt.nodes if n.type=="OUTPUT_MATERIAL").inputs[0])

def sleeve(name,a,b):
    axis=(b-a).normalized()
    shell=cylinder(name+" glass",a,b,.38,glass,pipe,24)
    for face in shell.data.polygons:
        face.use_smooth=len(face.vertices)==4
    core=cylinder(name+" water",a+axis*.04,b-axis*.04,.23,teal,pipe,20)
    for face in core.data.polygons:
        face.use_smooth=len(face.vertices)==4
    for end in (a,b):
        cylinder("Sight glass coupling",end-axis*.15,end+axis*.15,.47,steel,pipe,16)
        ring_at("Machined copper seam",end+axis*.16,axis,.43,.048,edge,pipe)
    return core

for a,b in ((20.7,25.35),(30.9,36.8),(42.55,47.5)):
    cylinder("Copper header at the floor",point(8.65,a,.83),point(8.65,b,.83),.33,copper,pipe)
ends=[(point(8.65,25.35,.83),point(8.65,30.9,.83)),
      (point(8.65,36.8,.83),point(8.65,42.55,.83)),
      (point(-8.65,39.2,4.95),point(-8.65,45.0,4.95))]
for i,(a,b) in enumerate(ends):
    water=sleeve(f"Coolant sight glass {i+1}",a,b)
    tube("Protective metal guard over clear pipe",(a+Vector((0,0,.45)),b+Vector((0,0,.45))),.047,steel,pipe)
    direction=(b-a).normalized()
    for j in range(6):
        # The internal bands travel down the pressurized section after the valid valve opens.
        marker=ring_at(f"Water flow pulse {i+1}.{j+1}",Vector((0,0,0)),direction,.22,.037,water_crest,pipe)
        ticks=[(1,a,0),(147,a,0)]
        delay=2*i+4*j+159
        for cycle in range(6):
            t=delay+20*cycle
            ticks.extend([(t,a+direction*.16,0),(t+2,a+direction*.25,1),
                          (t+15,b-direction*.25,1),(t+18,b-direction*.16,0)])
        set_keys(marker,"location",[(frame,pos) for frame,pos,_ in ticks])
        set_keys(marker,"scale",[(frame,(s,s,s)) for frame,_,s in ticks])
        for curve in marker.animation_data.action.layers[0].strips[0].channelbag(marker.animation_data.action_slot).fcurves:
            for key in curve.keyframe_points:
                key.interpolation="LINEAR"

line("Return from header to existing cold circuit",
     [(8.65,47.5,.83),(7.45,49.1,.83),(6.1,50.1,.98),(4.7,50.3,1)],.30,copper,pipe)
line("Phase insulated feed before the observation sleeve",
     [(-22,40,5.5),(-20,40,5.1),(-10,39.2,4.95),(-8.65,39.2,4.95)],.33,copper,pipe)
line("Phase return line towards heat exchanger",
     [(-8.65,45,4.95),(-8.65,46.9,4.95),(-7.3,48.4,4.2),(-4.95,49.5,1.22)],.33,copper,pipe)
for v in (40.25,44.0):
    cylinder("Phase overhead pipe collar",point(-8.65,v-.13,4.95),point(-8.65,v+.13,4.95),.46,steel,pipe)
    line("Phase pipe suspension", [(-8.65,v,5.39),(-8.65,v,7.3),(-7.0,v,8.1)],.093,bronze,pipe)

def rock_column(name,u,v,z,h,base,mat,col,widen=False):
    n=8
    angles=[math.tau*i/n+rng.uniform(-.17,.17) for i in range(n)]
    radial=[rng.uniform(.86,1.25) for i in range(n)]
    lean=rng.uniform(-.7,.6)
    vertices=[]
    for j,t in enumerate((0,.24,.59,.84,1)):
        factor=(.22+t*.95) if widen else (1.10-.49*t)
        for i,a in enumerate(angles):
            r=base*factor*radial[i]*rng.uniform(.91,1.1)
            vertices.append(point(u+r*math.cos(a)+lean*t,v+r*math.sin(a)*.77,z+t*h+rng.uniform(-.22,.22)))
    faces=[tuple(reversed(range(n))),tuple(range(4*n,5*n))]
    for j in range(4):
        for i in range(n):
            k=j*n+i
            l=j*n+(i+1)%n
            faces.extend(((k,l,k+n),(k+n,l,l+n)))
    return mesh(name,vertices,faces,mat,col)

# Spread cliff detail along the outside edges of the role lanes.
for side in (-1,1):
    for v in ([12.3,16.1,21,25,29.9,35.4,40.4,45.7,51] if side<0 else [12.2,15.1,17.1,27.9,31.7,42.5,45.8,51.4]):
        u=side*rng.uniform(24.9,26.3)
        rock_column("Broken wet basalt face",u,v,-1.05,rng.uniform(12,21),
                    rng.uniform(1.45,2.27),rng.choice(basalt),rocks)
        if rng.random()>.12:
            rock_column("Damp flake beside the built wall",side*24.1,v+.65,-.32,rng.uniform(3.4,8.3),
                        .78,wet,rocks)
        for j in range(2):
            rock_column("Cave fragments at the wall foot",side*rng.uniform(22.2,23.1),v+j*.56,-.12,
                        rng.uniform(.4,.97),rng.uniform(.39,.58),wet,rocks)
    for v in (13.4,19.7,28.3,34.9,41.3,48.5):
        u=side*rng.uniform(17.1,22.2)
        bottom=rng.uniform(8.6,11.7)
        rock_column("Wet stalactite over gallery",u,v,bottom,rng.uniform(6.8,11.2),
                    rng.uniform(1.17,2.65),rng.choice(basalt),rocks,True)
    for v in (16.1,28.6,42.5,46.0):
        u=side*23.32
        line("Mineral track left by condensation",
             [(u,v-.55,9.6),(u+side*.17,v+.09,8.0),(u,v-.21,6.11),
              (u-side*.14,v+.14,4.8),(u-side*.36,v+.33,3.0)],.067,ice,rocks)
        line("Blue moisture along fissure",[(u-side*.08,v-.31,8.1),
          (u-side*.22,v-.49,7.1),(u-side*.11,v+.07,5.8)],.031,cyan,rocks)
for u in (-21.55,21.55):
    for v in (14.8,18.4,29.3,43.5,46.3):
        line("Stone gutter outside the walkway",[(u,v-1.47,.065),(u,v+1.47,.065)],.055,ice,rocks)
for j,v in enumerate((20.1,31.4,42.5)):
    u = -15.8 if j!=1 else -17.7
    line("Copper inlay around the Phase tablet",
         [(u-1.1,v-.53,1.17),(u-1.25,v-.53,1.50),(u-1.25,v-.53,3.55),
          (u-.93,v-.53,3.82),(u+.93,v-.53,3.82),(u+1.25,v-.53,3.55),
          (u+1.25,v-.53,1.50),(u+1.10,v-.53,1.17)],.034,edge,rocks)

# Overlap the mineral walls with a dark broken cornice above both aisles.
for side in (-1,1):
    for i,v in enumerate((12.4,18.6,25.4,31.9,38.5,44.9,50.6)):
        u=side*(27.1+rng.uniform(-1.1,.9))
        rock_column("Overhung gallery cornice",u,v,12.7+rng.uniform(-.8,1.3),
                    rng.uniform(11.8,18.1),rng.uniform(4.3,6.0),basalt[i%4],rocks,True)

# Add an animated humid plume to the existing vent storyboard and keep the old physical grille.
def cloud_material():
    m=bpy.data.materials.new("Gallery | softly dissipating steam")
    m.use_nodes=True
    nt=m.node_tree
    nt.nodes.clear()
    tex=nt.nodes.new("ShaderNodeTexCoord")
    dist=nt.nodes.new("ShaderNodeVectorMath")
    dist.operation="DISTANCE"
    dist.inputs[1].default_value=(.5,.5,.44)
    nt.links.new(tex.outputs["Generated"],dist.inputs[0])
    ramp=nt.nodes.new("ShaderNodeValToRGB")
    r=ramp.color_ramp
    r.elements[0].position=.08
    r.elements[0].color=(.93,.93,.93,1)
    r.elements[1].position=.51
    r.elements[1].color=(0,0,0,1)
    nt.links.new(dist.outputs["Value"],ramp.inputs[0])
    noise=nt.nodes.new("ShaderNodeTexNoise")
    noise.noise_dimensions="4D"
    noise.inputs["Scale"].default_value=4.6
    noise.inputs["Detail"].default_value=3.1
    driver=noise.inputs["W"].driver_add("default_value").driver
    driver.type="SCRIPTED"
    driver.expression="frame*.064"
    nt.links.new(tex.outputs["Generated"],noise.inputs["Vector"])
    multiply=nt.nodes.new("ShaderNodeMath")
    multiply.operation="MULTIPLY"
    nt.links.new(ramp.outputs[0],multiply.inputs[0])
    nt.links.new(noise.outputs["Fac"],multiply.inputs[1])
    density=nt.nodes.new("ShaderNodeMath")
    density.operation="MULTIPLY"
    density.inputs[1].default_value=1.18
    nt.links.new(multiply.outputs[0],density.inputs[0])
    phase=nt.nodes.new("ShaderNodeVolumePrincipled")
    phase.inputs["Color"].default_value=(.66,.76,.80,1)
    phase.inputs["Anisotropy"].default_value=.13
    nt.links.new(density.outputs[0],phase.inputs["Density"])
    out=nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(phase.outputs[0],out.inputs["Volume"])
    return m

steam=cloud_material()
corners=[(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]
faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
for i,(u,v) in enumerate(((20.2,33.9),(21.4,34.7))):
    for j in range(3):
        rise=mesh(f"Rolling vent steam {i+1}.{j+1}",corners,faces,steam,vent)
        rise.display_type="WIRE"
        rise.rotation_euler.y=-.23
        start=97+2*j+i
        visible=[(1,True),(start-1,True),(start,False),(119,True)]
        for field in ("hide_render","hide_viewport"):
            set_keys(rise,field,visible)
        set_keys(rise,"location",[(start,point(u,v,.63)),(104+2*j,point(u+.26+j*.13,v+.48+j*.29,1.7+j*.39)),
               (118,point(u+.58,v+1.55,3.15+j*.58))])
        set_keys(rise,"scale",[(start,(.23,.25,.46)),(104+2*j,(.52+j*.13,.67+j*.16,1.08+j*.24)),
              (118,(.43,.62,1.03))])
    for part,angle in enumerate((20,65,110,190,250,310)):
        a=math.radians(angle)
        edge_point=point(u+.72*math.cos(a),v+.72*math.sin(a),.095)
        cylinder("Blackened steam grille fastener",edge_point,edge_point+Vector((0,0,.09)),.11,steel,vent,9)

def fill(name,pos,target,energy,diameter,color):
    data=bpy.data.lights.new(name,"AREA")
    data.energy=energy
    data.color=color
    data.shape="DISK"
    data.size=diameter
    data.use_shadow=False
    lamp=bpy.data.objects.new(name,data)
    lighting.objects.link(lamp)
    lamp.location=point(*pos)
    lamp.rotation_euler=(point(*target)-lamp.location).to_track_quat("-Z","Y").to_euler()

fill("Amber reflections in the Anchor gallery",(15.8,23,7.8),(17,32,2.3),1470,8.2,(1,.53,.28))
fill("Cool backlight through steam",(23.7,37.5,6),(19,32,1.2),1120,5.4,(.49,.77,1))
fill("Phase inscription wash",(-9.8,23.4,7.8),(-18,34,1.75),1620,9.4,(.34,.73,1))
fill("Low reflection on the wet Phase wall",(-18.7,38,2.6),(-24,41,5),694,5.8,(.25,.59,1))
fill("Warm return from the lava chamber",(-5,52,6.2),(-15,42,3),970,8.7,(1,.44,.20))

def camera(name,pos,target,lens):
    data=bpy.data.cameras.new(name)
    data.lens=lens
    data.clip_start=.08
    c=bpy.data.objects.new(name,data)
    lighting.objects.link(c)
    c.location=point(*pos)
    c.rotation_euler=(point(*target)-c.location).to_track_quat("-Z","Y").to_euler()
    return c

anchor_view=camera("18 | Anchor valve gallery and steam vent",(9.75,10.4,6.80),(16.8,29.0,2.62),24)
phase_view=camera("19 | Phase gallery and wet basalt",(-9.7,15.6,6.0),(-17.7,32.7,2.55),24)
flow_view=camera("20 | Clear coolant pipe at valve C",(5.7,31.8,4.05),(11.8,41.4,1.83),31)
scene.camera=anchor_view
scene.frame_set(103)
scene["Valve gallery animation"]="Valve B: 75–84, warning 84, vent 97–118, reset 126. Valve C: 147–157. Visible coolant pulses after 159."
for screen in bpy.data.screens:
    for a in screen.areas:
        if a.type=="VIEW_3D":
            a.spaces.active.region_3d.view_perspective="CAMERA"
            a.spaces.active.overlay.show_overlays=False
scene.render.resolution_x=1440
scene.render.resolution_y=900
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/"Lavaheart-Cooling-Sanctum-Galleries.blend"),compress=True)
print("GALLERIES_SAVED",len(root.all_objects),"objects",flush=True)
if "--build-only" in sys.argv:
    raise SystemExit(0)
for view,frame,name in [(anchor_view,106,"Cooling-Anchor-Valves.png"),
                         (phase_view,60,"Cooling-Phase-Gallery.png"),
                         (flow_view,177,"Cooling-Coolant-Flow.png")]:
    scene.camera=view
    scene.frame_set(frame)
    scene.render.filepath=str(out/name)
    bpy.ops.render.render(write_still=True)
