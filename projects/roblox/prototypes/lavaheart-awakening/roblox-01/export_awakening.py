
"""Extract route anchors and one bounded visual mesh from the Hub Blender blockout."""
from pathlib import Path
from collections import defaultdict
import json
import sys

import bpy
from mathutils import Vector

out = Path(sys.argv[sys.argv.index("--") + 1])
scene = bpy.context.scene
scene.frame_set(352)
root = scene.collection.children["LAVAHEART | Trial 03 The Awakening blockout"]
names = ("CP2 approach", "CP2 arrival", "Shared ascent", "First true refuge",
         "Long route level departure", "Long route climbing", "Long route level arrival",
         "Long route basalt resting shelf", "Approach to the two-person",
         "Lower dock", "Upper dock", "Shortcut from", "Level shortcut", "Second refuge",
         "Last shared ascent", "Level arrival on", "Final exit terrace",
         "Ancient Lookout side", "Ancient Lookout ledge", "Exit foothold")
ramp_names = ("CP2 approach", "Shared ascent", "Long route level departure",
              "Long route climbing", "Long route level arrival", "Approach to the two-person",
              "Shortcut from", "Level shortcut", "Last shared ascent", "Level arrival on",
              "Ancient Lookout side")

def rob(co):
    return Vector((co.y - 92, co.z, co.x - 91))

def rounded(values):
    return [round(v, 4) for v in values]

def points(obj):
    return [rob(obj.matrix_world @ v.co) for v in obj.data.vertices]

route = []
for obj in sorted(root.all_objects, key=lambda ob: ob.name):
    if obj.type != "MESH" or not obj.name.startswith(names):
        continue
    v = points(obj)
    assert len(v) == 8, obj.name
    depth = v[4].y - v[0].y
    if obj.name.startswith(ramp_names):
        row = {"name": obj.name, "kind": "ramp", "start": rounded((v[4]+v[5])/2),
               "end": rounded((v[6]+v[7])/2), "width": round((v[5]-v[4]).length,4), "depth": depth}
    else:
        mid = sum(v[4:], Vector())/4
        width = max(p.x for p in v) - min(p.x for p in v)
        length = max(p.z for p in v) - min(p.z for p in v)
        row = {"name": obj.name, "kind":"deck", "top":rounded(mid), "width":width, "length":length,"depth":depth}
    route.append(row)
assert len(route) >= 24

def box_top(obj):
    v=points(obj)
    return rounded(((min(p.x for p in v)+max(p.x for p in v))/2, max(p.y for p in v),
                    (min(p.z for p in v)+max(p.z for p in v))/2))

def object_named(name):
    return next(o for o in root.all_objects if o.name==name)

platform=object_named("Team lift platform")
scene.frame_set(397)
low=box_top(platform)
scene.frame_set(448)
high=box_top(platform)
scene.frame_set(352)
final={r:box_top(object_named(f"Final {r} confirmation plate")) for r in ("Phase","Anchor")}
fixtures={key:box_top(object_named(name)) for key,name in {
    "phaseSign":"Phase route-reading point","anchorConsole":"Anchor lift console",
    "gate":"Final gate slab"}.items()}

selected=[o for o in root.children["07 Caldera blockout"].all_objects if o.type=="MESH"]
selected += [o for o in root.all_objects if o.type=="MESH" and o.name.startswith(
    ("Exit basalt gate jamb","Exit keystone","Old basalt relic","Lift guide pier",
     "Low lintel above","Stone sleeve alongside"))]
vertices, indices, colors, lookup, palette = [], [], [], {}, {}
for obj in sorted(selected, key=lambda ob: ob.name):
    mesh=obj.data
    mesh.calc_loop_triangles()
    coords=points(obj)
    for tri in mesh.loop_triangles:
        mat=mesh.materials[tri.material_index] if mesh.materials else None
        color=tuple(round(255 * min(1,max(0,c)**(1/2.2))) for c in mat.diffuse_color[:3]) if mat else (58,52,51)
        if color not in palette:
            colors.append(color)
            palette[color]=len(colors)
        faces=[]
        for i in tri.vertices:
            p=tuple(rounded(coords[i]))
            if p not in lookup:
                vertices.append(p)
                lookup[p]=len(vertices)
            faces.append(lookup[p])
        if len(set(faces))==3:
            indices.append((*faces,palette[color]))
assert len(indices)<3300
center=[round((min(p[i] for p in vertices)+max(p[i] for p in vertices))/2,4) for i in range(3)]
relative=[rounded(p[i]-center[i] for i in range(3)) for p in vertices]
def flatten(rows):
    return "{\n"+"".join(",".join(map(str,row))+",\n" for row in rows)+"}"
(out/"AwakeningArt.luau").write_text(
    'return {name="Awakening_Caldera",style="stone",center='+flatten([center])+',v='+flatten(relative)
    +',f='+flatten(indices)+',c='+flatten(colors)+'}\n',encoding="utf-8")
(out/"layout.json").write_text(json.dumps({"route":route,"liftLow":low,"liftHigh":high,
    "pads":final,"fixtures":fixtures,"artTriangles":len(indices),"artObjects":len(selected)},indent=2)+"\n",encoding="utf-8")
print("AWAKENING EXPORT",len(route),"route surfaces;",len(indices),"art triangles")
