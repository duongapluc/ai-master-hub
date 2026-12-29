"""Add low-poly static decor in batches around the existing route."""

import math
from pathlib import Path
import random
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import bpy
from mathutils import Vector

from lavaheart_common import art_collection, art_object, bounds, log, material, mesh_object, run


class Batch:
    def __init__(self):
        self.vertices = []
        self.faces = []
        self.slots = []

    def add(self, vertices, faces, slot):
        offset = len(self.vertices)
        self.vertices.extend(vertices)
        self.faces.extend(tuple(offset + i for i in face) for face in faces)
        self.slots.extend([slot] * len(faces))

    def bar(self, start, end, width, depth, slot=0):
        a, b = Vector(start), Vector(end)
        axis = (b - a).normalized()
        ref = Vector((0, 0, 1)) if abs(axis.z) < .9 else Vector((1, 0, 0))
        u = axis.cross(ref).normalized() * width / 2
        v = axis.cross(u).normalized() * depth / 2
        vertices = [p + i * u + j * v for p in (a, b)
                    for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        self.add(vertices, ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4),
                            (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)), slot)

    def shard(self, base, radius, height, drift, slot):
        x, y, z = base
        ring = [(x + radius * math.cos(i * math.tau / 5), y + radius * math.sin(i * math.tau / 5), z)
                for i in range(5)]
        waist = [(x + .76 * (p[0] - x) + drift * .35, y + .76 * (p[1] - y), z + .63 * height)
                 for p in ring]
        faces = [(4, 3, 2, 1, 0)]
        for i in range(5):
            j = (i + 1) % 5
            faces.extend(((i, j, j + 5, i + 5), (i + 5, j + 5, 10)))
        if height < 0:
            faces = [tuple(reversed(face)) for face in faces]
        self.add(ring + waist + [(x + drift, y, z + height)], faces, slot)

    def save(self, col, name, materials, bevel=0):
        if not self.faces or art_object(col, name):
            return
        obj = mesh_object(col, name, self.vertices, self.faces, materials, self.slots)
        obj["ps_export_geometry"] = True
        if bevel:
            modifier = obj.modifiers.new("Art edge highlight", "BEVEL")
            modifier.width = bevel
            modifier.segments = 1
            modifier.limit_method = "ANGLE"
        log(f"{name}: {len(self.faces)} base faces in one batch")


def bridge_ribs(anchors, lava):
    batch = Batch()
    if not anchors or not lava:
        return batch
    lo, hi = bounds(anchors)
    _, hot = bounds(lava)
    span = hi - lo
    along = 0 if span.x >= span.y else 1
    across = 1 - along
    if min(span.x, span.y) < 1 or span[along] < 3:
        return batch
    for fraction in (.14, .37, .61, .84):
        for side in (lo[across] - .22, hi[across] + .22):
            p = [0, 0, hot.z - 2.4]
            p[along] = lo[along] + span[along] * fraction
            p[across] = side
            q = p.copy()
            q[along] += min(.5, span[along] * .055)
            q[2] = hot.z + .46
            batch.bar(p, q, .45, .54)
            batch.shard(q, .24, .17, .14, 1)
    return batch


def corridor_ribs(anchors):
    batch = Batch()
    for index, anchor in enumerate(anchors[:8]):
        lo, hi = bounds([anchor])
        span, center = hi - lo, (lo + hi) / 2
        across = 0 if span.x >= span.y else 1
        along = 1 - across
        if span[across] < 3 or span.z < 4.5 or span[along] < .1:
            log(f"Skipped arch trim on {anchor.name}: anchor needs the full arch envelope")
            continue
        # Follow the outside profile and keep the central headroom clear.
        def p(width, height):
            point = list(center)
            point[along] = lo[along] - .07
            point[across] += span[across] * width
            point[2] = lo.z + span.z * height
            return point

        profile = ((-.47, .21), (-.47, .66), (-.34, .83), (-.18, .94),
                   (.18, .94), (.34, .83), (.47, .66), (.47, .21))
        for a, b in zip(profile, profile[1:]):
            batch.bar(p(*a), p(*b), .17, .17)
        for side in (-.47, .47):
            batch.bar(p(side, .33), p(side, .48), .23, .23, 1 + int(index >= len(anchors) * .65))
    return batch


def ray_height(objects, x, y, z, direction):
    hits = []
    for obj in objects:
        if obj.type != "MESH" or abs(obj.matrix_world.determinant()) < 1e-9:
            continue
        evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        inverse = evaluated.matrix_world.inverted()
        hit, local, _, _ = evaluated.ray_cast(inverse @ Vector((x, y, z)),
                                             inverse.to_3x3() @ Vector((0, 0, direction)))
        if hit:
            hits.append((evaluated.matrix_world @ local).z)
    return min(hits, key=lambda height: abs(height - z), default=None)


def grotto(altar, ceiling, floor):
    crystals, stone, decals = Batch(), Batch(), Batch()
    if not altar:
        return crystals, stone, decals
    lo, hi = bounds(altar)
    center, width = (lo + hi) / 2, hi.x - lo.x
    for side in (-1, 1):
        for i in range(3):
            crystals.shard((center.x + side * (width / 2 + .18 + .16 * i),
                            center.y + .35 + i * .31, hi.z + .16 + .19 * i),
                           .12 + i * .035, .42 + .11 * i, side * .19, i % 2)
    if ceiling:
        lower, upper = bounds(ceiling)
        rng = random.Random(19)
        for side in (-1, 1):
            for i in range(6):
                x = center.x + side * (2.8 + rng.uniform(-.60, .60))
                y = center.y - 1 + i * .49
                roof = ray_height(ceiling, x, y, lower.z - .5, 1)
                if roof is not None and roof <= upper.z and roof - hi.z > 4.6:
                    length = min(roof - hi.z - 4.6, rng.uniform(.45, 1.35))
                    stone.shard((x, y, roof + .1), rng.uniform(.18, .40), -length, rng.uniform(-.18, .18), 0)
    if floor:
        for side in (-1, 1):
            points = [(center.x + side * (width / 2 + shift), center.y + depth)
                      for shift, depth in ((.18, .19), (.47, .68), (.24, 1.13), (.74, 1.55), (.49, 1.91))]
            levels = [ray_height(floor, x, y, hi.z + 1, -1) for x, y in points]
            for (x, y), (nx, ny), z, nz in zip(points, points[1:], levels, levels[1:]):
                if z is None or nz is None or abs(z - nz) > .12:
                    continue
                dx, dy = (Vector((-(ny - y), nx - x)).normalized() * .027)
                # Flat ribbons just above the ground, no displacement or collider.
                verts = [(x + dx, y + dy, z + .012), (x - dx, y - dy, z + .012),
                         (nx - dx, ny - dy, nz + .012), (nx + dx, ny + dy, nz + .012)]
                decals.add(verts, [(0, 1, 2, 3)], 0)
    return crystals, stone, decals


def upgrade(scene, anchors, _args):
    """Build only new props around the mapped route and altar."""
    col = art_collection(scene, "02 | Static decor by zone")
    dark = material("Basalt trim", "1B1B1F", .78)
    warm = material("Fissure iron", "7D3D2B", .47, .18)
    teal = material("Guide trim", "2A7F8F", .42, 1.25)
    crystal = material("Rift cyan facet", "7FE7FF", .36, .8)
    bridge_ribs(anchors["bridge"], anchors["lava"]).save(col, "PS_Bridge_BatchedRibs", [dark, warm], .025)
    corridor_ribs(anchors["corridor"]).save(col, "PS_Corridor_BatchedArches", [dark, warm, teal])
    crystals, roof, cracks = grotto(anchors["rift"], anchors["ceiling"], anchors["floor"])
    crystals.save(col, "PS_Rift_BatchedFloatingCrystals", [crystal, teal])
    roof.save(col, "PS_Rift_BatchedStalactites", [dark])
    cracks.save(col, "PS_Rift_BatchedFloorDecals", [teal])
    for role in ("bridge", "lava", "corridor", "rift", "ceiling", "floor"):
        if not anchors[role]:
            log(f"Decor input unmapped: {role}")
    if anchors["floor"] and not cracks.faces:
        log("Floor crack decals skipped: no suitable ground hits beside the altar")


if __name__ == "__main__":
    run(upgrade)
