"""Verify the native Blender deliverable and timing examples."""
import bpy
import hashlib
import itertools
import json
import sys
from mathutils import Vector
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from layout_contract import CP2_PADS, HALL_ORIGIN, LAYOUTS, cp2_is_ready, valve_is_ready

source,target,evidence = map(Path,sys.argv[sys.argv.index("--")+1:])
p1_sections=("ObsidianGate","Pier11","Pier12","Pier13","Relay","Pier21","Pier22","Pier23","Temple","Astrarium")
frames=(1,145,289)


def geometry_fingerprint(obj):
    if obj.type!="MESH":
        return obj.type
    data=obj.data
    signature=hashlib.sha256()
    for vertex in data.vertices:
        signature.update(repr(tuple(vertex.co)).encode("ascii"))
    for poly in data.polygons:
        signature.update(repr(tuple(poly.vertices)).encode("ascii"))
    return signature.hexdigest()


def p1_fingerprint(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    items={o.name:o for name in p1_sections for o in bpy.data.collections[name].objects}
    geometry={n:geometry_fingerprint(o) for n,o in sorted(items.items())}
    transforms={}
    for frame in frames:
        bpy.context.scene.frame_set(frame)
        transforms[frame]={n:tuple(round(v,6) for row in o.matrix_world for v in row)
                          for n,o in sorted(items.items())}
    return geometry,transforms


before=p1_fingerprint(source)
after=p1_fingerprint(target)
assert before==after, "P1 mesh data or placement differs"
scene=bpy.context.scene
new=bpy.data.collections["LAVAHEART | 02 Cooling Sanctum"]
edits=json.loads(scene["CP1 clearance objects"])
assert all(bpy.data.objects[n].modifiers.get("Cooling Sanctum passage") is not None for n in edits)
assert not bpy.data.libraries
assert all(i.source!="FILE" or not i.filepath or i.packed_file for i in bpy.data.images)


def world(u,v,z):
    return Vector((HALL_ORIGIN[0]+v,HALL_ORIGIN[1]+u,z))


def support(u,v,z=.86):
    ok,pt,_,_,obj,_=scene.ray_cast(bpy.context.evaluated_depsgraph_get(),world(u,v,z),
                                  Vector((0,0,-1)),distance=z+3.8)
    return (obj.name,float(pt.z)) if ok else (None,None)


scene.frame_set(145)
walk = []
for p in range(-73, 14):
    for u in (-2.6, 0, 2.6):
        name,z=support(u,p)
        walk.append((p,u,name,z))
gaps=[row for row in walk if row[3] is None or not -.15<row[3]<.42]
assert not gaps, gaps[:25]
graph=bpy.context.evaluated_depsgraph_get()
clearance=[]
for u in (-2.4,0,2.4):
    for z in (.72,2.15,3.6,5.20):
        ok,pt,_,_,obj,_=scene.ray_cast(graph,world(u,-73,z),Vector((1,0,0)),distance=72)
        if ok:
            clearance.append((u,z,obj.name,tuple(round(a,2) for a in pt)))
assert not clearance, clearance

grotto_links = []
for v in (22.5,37.0):
    for u in (22.75,24,25.2,28.0):
        piece,z=support(u,v)
        # Two beveled deck faces meet here. Allow the .13-stud bevel at the seam.
        assert z is not None and -.15<z<.30,(piece,z,u,v)
    ok,pt,_,_,obj,_=scene.ray_cast(graph,world(22.0,v,1.15),Vector((0,1,0)),distance=7.1)
    assert not ok,(v,obj.name,tuple(pt))
    grotto_links.append(v)
scene.frame_set(150)
open_before = [support(u,v) for u in (-2.8,0,2.8) for v in range(66,85)]
assert all(z is None or z < -.9 for _,z in open_before)
scene.frame_set(204)
solid_after = [support(u,v) for u in (-2.8,0,2.8) for v in range(65,86)]
assert all(z is not None and -.11 < z < .41 for _,z in solid_after), solid_after

presentation = {
    "wrong_valve_84": (84,{"Wrong valve warning lamp":True,"Local steam outside walkway":False}),
    "local_steam_103": (103,{"Wrong valve warning lamp":True,"Local steam outside walkway":True,"Team CP2 match":False}),
    "retry_126": (126,{"Wrong valve warning lamp":False,"Local steam outside walkway":False}),
    "phase_alone_239": (239,{"CP2 occupied signal 1":True,"CP2 occupied signal 2":False,"Team CP2 match":False}),
    "both_280": (280,{"CP2 occupied signal 1":True,"CP2 occupied signal 2":True,"Team CP2 match":True}),
}

for frame, flags in presentation.values():
    scene.frame_set(frame)
    for name,seen in flags.items():
        targets=[obj for obj in new.all_objects if obj.name==name or obj.name.startswith(name+".")]
        assert targets and all(obj.hide_render == (not seen) for obj in targets), (frame,name,seen)

for i, role in enumerate(("Phase","Anchor")):
    obj=bpy.data.objects[role+" review marker"]
    assert (obj.location-world(*CP2_PADS[i],.20)).length < .01

for preset in LAYOUTS:
    good=[i for i in range(3) if valve_is_ready(preset,i,True,True)]
    assert len(good)==1
    assert not any(valve_is_ready(preset,i,scan,hold)
                   for scan,hold in [(True,False),(False,True),(False,False)] for i in range(3))

assert sum(cp2_is_ready(*flags) for flags in itertools.product((False,True),repeat=6))==1
report={
    "baseline_and_build_sha256":[hashlib.sha256(p.read_bytes()).hexdigest() for p in (source,target)],
    "original_layout_objects_checked":len(before[0]),
    "original_layout_frames":frames,
    "reversible_cp1_doorway_cuts":edits,
    "cp1_walkable_surface_samples":len(walk),
    "cp1_forward_clearance_rays":12,
    "crystal_grotto_open_connections":len(grotto_links),
    "trench_pre_cooling_samples":len(open_before),
    "trench_after_cooling_samples":len(solid_after),
    "storyboard_markers_verified":list(presentation),
    "rule_examples":"3 puzzle presets and 64 CP2 boolean combinations verified in Python",
    "packaging":"Native Blender. No linked libraries or missing images.",
}
evidence.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("SANCTUM_VERIFIED",json.dumps(report,ensure_ascii=False))
