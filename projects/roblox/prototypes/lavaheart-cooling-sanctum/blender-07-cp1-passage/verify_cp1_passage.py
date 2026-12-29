"""Check the rebuilt passage against the original route and verify the color progression."""
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import hashlib
import json
import math
import sys
from pathlib import Path

base,target,report=map(Path,sys.argv[sys.argv.index("--")+1:])
frames=(84,103,157,204,239,280)
tracks=("CP1 connector walking surface","Approach paving","Threshold of the Cooling Sanctum",
        "Crossing basalt lock","CP2 role pad","Team CP2 match","Lore altar",
        "Lava sheet in contact with basalt","Valve ","Water flow pulse","Falling droplet")

def signature(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    scene=bpy.context.scene
    objects=sorted((o for o in scene.objects if o.name.startswith(tracks)),key=lambda o:o.name)
    data={}
    matrices={}
    for o in objects:
        if o.type=="MESH":
            h=hashlib.sha256()
            for v in o.data.vertices:
                h.update(repr(tuple(v.co)).encode())
            for face in o.data.polygons:
                h.update(repr(tuple(face.vertices)).encode())
            data[o.name]=h.hexdigest()
    for f in frames:
        scene.frame_set(f)
        for o in objects:
            matrices[(f,o.name)]=(tuple(round(v,6) for row in o.matrix_world for v in row),o.hide_render)
    return data,matrices

original=signature(base)
assert original==signature(target)
bpy.ops.wm.open_mainfile(filepath=str(target),load_ui=False)
scene=bpy.context.scene
assert scene.frame_current==204 and scene.camera.name.startswith("27 |")
root=bpy.data.collections["LAVAHEART | CP1 to Cooling Sanctum finish"]
lights=sorted([o for o in root.all_objects if o.name.startswith("Passage temperature wash")],key=lambda o:o.name)
assert len(lights)==7
positions=[o.location.x for o in lights]
temperatures=[round(o.data.color.r-o.data.color.b,3) for o in lights]
assert positions==sorted(positions)
assert temperatures==sorted(temperatures,reverse=True) and temperatures[0]>.75 and temperatures[-1]<-.75
assert all(l.data.energy>300 for l in lights)

# Cast against the evaluated visible corridor with the doorway boolean cuts active.
graph=bpy.context.evaluated_depsgraph_get()
start,end=18.2,95.0
vertices=[]
faces=[]
names=[]
for o in scene.objects:
    if o.type not in {"MESH","CURVE","FONT"} or o.hide_render:
        continue
    box=[o.matrix_world@Vector(v) for v in o.bound_box]
    if max(v.x for v in box)<start-.15 or min(v.x for v in box)>end+.15:
        continue
    if max(v.y for v in box)<88.4 or min(v.y for v in box)>95.6:
        continue
    if any(m and m.node_tree and any(n.type=="PRINCIPLED_VOLUME" for n in m.node_tree.nodes)
           for m in o.data.materials):
        continue
    computed=o.evaluated_get(graph)
    data=computed.to_mesh()
    offset=len(vertices)
    vertices.extend(computed.matrix_world@v.co for v in data.vertices)
    for f in data.polygons:
        faces.append(tuple(offset+i for i in f.vertices))
        names.append(o.name)
    computed.to_mesh_clear()

tree=BVHTree.FromPolygons(vertices,faces)
upright=0
levels=(.35,1.15,2.05,3.1,4.25)
tracks=(-3.15,-2.6,-1.35,0,1.35,2.6,3.15)
for track in tracks:
    for z in levels:
        pos,_,index,d=tree.ray_cast(Vector((start,92+track,z)),Vector((1,0,0)),end-start)
        assert index is None,(track,z,names[index],tuple(pos),d)
        upright+=1

nd=math.ceil((end-start)/.43)
standing=0
minimum=1
maximum=-1
for k in range(nd+1):
    x=start+(end-start)*k/nd
    for track in tracks:
        pos,_,index,d=tree.ray_cast(Vector((x,92+track,.38)),Vector((0,0,-1)),.56)
        assert index is not None and -.15<pos.z<.23,(x,track,pos)
        minimum=min(minimum,pos.z)
        maximum=max(maximum,pos.z)
        standing+=1

assert not bpy.data.libraries and all(i.source!="FILE" or i.packed_file for i in bpy.data.images)
report_data=dict(sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
    baseline_sha256=hashlib.sha256(base.read_bytes()).hexdigest(),
    walkable_floor_samples=standing,continuous_clearance_rays=upright,clear_width=6.3,clear_height=4.25,
    path_world_x=[start,end],floor_height_range=[round(minimum,3),round(maximum,3)],
    preserved_object_frame_records=len(original[1]),checked_frames=frames,
    light_positions_x=positions,light_colors_r_minus_b=temperatures,default_frame=204)
report.write_text(json.dumps(report_data,indent=2)+"\n",encoding="utf-8")
print("CP1_PASSAGE_VERIFIED",json.dumps(report_data))
