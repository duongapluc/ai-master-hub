"""Verify joined paths and basalt-seated crystals in the saved Grotto."""
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
import hashlib
import json
import math
import sys

source,target,proof=map(Path,sys.argv[sys.argv.index("--")+1:])
frames=(84,103,157,204,239,280)
selected=("Valve ","Crossing basalt lock","CP2","Team CP2 match","Lore altar","Lore echo",
          "Lore annotation","Water flow pulse","Gravity-led vertical fall",
          "Falling droplet","Private Phase reading")

def snapshot(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    s=bpy.context.scene
    keep=[o for o in s.objects if o.name.startswith(selected)]
    result={}
    for f in frames:
        s.frame_set(f)
        for o in keep:
            matrix=tuple(round(a,6) for row in o.matrix_world for a in row)
            result[(f,o.name)]=(matrix,o.hide_render)
    return result

baseline=snapshot(source)
assert baseline==snapshot(target)
bpy.ops.wm.open_mainfile(filepath=str(target),load_ui=False)
s=bpy.context.scene
assert s.frame_current==204 and s.camera.name.startswith("24 |")
assert all(o.hide_render for o in bpy.data.collections["05 Crystal Grotto"].objects
           if o.name.startswith(("Faceted mineral shard","Crystal Grotto crosswall","Grotto end basalt")))
clusters=list(bpy.data.collections["03 Rooted crystal clusters"].objects)
assert len(clusters)>180
assert len(set(o["seam_index"] for o in clusters))==6
root_bvhs={}
max_distance=0
for crystal in clusters:
    key=crystal["root_host"]
    host=s.objects[key]
    if key not in root_bvhs:
        root_bvhs[key]=BVHTree.FromPolygons([host.matrix_world@v.co for v in host.data.vertices],
            [tuple(f.vertices) for f in host.data.polygons])
    u,v,z=crystal["root_position"]
    base=Vector((91+v,92+u,z))
    point,normal,_,distance=root_bvhs[key].find_nearest(base)
    assert point is not None and distance<.75,(crystal.name,distance)
    # Check that a long upward ray from an enclosed root crosses the outer shell once.
    _,_,exit_face,d=root_bvhs[key].ray_cast(base,Vector((.071,.043,1)).normalized(),2.6)
    assert exit_face is not None,(crystal.name,d)
    hit=base+d*Vector((.071,.043,1)).normalized()+Vector((.00071,.00043,.01))
    _,_,other,_=root_bvhs[key].ray_cast(hit,Vector((.071,.043,1)).normalized(),2.6)
    assert other is None,(crystal.name,other)
    max_distance=max(max_distance,distance)
assert len(root_bvhs)==48

# Use the visible evaluated scene to check support and clearance across both exits.
g=bpy.context.evaluated_depsgraph_get()
verts=[]
faces=[]
tags=[]
for o in s.objects:
    if o.hide_render or o.type not in {"MESH","CURVE","FONT"} or o.name.startswith(("Falling droplet","Small splash")):
        continue
    if any(m and m.node_tree and any(n.type=="PRINCIPLED_VOLUME" for n in m.node_tree.nodes)
           for m in o.data.materials):
        continue
    ev=o.evaluated_get(g)
    data=ev.to_mesh()
    base=len(verts)
    verts.extend(ev.matrix_world@v.co for v in data.vertices)
    for face in data.polygons:
        faces.append(tuple(base+i for i in face.vertices))
        tags.append(o.name)
    ev.to_mesh_clear()
tree=BVHTree.FromPolygons(verts,faces)

def coord(u,v,z):
    return Vector((91+v,92+u,z))

def walk(a,b):
    start=Vector(a)
    end=Vector(b)
    move=(end-start).normalized()
    cross=Vector((-move.y,move.x))
    length=(end-start).length
    count=0
    for width in (-.90,0,.90):
        offset=cross*width
        origin=start+offset
        dest=end+offset
        for z in (.38,1.05,2.05,3.45):
            loc,_,i,d=tree.ray_cast(coord(*origin,z),(coord(*dest,z)-coord(*origin,z)).normalized(),length)
            assert i is None,(a,b,width,z,tags[i],tuple(round(c,2) for c in loc))
            count+=1
        for j in range(math.ceil(length/.44)+1):
            x=origin.lerp(dest,j/math.ceil(length/.44))
            loc,_,i,d=tree.ray_cast(coord(*x,.36),Vector((0,0,-1)),.57)
            assert i is not None and -.16<loc.z<.22,(a,b,tuple(x),tags[i] if i is not None else None,d)
            count+=1
    return count

segments={
    "south_gate_from_anchor":walk((19.75,22.5),(29.05,22.5)),
    "inside_grotto_between_doors":walk((29.05,22.5),(29.05,37.0)),
    "north_gate_to_anchor":walk((29.05,37.0),(19.75,37.0)),
    "rift_alcove_approach":walk((29.05,29.2),(36.65,29.2)),
}
middle_hits=0
for v in (27.0,29.5,32.2):
    for z in (.42,2.20,3.45):
        _,_,i,_=tree.ray_cast(coord(26.9,v,z),Vector((0,-1,0)),3.35)
        assert i is not None and ("partition" in tags[i] or "basalt face" in tags[i] or "Damp flake" in tags[i]),(v,z,tags[i] if i is not None else None)
        middle_hits+=1
assert not bpy.data.libraries and all(i.source!="FILE" or i.packed_file for i in bpy.data.images)
result=dict(sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
    input_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
    crystal_prisms=len(clusters),veins=6,rock_cluster_roots=len(root_bvhs),
    paths=segments,walkability_samples=sum(segments.values()),
    prior_object_frame_states=len(baseline),return_doors=2,middle_partition_samples=middle_hits,default_frame=204)
proof.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print("GROTTO_VERIFIED",json.dumps(result))
