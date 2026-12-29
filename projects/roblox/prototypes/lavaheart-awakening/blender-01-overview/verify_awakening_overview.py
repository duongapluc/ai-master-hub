"""Verify the saved P3 overview in Blender, including the inherited CP2 connection."""
import bpy
from mathutils import Vector
from pathlib import Path
import hashlib
import json
import math
import sys

base,target,report=map(Path,sys.argv[sys.argv.index("--")+1:])
prior=("CP1 connector walking surface","Crossing basalt lock","CP2 role pad","Valve ",
       "Water flow pulse","Lore altar","Team CP2 match","Sealed next challenge gate")
frames=(84,157,204,239,280)

def prior_states(path):
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    scene=bpy.context.scene
    tracked=[o for o in scene.objects if o.name.startswith(prior)]
    result={}
    for frame in frames:
        scene.frame_set(frame)
        for o in tracked:
            result[(o.name,frame)]=(tuple(round(a,6) for row in o.matrix_world for a in row),o.hide_render)
    return result

original=prior_states(base)
assert original==prior_states(target)
bpy.ops.wm.open_mainfile(filepath=str(target),load_ui=False)
s=bpy.context.scene
assert s.camera.name.startswith("30 |") and s.frame_current==352 and s.frame_end==590

def at(co):
    return Vector((217+co[0],92+co[1],co[2]))

def deck_samples(name,a,b,frame,N=9):
    s.frame_set(frame)
    dg=bpy.context.evaluated_depsgraph_get()
    a,b=Vector(a),Vector(b)
    seats=(b-a).xy.normalized()
    side=Vector((-seats.y,seats.x,0))
    worst=0
    for i in range(N):
        co=a.lerp(b,(i+.25)/N)
        for u in (-1.0,0,1.0):
            q=co+side*u
            ray_origin=at(q)+Vector((0,0,1.55))
            direction=Vector((0,0,-1))
            for attempt in range(5):
                seen,hit,_,_,obj,_=s.ray_cast(dg,ray_origin,direction,distance=ray_origin.z-q.z+.73)
                if not seen or not obj.name.endswith("storyboard position"):
                    break
                ray_origin=hit+direction*.01
            assert seen and abs(hit.z-q.z)<1.28,(name,frame,tuple(q),obj.name if obj else None)
            worst=max(worst,abs(hit.z-q.z))
    return round(worst,3)

# The open door has headroom in the original CP2 wall and a walkable surface into the new chamber.
s.frame_set(346)
dg=bpy.context.evaluated_depsgraph_get()
rays=0
for u in (-2.6,0,2.6):
    for z in (2.30,3.60,4.75):
        a,b=at((-18.0,u,z)),at((.9,u,z))
        hit,loc,_,_,obj,_=s.ray_cast(dg,a,(b-a).normalized(),distance=(b-a).length)
        assert not hit,(u,z,obj.name if obj else "",tuple(loc))
        rays+=1
s.frame_set(280)
dg=bpy.context.evaluated_depsgraph_get()
seen,_,_,_,ob,_=s.ray_cast(dg,at((-18.9,0,3.0)),Vector((1,0,0)),distance=19)
assert seen and ob.name.startswith("Sealed next challenge gate")

long=((36,-8,8.4),(45,-22,12.8),(61,-29,17.8),(77,-24,22.5),(90,-13.5,25.4))
route_checks={"cp2_join":deck_samples("cp2_join",(-18.0,0,.10),(.15,0,2),346),
              "shared_first":deck_samples("shared_first",(13.7,0,2),(27.15,0,8.4),354)}
for i,(a,b) in enumerate(zip(long,long[1:]),1):
    assert abs(b[2]-a[2])/math.dist(a[:2],b[:2])<.4
    direction=Vector((b[0]-a[0],b[1]-a[1])).normalized()
    leave=(a[0]+4.2*direction.x,a[1]+4.2*direction.y,a[2])
    arrive=(b[0]-4.45*direction.x,b[1]-4.45*direction.y,b[2])
    for j,(start,end) in enumerate(zip((a,leave,arrive),(leave,arrive,b)),1):
        key=f"long_{i}_{j}"
        route_checks[key]=deck_samples(key,start,end,390+23*i)
route_checks["shortcut_approach"]=deck_samples("shortcut_approach",(39,8.65,8.4),(49.6,15,8.4),390)
route_checks["shortcut_exit"]=deck_samples("shortcut_exit",(82.1,18.55,20.8),(88.9,15.3,25.4),450)
route_checks["shortcut_level_arrival"]=deck_samples("shortcut_level_arrival",(88.9,15.3,25.4),(94,13,25.4),451)
route_checks["last_ascent"]=deck_samples("last_ascent",(102.2,0,25.4),(115.15,0,32.5),502)
route_checks["ancient_lookout"]=deck_samples("ancient_lookout",(97.6,-13.6,25.4),(106.2,-24,26.7),492)

lift=s.objects["Team lift platform"]
samples={}
for frame in (397,426,448):
    s.frame_set(frame)
    sample={"lift_z":round(lift.location.z,3),"lava_z":round(s.objects["Awakening lava wave height"].location.z-5.1,3)}
    assert sample["lift_z"]-sample["lava_z"]>.9,(frame,sample)
    for role in ("Phase","Anchor"):
        player=s.objects[role+" storyboard position"]
        assert (player.location-lift.location).xy.length<1.7
    samples[frame]=sample
assert abs(samples[397]["lift_z"]-8.4)<.01 and abs(samples[448]["lift_z"]-20.8)<.01

for frame, minimum in [(380,8.4),(426,17.8),(493,25.4)]:
    s.frame_set(frame)
    assert s.objects["Awakening lava wave height"].location.z-5.1<minimum-.5
for f in (333,402,464):
    s.frame_set(f)
    assert any(s.objects[f"Wave {i} advance warning"].scale.x>.5 for i in (1,2,3)),f
s.frame_set(549)
assert s.objects["Final Phase activated"].hide_render is False
assert s.objects["Final Anchor activated"].hide_render is True
assert abs(s.objects["Final gate slab"].location.z)<.01
s.frame_set(590)
assert s.objects["Final Phase activated"].hide_render is False
assert s.objects["Final Anchor activated"].hide_render is False
assert s.objects["Final gate slab"].location.z >10.5

result=dict(input_sha256=hashlib.sha256(base.read_bytes()).hexdigest(),
    sha256=hashlib.sha256(target.read_bytes()).hexdigest(),existing_cp2_records=len(original),
    preserved_frames=frames,cp2_open_clearance_rays=rays,
    walkway_sample_count=len(route_checks)*27,walkway_height_max_deviation=route_checks,
    team_lift_samples=samples,refuge_levels=[8.4,17.8,25.4,32.5],warning_frames=[333,402,464],
    dual_exit_storyboard=True,verified_in="Blender 5.3.1",default_frame=352)
report.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print("AWAKENING_OVERVIEW_VERIFIED",json.dumps(result))
