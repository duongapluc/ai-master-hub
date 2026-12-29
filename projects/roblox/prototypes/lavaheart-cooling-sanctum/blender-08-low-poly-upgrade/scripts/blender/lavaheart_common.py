"""Shared scene contract and CLI for the additive Lavaheart art pass."""

import argparse
import json
from pathlib import Path
import sys
import traceback

import bpy
from mathutils import Vector


OWNER = "phase_shift_lavaheart_art"
PREFIXES = ("LAVA_", "CP2_", "DIAL_", "RIFT_", "BRIDGE_", "CORRIDOR_")
PREFIX_ANCHORS = {
    "lava": "LAVA_LAKE", "gate": "CP2_GATE", "rift": "RIFT_PEDESTAL",
    "ceiling": "RIFT_CEILING", "floor": "RIFT_FLOOR", "swirl": "RIFT_SWIRL_PAD",
    "bridge": "BRIDGE_DECK", "corridor": "CORRIDOR_ARCH", "wet": "LAVA_WET_BANK",
    **{f"dial_{c}": f"DIAL_{c}" for c in "ABC"},
    **{f"pipe_{c}": f"DIAL_PIPE_{c}" for c in "ABC"},
}
# Exact names from the Cooling Sanctum CP1-passage build. No global name guesses.
COOLING_ANCHORS = {
    "lava": ("Active lava blocking the crossing",),
    "gate": ("CP2 gate title",),
    "rift": ("Lore altar",),
    "ceiling": ("Continuous rough grotto ceiling",),
    "floor": ("Crystal Grotto foundation",) + tuple(
        f"Crystal Grotto pavement.{n:03}" for n in (13, 14, 18, 19)
    ),
    "bridge": tuple(f"Crossing basalt lock {n}" for n in range(1, 6)),
    "corridor": tuple(f"Approach basalt arch {n}" for n in (-71, -56, -41, -26, -11, -1)),
    "wet": ("Basalt rim extending into the chamber",) + tuple(
        f"Basalt rim extending into the chamber.{n:03}" for n in range(1, 10)
    ),
    **{f"dial_{c}": (f"Valve {c} pedestal",) for c in "ABC"},
    **{f"pipe_{c}": ("Valve outlet pipe" + suffix,) for c, suffix in zip("ABC", ("", ".001", ".002"))},
}


def log(message):
    print(f"[Lavaheart Art] {message}", flush=True)


def is_collider(obj):
    name = obj.name.upper()
    return bool(obj.rigid_body or obj.get("ps_collider_for")
                or name.startswith(("COL_", "COLLIDER_")) or name.endswith("_COLLIDER"))


def resolve(scene, mapping_path):
    overrides = json.loads(Path(mapping_path).read_text(encoding="utf-8-sig")) if mapping_path else {}
    if not isinstance(overrides, dict) or set(overrides) - set(PREFIX_ANCHORS):
        raise ValueError("Anchor JSON must be an object keyed by known anchor roles")
    cooling = all(scene.objects.get(n) for n in ("Lore altar", "Crossing basalt lock 1", "CP2 gate title"))
    source = [obj for obj in scene.objects if not obj.get(OWNER) and not is_collider(obj)]
    by_name = {obj.name: obj for obj in source if not obj.hide_render}
    result = {}
    for role, prefix in PREFIX_ANCHORS.items():
        if role in overrides:
            names = overrides[role]
            if isinstance(names, str):
                names = [names]
            if not isinstance(names, list) or not all(isinstance(name, str) for name in names):
                raise ValueError(f"Mapping for {role} must be a name or list of names")
        else:
            names = sorted(name for name in by_name if name == prefix or name.startswith(prefix + "."))
            if not names and cooling:
                names = COOLING_ANCHORS.get(role, ())
        result[role] = [by_name[name] for name in dict.fromkeys(names) if name in by_name]
        if names and len(result[role]) != len(set(names)):
            log(f"Anchor {role}: unavailable {sorted(set(names) - by_name.keys())}")
        if result[role]:
            log(f"Anchor {role}: {', '.join(obj.name for obj in result[role])}")
    return result


def bounds(objects):
    points = [
        obj.matrix_world @ Vector(corner)
        for obj in objects
        for corner in (obj.bound_box if obj.type != "EMPTY" else [(0, 0, 0)])
    ]
    return (Vector(tuple(min(p[i] for p in points) for i in range(3))),
            Vector(tuple(max(p[i] for p in points) for i in range(3))))


def collection(scene, name, parent=None):
    children = (parent if parent is not None else scene.collection).children
    current = children.get(name)
    if current is not None:
        if not current.get(OWNER):
            raise RuntimeError(f"Collection belongs to the source: {name}")
        return current
    current = bpy.data.collections.new(name)
    current[OWNER] = True
    children.link(current)
    return current


def art_collection(scene, name):
    return collection(scene, name, collection(scene, "PS | Lavaheart Art"))


def new_object(col, name, data=None):
    obj = bpy.data.objects.new(name, data)
    obj[OWNER] = True
    obj["ps_art_key"] = name
    obj["ps_export_collision"] = False
    col.objects.link(obj)
    return obj


def art_object(col, name):
    direct = col.objects.get(name)
    if direct is not None:
        if not direct.get(OWNER):
            raise RuntimeError(f"Art object name is already in use: {name}")
        return direct
    return next((obj for obj in col.objects if obj.get(OWNER) and obj.get("ps_art_key") == name), None)


def linear_color(hex_rgb):
    values = [int(hex_rgb[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in values) + (1,)


def principled(material):
    return next(node for node in material.node_tree.nodes if node.type == "BSDF_PRINCIPLED")


def emission_socket(shader):
    return shader.inputs.get("Emission Color") or shader.inputs["Emission"]


def material(name, color, roughness=.65, emission=0):
    name = "PS | " + name
    current = next((mat for mat in bpy.data.materials
                    if mat.get(OWNER) and mat.get("ps_art_key") == name), None)
    if current is not None:
        return current
    current = bpy.data.materials.new(name)
    current[OWNER] = True
    current["ps_art_key"] = name
    current.use_nodes = True
    rgba = linear_color(color)
    current.diffuse_color = rgba
    shader = principled(current)
    shader.inputs["Base Color"].default_value = rgba
    shader.inputs["Roughness"].default_value = roughness
    emission_socket(shader).default_value = rgba
    shader.inputs["Emission Strength"].default_value = emission
    return current


def mesh_object(col, name, vertices, faces, materials, face_slots=()):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    for mat in materials:
        mesh.materials.append(mat)
    for polygon, slot in zip(mesh.polygons, face_slots):
        polygon.material_index = slot
    return new_object(col, name, mesh)


def run(action, configure=None, can_save=True):
    parser = argparse.ArgumentParser(description=action.__doc__)
    parser.add_argument("--anchors", help="JSON mapping of anchor roles to exact object names")
    if can_save:
        parser.add_argument("--save-copy", type=Path, help="Write to a NEW .blend path")
    if configure:
        configure(parser)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    try:
        output = getattr(args, "save_copy", None)
        if output:
            output = output.resolve()
            if (output.suffix.lower() != ".blend" or output.exists()
                    or (bpy.data.filepath and output == Path(bpy.data.filepath).resolve())):
                raise ValueError("--save-copy requires a new .blend path")
        scene = bpy.context.scene
        action(scene, resolve(scene, args.anchors), args)
        if output:
            bpy.ops.wm.save_as_mainfile(filepath=str(output), copy=True)
    except Exception:
        log("Aborted before saving. Details:")
        traceback.print_exc()
        raise


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import upgrade_geo_modular
    import upgrade_lighting_atmosphere
    import upgrade_materials
    import validate_scene

    def configure(parser):
        upgrade_lighting_atmosphere.configure(parser)
        upgrade_materials.configure(parser)
        validate_scene.configure(parser)

    def upgrade(scene, anchors, args):
        """Build all three passes, then validate the result before saving."""
        if args.restore_materials:
            upgrade_materials.upgrade(scene, anchors, args)
        else:
            upgrade_lighting_atmosphere.upgrade(scene, anchors, args)
            upgrade_materials.upgrade(scene, anchors, args)
            upgrade_geo_modular.upgrade(scene, anchors, args)
        bpy.context.view_layer.update()
        validate_scene.validate(scene, anchors, args)

    run(upgrade, configure)
