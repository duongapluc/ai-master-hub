"""Add reversible basalt and lava shading, plus preview state markers."""

from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))

import bpy

from lavaheart_common import (
    OWNER, art_collection, art_object, bounds, linear_color, log, material, mesh_object, principled, run,
)


def configure(parser):
    parser.add_argument("--basalt-texture", type=Path, help="Optional image for triplanar basalt overlay")
    parser.add_argument("--restore-materials", action="store_true", help="Restore source material slots")


def restore(scene):
    count = 0
    for obj in scene.objects:
        if obj.get(OWNER) or obj.type != "MESH":
            continue
        for slot in obj.material_slots:
            if slot.link == "OBJECT" and slot.material and slot.material.get("ps_material_override"):
                slot.link = "DATA"
                count += 1
    log(f"Restored {count} source slots")


def ramp(tree, socket, stops):
    node = tree.nodes.new("ShaderNodeValToRGB")
    elements = node.color_ramp.elements
    for i, (position, color) in enumerate(stops):
        element = elements[i] if i < 2 else elements.new(position)
        # Keep the default first two sorted until both are initialized.
        element.position = position
        element.color = color
    tree.links.new(socket, node.inputs["Fac"])
    return node


def mix_input(tree, socket, factor, accent):
    mix = tree.nodes.new("ShaderNodeMixRGB")
    mix.inputs[0].default_value = factor
    if socket.is_linked:
        tree.links.new(socket.links[0].from_socket, mix.inputs[1])
    else:
        mix.inputs[1].default_value = socket.default_value
    tree.links.new(accent, mix.inputs[2])
    tree.links.new(mix.outputs[0], socket)


def basalt(tree, shader, image):
    position = tree.nodes.new("ShaderNodeNewGeometry").outputs["Position"]
    noise = tree.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1.4
    noise.inputs["Detail"].default_value = 2
    tree.links.new(position, noise.inputs["Vector"])
    stone = ramp(tree, noise.outputs["Fac"], [
        (.22, linear_color("1B1B1F")), (.79, linear_color("423330")),
    ]).outputs["Color"]
    if image:
        texture = tree.nodes.new("ShaderNodeTexImage")
        texture.image = image
        texture.projection = "BOX"
        texture.projection_blend = .28
        mapping = tree.nodes.new("ShaderNodeVectorMath")
        mapping.operation = "SCALE"
        mapping.inputs["Scale"].default_value = .18
        tree.links.new(position, mapping.inputs[0])
        tree.links.new(mapping.outputs["Vector"], texture.inputs["Vector"])
        stone = texture.outputs["Color"]
    mix_input(tree, shader.inputs["Base Color"], .42, stone)
    roughness = shader.inputs["Roughness"]
    if not roughness.is_linked:
        rough = ramp(tree, noise.outputs["Fac"], [
            (.20, (.27, .27, .27, 1)), (.76, (.66, .66, .66, 1)),
        ])
        tree.links.new(rough.outputs["Color"], roughness)


def lava(tree):
    output = next(n for n in tree.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output)
    surface = output.inputs["Surface"]
    if not surface.is_linked:
        return
    base = surface.links[0].from_socket
    cells = tree.nodes.new("ShaderNodeTexVoronoi")
    cells.feature = "DISTANCE_TO_EDGE"
    cells.inputs["Scale"].default_value = .85
    position = tree.nodes.new("ShaderNodeNewGeometry").outputs["Position"]
    tree.links.new(position, cells.inputs["Vector"])
    seams = ramp(tree, cells.outputs["Distance"], [
        (0, linear_color("FFB347")), (.024, linear_color("FF5A1F")), (.076, (0, 0, 0, 1)),
    ])
    glow = tree.nodes.new("ShaderNodeEmission")
    glow.inputs["Strength"].default_value = .85
    tree.links.new(seams.outputs["Color"], glow.inputs["Color"])
    add = tree.nodes.new("ShaderNodeAddShader")
    tree.links.new(base, add.inputs[0])
    tree.links.new(glow.outputs[0], add.inputs[1])
    tree.links.new(add.outputs[0], surface)


def override_slots(objects, style, image):
    cache = {}
    count = 0
    for obj in objects:
        if obj.type != "MESH" or obj.library:
            continue
        for slot in obj.material_slots:
            source = slot.material
            if slot.link != "DATA" or source is None or not source.use_nodes:
                continue
            if source not in cache:
                variant = source.copy()
                variant.name = f"PS | {style} | {source.name}"
                variant[OWNER] = True
                variant["ps_material_override"] = True
                if style == "lava fissures":
                    lava(variant.node_tree)
                elif any(n.type == "BSDF_PRINCIPLED" for n in variant.node_tree.nodes):
                    basalt(variant.node_tree, principled(variant), image)
                cache[source] = variant
            slot.link = "OBJECT"
            slot.material = cache[source]
            count += 1
    return count


def state_material():
    mat = material("Shared state emission", "7FE7FF", .35, 1.5)
    tree = mat.node_tree
    if not any(n.type == "OBJECT_INFO" for n in tree.nodes):
        info = tree.nodes.new("ShaderNodeObjectInfo")
        state = ramp(tree, info.outputs["Alpha"], [
            (0, linear_color("7FE7FF")), (.45, linear_color("FFD447")), (.95, linear_color("FF3226")),
        ])
        state.color_ramp.interpolation = "CONSTANT"
        shader = principled(mat)
        for name in ("Base Color", "Emission Color" if "Emission Color" in shader.inputs else "Emission"):
            tree.links.new(state.outputs["Color"], shader.inputs[name])
    return mat


def state_marker(col, role, anchor, mat):
    name = "PS_State_" + role
    if art_object(col, name):
        return
    lo, hi = bounds([anchor])
    center = (lo + hi) / 2
    w = min(.26, max(.06, (hi.x - lo.x) * .16))
    d = min(.58, max(.08, (hi.y - lo.y) * .32))
    z = hi.z + .025
    x, y = center.x, center.y
    if role.startswith("dial_"):
        x = lo.x + min(.25, (hi.x - lo.x) / 4)
    vertices = [(x - w, y - d, z), (x + w, y - d, z), (x + w, y + d, z),
                (x - w, y + d, z), (x, y, z + .09)]
    marker = mesh_object(col, name, vertices, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], [mat])
    marker["ps_state"] = 0
    marker["ps_state_target"] = role
    marker["ps_source_anchor"] = anchor.name
    marker.id_properties_ui("ps_state").update(min=0, max=2, description="0 NORMAL, 1 HIGH, 2 OVERLOAD")
    driver = marker.driver_add("color", 3).driver
    variable = driver.variables.new()
    variable.name = "state"
    variable.targets[0].id = marker
    variable.targets[0].data_path = '["ps_state"]'
    driver.expression = "state / 2.0"


def upgrade(scene, anchors, args):
    """Upgrade target materials and create palette-driven art markers."""
    if args.restore_materials:
        restore(scene)
        return
    image = bpy.data.images.load(str(args.basalt_texture.resolve()), check_existing=True) if args.basalt_texture else None
    count = override_slots(anchors["lava"], "lava fissures", None)
    count += override_slots(anchors["wet"] + anchors["corridor"], "basalt box", image)
    col = art_collection(scene, "03 | State markers")
    mat = state_material()
    for role in ("swirl", *(f"{part}_{c}" for part in ("dial", "pipe") for c in "ABC")):
        if len(anchors[role]) == 1:
            state_marker(col, role, anchors[role][0], mat)
        else:
            log(f"State marker {role} skipped: expected one anchor, got {len(anchors[role])}")
    log(f"Added {count} reversible object material slots")


if __name__ == "__main__":
    run(upgrade, configure)
