"""Check the saved cave seepage scene against the input and animation timings."""
import bpy
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import hashlib
import json
import sys

base, target, report = map(Path, sys.argv[sys.argv.index("--")+1:])
sections = ("CP2", "Crossing basalt lock", "Cold spring return", "Valve ", "Lava curtain")
frames = (84, 103, 157, 204, 239, 280)

def fingerprint(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    s=bpy.context.scene
    names=[o.name for o in s.objects if o.name.startswith(sections)]
    result={}
    for frame in frames:
        s.frame_set(frame)
        for name in names:
            o=s.objects[name]
            digest=hashlib.sha256()
            if o.type=="MESH":
                for vertex in o.data.vertices:
                    digest.update(repr(tuple(vertex.co)).encode())
                for face in o.data.polygons:
                    digest.update(repr(tuple(face.vertices)).encode())
            if o.type=="CURVE":
                digest.update(repr((o.data.bevel_depth,
                    [[tuple(pt.co) for pt in cu.points] for cu in o.data.splines])).encode())
            result[(frame,name)]=(tuple(round(k,6) for row in o.matrix_world for k in row),digest.hexdigest(),
                tuple(m.name for m in getattr(o.data,'materials',()) if m),o.hide_render)
    return result

before=fingerprint(base)
bpy.ops.wm.open_mainfile(filepath=str(target),load_ui=False)
scene=bpy.context.scene
assert scene.frame_current==204 and scene.camera.name.startswith("15 |")
after=fingerprint(target)
assert before==after, "Existing pipes, valves, basin bridge, checkpoint, or lava curtains differ"
scene=bpy.context.scene

group=bpy.data.collections["LAVAHEART | Cave seepage"]
new=list(group.all_objects)
count=lambda prefix:sum(o.name.startswith(prefix) for o in new)
assert (count("Water surface"),count("Falling droplet"),count("Impact ripple"),count("Small splash"),
        count("Moving coolant glint"))==(3,12,24,36,10)
assert not bpy.data.libraries
assert not bpy.data.images or all(i.source!="FILE" or i.packed_file for i in bpy.data.images)

def state(frame,obj):
    scene.frame_set(frame)
    return (obj.location.copy(),obj.scale.copy())

for pool in range(3):
    for bead in range(4):
        start=155+pool*4+bead*13
        hit=start+24+bead%2
        droplet=bpy.data.objects[f"Falling droplet {pool+1}.{bead+1}"]
        ring=bpy.data.objects[f"Impact ripple {pool+1}.{bead+1}.1"]
        splash=bpy.data.objects[f"Small splash {pool+1}.{bead+1}.1"]
        earlier,_=state(start+8,droplet)
        lower,_=state(hit-1,droplet)
        last,hidden=state(hit,droplet)
        center,spread=state(hit,ring)
        _,widened=state(hit+7,ring)
        spray,active=state(hit+4,splash)
        assert earlier.z>lower.z>last.z
        assert abs(last.z-.19)<1e-5 and hidden.length<1e-5
        assert (last-center).length<.045 and widened.x>spread.x>0
        assert spray.z>center.z and active.length>0

glints=[o for o in new if o.name.startswith("Moving coolant glint")]
assert all((state(181,o)[0]-state(193,o)[0]).length>.1 for o in glints)
for o in scene.objects:
    if o.name.startswith("Warm vapor off the circuit"):
        assert o.display_type=="WIRE" and not o.hide_render

scene.frame_set(204)
vertices=[]
faces=[]
graph=bpy.context.evaluated_depsgraph_get()
for o in new:
    if o.type!="MESH" or o.name.startswith(("Falling droplet","Small splash","Moving coolant")):
        continue
    ev=o.evaluated_get(graph)
    start=len(vertices)
    data=ev.to_mesh()
    vertices.extend(ev.matrix_world@v.co for v in data.vertices)
    faces.extend(tuple(start+i for i in f.vertices) for f in data.polygons)
    ev.to_mesh_clear()
geo=BVHTree.FromPolygons(vertices,faces)
probes=0
for u in (-3.1,0,3.1):
    for z in (.35,1.8,3,6):
        *_,idx,_dist=geo.ray_cast(Vector((141,92+u,z)),Vector((1,0,0)),55)
        assert idx is None
        probes+=1

result=dict(original_object_frame_records=len(before),frames=frames,
            falling_drops=12,impact_ripples=24,splash_particles=36,animated_coolant_glints=10,
            catch_pools=3,matched_drop_collisions=12,passage_rays=probes,default_frame=204,
            sha256=hashlib.sha256(target.read_bytes()).hexdigest())
report.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print("WATER_PASS_VERIFIED",json.dumps(result))
