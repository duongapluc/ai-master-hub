"""Inspect the two spillways, continuous pool contact and retained route."""
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
import hashlib
import json
import math
import sys

source,target,report=map(Path,sys.argv[sys.argv.index("--")+1:])
frames=(84,103,126,145,157,177,204,239,280)
tracked=("Crossing basalt lock","CP2","Team CP2 match","Valve ","Water flow pulse",
         "Falling droplet","Cold spring return","Private Phase reading")

def fingerprint(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    s=bpy.context.scene
    items=[o for o in s.objects if o.name.startswith(tracked)]
    result={}
    for frame in frames:
        s.frame_set(frame)
        for o in items:
            result[(frame,o.name)]=(tuple(round(x,6) for row in o.matrix_world for x in row),o.hide_render)
    return result

initial=fingerprint(source)
assert initial==fingerprint(target),"A valve, water, bridge or CP2 marker differs"
bpy.ops.wm.open_mainfile(filepath=str(target),load_ui=False)
s=bpy.context.scene
assert s.frame_current==204 and s.camera.name.startswith("21 |")
root=bpy.data.collections["LAVAHEART | Supported lava flows"]
old_falls=[o for o in s.objects if o.name.startswith("Lava curtain | recessed natural feeder")]
assert len(old_falls)==2 and all(o.hide_render for o in old_falls)
basin=s.objects["Active lava blocking the crossing"]
assert basin.data.materials[0].name=="Lavaheart | fractured black crust and hot channels"
assert basin.data.attributes.get("impact_heat") is not None

records=[]
for i in (1,2):
    fall=s.objects[f"Gravity-led vertical fall {i}"]
    shelf=s.objects[fall["support"]]
    attached=s.objects[f"Lava sheet in contact with basalt {i}"]
    n=fall["row_size"]
    coords=[fall.matrix_world@v.co for v in fall.data.vertices]
    sections=[coords[k:k+n] for k in range(0,len(coords),n)]
    points=[r[len(r)//2] for r in sections]
    drifts=max(p.y for p in points)-min(p.y for p in points)
    height=points[0].z-points[-1].z
    assert drifts<.30 and height>14
    assert all(a.z>b.z for a,b in zip(points,points[1:]))
    crest=(attached.matrix_world@attached.data.vertices[13].co)
    assert (points[0]-crest).length<.04
    support_tree=BVHTree.FromPolygons([shelf.matrix_world@v.co for v in shelf.data.vertices],
                                      [tuple(p.vertices) for p in shelf.data.polygons])
    contacts=0
    for row in (1,4,9,14,19,23):
        for j in (2,8,13,18,24):
            v=attached.matrix_world@attached.data.vertices[row*27+j].co
            _,_,idx,distance=support_tree.ray_cast(v+Vector((0,0,.16)),Vector((0,0,-1)),.61)
            assert idx is not None and .10<distance<.59,(i,row,j,distance)
            contacts+=1
    for frame in (145,204,280):
        s.frame_set(frame)
        mat=basin.matrix_world
        lake_tree=BVHTree.FromPolygons([mat@v.co for v in basin.data.vertices],
                                       [tuple(p.vertices) for p in basin.data.polygons])
        origin=points[-1]+Vector((0,0,12))
        location,_,idx,_=lake_tree.ray_cast(origin,Vector((0,0,-1)),17)
        assert idx is not None and points[-1].z<location.z<points[0].z,(i,frame)
    records.append(dict(fall=i,height=round(height,2),lateral_drift=round(drifts,3),
                        lip_contact_samples=contacts,pool_contact_frames=[145,204,280]))

s.frame_set(145)
plates=list(bpy.data.collections["03 Cooling plates on the lake"].objects)
initial_z=[o.location.z for o in plates]
at_start=basin.location.z
s.frame_set(204)
for o,z in zip(plates,initial_z):
    assert abs((o.location.z-z)-(basin.location.z-at_start))<1e-4

# The full new solid geometry must stay outside the travelled strip above the bridge.
g=bpy.context.evaluated_depsgraph_get()
vertices=[]
faces=[]
names=[]
for col in ("01 Basalt spillways and lake banks","02 Vertical falls and molten lake","03 Cooling plates on the lake"):
    for obj in bpy.data.collections[col].objects:
        if obj.type!="MESH":
            continue
        ev=obj.evaluated_get(g)
        m=ev.to_mesh()
        start=len(vertices)
        vertices.extend(ev.matrix_world@v.co for v in m.vertices)
        for f in m.polygons:
            faces.append(tuple(start+i for i in f.vertices))
            names.append(obj.name)
        ev.to_mesh_clear()

tree=BVHTree.FromPolygons(vertices,faces)
samples=0
for y in (88.7,90.3,92.0,93.7,95.3):
    for z in (.31,1.1,2.28,4.62):
        _,_,idx,_=tree.ray_cast(Vector((145,y,z)),Vector((1,0,0)),52)
        assert idx is None,(y,z,names[idx])
        samples+=1

assert not bpy.data.libraries and all(i.source!="FILE" or i.packed_file for i in bpy.data.images)
results=dict(input_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
             sha256=hashlib.sha256(target.read_bytes()).hexdigest(),fall_geometry=records,
             original_object_frame_records=len(initial),checked_frames=frames,
             lake_level_plates=len(plates),clearance_samples=samples,default_frame=204)
report.write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8")
print("LAVA_FLOW_VERIFIED",json.dumps(results))
