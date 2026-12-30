"""Export bounded Roblox art batches from the three Master Hub Blender scenes."""
from pathlib import Path
import json
import math
import random
import sys

import bpy
from mathutils import Vector, noise

trial, output = sys.argv[sys.argv.index("--") + 1:]
output = Path(output)
scene = bpy.context.scene
scene.frame_set({"molten": 145, "cooling": 204, "awakening": 1}[trial])
dep = bpy.context.evaluated_depsgraph_get()
batches = []
manifest = []

def coords(point):
    if trial == "molten":
        return (point.x, point.z, -point.y)
    return (point.y - 92, point.z, point.x - 91)

def rgb(material, default):
    if material is None:
        return default
    def channel(v):
        return round(255 * min(1, max(0, v) ** (1 / 2.2)))
    return tuple(channel(v) for v in material.diffuse_color[:3])

def rows(items):
    return "{\n" + "".join(",".join(map(str, row)) + ",\n" for row in items) + "}"

def batch(name, style, triangles, follow=False):
    verts, indices, colors = [], [], []
    vertex_map, color_map = {}, {}
    for points, tint in triangles:
        points = [tuple(round(v, 3) for v in p) for p in points]
        if len(set(points)) < 3:
            continue
        face = []
        for p in points:
            if p not in vertex_map:
                verts.append(p)
                vertex_map[p] = len(verts)
            face.append(vertex_map[p])
        tints = (tint, tint, tint) if isinstance(tint[0], int) else tint
        for color in tints:
            if color not in color_map:
                colors.append(color)
                color_map[color] = len(colors)
            face.append(color_map[color])
        indices.append(tuple(face))
    assert 0 < len(indices) <= 7400, (name, len(indices))
    center = [round((min(p[axis] for p in verts) + max(p[axis] for p in verts)) / 2, 4) for axis in range(3)]
    relative = [tuple(round(v - center[i], 3) for i, v in enumerate(p)) for p in verts]
    fields = (f'name="{name}",style="{style}",follow={str(follow).lower()},'
              + 'center=' + rows([center]) + ',v=' + rows(relative)
              + ',f=' + rows(indices) + ',c=' + rows(colors))
    (output / (name + ".luau")).write_text("return {" + fields + "}\n", encoding="utf-8")
    manifest.append({"name": name, "style": style, "triangles": len(indices), "vertices": len(verts)})
    batches.append(name)

def from_objects(objects, limit_per_object, tint):
    for source in objects:
        scratch = source.copy()
        scene.collection.objects.link(scratch)
        try:
            rough_triangles = max(1, sum(len(p.vertices) - 2 for p in scratch.data.polygons))
            if rough_triangles > limit_per_object:
                decimate = scratch.modifiers.new("Roblox geometry budget", "DECIMATE")
                decimate.ratio = limit_per_object / rough_triangles
                decimate.use_collapse_triangulate = True
            evaluated = scratch.evaluated_get(dep)
            mesh = evaluated.to_mesh()
            try:
                mesh.calc_loop_triangles()
                positions = [coords(evaluated.matrix_world @ v.co) for v in mesh.vertices]
                for index, t in enumerate(mesh.loop_triangles):
                    mat = mesh.materials[t.material_index] if t.material_index < len(mesh.materials) else None
                    yield [positions[i] for i in t.vertices], tint(source, mat, index)
            finally:
                evaluated.to_mesh_clear()
        finally:
            bpy.data.objects.remove(scratch, do_unlink=True)

def sample_molten_river():
    source = next(o for o in scene.objects if o.name.startswith("Central river |"))
    attr = source.data.attributes["channel_heat"]
    nx, ny = 156, 160
    step = 3
    def cell(i,j):
        k = i+j*(nx+1)
        v = source.matrix_world @ source.data.vertices[k].co
        x,y,z=coords(v)
        return (x,y+.24,z), attr.data[k].value
    for j in range(0, ny, step):
        for i in range(0, nx, step):
            p = [cell(x,y) for x,y in [(i,j), (min(i+step,nx),j),
                 (min(i+step,nx),min(j+step,ny)), (i,min(j+step,ny))]]
            for f in ((0,1,2),(0,2,3)):
                samples = [p[k] for k in f]
                def surface_color(sample):
                    (x, _, z), heat = sample
                    ridge = noise.fractal(Vector((x*.11, z*.25, .7)), 1, 2, 3)
                    filament = math.sin(z*.64+1.8*math.sin(x*.15))
                    strength = heat + .40*ridge + .095*filament
                    warmth=max(0,min(1,(strength-.26)*3.45))
                    glow=max(0,min(1,(strength-.53)*5))
                    return (round(32+205*warmth),round(17+54*warmth+68*glow),round(19+9*warmth+28*glow))
                yield [a[0] for a in samples], tuple(surface_color(a) for a in samples)


def material_pool():
    source = bpy.data.objects["Awakening lava wave height"]
    footprint = [coords(source.matrix_world @ v.co) for v in source.data.vertices]
    left, right = min(x for x,y,z in footprint), max(x for x,y,z in footprint)
    near, far = min(z for x,y,z in footprint), max(z for x,y,z in footprint)
    rng = random.Random(438)
    nx, nz = 9, 15
    sx, sz = (right-left)/nx, (far-near)/nz
    seeds = {(i,j):(left+sx*(i+rng.uniform(.17,.83)),near+sz*(j+rng.uniform(.17,.83)))
             for i in range(nx) for j in range(nz)}
    def clip(poly, a, b):
        mid = ((a[0]+b[0])/2,(a[1]+b[1])/2)
        dx, dz = b[0]-a[0], b[1]-a[1]
        def dist(p):
            return (p[0]-mid[0])*dx+(p[1]-mid[1])*dz
        out = []
        previous, dp = poly[-1], dist(poly[-1])
        for current in poly:
            dc = dist(current)
            if (dp<=0)!=(dc<=0):
                t=dp/(dp-dc)
                out.append(tuple(x+t*(y-x) for x,y in zip(previous,current)))
            if dc<=0:
                out.append(current)
            previous, dp = current, dc
        return out
    for (i,j), a in seeds.items():
        poly = [(left,near),(left,far),(right,far),(right,near)]
        for u in range(max(i-2,0), min(i+3,nx)):
            for v in range(max(j-2,0), min(j+3,nz)):
                if (u,v)!=(i,j) and poly:
                    poly=clip(poly,a,seeds[u,v])
        def point(v, y):
            return (v[0],y,v[1])
        ring=[(a[0]+(p[0]-a[0])*.81,a[1]+(p[1]-a[1])*.81) for p in poly]
        random_tint = rng.randrange(13)
        for k,p in enumerate(poly):
            n=(k+1)%len(poly)
            # Published source uses a Voronoi crack ramp. The ring bakes the hot
            # perimeter and dark cooling center into ordinary mesh face colors.
            yield [point(a,.08), point(ring[k],.11), point(ring[n],.11)], (29+random_tint,17+random_tint,19+random_tint)
            yield [point(ring[k],.11),point(p,.045),point(poly[n],.045)], (255,97+random_tint*3,26)
            yield [point(ring[k],.11),point(poly[n],.045),point(ring[n],.11)], (205,57+random_tint*3,21)

if trial == "molten":
    batch("MoltenRiver", "lava", sample_molten_river())
    falls = sorted((o for o in scene.objects if o.name.startswith("Cascade ") and o.type=="MESH"), key=lambda o:o.name)
    assert len(falls)==6
    def falling():
        for source in falls:
            nx, nz = 25, 61
            assert len(source.data.vertices)==(nx+1)*(nz+1)
            def vertex(i, j):
                return coords(source.matrix_world @ source.data.vertices[j*(nx+1)+i].co)
            for j in range(0, nz, 4):
                for i in range(0, nx, 3):
                    u,v=min(i+3,nx),min(j+4,nz)
                    p=[vertex(i,j),vertex(u,j),vertex(u,v),vertex(i,v)]
                    def strand(x,z):
                        t=.5+.5*math.sin(x*.64+.018*z+math.sin(z*.13))
                        return (round(209+40*t),round(61+88*t),round(19+27*t))
                    colors = [strand(i,j),strand(u,j),strand(u,v),strand(i,v)]
                    for order in ((0,1,2),(0,2,3),(0,2,1),(0,3,2)):
                        yield [p[k] for k in order],tuple(colors[k] for k in order)
    batch("MoltenCascades", "lava", falling())
    crust = sorted((o for o in scene.objects if any(c.name.startswith("02 | Basalt and crust rafts") for c in o.users_collection)), key=lambda o:o.name)
    batch("MoltenBasaltRafts", "stone", from_objects(crust, 78, lambda o,m,i: rgb(m,(46,34,36))))
elif trial == "cooling":
    water = [o for o in scene.objects if o.type=="MESH" and o.name.startswith(("Thin sheet of water peeling", "Water surface inside"))]
    assert len(water)==6
    batch("SanctumSeepage", "water", from_objects(water, 110, lambda o,m,i:(84,160,176)))
elif trial == "awakening":
    batch("AwakeningLavaSkin", "lava", material_pool(), follow=True)
else:
    raise ValueError(trial)
(output / ("manifest-" + trial + ".json")).write_text(json.dumps(manifest, indent=2)+"\n",encoding="utf-8")
print("ART EXPORT", trial, [(r["name"],r["triangles"]) for r in manifest])
