"""Verify saved art and the original P1 layout using Blender itself."""
import bpy
from pathlib import Path
import sys,json,hashlib
from mathutils import Vector
source,target=map(Path,sys.argv[sys.argv.index("--")+1:])
sections=("ObsidianGate","Pier11","Pier12","Pier13","Relay","Pier21","Pier22","Pier23","Temple","Astrarium")
frame_ids=(1,145,289,575)
def scene_fingerprint(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    record={}
    def mesh_geometry(obj):
        if obj.type != "MESH":
            return None
        geometry = hashlib.sha256()
        for vertex in obj.data.vertices:
            geometry.update(repr(tuple(vertex.co)).encode("ascii"))
        for polygon in obj.data.polygons:
            geometry.update(repr(tuple(polygon.vertices)).encode("ascii"))
        return geometry.hexdigest()
    geometry = {obj.name: mesh_geometry(obj) for name in sections for obj in bpy.data.collections[name].objects}
    for frame in frame_ids:
        bpy.context.scene.frame_set(frame)
        for name in sections:
            items={}
            for obj in sorted(bpy.data.collections[name].objects,key=lambda x:x.name):
                values=tuple(round(v,6) for row in obj.matrix_world for v in row)
                items[obj.name]=(obj.type,values,geometry[obj.name],obj.hide_render)
            record[(frame,name)]=items
    return record
a=scene_fingerprint(source)
b=scene_fingerprint(target)
assert a==b,"P1 layout, transforms or lift animation differ"
s=bpy.context.scene
c=lambda n: bpy.data.collections[n]
m=bpy.data.materials["Kīlauea | fractured orange melt and cooling basalt"]
f=bpy.data.materials["Kīlauea | cascading molten surface"]
assert m.node_tree.animation_data.drivers[0].is_valid and f.node_tree.animation_data.drivers[0].is_valid
assert len(c("03 | Lava curtains").objects)==6
assert len([o for o in c("04 | Bubbles, embers and vent haze").objects if o.name.startswith("Hot spatter")])==57
assert len([o for o in c("04 | Bubbles, embers and vent haze").objects if o.name.startswith("Bubble ") and "rim" in o.name])==26
assert len([o for o in c("02 | Basalt and crust rafts").objects if o.name.startswith("Raft ")])==64
assert len(c("06 | Art review cameras").objects)==3
assert not bpy.data.libraries and all(i.source!="FILE" or i.packed_file or not i.filepath for i in bpy.data.images)
def motion_samples(frame):
    s.frame_set(frame)
    return ([round(o.location.x,6) for o in c("02 | Basalt and crust rafts").objects if o.name.startswith("Raft ")],
            tuple(v.default_value for v in next(x for x in m.node_tree.nodes if x.label=="Animated advection").inputs))
motion1=motion_samples(140)
motion2=motion_samples(154)
assert motion1[0]!=motion2[0] and motion1[1]!=motion2[1]
print("LAVA_VERIFIED",json.dumps(
    {"source_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
     "blend_sha256":hashlib.sha256(target.read_bytes()).hexdigest(),"objects_checked":sum(len(v) for k,v in a.items() if k[0]==1),
     "layout_frames":frame_ids,"river_faces":len(bpy.data.objects["Central river | two flows under the bridge spans"].data.polygons),
     "source_match":True,"shader_motion_verified":True,"raft_motion_verified":True,"external_assets":False}))
