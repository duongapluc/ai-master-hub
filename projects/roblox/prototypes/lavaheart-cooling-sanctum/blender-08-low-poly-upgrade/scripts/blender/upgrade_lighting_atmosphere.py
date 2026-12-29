"""Layer restrained cave haze, warm bounce and cool landmarks."""

from pathlib import Path
import random
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import bpy

from lavaheart_common import (
    OWNER, art_collection, art_object, bounds, linear_color, log, material, mesh_object, new_object, run,
)


BOX_FACES = ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))


def configure(parser):
    parser.add_argument("--world-haze", action="store_true", help="Use a copied World volume in Cycles")


def point(col, name, position, color, watts, radius, reach):
    if art_object(col, name):
        return
    data = bpy.data.lights.new(name, type="POINT")
    data.color = linear_color(color)[:3]
    data.energy = watts
    data.shadow_soft_size = radius
    data.use_shadow = False
    data.use_custom_distance = True
    data.cutoff_distance = reach
    new_object(col, name, data).location = position


def volume_node(tree, output, density):
    volume = tree.nodes.new("ShaderNodeVolumePrincipled")
    volume.inputs["Color"].default_value = linear_color("AD7770")
    volume.inputs["Density"].default_value = density
    volume.inputs["Anisotropy"].default_value = .24
    tree.links.new(volume.outputs["Volume"], output.inputs["Volume"])
    return volume


def world_haze(scene):
    if scene.render.engine != "CYCLES":
        log("World volume requires Cycles here. Using bounded haze for the current renderer")
        return False
    if scene.world and scene.world.get(OWNER):
        return True
    old = scene.world
    if old and old.use_nodes:
        active = next((n for n in old.node_tree.nodes if n.type == "OUTPUT_WORLD" and n.is_active_output), None)
        if active and active.inputs["Volume"].is_linked:
            log("Authored World already has a volume. Keeping it")
            return True
    world = old.copy() if old else bpy.data.worlds.new("PS | Cave World")
    world.name = "PS | Cave World"
    world[OWNER] = True
    world.use_nodes = True
    world.use_fake_user = False
    tree = world.node_tree
    output = next((n for n in tree.nodes if n.type == "OUTPUT_WORLD" and n.is_active_output), None)
    if output is None:
        output = tree.nodes.new("ShaderNodeOutputWorld")
    volume_node(tree, output, .0015)
    # Keep the original referenced when the preview is saved.
    if old:
        world["ps_original_world"] = old
    scene.world = world
    return True


def local_haze(col, lo, hi):
    name = "PS_LavaChamber_Haze"
    if art_object(col, name):
        return
    mat = material("Bounded cavern haze", "AD7770")
    tree = mat.node_tree
    output = next(n for n in tree.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output)
    if not output.inputs["Volume"].is_linked:
        tree.links.remove(output.inputs["Surface"].links[0])
        vol = volume_node(tree, output, .018)
        coords = tree.nodes.new("ShaderNodeTexCoord")
        distance = tree.nodes.new("ShaderNodeVectorMath")
        distance.operation = "DISTANCE"
        distance.inputs[1].default_value = (.5, .5, .33)
        fade = tree.nodes.new("ShaderNodeMapRange")
        for field, value in (("From Min", .15), ("From Max", .48), ("To Min", .020), ("To Max", 0)):
            fade.inputs[field].default_value = value
        tree.links.new(coords.outputs["Generated"], distance.inputs[0])
        tree.links.new(distance.outputs["Value"], fade.inputs["Value"])
        tree.links.new(fade.outputs["Result"], vol.inputs["Density"])
    x0, y0, z0 = lo
    x1, y1, z1 = hi
    vertices = [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    obj = mesh_object(col, name, vertices, BOX_FACES, [mat])
    obj.display_type = "WIRE"
    obj["ps_export_geometry"] = False


def embers(col, lo, hi):
    name = "PS_Lava_EmberPreview"
    if art_object(col, name):
        return
    rng = random.Random(37)
    vertices, faces = [], []
    for i, fraction in enumerate((.20, .70), 1):
        x = lo.x + fraction * (hi.x - lo.x)
        y = lo.y + (.24 if i == 1 else .76) * (hi.y - lo.y)
        z = hi.z + .55
        source = new_object(col, f"PS_EmberEmitter_{i:02}")
        source.empty_display_type = "SPHERE"
        source.empty_display_size = .32
        source.location = (x, y, z)
        source["ps_vfx_hook"] = "LavaEmbers"
        for _ in range(9):
            px = x + rng.uniform(-1.6, 1.6)
            py = y + rng.uniform(-1.1, 1.1)
            pz = z + rng.uniform(.15, 2.15)
            r = rng.uniform(.022, .062)
            start = len(vertices)
            vertices.extend(((px - r, py, pz), (px + r, py, pz),
                             (px, py + r, pz + r * 1.9), (px, py - r, pz - r)))
            faces.extend(tuple(start + j for j in f) for f in ((0, 1, 2), (1, 0, 3), (0, 2, 3), (2, 1, 3)))
    obj = mesh_object(col, name, vertices, faces, [material("Ember preview", "FFB347", .6, 4)])
    obj["ps_export_geometry"] = False


def upgrade(scene, anchors, args):
    """Generate bounded visual effects from the mapped lava, gate and Rift landmarks."""
    col = art_collection(scene, "01 | Atmosphere and lights")
    world_enabled = args.world_haze and world_haze(scene)
    existing_haze = art_object(col, "PS_LavaChamber_Haze")
    if existing_haze:
        existing_haze.hide_render = bool(world_enabled)
        existing_haze.hide_viewport = bool(world_enabled)
    if anchors["lava"]:
        lo, hi = bounds(anchors["lava"])
        center = (lo + hi) / 2
        for i, fraction in enumerate((.26, .74), 1):
            point(col, f"PS_Lava_Underglow_{i:02}",
                  (center.x, lo.y + (hi.y - lo.y) * fraction, hi.z + 1.65),
                  "FF5A1F", 480, 2.1, 19)
        if not world_enabled:
            local_haze(col, (lo.x - 2, lo.y - 2, hi.z - .8), (hi.x + 2, hi.y + 2, hi.z + 8))
        embers(col, lo, hi)
    else:
        log("Lava atmosphere skipped: no mapped lava")
    for role, energy, z_offset in (("rift", 60, 1.9), ("gate", 210, -1.2)):
        if anchors[role]:
            lo, hi = bounds(anchors[role])
            x, y, _ = (lo + hi) / 2
            point(col, "PS_Rim_" + role, (x - 1.25, y + .7, hi.z + z_offset),
                  "7FE7FF", energy, 1.15, 11)


if __name__ == "__main__":
    run(upgrade, configure)
