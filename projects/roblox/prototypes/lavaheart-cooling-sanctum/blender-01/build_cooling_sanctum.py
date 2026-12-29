"""Extend the verified Lavaheart P1 Blender scene with the Cooling Sanctum."""
import bpy
import hashlib
import json
import math
import random
import sys
from mathutils import Matrix, Vector
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from layout_contract import CP2_PADS, FRAMES, HALL_ORIGIN, LAYOUTS, TRENCH

scene = bpy.context.scene
source_file = Path(bpy.data.filepath)
outputs = Path(sys.argv[sys.argv.index("--") + 1])
render_requested = "--render" in sys.argv
rng = random.Random(240219)
source_sha = hashlib.sha256(source_file.read_bytes()).hexdigest()
assert source_sha == "1ff7ee162875e37402f8ed7023982e704119b8d1b624ed88139f1d7e8fba27e0"


def group(name, parent=None):
    coll = bpy.data.collections.new(name)
    (parent or scene.collection).children.link(coll)
    return coll


root = group("LAVAHEART | 02 Cooling Sanctum")
connector = group("01 CP1 passage", root)
stonework = group("02 Sanctum architecture", root)
phase_col = group("03 Phase rune gallery", root)
anchor_col = group("04 Anchor pressure gallery", root)
grotto = group("05 Crystal Grotto", root)
thermal = group("06 Cooling channel and basalt crossing", root)
cp2 = group("07 CP2 and sealed stair", root)
roles = group("08 Storyboard markers", root)
shots = group("09 Cameras and light", root)
cutters = group("10 Passage clearance", root)

def world(u, v, h):
    return (HALL_ORIGIN[0] + v, HALL_ORIGIN[1] + u, h)


def material(name, rgb, rough=.79, metallic=0, emission=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1)
    m.use_nodes = True
    shader = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    shader.inputs["Base Color"].default_value = (*rgb, 1)
    shader.inputs["Roughness"].default_value = rough
    shader.inputs["Metallic"].default_value = metallic
    shader.inputs["Emission Color"].default_value = (*rgb, 1)
    shader.inputs["Emission Strength"].default_value = emission
    return m


dark = material("Sanctum | iron basalt", (.045,.059,.073))
walls = [material(f"Sanctum | stratified basalt {i}", rgb) for i,rgb in enumerate(
    [(.072,.095,.116),(.049,.072,.087),(.074,.077,.096),(.088,.105,.111)])]
floor_mats = [material(f"Sanctum | ash tile {i}", rgb) for i,rgb in enumerate(
    [(.091,.126,.144),(.106,.133,.144),(.115,.139,.148),(.080,.118,.133)])]
bronze = material("Sanctum | aged copper", (.40,.20,.075), .54, .64)
worn = material("Sanctum | pale etched bronze", (.66,.44,.205), .56, .39)
glyph_cyan = material("Sanctum | phase trace", (.028,.67,1), .34, .18, 2.4)
glyph_purple = material("Sanctum | refracted amethyst", (.40,.17,1), .31, .25, .92)
accent = material("Sanctum | cold spring", (.025,.60,.52), .48, .11, 1.9)
steam_blue = material("Sanctum | warning coral", (1,.21,.065), .42, .13, 2.45)
anchor_gold = material("Sanctum | anchor amber", (1,.54,.13), .50, .13, 1.24)
paper = material("Sanctum | ivory engraving", (.80,.85,.70), .63, 0, .40)
lava = bpy.data.materials["Kīlauea | fractured orange melt and cooling basalt"]


def mesh(name, vertices, faces, mat, col, position=None):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], faces)
    data.update()
    obj = bpy.data.objects.new(name, data)
    col.objects.link(obj)
    if position is not None:
        obj.location = position
    if mat is not None:
        data.materials.append(mat)
    return obj


def prism(name, points, bottom, top, center, mat, col, bevel=.0):
    n = len(points)
    ring = [(x, y, bottom) for x,y in points]
    if bevel:
        ring.extend((x,y,top-bevel) for x,y in points)
        ring.extend((x*.94,y*.94,top) for x,y in points)
    else:
        ring.extend((x,y,top) for x,y in points)
    rows = len(ring)//n
    faces = [tuple(reversed(range(n))), tuple(range((rows-1)*n,rows*n))]
    for k in range(rows-1):
        for i in range(n):
            j = (i+1)%n
            faces.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    return mesh(name, ring, faces, mat, col, center)


def slab(name, u, v, h, width, depth, height, mat, col, turn=0):
    x,y = depth/2,width/2
    chamfer = min(.27, x*.25, y*.25)
    outline = [(-x+chamfer,-y),(x-chamfer,-y),(x,-y+chamfer),(x,y-chamfer),
        (x-chamfer,y),(-x+chamfer,y),(-x,y-chamfer),(-x,-y+chamfer)]
    obj = prism(name, outline, -height/2,height/2,world(u,v,h),mat,col,min(.13,height*.3))
    obj.rotation_euler.z = turn
    return obj


def tube(name, points, radius, mat, col, loop=False):
    curve = bpy.data.curves.new(name,"CURVE")
    curve.dimensions = "3D"
    curve.resolution_u = 1
    curve.bevel_depth = radius
    curve.bevel_resolution = 2
    curve.use_fill_caps = True
    line = curve.splines.new("POLY")
    line.points.add(len(points)-1)
    for p, (u,v,h) in zip(line.points,points):
        p.co = (*world(u,v,h),1)
    line.use_cyclic_u = loop
    obj = bpy.data.objects.new(name, curve)
    col.objects.link(obj)
    curve.materials.append(mat)
    return obj


def cylinder(name,u,v,h,radius,height,mat,col,sides=12,forward=False,point=0):
    points = [(radius*math.cos(math.tau*i/sides+point),radius*math.sin(math.tau*i/sides+point))
        for i in range(sides)]
    obj = prism(name,points,-height/2,height/2,world(u,v,h),mat,col,min(.1,height*.3))
    if forward:
        obj.rotation_euler.y = math.pi/2
    return obj


def plate_text(name,body,u,v,h,size,mat,col):
    font = bpy.data.curves.new(name,"FONT")
    font.body = body
    font.align_x = "CENTER"
    font.size = size
    font.extrude = .012
    obj = bpy.data.objects.new(name,font)
    col.objects.link(obj)
    obj.location = world(u,v,h)
    obj.rotation_euler = Matrix(((0,0,-1),(-1,0,0),(0,1,0))).to_euler()
    font.materials.append(mat)
    return obj


def glyph(name, symbol, u, v, h, r, mat, col):
    n = {"diamond":4,"circle":24,"triangle":3}[symbol]
    return tube(name,[(u+r*math.cos(math.pi/2+i*math.tau/n),v,h+r*math.sin(math.pi/2+i*math.tau/n))
            for i in range(n)], .056 if r < .8 else .092, mat, col, True)


def animated_visibility(obj, events):
    for frame, enabled in events:
        obj.hide_render = not enabled
        obj.hide_viewport = not enabled
        obj.keyframe_insert("hide_render",frame=frame)
        obj.keyframe_insert("hide_viewport",frame=frame)


def keys(obj, path, index, values):
    for frame, value in values:
        getattr(obj,path)[index] = value
        obj.keyframe_insert(path,index=index,frame=frame)


def arch(name,v,half,spring,top,depth,col,mat=walls[1]):
    ring = [(-half,0),(-half,spring),(-.77*half,top*.82),(-.46*half,top),
            (.46*half,top),(.77*half,top*.82),(half,spring),(half,0)]
    outer = [(u+math.copysign(1.25,u),h+.90 if h else 0) for u,h in ring]
    n = len(ring)
    verts = [world(u,v+d,h) for d in (-.5*depth,.5*depth) for line in (ring,outer) for u,h in line]
    faces = []
    for i in range(n-1):
        j=i+1
        faces.extend(((i,j,j+n,i+n),(i+2*n,i+3*n,j+3*n,j+2*n),
            (i,i+2*n,j+2*n,j),(i+n,j+n,j+3*n,i+3*n)))
    faces.extend(((0,n,3*n,2*n),(n-1,3*n-1,4*n-1,2*n-1)))
    obj = mesh(name,verts,faces,mat,col)
    tube(name+" etched line", [(u,v-depth*.53,h) for u,h in ring], .062,worn,col)
    return obj


# An eight-stud passage is cut into specific overlapping façade meshes in this derivative scene.
# The original mesh datablocks survive, and the cutting object is excluded from render.
scene.frame_set(145)
old_members = [o for o in scene.objects if o.type == "MESH" and not o.hide_render]
box = slab("CP1 doorway and tunnel clearance", 0, -37.0, 4.1, 8.4, 74.0, 7.98, None, cutters)
box.hide_render = True
box.display_type = "WIRE"
clip_names = []
for obj in old_members:
    if not set(c.name for c in obj.users_collection) & {
        "Temple","Geodes","RiftWalls","Spires","Aqueduct","Falls","03 | Lava curtains","04 | Bubbles, embers and vent haze"
    }:
        continue
    b = [obj.matrix_world @ Vector(p) for p in obj.bound_box]
    if any(max(q[i] for q in b) <= limit[0] or min(q[i] for q in b) >= limit[1]
            for i,limit in enumerate(((17,90.99),(87.9,96.1),(.15,8.05)))):
        continue
    mod = obj.modifiers.new("Cooling Sanctum passage", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.solver = "EXACT"
    mod.object = box
    clip_names.append(obj.name)
box.hide_set(True)
slab("CP1 connector walking surface",0,-36.7,-.52,8.4,74.0,1.20,walls[0],connector)
for index,v in enumerate(range(-71,1,5)):
    slab(f"Approach paving {index+1:02d}",0,v,.06,8.25,4.94,.12,floor_mats[index%4],connector)
for v in (-71,-56,-41,-26,-11,-1):
    arch(f"Approach basalt arch {v}",v,4.25,5.7,8.05,1.70,connector)
    for side in (-1,1):
        slab("Inset approach lantern",side*4.15,v-.9,4.62,.28,.35,.92,accent,connector)
for side in (-1,1):
    slab("Approach retaining wall",side*5.10,-35.5,4.2,1.17,68,8.2,dark,connector)
    tube("Continuous CP1 handrail",[(side*4.12,v,1.12) for v in (-69,-53,-36,-19,-2)],.115,bronze,connector)
slab("Approach vaulted roof",0,-36,8.72,10.6,72,1.28,walls[2],connector)
plate_text("Sign visible from CP1","COOLING SANCTUM",0,-72.3,6.18,.58,paper,connector)

# Hall decks. The basalt bridge is the sole clear connection across the trench.
decks=[
    ("Entrance terrace",-24,24,0,14),("Phase west gallery",-24,-6,14,48),
    ("Anchor east gallery",6,24,14,48),("Confluence",-24,24,48,65),
    ("CP2 terrace",-24,24,85,110),("Crystal Grotto",24,43,19,41),
]
for name,left,right,begin,end in decks:
    slab(name+" foundation",(left+right)/2,(begin+end)/2,-.85,right-left,end-begin,1.7,dark,stonework)
    cols=math.ceil((right-left)/4.6)
    rows=math.ceil((end-begin)/5)
    w,d=(right-left)/cols,(end-begin)/rows
    for j in range(rows):
        for i in range(cols):
            u=left+w*(i+.5)
            v=begin+d*(j+.5)
            slab(name+" pavement",u,v,.01,w-.043,d-.067,.075,
                 rng.choice(floor_mats),stonework)
arch("Threshold of the Cooling Sanctum",2,8,8.7,13,2.5,stonework)
plate_text("Sanctum name above entrance","COOLING SANCTUM",0,.28,10.85,.61,paper,stonework)

# Tall chamber ribs and cave rock, with a connected crystal side room.
for side in (-1,1):
    for v in range(0,116,7):
        if side==1 and 16<=v<=43:
            continue
        u=side*rng.uniform(25.2,27.2)
        height=rng.uniform(15,25)
        stone=cylinder("Basalt wall monolith",u,v,height/2-2,rng.uniform(3.5,5.0),
           height+3,rng.choice(walls),stonework,6,point=math.pi/6)
        stone.rotation_euler.x=rng.uniform(-.09,.09)
    for v in (8,46,60,91,103):
        slab("Arch pilaster plinth",side*21.8,v,.64,3.05,3.5,1.28,walls[0],stonework)
        slab("Arch pilaster",side*21.8,v,6.5,1.9,1.9,11.6,walls[2],stonework)
        slab("Pilaster cap",side*21.8,v,12.25,3.65,3.0,1.40,dark,stonework)
        slab("Pilaster copper relief",side*21.8,v-1.01,6.55,.53,.19,8.1,bronze,stonework)
        glyph("Pilaster spring emblem","diamond",side*21.8,v-1.14,8.45,.63,accent,stonework)
arch("First rib of the vaulted nave",8,21.0,12.6,20.5,1.80,stonework)
arch("Second rib of the vaulted nave",46,21.0,12.6,20.5,1.80,stonework)
arch("End rib of the vaulted nave",103,21.0,12.6,20.5,1.80,stonework)
for v in (65,71,78,85):
    for side in (-1,1):
        slab("Trench boundary buttress",side*21.1,v,1.8,6.4,6.95,7.0,dark,thermal)
        slab("Hazard edge inlay",side*17.85,v,.89,.12,4.9,.23,anchor_gold,thermal)
for lo,hi in ((14,47),(49,64),(86,105)):
    for side in (-1,1):
        intervals=((lo,20.6),(25.4,34.6),(39.4,hi)) if side==1 and lo==14 else ((lo,hi),)
        for a,b in intervals:
            tube("Guard rail along stone path",[(side*23.45,a,.74),(side*23.45,b,.74)],.15,bronze,stonework)

# Distinct route symbols use silhouettes and pattern as well as color.
for side, mat, shape, col in ((-1,glyph_cyan,"triangle",phase_col),(1,anchor_gold,"circle",anchor_col)):
    for v in (10,14,45,50,55,60):
        slab("Role route inlay",side*13.8,v,.073,.22,2.7,.064,mat,col)
    glyph("Gallery identity",shape,side*14.4,12.95,4.8,1.10,mat,col)
    plate_text("Gallery name","PHASE" if side<0 else "ANCHOR",side*14.4,12.95,2.8,.70,paper,col)

# Centre spine: a tall, ribbed copper heat exchanger above the flooded shaft.
cylinder("Heat exchanger foundation",0,31,-2.95,4.65,2.36,walls[1],thermal,10)
cylinder("Heat exchanger pressure vessel",0,31,3.80,3.08,13.2,bronze,thermal,12)
cylinder("Heat exchanger upper cap",0,31,10.38,3.6,1.7,walls[0],thermal,12)
for z in (-1.0,1.35,4.90,8.45,10.45):
    cylinder("Pressure vessel ring",0,31,z,3.32,.46,worn,thermal,12)
for i in range(10):
    a = math.tau*i/10
    u,v=3.14*math.cos(a),31+3.14*math.sin(a)
    tube("Coolant sight strip",[(u,v,.5),(u,v,8.1)],.076,accent,thermal)
for side in (-1,1):
    tube("Copper feed from condenser",[(0,31,10.9),(side*7,31,10.9),(side*9,34,9.6),
         (side*11,36,7.5),(side*19,37,7.5),(side*22,40,5.5)],.49,bronze,thermal)
    tube("Cold spring return",[(side*2.7,34,1),(side*4.7,36,1),(side*4.7,48,1),
         (side*4.7,57,1),(side*6,62,1),(side*7.2,65,-.86)],.31,accent,thermal)
    for v in (20,25,33,40,46):
        tube("Shaft guard",[(side*6.05,v,.16),(side*6.05,v,1.16)],.13,worn,thermal)
    tube("Shaft handrail",[(side*6.05,16,1.14),(side*6.05,46,1.14)],.11,bronze,thermal)

# A visible warm spill drains out of the crossing once coolant is routed.
u0,u1=-20.5,20.5
v0,v1=TRENCH[0]-.44,TRENCH[1]+.44
vertices=[]
faces=[]
for j in range(28):
    for i in range(44):
        u=u0+(u1-u0)*i/43
        v=v0+(v1-v0)*j/27
        vertices.append(world(u,v,-2.13+.065*math.sin(u*.72+v*.41)))
        if j and i:
            k=j*44+i
            faces.append((k-45,k-44,k,k-1))
flow=mesh("Active lava blocking the crossing",vertices,faces,lava,thermal)
heat=flow.data.attributes.new("channel_heat","FLOAT","POINT")
heat.data.foreach_set("value",[.86-.33*abs(world_u-HALL_ORIGIN[1])/17.8 for _,world_u,_ in vertices])
keys(flow,"location",2,[(1,0),(157,0),(196,-1.42),(300,-1.42)])
for i in range(5):
    v=67+i*4
    slab_obj=slab(f"Crossing basalt lock {i+1}",0,v,-.31,8.4,4.16,.70,floor_mats[i%4],thermal)
    keys(slab_obj,"location",2,[(1,-3.42),(166+i*4,-3.42),(189+i*4,-.31),(300,-.31)])
    for w in (-3.78,3.78):
        lamp=slab(f"Crossing inlay {i+1}",w,v,.055,.16,3.7,.12,accent,thermal)
        keys(lamp,"location",2,[(1,-3.05),(166+i*4,-3.05),(189+i*4,.055),(300,.055)])
for u in (-8.2,8.2):
    for v in (64,85.3):
        slab("Quench nozzle base",u,v,.43,2.2,1.8,1.1,bronze,thermal)
        cylinder("Quench nozzle mouth",u,v,1.18,.45,.47,accent,thermal,10)
    for j in range(14):
        z=-2.02+rng.uniform(.01,.16)
        body=cylinder("Cooling crust island",u+rng.uniform(-6.9,6.9),rng.uniform(65.6,84.3),z,
              rng.uniform(.42,1.25),rng.uniform(.17,.5),dark,thermal,rng.randrange(5,9))
        body.scale=(1.5,.74,1)

# Anchor's meter gallery and Phase's reading stations.
preset=LAYOUTS[0]
for i,v in enumerate((20.1,31.4,42.5)):
    u=-15.8 if i!=1 else -17.7
    slab("Rune gallery plinth",u,v,.33,3.6,2.8,.66,dark,phase_col)
    slab("Ancient reading tablet",u,v,2.30,2.82,.68,3.89,walls[3],phase_col)
    slab("Inset rune slate",u,v-.39,2.40,2.18,.15,2.89,walls[1],phase_col)
    mark=glyph(f"Private Phase reading {i+1}",("diamond","circle",preset.chord)[i],u,v-.49,2.73,.77,
        glyph_cyan if i==2 else glyph_purple,phase_col)
    mark["audience"]="Phase only in Roblox; combined storyboard visualization"
    animated_visibility(mark,[(1,False),(49+i*3,True)])
    plate_text("Etched tablet index",f"{i+1:02d}",u,v-.50,1.36,.32,paper,phase_col)
    au=15.2
    slab(f"Valve {chr(65+i)} pedestal",au,v,.56,4.9,3.52,1.16,walls[1],anchor_col)
    slab("Valve housing",au,v,2.25,3.75,1.35,2.5,bronze,anchor_col)
    cylinder("Axle bearing",au,v-.83,2.48,.74,.47,worn,anchor_col,12,True)
    wheel_u=au
    wheel_center=world(wheel_u,v-1.25,2.48)
    wheel=cylinder(f"Valve {chr(65+i)} wheel",au,v-1.25,2.48,1.12,.24,bronze,anchor_col,10,True)
    for j in range(6):
        a=math.tau*j/6
        tube("Wheel rim spoke",[(au+.33*math.cos(a),v-1.39,2.48+.33*math.sin(a)),
              (au+1.08*math.cos(a),v-1.39,2.48+1.08*math.sin(a))],.084,worn,anchor_col)
    lever=slab("Valve hand grip",au+.73,v-1.47,2.69,.49,.24,.30,anchor_gold,anchor_col)
    lever_origin=Vector(lever.location)
    for frame,angle in ([(1,0),(75,0),(84,.81),(111,.81),(126,0)] if i==1 else
                        [(1,0),(147,0),(157,1.05),(300,1.05)] if i==2 else [(1,0)]):
        c=Vector(wheel_center)
        d=lever_origin-c
        d.rotate(Matrix.Rotation(angle,3,"X"))
        lever.location=c+d
        lever.keyframe_insert("location",frame=frame)
        lever.rotation_euler.x=angle
        lever.keyframe_insert("rotation_euler",frame=frame)
    meter=cylinder(f"Pressure meter {chr(65+i)}",au,v-.71,4.05,.94,.37,dark,anchor_col,12,True)
    for j in range(5):
        col=steam_blue if (preset.meters[i]=="high" and j>=2) else accent
        slab("Pressure meter tick",au+(j-2)*.26,v-.96,4.18,.14,.21,.16,col,anchor_col)
    plate_text("Gauge label","HIGH" if preset.meters[i]=="high" else "NORMAL",au,v-1.01,3.81,.24,paper,anchor_col)
    glyph("Valve symbol",preset.valve_symbols[i],au,v-1.83,2.48,.54,anchor_gold,anchor_col)
    plate_text("Valve label",chr(65+i),au,v-1.79,1.02,.49,paper,anchor_col)
    tube("Valve outlet pipe",[(au,v,1.25),(au-2,v+.6,1.3),(au-4.5,v+2.6,1.3),
           (au-5.4,v+3.2,.83),(8.7,v+3.6,.83)],.25,bronze,anchor_col)
    slab("Safe valve stance",au,v-3.9,.048,3.15,2.15,.13,bronze,anchor_col)

slab("Phase coolant lens stand",-13.4,51.7,1.3,2.1,1.58,2.60,bronze,phase_col)
glyph("Phase coolant lever","triangle",-13.4,50.83,1.7,.60,glyph_cyan,phase_col)
plate_text("Coolant stand placard","COOLANT",-13.4,50.71,2.67,.36,paper,phase_col)

# Vents are localized behind the rail. Separate telegraph and vent animation.
for u,v in [(20.2,33.9),(21.4,34.7)]:
    cylinder("Steam vent grille",u,v,.07,.88,.12,bronze,anchor_col)
    lamp=glyph("Wrong valve warning lamp","triangle",u,v-.29,1.23,.62,steam_blue,anchor_col)
    animated_visibility(lamp,[(1,False),(84,True),(118,False)])
    cloud=material(f"Sanctum | steam {u}",(.35,.48,.55))
    nt=cloud.node_tree
    nt.nodes.clear()
    coord=nt.nodes.new("ShaderNodeTexCoord")
    sep=nt.nodes.new("ShaderNodeVectorMath")
    sep.operation="DISTANCE"
    sep.inputs[1].default_value=(.5,.5,.45)
    nt.links.new(coord.outputs["Generated"],sep.inputs[0])
    ramp=nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position=.05
    ramp.color_ramp.elements[0].color=(.50,.50,.50,1)
    ramp.color_ramp.elements[1].position=.50
    ramp.color_ramp.elements[1].color=(0,0,0,1)
    nt.links.new(sep.outputs["Value"],ramp.inputs[0])
    vol=nt.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value=(.58,.75,.77,1)
    nt.links.new(ramp.outputs["Color"],vol.inputs["Density"])
    mout=nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(vol.outputs[0],mout.inputs["Volume"])
    plume=slab("Local steam outside walkway",u,v,1.57,3.0,2.8,3.3,cloud,anchor_col)
    animated_visibility(plume,[(1,False),(97,True),(119,False)])
    keys(plume,"scale",2,[(97,.21),(105,1.12),(118,1.44)])

# The optional grotto joins two points on the same side of the trench.
for v in (18.5,41.5):
    slab("Crystal Grotto crosswall",33.5,v,4.5,18.8,1.22,9.2,walls[0],grotto)
for v in (20,26,32,38,41):
    ob=cylinder("Grotto end basalt",43.8,v,5.2,rng.uniform(2.6,3.7),13.8,
                rng.choice(walls),grotto,6)
    ob.rotation_euler.x=rng.uniform(-.09,.09)
plate_text("Crystal route placard","CRYSTAL GROTTO",31.8,19.75,3.39,.37,paper,grotto)
crystal_mats=[glyph_purple,glyph_cyan,accent]
for i in range(29):
    u=rng.uniform(31.7,41.5)
    v=rng.uniform(21.7,38.9)
    h=rng.uniform(.77,3.9)
    radius=rng.uniform(.20,.66)
    n=6
    rings=[(radius*math.cos(j*math.tau/n), radius*math.sin(j*math.tau/n),z)
           for z in (0,h*.75) for j in range(n)]
    rings.append((radius*.31,-radius*.19,h))
    faces=[(j,(j+1)%n,(j+1)%n+n,j+n) for j in range(n)]
    faces.extend((j+n,(j+1)%n+n,2*n) for j in range(n))
    ob=mesh("Faceted mineral shard",rings,faces,rng.choice(crystal_mats),grotto,world(u,v,0))
    ob.rotation_euler=(rng.uniform(-.29,.29),rng.uniform(-.17,.37),rng.uniform(0,math.pi))
slab("Lore altar",37.6,32.5,.4,3.4,3.0,.86,walls[1],grotto)
glyph("Lore echo","diamond",37.6,30.91,1.93,.72,glyph_purple,grotto)
plate_text("Lore annotation","RIFT TRACE",37.6,30.82,1.07,.34,paper,grotto)

# CP2 confirmation lights require both roles in the storyboard.
for i,(u,v) in enumerate(CP2_PADS):
    tone=glyph_cyan if i==0 else anchor_gold
    cylinder(f"CP2 role pad {i+1}",u,v,.08,1.86,.20,bronze,cp2,10)
    cylinder(f"CP2 role pad light {i+1}",u,v,.177,1.54,.055,tone,cp2,10)
    frame=239 if i==0 else 278
    light=cylinder(f"CP2 occupied signal {i+1}",u,v,.245,.69,.10,accent,cp2,10)
    animated_visibility(light,[(1,False),(frame,True)])
arch("Sealed stair toward The Awakening",108.7,6.15,6.6,9.60,1.82,cp2)
for i in range(7):
    slab("Sealed next challenge gate",i*1.65-4.95,109.1,3.68,1.59,.68,7.27,walls[1],cp2)
plate_text("CP2 gate title","CP2",0,107.72,7.89,.91,paper,cp2)
seal=glyph("Team CP2 match","diamond",0,108.70,4.83,1.38,accent,cp2)
animated_visibility(seal,[(1,False),(280,True)])
for v in (112,115,118):
    slab("Suggestion of the next stair",0,v,(v-111)*.12,12.3,3.1,1.75,dark,cp2)

# Small non-player markers make each route readable at a glance.
def avatar_marker(name,mat,path):
    guide=bpy.data.objects.new(name,None)
    roles.objects.link(guide)
    guide.empty_display_size=.22
    pieces=(
        cylinder(name+" torso",0,0,1.09,.40,1.10,mat,roles,8),
        cylinder(name+" helmet",0,0,1.93,.30,.49,paper,roles,8),
        slab(name+" equipment",0,-.39,1.21,.62,.32,.66,bronze,roles),
    )
    for p in pieces:
        p.parent=guide
        p.location.x-=HALL_ORIGIN[0]
        p.location.y-=HALL_ORIGIN[1]
    for frame,u,v,h in path:
        guide.location=world(u,v,h)
        guide.keyframe_insert("location",frame=frame)
    for layer in guide.animation_data.action.layers:
        for strip in layer.strips:
            for f in strip.channelbag(guide.animation_data.action_slot).fcurves:
                for k in f.keyframe_points:
                    k.interpolation="LINEAR"
    return guide


avatar_marker("Phase review marker",glyph_cyan,[
    (1,-1.45,-6,.10),(30,-14,12,.10),(56,-14,37,.10),(80,-15.8,40,.10),(115,-15.8,45,.10),
    (140,-13.4,49.4,.10),(159,-13.4,49.4,.10),(188,-1.9,61,.10),(204,-1.85,65,.10),
    (226,-1.85,85.7,.10),(239,-2.8,96,.20),(300,-2.8,96,.20)])
avatar_marker("Anchor review marker",anchor_gold,[
    (1,1.4,-6,.10),(30,14,13,.10),(56,15,23,.10),(78,15.2,27.1,.10),(121,15.2,27.1,.10),
    (146,15.2,38.6,.10),(159,15.2,38.6,.10),(197,1.95,61,.10),(211,1.95,65,.10),
    (257,1.95,86,.10),(278,2.8,96,.20),(300,2.8,96,.20)])

# Cave strata close the silhouette behind CP2, around the nave and beneath the decks.
for i, u in enumerate(range(-31,32,5)):
    v=119+rng.uniform(-2.4,1.7)
    h=rng.uniform(26.0,36.0)
    crag=cylinder("Rear volcanic bedrock",u,v,h/2-4,rng.uniform(3.4,4.7),h+6,
                  walls[i%4],stonework,6,point=.13*i)
    crag.scale=(1.06,1.20,1)
    crag.rotation_euler.y=rng.uniform(-.17,.22)
    column=slab("Rear sanctuary panel",u,114.3,8.3,4.88,2.05,18.6,walls[(i+1)%4],cp2)
    if abs(u)>7:
        for k in range(3):
            slab("CP2 wall fossil band",u,113.19,2.7+3.2*k,4.20,.16,.23,bronze,cp2)
        glyph("End wall mineral mark","diamond",u,113.05,6.4,.44,accent,cp2)
arch("Deep relief around CP2",111.2,12.5,10.7,15.5,1.14,cp2)
slab("Cave floor beneath both galleries",0,31,-5.25,48,36,1.60,walls[2],thermal)
for i in range(13):
    u=rng.uniform(-4.5,4.5)
    v=rng.uniform(16,46)
    h=rng.uniform(.35,1.2)
    cylinder("Submerged basalt boulder",u,v,-4.34,rng.uniform(.51,1.4),h,walls[i%4],thermal,6)
for side in (-1,1):
    slab("Lava trench rock bank",17.5*side,75,-3.43,10.0,23.5,4.3,walls[1],thermal)
    tube("Trench copper reinforcement",[(side*20.4,v,-.63) for v in (64,68,73,78,83,86)],
         .18,bronze,thermal)
    tube("Mineral seam in the lower shaft",[(side*4.82,v,-4.19) for v in (15.5,19,24,36,42,47)],
         .15,accent,thermal)
    for v in (6,53,59,90,101):
        for i in range(5):
            u=side*(22.2+rng.uniform(-.25,.95))
            h=rng.uniform(.42,2.15)
            ob=cylinder("Vein mineral",u,v+rng.uniform(-1.7,1.7),h/2,.24+h*.11,h,
                        rng.choice((glyph_cyan,accent,glyph_purple)),stonework,5)
            ob.rotation_euler.x=rng.uniform(-.28,.34)
for i in range(8):
    v=13.5+i*11.2
    for side in (-1,1):
        u=side*(29.8+rng.uniform(-1.6,3.2))
        if side==1 and v<43:
            continue
        crag=cylinder("High cavern silhouette",u,v,13.2,rng.uniform(3.3,5.5),
                      rng.uniform(26,36),walls[i%4],stonework,7,point=rng.random())
        crag.rotation_euler.x=rng.uniform(-.22,.29)
slab("Cavern crown",1,61,38,86,115,2.5,dark,stonework)

# Procedural stone grain uses native material nodes and no external textures.
for mat in (*walls,*floor_mats,dark):
    nt=mat.node_tree
    shader=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
    tex=nt.nodes.new("ShaderNodeTexCoord")
    noise=nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value=2.60
    noise.inputs["Detail"].default_value=3.0
    nt.links.new(tex.outputs["Object"],noise.inputs["Vector"])
    bump=nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value=.27
    bump.inputs["Distance"].default_value=.16
    nt.links.new(noise.outputs["Fac"],bump.inputs["Height"])
    nt.links.new(bump.outputs[0],shader.inputs["Normal"])
    rgb=tuple(shader.inputs["Base Color"].default_value)
    ramp=nt.nodes.new("ShaderNodeValToRGB")
    for stop, position, tint in zip(ramp.color_ramp.elements,(.20,.80),(.76,1.23)):
        stop.position=position
        stop.color=(*[part*tint for part in rgb[:3]],1)
    nt.links.new(noise.outputs["Fac"],ramp.inputs[0])
    nt.links.new(ramp.outputs[0],shader.inputs["Base Color"])

def light(name,u,v,z,target,color,power,size):
    d=bpy.data.lights.new(name,"AREA")
    d.energy=power
    d.color=color
    d.shape="DISK"
    d.size=size
    o=bpy.data.objects.new(name,d)
    shots.objects.link(o)
    o.location=world(u,v,z)
    o.rotation_euler=(Vector(world(*target))-o.location).to_track_quat("-Z","Y").to_euler()


light("Nave skylight",1,36,24,(0,42,0),(.40,.66,1),6350,22)
light("Crystal grotto reflected light",39,27,7,(31,31,0),(.38,.25,1),2250,10)
light("Phase veiled glyph light",-16,38,7,(-16,34,1),(.17,.75,1),2850,10)
light("Anchor copper bounce",20,31,8,(15,34,1),(1,.51,.24),3250,14)
light("Light across the molten trench",-5,70,12,(0,76,-1),(1,.32,.12),2550,11)
light("CP2 cool pale light",2,98,11,(0,100,0),(.28,1,.87),4300,15)
light("Entrance spill",0,8,13,(0,18,3),(.64,.69,1),3300,14)
for v in (-62,-46,-29,-12):
    light("Low passage lamp",0,v,6.5,(0,v+3,0),(.43,.74,.90),395,5.5)


def camera(name,loc,target,lens):
    data=bpy.data.cameras.new(name)
    data.lens=lens
    data.clip_start=.10
    data.clip_end=410
    obj=bpy.data.objects.new(name,data)
    shots.objects.link(obj)
    obj.location=world(*loc)
    obj.rotation_euler=(Vector(world(*target))-obj.location).to_track_quat("-Z","Y").to_euler()
    return obj


survey=camera("08 | Cooling Sanctum nave",(-6,15,28),(2,51,2.4),23)
puzzle=camera("09 | Pressure gallery retry",(7.6,13.2,7.6),(17.4,31.8,2.1),25)
bridge=camera("10 | Basalt crossing to CP2",(-6,55,9.1),(0,86,1.4),28)
join=camera("11 | CP1 tunnel entrance",(-1.5,-84,5.5),(0,-68,3.35),30)
crystal=camera("12 | Crystal Grotto",(28,21.6,7.2),(36,32,1.4),25)

for name,frame in FRAMES.items():
    scene.timeline_markers.new(name,frame=frame)
scene.frame_start=1
scene.frame_end=300
scene.render.fps=24
scene.name="PHASE SHIFT | Lavaheart Cavern · Cooling Sanctum"
scene["baseline blend SHA256"]=source_sha
scene["construction scope"]="Cooling Sanctum environment and animated storyboard"
scene["CP1 clearance objects"]=json.dumps(sorted(clip_names),ensure_ascii=False)
scene["puzzle presets"]=json.dumps([layout.__dict__ for layout in LAYOUTS])
scene.render.engine="BLENDER_EEVEE"
scene.render.resolution_x=1440
scene.render.resolution_y=900
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
scene.render.use_file_extension=True
scene.view_settings.exposure=-.16
scene.camera=survey
scene.frame_set(193)
for screen in bpy.data.screens:
    for a in screen.areas:
        if a.type == "VIEW_3D" and a.spaces.active.region_3d:
            a.spaces.active.region_3d.view_perspective="CAMERA"
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(outputs/"Lavaheart-Cooling-Sanctum.blend"),compress=True)
print("SANCTUM_BUILT",len(root.all_objects),"new objects",len(clip_names),"clearance cuts",flush=True)
if render_requested:
    for shot,frame,name in (
        (survey,204,"Cooling-Sanctum.png"),(puzzle,103,"Cooling-Valves.png"),
        (bridge,280,"Cooling-CP2.png"),(join,56,"Cooling-CP1-Entry.png"),
        (crystal,157,"Cooling-Crystal-Grotto.png"),
    ):
        scene.camera=shot
        scene.frame_set(frame)
        scene.render.filepath=str(outputs/name)
        bpy.ops.render.render(write_still=True)
