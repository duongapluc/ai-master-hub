
"""Bake selected Cooling Sanctum art into compact, local Roblox mesh batches."""
import bpy
import json
from pathlib import Path
import sys

folder = Path(sys.argv[sys.argv.index("--") + 1])
scene = bpy.context.scene
scene.frame_set(204)

# Scope is CP1 to CP2. Earlier P1 geometry and Blender storyboard avatars stay out.
collections = {
    "LAVAHEART | 02 Cooling Sanctum": ("01 CP1 passage", "02 Sanctum architecture",
        "03 Phase rune gallery", "04 Anchor pressure gallery", "05 Crystal Grotto",
        "06 Cooling channel and basalt crossing", "07 CP2 and sealed stair"),
    "LAVAHEART | Valve and Phase galleries": ("01 Anchor valve movement and gauges",
        "02 Coolant pipes and sight glasses"),
    "LAVAHEART | Supported lava flows": ("01 Basalt spillways and lake banks",
        "02 Vertical falls and molten lake", "03 Cooling plates on the lake"),
    "LAVAHEART | Crystal Grotto art": ("01 Basalt pockets and cavern roof",
        "03 Rooted crystal clusters", "04 Two returns to Anchor"),
    "LAVAHEART | CP1 to Cooling Sanctum finish": ("01 Basalt strata and fractured vault",
        "02 Mineral seams along the walls", "03 CP1 lintel and route inlays"),
    "PS | Lavaheart Art": ("02 | Static decor by zone",),
}

def color_strength(obj, mat):
    name = (obj.name + " " + (mat.name if mat else "")).casefold()
    if any(t in name for t in ("gravity-led", "rivulet", "lava sheet", "melt sheet")):
        return "lava", (255, 97, 34)
    if "crystal" in name or "shard" in name:
        if "cyan" in name or "glow" in name:
            return "rift", (127, 231, 255)
        if "purple" in name:
            return "rift", (137, 113, 234)
    if any(t in name for t in ("inlay", "amber", "guide trim", "trace", "mineral mark")):
        if any(t in name for t in ("teal", "cyan", "cool", "trace", "guide")):
            return "rift", (55, 156, 171)
        return "rift", (233, 134, 54)
    if not mat:
        return "stone", (44, 40, 43)
    def srgb(c):
        return round(255 * max(0, min(1, 12.92 * c if c <= .0031308 else 1.055 * c ** (1/2.4) - .055)))
    color = tuple(srgb(c) for c in mat.diffuse_color[:3])
    return "stone", tuple(max(18, c) for c in color)

def skip(obj, group, index):
    name = obj.name.casefold()
    if obj.hide_render or obj.type != "MESH":
        return True
    if name.startswith(("crossing basalt lock", "crossing inlay", "active lava blocking",
                        "sealed next challenge gate", "cp2 occupied signal", "team cp2 match")):
        return True  # Runtime-owned bridge and gate use their own parts.
    if "vertical falls" in group.casefold() and not name.startswith(("gravity-led", "thin rivulet", "lava sheet")):
        return True
    if "rooted crystal" in group.casefold() and not index % 3 == 0:
        return True
    if ("strata and fractured vault" in group.casefold() or "mineral seams" in group.casefold()) and index % 2:
        return True
    return name.startswith(("review ", "marker ", "comparison "))

batches = []
current = {}
deps = bpy.context.evaluated_depsgraph_get()
seen = set()
objects = []
for parent, children in collections.items():
    for name in children:
        col = scene.collection.children[parent].children[name]
        for index, obj in enumerate(sorted(col.all_objects, key=lambda entry: entry.name)):
            if obj.name in seen or skip(obj, name, index):
                continue
            seen.add(obj.name)
            objects.append(obj.name)
            evaluated = obj.evaluated_get(deps)
            mesh = evaluated.to_mesh()
            try:
                mesh.calc_loop_triangles()
                slots = [(slot.material) for slot in evaluated.material_slots]
                for tri in mesh.loop_triangles:
                    material = slots[tri.material_index] if tri.material_index < len(slots) else None
                    style, color = color_strength(obj, material)
                    position = [evaluated.matrix_world @ mesh.vertices[j].co for j in tri.vertices]
                    # Round after a right-handed axis permutation, so winding is preserved.
                    vertices = [tuple(round(v, 3) for v in (p.y - 92, p.z, p.x - 91)) for p in position]
                    if len(set(vertices)) < 3:
                        continue
                    longitudinal = sum(p[2] for p in vertices) / 3
                    zone = ("Corridor" if longitudinal < 0 else "Rift" if max(p[0] for p in vertices) > 25 and longitudinal < 47
                            else "Galleries" if longitudinal < 62 else "Crossing" if longitudinal < 85 else "CP2")
                    if obj.name.startswith("PS_"):
                        zone, style = "Upgrade", "stone"
                    elif style == "lava":
                        zone = "Lava"
                    else:
                        style = "stone"
                    key = zone, style
                    batch = current.get(key)
                    if batch is None:
                        batch = {"zone": zone, "style": style, "vertices": [], "vmap": {}, "tris": [], "colors": [], "cmap": {}}
                        current[key] = batch
                        batches.append(batch)
                    vmap = batch["vmap"]
                    for p in vertices:
                        if p not in vmap:
                            batch["vertices"].append(p)
                            vmap[p] = len(batch["vertices"])
                    if color not in batch["cmap"]:
                        batch["colors"].append(color)
                        batch["cmap"][color] = len(batch["colors"])
                    batch["tris"].append(tuple(vmap[p] for p in vertices) + (batch["cmap"][color],))
            finally:
                evaluated.to_mesh_clear()

# Flatten one row per vertex/face. Short lines keep Studio and diffs responsive.
def flat(rows):
    return "{\n" + "".join(",".join(map(str, row)) + ",\n" for row in rows) + "}"

# Measure Studio with an always-resident art profile, below the observed
# EditableMesh ceiling of the original draft. Keep all five upgrade props.
targets = {"Corridor": 2850, "Galleries": 2750, "Rift": 2100, "Crossing": 1700,
           "CP2": 2050, "Lava": 1450}
source_total = sum(len(batch["tris"]) for batch in batches)
def optimize(batch, target):
    if not target or len(batch["tris"]) <= target:
        return batch["vertices"], batch["tris"]
    mesh = bpy.data.meshes.new("Cooling export scratch")
    mesh.from_pydata(batch["vertices"], [], [[i-1 for i in tri[:3]] for tri in batch["tris"]])
    for i, _ in enumerate(batch["colors"]):
        name = f"Cooling export palette {i}"
        mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
        mesh.materials.append(mat)
    for polygon, face in zip(mesh.polygons, batch["tris"]):
        polygon.material_index = face[3] - 1
    scratch = bpy.data.objects.new("Cooling export scratch", mesh)
    scene.collection.objects.link(scratch)
    decimate = scratch.modifiers.new("Roblox low-poly profile", "DECIMATE")
    decimate.ratio = target / len(batch["tris"])
    decimate.use_collapse_triangulate = True
    evaluated = scratch.evaluated_get(bpy.context.evaluated_depsgraph_get())
    reduced = evaluated.to_mesh()
    try:
        reduced.calc_loop_triangles()
        verts = [tuple(round(c, 3) for c in v.co) for v in reduced.vertices]
        faces = [tuple(i + 1 for i in f.vertices) + (f.material_index + 1,) for f in reduced.loop_triangles]
        return verts, faces
    finally:
        evaluated.to_mesh_clear()
        bpy.data.objects.remove(scratch, do_unlink=True)
        bpy.data.meshes.remove(mesh)

manifest = []
art_dir = folder / "art"
art_dir.mkdir(exist_ok=True)
for index, batch in enumerate(batches, 1):
    verts, tris = optimize(batch, targets.get(batch["zone"]))
    name = f'{batch["zone"]}_{batch["style"]}_{index:02}'
    center = [round((min(p[i] for p in verts) + max(p[i] for p in verts)) / 2, 3) for i in range(3)]
    verts = [tuple(round(p[i] - center[i], 3) for i in range(3)) for p in verts]
    out = (
        f'return {{name="{name}", style="{batch["style"]}", center={flat([center])},\n'
        f'v={flat(verts)},\nf={flat(tris)},\nc={flat(batch["colors"])}}}\n'
    )
    (art_dir / (name + ".luau")).write_text(out, encoding="utf-8")
    manifest.append({"name": name, "vertices": len(verts), "triangles": len(tris)})
report = {"frame": scene.frame_current, "objects": len(objects), "batches": manifest,
          "triangles": sum(b["triangles"] for b in manifest), "source_triangles": source_total, "blender_art_batch_count": sum(n.startswith("PS_") for n in objects)}
(folder / "art-manifest.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print("COOL_ART_EXPORT", report["objects"], len(manifest), report["triangles"], report["blender_art_batch_count"])
