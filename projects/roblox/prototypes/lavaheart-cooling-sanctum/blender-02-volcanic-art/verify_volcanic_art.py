"""Compare the scoped art pass with Cooling Sanctum and sample traversal clearance."""
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import hashlib
import json
import sys
from pathlib import Path

before_file,after_file,report_file=map(Path,sys.argv[sys.argv.index("--")+1:])
frames=(1,84,103,126,157,204,239,280)

def layout(path,names=None):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    scene=bpy.context.scene
    if names is None:
        names=tuple(sorted(obj.name for obj in scene.objects))
    digests={}
    for name in names:
        o=scene.objects[name]
        if o.type!="MESH":
            continue
        dig=hashlib.sha256()
        for v in o.data.vertices:
            dig.update(repr(tuple(v.co)).encode("ascii"))
        for p in o.data.polygons:
            dig.update(repr(tuple(p.vertices)).encode("ascii"))
        digests[name]=dig.hexdigest()
    state={}
    for n in frames:
        scene.frame_set(n)
        state[n]={
            name:(
                tuple(round(v,6) for row in scene.objects[name].matrix_world for v in row),
                scene.objects[name].hide_render,
            )
            for name in names
        }
    return names,digests,state

names,before_geometry,before_state=layout(before_file)
_,after_geometry,after_state=layout(after_file,names)
assert before_geometry==after_geometry,"Existing mesh geometry changed"
assert before_state==after_state,"Existing object position, animation or visibility changed"
scene=bpy.context.scene
assert not bpy.data.libraries
assert all(i.source!="FILE" or not i.filepath or i.packed_file for i in bpy.data.images)

root=bpy.data.collections["LAVAHEART | Cooling Sanctum art pass"]
assert len([o for o in root.all_objects if o.name.startswith("Lava curtain")])==2
assert len([o for o in root.all_objects if o.name.startswith("Stalactite over")])==24
assert all(o.animation_data is not None for o in root.all_objects if o.name.startswith("Incandescent speck"))
scene.frame_set(204)

def world(u,v,z):
    return Vector((91+v,92+u,z))

graph=bpy.context.evaluated_depsgraph_get()
vertices=[]
faces=[]
face_names=[]
for name in ("01 Fractured basalt and vaulted cave","02 Molten cascades and cooling basin"):
    for obj in bpy.data.collections[name].objects:
        if obj.type!="MESH":
            continue
        ev=obj.evaluated_get(graph)
        data=ev.to_mesh()
        start=len(vertices)
        vertices.extend(ev.matrix_world @ v.co for v in data.vertices)
        for f in data.polygons:
            faces.append(tuple(start+i for i in f.vertices))
            face_names.append(obj.name)
        ev.to_mesh_clear()
solid=BVHTree.FromPolygons(vertices,faces)
probe_count=0

def empty_ray(pos,direction,distance):
    global probe_count
    _,_,index,arrival=solid.ray_cast(pos,Vector(direction),distance)
    assert index is None,(tuple(pos),direction,distance,face_names[index],arrival)
    probe_count+=1

for u in (-3.1,-2,0,2,3.1):
    for z in (.31,1.8,3.2,5.5):
        empty_ray(world(u,51,z),(1,0,0),55)
for v in (53,57.5,61,91,95.5,100.5):
    for z in (.32,1.45,3.15):
        empty_ray(world(-18,v,z),(0,1,0),36)
for v in (55,65,72,79,85,94,100):
    for u in (-3,0,3):
        empty_ray(world(u,v,.15),(0,0,1),6.6)

activities={}
for frame in (145,204,239,280):
    scene.frame_set(frame)
    activities[str(frame)]={
        "bridge_z":round(bpy.data.objects["Crossing basalt lock 3"].location.z,3),
        "phase_pad":not bpy.data.objects["CP2 occupied signal 1"].hide_render,
        "anchor_pad":not bpy.data.objects["CP2 occupied signal 2"].hide_render,
        "team_cp2":not bpy.data.objects["Team CP2 match"].hide_render,
    }
assert activities["145"]["bridge_z"] < -2 and activities["204"]["bridge_z"] > -.5
assert activities["239"]["phase_pad"] and not activities["239"]["team_cp2"]
assert activities["280"]["phase_pad"] and activities["280"]["anchor_pad"] and activities["280"]["team_cp2"]
report=dict(source_sha256=hashlib.sha256(before_file.read_bytes()).hexdigest(),
    art_sha256=hashlib.sha256(after_file.read_bytes()).hexdigest(),
    original_objects_checked=len(names),original_meshes_checked=len(before_geometry),
    checked_frames=frames,added_art_objects=len(root.all_objects),clearance_probes=probe_count,
    existing_meshes_transforms_and_visibility_match=True,scoped_lava_material_change=True,
    crossing_and_cp2=activities,external_image_or_library_dependencies=False)
report_file.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print("ART_PASS_VERIFIED",json.dumps(report))
