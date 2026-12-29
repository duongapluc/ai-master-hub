"""Compare the gallery art against the Hub baseline and sample its animation."""
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
import hashlib
import json
import sys

baseline,target,proof=map(Path,sys.argv[sys.argv.index("--")+1:])
frames=(1,84,97,106,126,157,177,204,239,280)
original=("Private Phase reading","Phase coolant lever","Gauge label","Warning","Wrong valve",
          "Valve hand grip","Crossing basalt lock","CP2","Team CP2 match","Lava curtain",
          "Falling droplet","Impact ripple","Cold spring return")

def fingerprint(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    s=bpy.context.scene
    names=sorted(o.name for o in s.objects if o.name.startswith(original))
    record={}
    for frame in frames:
        s.frame_set(frame)
        for name in names:
            ob=s.objects[name]
            record[(frame,name)]=(tuple(round(a,6) for row in ob.matrix_world for a in row),
                                 ob.hide_render,
                                 tuple(m.name for m in getattr(ob.data,"materials",()) if m))
    return record

source=fingerprint(baseline)
assert source==fingerprint(target),"Existing clue, warning, checkpoint or lava/water timing changed"
scene=bpy.context.scene
art=bpy.data.collections["LAVAHEART | Valve and Phase galleries"]
scene.frame_set(1)
spoke_counts=[]
record={}
for name,grip_name in zip("ABC",("Valve hand grip","Valve hand grip.001","Valve hand grip.002")):
    pivot=scene.objects[f"Valve {name} wheel spindle"]
    wheel=scene.objects[f"Valve {name} wheel"]
    new_rim=scene.objects[f"Valve {name} handwheel rim"]
    spokes=sum(child.name.startswith("Wheel rim spoke") for child in pivot.children)
    assert wheel.parent==pivot and new_rim.parent==pivot and spokes==6,(name,spokes)
    spoke_counts.append(spokes)
    samples={}
    for frame in (1,79,84,106,126,153,157,177):
        scene.frame_set(frame)
        angle=float(pivot.rotation_euler.x)
        assert abs(angle-scene.objects[grip_name].rotation_euler.x)<.0001,(name,frame,angle)
        samples[frame]=round(angle,3)
    record[name]=samples

assert record["A"][177]==0 and .1<record["B"][79]<record["B"][84]
assert .7<record["B"][106]<.9 and record["B"][126]==0
assert .1<record["C"][153]<record["C"][157] and record["C"][177]>1

def seen(prefix,frame):
    scene.frame_set(frame)
    return sum(o.name.startswith(prefix) and not o.hide_render for o in scene.objects)

assert seen("Wrong valve warning lamp",84)>0
assert seen("Rolling vent steam",84)==0
assert seen("Rolling vent steam",106)==6
assert seen("Rolling vent steam",126)==0

pulses=[o for o in art.all_objects if o.name.startswith("Water flow pulse")]
assert len(pulses)==18
scene.frame_set(145)
assert all(o.scale.length<1e-5 for o in pulses)
for i in range(1,4):
    pulse=scene.objects[f"Water flow pulse {i}.1"]
    later=[]
    for frame in (167,172):
        scene.frame_set(frame)
        assert pulse.scale.length>1
        later.append(pulse.location.copy())
    assert (later[1]-later[0]).length>.5

scene.frame_set(106)
vertices=[]
faces=[]
ids=[]
graph=bpy.context.evaluated_depsgraph_get()
for col in ("02 Coolant pipes and sight glasses","04 Wet basalt in both galleries"):
    for obj in bpy.data.collections[col].objects:
        if obj.type!="MESH":
            continue
        ev=obj.evaluated_get(graph)
        mesh=ev.to_mesh()
        offset=len(vertices)
        vertices.extend(ev.matrix_world@v.co for v in mesh.vertices)
        for face in mesh.polygons:
            faces.append(tuple(offset+i for i in face.vertices))
            ids.append(obj.name)
        ev.to_mesh_clear()
bvh=BVHTree.FromPolygons(vertices,faces)
checks=0

def check(start,direction,distance):
    global checks
    _,_,index,_=bvh.ray_cast(Vector(start),Vector(direction),distance)
    assert index is None, (start,ids[index])
    checks+=1

# The centre of each role lane stays clear from the entrance to the confluence.
for y in (80.0,82.5,104,105.5):
    for z in (.36,1.25,2.25,3.0):
        check((104,y,z),(1,0,0),34)
# Both connections to the Grotto and the stance in front of each valve stay open.
for v in (22.5,37.0):
    for z in (.66,1.15,2.42):
        check((91+v,114,z),(0,1,0),7.0)
for v in (16.0,27.3,38.4):
    for z in (.36,1.25,2.15):
        check((91+v,105,z),(0,1,0),5)

assert not bpy.data.libraries
bpy.ops.wm.open_mainfile(filepath=str(target),load_ui=False)
scene=bpy.context.scene
assert scene.frame_current==103 and scene.camera.name.startswith("18 |")
result=dict(sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
    baseline_sha256=hashlib.sha256(baseline.read_bytes()).hexdigest(),original_frame_records=len(source),
    historical_frames=frames,rotating_spokes=spoke_counts,valve_rotation_radians=record,
    warning_frame=84,visible_steam_frame=106,steam_gone_frame=126,
    animated_sight_glasses=3,clearance_samples=checks,default_frame=103)
proof.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print("GALLERIES_VERIFIED",json.dumps(result))
