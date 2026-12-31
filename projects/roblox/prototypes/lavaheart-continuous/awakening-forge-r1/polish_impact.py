"""Distort the Blender lava impact with uneven hot crests and cooling droplets."""
import math
from pathlib import Path
import bpy

def material(name, rgb, energy):
    result = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    result.diffuse_color = (*rgb, 1)
    bsdf = result.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1)
    bsdf.inputs["Emission Color"].default_value = (*rgb, 1)
    bsdf.inputs["Emission Strength"].default_value = energy
    bsdf.inputs["Roughness"].default_value = 0.42
    return result

def polish(scene):
    outer = material("Lava crest · cooler slopes", (0.49, 0.019, 0.006), 0.6)
    hot = material("Lava crest · breaks of open melt", (1.0, 0.079, 0.009), 2.15)
    warm = material("Lava drops · crust", (0.48, 0.038, 0.009), 0.8)
    glass = material("Lava drops · hotter underside", (0.84, 0.074, 0.009), 1.35)
    for o in sorted(bpy.data.objects, key=lambda item: item.name):
        if o.get("impact_polished") or o.type != "MESH":
            continue
        if o.name.startswith("Lava impact ring"):
            o.data.materials.clear()
            o.data.materials.append(outer)
            o.data.materials.append(hot)
            seed = 1.8 if o.name.endswith(".001") else .31
            for v in o.data.vertices:
                x,y,z = v.co
                theta = math.atan2(y,x)
                radius = math.hypot(x,y)
                warp = .033*math.sin(theta*7+seed) + .023*math.cos(theta*11-seed) + .022*math.cos(theta*3)
                thickness = .66+.26*math.sin(theta*9+seed)+.1*math.cos(theta*17)
                new_radius = 1+warp+(radius-1)*thickness
                v.co = (math.cos(theta)*new_radius,math.sin(theta)*new_radius,z*.74+.022*math.sin(theta*7+seed))
            for face in o.data.polygons:
                theta=math.atan2(face.center.y,face.center.x)
                face.material_index=int(math.sin(theta*8+seed)+.27*math.cos(theta*15)>.21)
            o["impact_polished"]=True
        elif o.name.startswith("Molten ejecta"):
            o.data.materials.clear()
            o.data.materials.append(warm)
            o.data.materials.append(glass)
            for face in o.data.polygons:
                face.material_index=int(face.center.z<0 or face.index%3==0)
            o["impact_polished"]=True

if __name__ == "__main__":
    scene=bpy.context.scene
    polish(scene)
    original_camera=scene.camera
    path=Path(bpy.data.filepath)
    assert path.is_file(), "Run with the Forge Blender file"
    bpy.ops.wm.save_as_mainfile(filepath=str(path))
    scene.camera=next(c for c in bpy.data.objects if c.type=="CAMERA" and c.name.startswith("04"))
    scene.frame_set(94)
    scene.render.filepath=str(path.parent/"Awakening-Forge-Impact.png")
    bpy.ops.render.render(write_still=True)