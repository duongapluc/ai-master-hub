"""Build the third Lavaheart challenge as a connected Blender blockout."""
import bpy
from mathutils import Vector
from pathlib import Path
import hashlib
import json
import math
import random
import sys

output = Path(sys.argv[sys.argv.index("--") + 1])
assert hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest() == (
    "4441012a176bc3ad84a4eb23bd860da6d1f415e36bb2e04719b11eec18ed70e3"
)
scene = bpy.context.scene
rng = random.Random(1718)

def collection(name, parent):
    group = bpy.data.collections.new(name)
    parent.children.link(group)
    return group

root = collection("LAVAHEART | Trial 03 The Awakening blockout", scene.collection)
entry = collection("01 CP2 connection", root)
safe = collection("02 Longer route with refuges", root)
lift = collection("03 Team lift shortcut", root)
shared = collection("04 Shared landings and exit", root)
loft = collection("05 Ancient Lookout", root)
hazard = collection("06 Lava waves and signals", root)
environment = collection("07 Caldera blockout", root)
review = collection("08 Review labels, lights and cameras", root)

def world(co):
    x, y, z = co
    return Vector((217 + x, 92 + y, z))

def material(name, color, emission=0, metal=0, rough=.75):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    shader = next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Roughness"].default_value = rough
    shader.inputs["Metallic"].default_value = metal
    shader.inputs["Emission Color"].default_value = (*color, 1)
    shader.inputs["Emission Strength"].default_value = emission
    return mat

basalt = [bpy.data.materials[f"Caldera | basalt strata {i}"] for i in range(4)]
slate = material("Awakening | greybox slate", (.113, .169, .193))
unique = material("Awakening | shared landing", (.20, .265, .282))
care = material("Awakening | long route blue line", (.035, .48, .63), .7)
short = material("Awakening | lift route amber line", (.94, .37, .049), .7)
green = material("Awakening | green upper refuges", (.068, .54, .31), .64)
phase_mat = material("Awakening | Phase signal", (.15, .68, 1), 1)
anchor_mat = material("Awakening | Anchor signal", (1, .47, .12), .93)
lookout_mat = material("Awakening | ancient lookout", (.46, .24, .62), .45)
red = material("Awakening | advance heat warning", (1, .13, .021), 2.0)
ivory = material("Awakening | review lettering", (.84, .88, .88), .80)
rail_mat = material("Awakening | forged metal", (.20, .139, .10), .0, .56)
lava = material("Awakening | muted lava for layout review",(.21,.042,.011),.23)
nt = lava.node_tree
s = next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
coord = nt.nodes.new("ShaderNodeTexCoord")
vein = nt.nodes.new("ShaderNodeTexVoronoi")
vein.feature = "DISTANCE_TO_EDGE"
vein.inputs["Scale"].default_value = .20
nt.links.new(coord.outputs["Object"],vein.inputs["Vector"])
colors = nt.nodes.new("ShaderNodeValToRGB")
stops=((0,(.69,.148,.021,1)),(.05,(.36,.058,.009,1)),(.12,(.09,.025,.014,1)),
       (.23,(.030,.019,.021,1)))
for i,(amount,rgba) in enumerate(stops):
    e=colors.color_ramp.elements[i] if i<2 else colors.color_ramp.elements.new(amount)
    e.position=amount
    e.color=rgba
nt.links.new(vein.outputs["Distance"],colors.inputs[0])
nt.links.new(colors.outputs[0],s.inputs["Base Color"])
nt.links.new(colors.outputs[0],s.inputs["Emission Color"])
s.inputs["Emission Strength"].default_value=.92

def mesh(name, vertices, polygons, mat, where):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], polygons)
    data.update()
    obj = bpy.data.objects.new(name, data)
    where.objects.link(obj)
    if mat:
        data.materials.append(mat)
    return obj

def prism(name, outline, depth, mat, where):
    n = len(outline)
    verts = [world((x, y, z-depth)) for x, y, z in outline]
    verts.extend(world(co) for co in outline)
    faces = [tuple(reversed(range(n))), tuple(range(n, 2*n))]
    faces.extend((i, (i+1)%n, (i+1)%n+n, i+n) for i in range(n))
    return mesh(name, verts, faces, mat, where)

def deck(name, at, dx, dy, mat, where, depth=1.45):
    x, y, z = at
    return prism(name, [(x-dx/2,y-dy/2,z), (x+dx/2,y-dy/2,z),
                        (x+dx/2,y+dy/2,z), (x-dx/2,y+dy/2,z)], depth, mat, where)

def tube(name, path, radius, material, where):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 2
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(path)-1)
    for pt, xyz in zip(spline.points, path):
        pt.co = (*world(xyz),1)
    obj = bpy.data.objects.new(name, curve)
    where.objects.link(obj)
    curve.materials.append(material)
    return obj

def ramp(name, start, end, width, stripe, where, mat=slate):
    ax, ay, az = start
    bx, by, bz = end
    d = Vector((bx-ax, by-ay))
    perpendicular = Vector((-d.y,d.x)).normalized()
    ox, oy = perpendicular * (width/2)
    obj = prism(name, [(ax+ox,ay+oy,az),(ax-ox,ay-oy,az),
                       (bx-ox,by-oy,bz),(bx+ox,by+oy,bz)], 1.06, mat, where)
    if stripe:
        for sign in (-1,1):
            u, v = perpendicular * (sign*(width/2-.21))
            tube(name+" edge", [(ax+u,ay+v,az+.045),(bx+u,by+v,bz+.045)], .074, stripe, where)
    return obj

def disk(name, at, radius, thickness, material, where, sides=12):
    x,y,z = at
    return prism(name, [(x+radius*math.cos(i*math.tau/sides),
                         y+radius*math.sin(i*math.tau/sides),z) for i in range(sides)],
                 thickness, material, where)

def keys(obj, prop, values, index=None, linear=False):
    for at, val in values:
        if index is None:
            setattr(obj, prop, val)
            obj.keyframe_insert(prop, frame=at)
        else:
            getattr(obj,prop)[index] = val
            obj.keyframe_insert(prop, frame=at,index=index)
    if linear:
        for layer in obj.animation_data.action.layers:
            for strip in layer.strips:
                for curve in strip.channelbag(obj.animation_data.action_slot).fcurves:
                    if curve.data_path == prop:
                        for key in curve.keyframe_points:
                            key.interpolation = "LINEAR"

def sign(name, content, at, size, where, mat=ivory, flat=False):
    datablock = bpy.data.curves.new(name, "FONT")
    datablock.body = content
    datablock.align_x = "CENTER"
    datablock.size = size
    datablock.extrude = .008
    obj = bpy.data.objects.new(name,datablock)
    where.objects.link(obj)
    obj.location = world(at)
    if not flat:
        obj.rotation_euler.x = math.pi/2
    datablock.materials.append(mat)
    return obj

# Open the existing CP2 door in the storyboard after the confirmed two-role marker.
scene.frame_set(280)
for ob in list(scene.objects):
    if ob.name.startswith("Sealed next challenge gate"):
        z = ob.location.z
        keys(ob,"location",[(280,z),(300,z),(324,z+8.6),(590,z+8.6)],2)
    elif ob.name.startswith("Suggestion of the next stair"):
        keys(ob,"hide_render",[(1,False),(300,False),(324,True)])
        keys(ob,"hide_viewport",[(1,False),(300,False),(324,True)])
bell = scene.objects["Team CP2 match"]
for field in ("hide_render","hide_viewport"):
    keys(bell,field,[(323,False),(324,True)])
# A bounded tunnel through rear cladding and bedrock connects to the new room.
cutter = deck("CP2 passage bore",(-7.7,0,9.55),15.6,8.5,None,entry,10.2)
cutter.hide_render = True
cutter.display_type = "WIRE"
bore_names = []
for ob in list(scene.objects):
    if not ob.name.startswith(("Rear sanctuary panel", "Rear volcanic bedrock")):
        continue
    coords = [ob.matrix_world @ Vector(v) for v in ob.bound_box]
    if max(v.y for v in coords) <= 87.75 or min(v.y for v in coords) >= 96.25:
        continue
    mod = ob.modifiers.new("The Awakening doorway", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.solver = "EXACT"
    mod.object = cutter
    bore_names.append(ob.name)
cutter.hide_set(True)

ramp("CP2 approach under the original exit arch",(-18.6,0,.05),(.2,0,2),7.45,None,entry)
for x in (-14.7,-9.0,-3.8):
    for side in (-1,1):
        deck("Stone sleeve alongside CP2 passage",(x,side*4.15,5.92),4.1,.58,basalt[1],entry,5.14)
    deck("Low lintel above CP2 passage",(x,0,6.67),.82,8.24,basalt[2],entry,.78)

# The two routes separate at the first refuge and meet below the exit.
deck("CP2 arrival shelf",(7.0,0,2),15.2,16.5,slate,entry,2.1)
ramp("Shared ascent to the first refuge",(13.7,0,2),(27.15,0,8.4),8.0,green,shared)
deck("First true refuge",(34.6,0,8.4),15.4,22.0,unique,shared,2.4)
long_points = ((36,-8,8.4),(45,-22,12.8),(61,-29,17.8),(77,-24,22.5),(90,-13.5,25.4))
for i,(a,b) in enumerate(zip(long_points,long_points[1:]),1):
    travel=Vector((b[0]-a[0],b[1]-a[1])).normalized()
    ax,ay,az=a
    bx,by,bz=b
    leave=(ax+travel.x*4.20,ay+travel.y*4.20,az)
    arrive=(bx-travel.x*4.45,by-travel.y*4.45,bz)
    ramp(f"Long route level departure {i}",a,leave,6.35,care,safe)
    ramp(f"Long route climbing segment {i}",leave,arrive,6.35,care,safe)
    ramp(f"Long route level arrival {i}",arrive,b,6.35,care,safe)
for i,xyz in enumerate(long_points[1:-1],1):
    deck(f"Long route basalt resting shelf {i}",xyz,8.2,8.4,unique,safe,1.9)
    disk("Long route ledge signal",(xyz[0]-.65,xyz[1]+1.55,xyz[2]+.065),.62,.07,phase_mat,safe,6)
ramp("Approach to the two-person lift",(39,8.65,8.4),(49.6,15,8.4),6.5,short,lift)
deck("Lower dock with the Anchor console",(50.3,15,8.4),10.6,9.45,unique,lift,2)
deck("Upper dock behind the Phase marker",(82.1,18.55,20.8),9.4,10.2,unique,lift,2.1)
ramp("Shortcut from the upper dock to the reunion",(82.1,18.55,20.8),(88.9,15.3,25.4),6.6,short,lift)
ramp("Level shortcut arrival on refuge 2",(88.9,15.3,25.4),(94,13,25.4),6.6,short,lift)
deck("Second refuge and reunion",(96.6,0,25.4),16.0,31.9,unique,shared,2.4)
ramp("Last shared ascent",(102.2,0,25.4),(115.15,0,32.5),8.5,green,shared)
ramp("Level arrival on the exit terrace",(115.15,0,32.5),(117,0,32.5),8.5,green,shared)
deck("Final exit terrace",(125.8,0,32.5),21.1,18.2,unique,shared,2.7)
ramp("Ancient Lookout side alcove",(97.6,-13.6,25.4),(106.2,-24.0,26.7),5.05,lookout_mat,loft)
deck("Ancient Lookout ledge",(107.9,-25.6,26.7),9.0,8.2,slate,loft,2)
deck("Old basalt relic",(108.3,-28.0,27.64),2.2,1.2,basalt[2],loft,.98)

platform = deck("Team lift platform",(0,0,0),8.4,6.6,rail_mat,lift,.66)
for v in platform.data.vertices:
    v.co -= world((0,0,0))
lift_frames=[(1,(55.15,15,8.4)),(397,(55.15,15,8.4)),(448,(78.7,18.55,20.8)),
             (478,(78.7,18.55,20.8)),(525,(55.15,15,8.4)),(590,(55.15,15,8.4))]
keys(platform,"location",[(frame,world(pos)) for frame,pos in lift_frames],linear=True)
for side in (-1,1):
    u = side*2.8
    tread = tube("Amber guide on the moving platform",[(-3.6,u,.027),(3.6,u,.027)],.085,short,lift)
    for k in tread.data.splines[0].points:
        k.co.x -= 217
        k.co.y -= 92
    tread.parent = platform
    tube("Lift wheels follow the uphill guide",( (50.5,15+side*3.75,7.72),
         (55.1,15+side*3.75,7.72),(78.7,18.55+side*3.75,20.12),
         (84.9,18.55+side*3.75,20.12)),.27,rail_mat,lift)
    for x,y,z in ((54,15,8.4),(65.6,16.65,13.94),(76.4,18.15,19.5),(83,18.55,20.8)):
        deck("Lift guide pier",(x,y+side*3.75,z-.67),1.8,1.8,basalt[2],lift,max(z+1.7,2))

for at, name, color in [((34,-4.25,8.4),"Phase route-reading point",phase_mat),
                        ((47.0,18.5,8.4),"Anchor lift console",anchor_mat),
                        ((92.5,6.6,25.4),"Refuge guide marker",green)]:
    x,y,z=at
    deck(name,(x,y,z+1.13),1.24,1.15,rail_mat,shared,1.13)
    disk(name+" light",(x,y,z+1.26),.47,.13,color,shared,6)

# The final gate and two role plates are visual storyboard cues.
for i, (yy,role,glow) in enumerate(((-2.8,"Phase",phase_mat),(2.8,"Anchor",anchor_mat))):
    disk("Final "+role+" confirmation plate",(124.5,yy,32.67),1.6,.19,glow,shared,8)
    halo=disk("Final "+role+" activated",(124.5,yy,32.75),1.16,.085,green,shared,8)
    keys(halo,"hide_render",[(1,True),(549 if i==0 else 558,False)])
    keys(halo,"hide_viewport",[(1,True),(549 if i==0 else 558,False)])
for side in (-1,1):
    deck("Exit basalt gate jamb",(133.7,side*5.0,44.1),3.4,2.05,basalt[2],shared,11.6)
    tube("Exit amber inlay",[(132,side*4.64,32.7),(132,side*4.64,40.5),
         (132,side*3.1,43.25)],.105,short,shared)
deck("Exit keystone",(133.7,0,44.6),3.5,12.0,basalt[0],shared,1.9)
gate=deck("Final gate slab",(133.7,0,42.7),1.25,8.2,rail_mat,shared,10.20)
keys(gate,"location",[(558,0),(564,0),(590,11.1)],2)
deck("Exit foothold beyond the final seal",(138.4,0,32.5),9.1,11.6,unique,shared,1.85)

# Basalt supporting piers mark each landing without reducing the route width.
for name,x,y,z,r in (
    ("Arrival",7,0,2,5.6),("Refuge 1",33.4,0,8.4,6.75),("Long first",45,-22,12.8,3.0),
    ("Long second",61,-29,17.8,3.25),("Long third",77,-24,22.5,3.2),
    ("Lower lift dock",50.3,15,8.4,3.35),("Upper lift dock",82.1,18.55,20.8,3.25),
    ("Refuge 2 left",94.5,-7,25.4,4.5),("Refuge 2 right",98,7,25.4,4.6),
    ("Ancient Lookout",108,-25.8,26.7,2.7),("Exit terrace",128,0,32.5,6.5),
):
    cap=[(x+r*math.cos(i*math.tau/8),y+.80*r*math.sin(i*math.tau/8),z-.82)
         for i in range(8)]
    prism(name+" supporting basalt",cap,z+5.36,basalt[2],environment)

# Blockout outlines the lower lava basin and the surrounding volcanic chamber.
verts = [world((x,y,-5.1)) for x,y in [(-1,-45),(147,-45),(147,43),(-1,43)]]
pool = mesh("Awakening lava wave height",verts,[(0,1,2,3)],lava,hazard)
heights=[(1,-5.1),(344,-5.1),(365,2.05),(380,5.75),(403,4.15),(426,14.1),
         (445,10.9),(475,17.03),(493,20.65),(519,19.7),(590,19.7)]
keys(pool,"location",[(f,z+5.1) for f,z in heights],2)
for i in range(27):
    x=2+i*5.5
    for side in (-1,1):
        y=side*(43+rng.uniform(-2.1,2.4))
        h=rng.uniform(8.5,21.5)
        wide=rng.uniform(2.9,5.1)
        rim=[(x+wide*math.cos(a*math.tau/7), y+wide*.81*math.sin(a*math.tau/7),
              h+rng.uniform(-1.4,1.4)) for a in range(7)]
        prism("Caldera basalt boundary",rim,h+7,basalt[i%4],environment)
for x,y,z in ((10,-13,1.2),(24,15,.65),(48,-14,6.3),(71,2,8.4),(90,32,12.0),
              (106,-10,14.7),(124,-16,19.9),(133,18,20.5)):
    disk("Basalt crag above rising lava",(x,y,z),rng.uniform(2.6,4.8),z+6.6,basalt[2],environment,7)
for n,(x,y,h,delta) in enumerate(((20,-16,6.6,0),(60,-10,15.6,69),(94,19,23.65,128)),1):
    signal = disk(f"Wave {n} advance warning",(0,0,0),.90,.53,red,hazard,8)
    for vert in signal.data.vertices:
        vert.co -= world((0,0,0))
    signal.location=world((x,y,h))
    timeline=[(1,(0,0,0)),(329+delta,(0,0,0)),(331+delta,(1,1,1)),
              (341+delta,(.65,.65,.65)),(345+delta,(1,1,1)),(353+delta,(0,0,0))]
    keys(signal,"scale",timeline)

# Demonstrate the shortcut with both role markers. The longer route remains visible for review.
def marker(label, mat, moves):
    ob=disk(label,(0,0,1.47),.56,1.47,mat,review,6)
    for v in ob.data.vertices:
        v.co -= world((0,0,0))
    keys(ob,"location",[(f,world(pos)) for f,pos in moves],linear=True)

for role,k,mat in (("Phase",-1,phase_mat),("Anchor",1,anchor_mat)):
    marker(role+" storyboard position",mat,[
        (324,(-18,k*1.35,.14)),(346,(8,k*1.45,2.04)),(369,(33,k*1.45,8.44)),
        (381,(40,9+k*1.12,8.44)),(391,(50,15+k*1.15,8.44)),
        (397,(55.15,15+k*1.65,8.45)),(448,(78.7,18.55+k*1.65,20.85)),
        (458,(82.1,18.55+k*1.17,20.85)),(468,(88.9,15.3+k*1.15,25.45)),(473,(94,13+k*1.15,25.45)),
        (489,(100,k*1.25,25.45)),(497,(102.2,k*1.25,25.45)),(520,(115.15,k*1.35,32.55)),(524,(117,k*1.35,32.55)),
        (549 if k<0 else 558,(124.5,k*2.8,32.70)),(571,(124.5,k*2.8,32.70)),
        (590,(140,k*1.15,32.55))])
    ob=scene.objects[role+" storyboard position"]
    keys(ob,"hide_render",[(1,True),(323,True),(324,False)])
    keys(ob,"hide_viewport",[(1,True),(323,True),(324,False)])

def light(name, loc, target, color, energy, size):
    datablock=bpy.data.lights.new(name,"AREA")
    datablock.color=color
    datablock.energy=energy
    datablock.shape="DISK"
    datablock.size=size
    datablock.use_shadow=False
    obj=bpy.data.objects.new(name,datablock)
    review.objects.link(obj)
    obj.location=world(loc)
    obj.rotation_euler=(world(target)-obj.location).to_track_quat("-Z","Y").to_euler()

light("Awakening warm fill at CP2 mouth",(21,3,28),(18,0,3),(1,.29,.10),11800,42)
light("Awakening cold long route fill",(70,-28,49),(67,-23,12),(.30,.65,1),16800,57)
light("Awakening lift and wave light",(72,22,38),(65,17,7),(1,.50,.21),13500,38)
light("Awakening high exit light",(124,6,55),(123,0,33),(.50,.84,1),11300,37)

def camera(name, location, at, optical, ortho=False, absolute=False):
    data=bpy.data.cameras.new(name)
    data.clip_end=1250
    if ortho:
        data.type="ORTHO"
        data.ortho_scale=optical
    else:
        data.lens=optical
    ob=bpy.data.objects.new(name,data)
    review.objects.link(ob)
    ob.location=Vector(location) if absolute else world(location)
    target=Vector(at) if absolute else world(at)
    ob.rotation_euler=(target-ob.location).to_track_quat("-Z","Y").to_euler()
    return ob

overview=camera("30 | The Awakening full route overview",(34,-119,106),(66,-.5,10.4),174,True)
approach=camera("31 | From CP2 towards both routes",(12.1,3.95,9.05),(65,-4,13.7),23)
whole=camera("32 | Lavaheart all three trials",(133,31,511),(133,31,0),480,True,True)
for body,xyz in (("CP2 ARRIVAL",(7.2,-2.2,3.65)),("REFUGE 1",(33,2,10.22)),
                 ("LONG ROUTE",(59,-29,20.0)),("TEAM LIFT",(65,20.9,22.4)),
                 ("REFUGE 2",(96,-3.6,27.12)),("ANCIENT LOOKOUT",(110,-25,28.7)),
                 ("EXIT",(127,1.2,36.8))):
    label=sign("Overview · "+body,body,xyz,1.60,review)
    label.rotation_euler=overview.rotation_euler
    keys(label,"hide_render",[(1,True),(351,True),(352,False),(353,True)])

for frame,name in [(300,"P3 · CP2 rear gate begins opening"),(331,"P3 · warning wave 1"),
        (380,"P3 · refuge 1 above wave"),(397,"P3 · team lift departs"),(448,"P3 · upper dock"),
        (475,"P3 · reunite before wave 3"),(558,"P3 · both on exit plates"),(590,"P3 · exit")]:
    scene.timeline_markers.new(name,frame=frame)
scene.camera=overview
scene.frame_end=590
scene.frame_set(352)
scene["Awakening review"]="CP2, two contrasting routes, reunion, optional Ancient Lookout and two-role exit"
scene["Awakening passage cuts"]=json.dumps(sorted(bore_names))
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
bpy.ops.wm.save_as_mainfile(filepath=str(output/"Lavaheart-The-Awakening-Overview.blend"),compress=True)
print("AWAKENING_BUILT",len(root.all_objects),bore_names,flush=True)
if "--build-only" in sys.argv:
    raise SystemExit(0)

for cam,frame,name in [(overview,352,"Awakening-Route-Overview.png"),(approach,365,"Awakening-From-CP2.png")]:
    scene.camera=cam
    scene.frame_set(frame)
    scene.render.filepath=str(output/name)
    bpy.ops.render.render(write_still=True)

# Show the connected map from above. The render-only cutaway leaves the saved file intact.
for obj in scene.objects:
    if obj.name.startswith(("Cavern crown","Approach vaulted roof","Continuous fractured basalt vault",
       "Continuous rough grotto ceiling","Ceiling","Vault.","High cavern silhouette","Connected fractured vault ceiling")):
        obj.hide_render=True
for name,path,mat in [
    ("Map route 1", [(-217,-119,42),(-217,0,42)], care),
    ("Map route 2", [(-217,0,42),(-39,0,42),(-12,0,42)], short),
    ("Map route 3", [(-12,0,42),(19,0,42),(59,-29,42),(96,0,42),(136,0,48)], green),
    ("Map lift branch", [(33,0,43),(50,15,43),(79,19,43),(96,0,42)], short),
]:
    tube(name,path,.79,mat,review)
for title,pos in (("1  THE MOLTEN CROSSING",(-250,-66,49)),("2  COOLING SANCTUM",(-102,33,49)),
                  ("3  THE AWAKENING",(71,52,49))):
    sign("Map label "+title,title,pos,5.35,review,flat=True)
for title,pos in (("CP1",(-214,9,49)),("CP2",(-29,9,49)),("EXIT",(137,10,49))):
    sign("Map label "+title,title,pos,3.7,review,flat=True)
scene.camera=whole
scene.frame_set(352)
scene.render.filepath=str(output/"Lavaheart-Three-Trials.png")
bpy.ops.render.render(write_still=True)
