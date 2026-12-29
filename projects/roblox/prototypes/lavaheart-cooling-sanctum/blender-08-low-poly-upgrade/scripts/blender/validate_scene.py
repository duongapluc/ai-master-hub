"""Read-only audit of names, geometry, transforms and declared collider roles."""

import json
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import bpy

from lavaheart_common import OWNER, PREFIXES, is_collider, log, run


COLLIDER_ROLES = ("LAVA", "BRIDGE", "CP2", "CORRIDOR", "SWIRL")
REQUIRED_ANCHORS = ("lava", "bridge", "gate", "corridor", "rift", "swirl",
                    "dial_A", "dial_B", "dial_C", "pipe_A", "pipe_B", "pipe_C")


def configure(parser):
    parser.add_argument("--strict", action="store_true", help="Fail if prefixes, anchors, colliders or budget are missing")
    parser.add_argument("--art-triangle-budget", type=int, default=3200, help="Limit for new evaluated art mesh triangles")


def triangles(mesh):
    return sum(len(face.vertices) - 2 for face in mesh.polygons)


def evaluated_triangles(obj, depsgraph):
    evaluated = obj.evaluated_get(depsgraph)
    mesh = evaluated.to_mesh()
    try:
        return triangles(mesh) if mesh else 0
    finally:
        evaluated.to_mesh_clear()


def collider_roles(obj):
    explicit = obj.get("ps_collider_for")
    if isinstance(explicit, str):
        return {explicit.upper()}
    tokens = obj.name.upper().replace(".", "_").split("_")
    return {role for role in COLLIDER_ROLES if role in tokens}


def validate(scene, anchors, args):
    """Print a machine-readable report without adjusting scales or geometry."""
    if args.art_triangle_budget < 0:
        raise ValueError("Triangle budget must be nonnegative")
    source = [obj for obj in scene.objects if not obj.get(OWNER)]
    meshes = [obj for obj in scene.objects if obj.type == "MESH"]
    source_meshes = [obj for obj in meshes if not obj.get(OWNER)]
    new_meshes = [obj for obj in meshes if obj.get(OWNER)]
    off_scale = [obj for obj in source_meshes if any(abs(v - 1) > .01 for v in obj.scale)]
    prefixes = {prefix: sum(obj.name.startswith(prefix) for obj in source) for prefix in PREFIXES}
    colliders = {role: [] for role in COLLIDER_ROLES}
    for obj in source:
        if is_collider(obj):
            for role in collider_roles(obj).intersection(colliders):
                colliders[role].append(obj.name)
    depsgraph = bpy.context.evaluated_depsgraph_get()
    added = sum(evaluated_triangles(obj, depsgraph) for obj in new_meshes)
    missing_prefixes = [prefix for prefix, count in prefixes.items() if not count]
    missing_colliders = [role for role, names in colliders.items() if not names]
    missing_anchors = [role for role in REQUIRED_ANCHORS if not anchors[role]]
    report = {
        "scene": scene.name,
        "frame": scene.frame_current,
        "source_mesh_objects": len(source_meshes),
        "source_polygons": sum(len(obj.data.polygons) for obj in source_meshes),
        "source_base_triangles": sum(triangles(obj.data) for obj in source_meshes),
        "added_mesh_objects": len(new_meshes),
        "added_evaluated_triangles": added,
        "art_triangle_budget": args.art_triangle_budget,
        "unapplied_scale_source_count": len(off_scale),
        "unapplied_scale_shared_mesh_count": sum(obj.data.users > 1 for obj in off_scale),
        "unapplied_scale_sample": [
            {"object": obj.name, "scale": [round(v, 4) for v in obj.scale], "mesh_users": obj.data.users}
            for obj in sorted(off_scale, key=lambda entry: entry.name)[:15]
        ],
        "source_prefix_counts": prefixes,
        "missing_prefixes": missing_prefixes,
        "missing_anchors": missing_anchors,
        "declared_colliders": colliders,
        "missing_collider_declarations": missing_colliders,
    }
    log("VALIDATION " + json.dumps(report, ensure_ascii=True, sort_keys=True))
    if missing_colliders:
        log("Missing declarations must be checked in the engine. This file alone cannot prove missing gameplay collision")
    if added > args.art_triangle_budget:
        log(f"Art triangle budget exceeded: {added} > {args.art_triangle_budget}")
    if args.strict and (missing_prefixes or missing_colliders or missing_anchors or added > args.art_triangle_budget):
        raise ValueError("Strict validation failed. See VALIDATION report above")


if __name__ == "__main__":
    run(validate, configure, can_save=False)
