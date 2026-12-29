"""Add roof seepage, impact ripples and flowing coolant to Cooling Sanctum."""
import bpy
from mathutils import Vector
from pathlib import Path
import math
import random
import sys

args = sys.argv[sys.argv.index("--")+1:]
output = Path(args[0])
label = args[1]
scene = bpy.context.scene
assert bpy.data.collections.get("LAVAHEART | Cooling Sanctum art pass")
assert not bpy.data.collections.get("LAVAHEART | Cave seepage")
rng = random.Random(81492)

def coll(name, parent):
    collection = bpy.data.collections.new(name)
    parent.children.link(collection)
    return collection

roof_layer = coll("LAVAHEART | Cave seepage", scene.collection)
stone = coll("01 Wet limestone and basalt roof", roof_layer)
water = coll("02 Seepage and pools", roof_layer)
motion = coll("03 Drops, splashes and ripples", roof_layer)
lights = coll("04 Lights and review cameras", roof_layer)

def w(u, v, z):
    return (91 + v, 92 + u, z)

def mesh(name, vertices, faces, material, col):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vertices, [], faces)
    data.update()
    ob = bpy.data.objects.new(name, data)
    col.objects.link(ob)
    data.materials.append(material)
    return ob

def tube(name, points, radius, material, col, close=False):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 2
    line = curve.splines.new("POLY")
    line.points.add(len(points) - 1)
    for point, co in zip(line.points, points):
        point.co = (*co, 1)
    line.use_cyclic_u = close
    ob = bpy.data.objects.new(name, curve)
    col.objects.link(ob)
    curve.materials.append(material)
    return ob

def material(name, rgb, rough, metal=0, emission=0, coat=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Emission Color"].default_value = (*rgb, 1)
    b.inputs["Emission Strength"].default_value = emission
    return m, b

rock = [bpy.data.materials[f"Caldera | basalt strata {i}"] for i in range(4)]
wet = material("Seepage | wet basalt", (.049, .065, .078), .33, coat=.44)[0]
mineral = material("Seepage | blue calcite vein", (.13, .30, .30), .32, .18, .22)[0]
silver = material("Seepage | reflected water highlight", (.33, .68, .77), .24, .31, .67, .31)[0]
ripple = material("Seepage | spreading highlights", (.18, .55, .64), .40, .1, .95, .22)[0]
droplet = material("Seepage | falling water", (.11, .39, .52), .16, .20, .42, .68)[0]
warm_stain = material("Seepage | warm ochre mineral", (.29, .161, .086), .56, .13)[0]
pool_mat, water_shader = material("Seepage | animated pool reflections", (.019, .092, .123), .21, .24, .12, .73)
stream_mat, stream_shader = material("Seepage | falling sheet", (.068, .28, .37), .24, .18, .29, .57)

def wave_shader(mat, shader, direction, scale):
    nt = mat.node_tree
    tex = nt.nodes.new("ShaderNodeTexCoord")
    time = nt.nodes.new("ShaderNodeCombineXYZ")
    time.label = "Moving water"
    d = time.inputs[direction].driver_add("default_value").driver
    d.type = "SCRIPTED"
    d.expression = "frame * .098"
    offset = nt.nodes.new("ShaderNodeVectorMath")
    offset.operation = "ADD"
    nt.links.new(tex.outputs["Generated"], offset.inputs[0])
    nt.links.new(time.outputs[0], offset.inputs[1])
    pattern = nt.nodes.new("ShaderNodeTexNoise")
    pattern.inputs["Scale"].default_value = scale
    pattern.inputs["Detail"].default_value = 2.6
    nt.links.new(offset.outputs[0], pattern.inputs["Vector"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = .37
    bump.inputs["Distance"].default_value = .09
    nt.links.new(pattern.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs[0], shader.inputs["Normal"])

wave_shader(pool_mat, water_shader, "X", 9.3)
wave_shader(stream_mat, stream_shader, "Z", 6.1)

# A layered roof fills gaps above the existing chamber and eclipses the bright world background.
roof_rng=random.Random(2618)
columns,rows=12,12
roof_points=[]
for j in range(rows+1):
    for i in range(columns+1):
        u=-36+i*6
        v=44+j*6.75
        height=27.0+.24*(29-abs(u))+2.2*math.sin(v*.17+u*.21)+roof_rng.uniform(-2.4,2.5)
        roof_points.append(w(u,v,height))
roof_faces=[]
for j in range(rows):
    for i in range(columns):
        k=j*(columns+1)+i
        roof_faces.extend(((k,k+1,k+columns+1),(k+1,k+columns+2,k+columns+1)))
ceiling_mesh=mesh("Connected fractured vault ceiling",roof_points,roof_faces,rock[1],stone)
for material_variant in (rock[0],rock[2],rock[3]):
    ceiling_mesh.data.materials.append(material_variant)
for p in ceiling_mesh.data.polygons:
    p.material_index=roof_rng.choices((0,1,2,3),(67,15,11,7))[0]
ceiling_mesh.modifiers.new("Rock depth","SOLIDIFY").thickness=.65

# Rim surfaces are built separately so a low basin can have a real recessed water surface.
seep_points = ((-7.52, 61.6, 13.65, .43), (8.45, 61.65, 14.55, .34),
               (10.4, 92.28, 16.75, .30))
surface_z = .19

def radial_shape(name, u, v, radius, ring_profiles, mat, col, tall=1, bend=0, seed=None):
    n = 14
    rr = rng if seed is None else random.Random(seed)
    bulges = [rr.uniform(.85, 1.15) for _ in range(n)]
    vertices = []
    for z, profile in ring_profiles:
        for i, factor in enumerate(bulges):
            angle = math.tau*i/n
            factor *= profile*radius
            vertices.append(w(u+math.cos(angle)*factor+bend*z, v+math.sin(angle)*factor*tall, z))
    faces = [(row*n+i, row*n+(i+1)%n, (row+1)*n+(i+1)%n, (row+1)*n+i)
             for row in range(len(ring_profiles)-1) for i in range(n)]
    return mesh(name, vertices, faces, mat, col)

for i, (u, v, tip, span) in enumerate(seep_points):
    base = 3.4 if i < 2 else 2.9
    radial_shape("Asymmetric overhang fed by a water seam", u, v, base,
        [(tip, .05), (tip+1.15, .37), (tip+2.75, .57), (tip+4.30, .75),
         (tip+6.4, 1.18), (tip+10.5, 1.46)], rock[(i+1)%4], stone, .77)
    for j in range(5):
        height = tip + rng.uniform(.75, 4)
        offset = (j-2)*.91
        radial_shape("Thin wet pendant on the rock lip", u+offset, v+rng.uniform(-1.7,1.7),
            rng.uniform(.27,.59), [(height,.07),(height+1,.43),(height+2,.77),(height+4.3,1.10)],
            wet, stone, rng.uniform(.61,1.03))
    for side in (-1, 1):
        tube("Mineral tracks down the overhang",
             [w(u+side*.51,v+.15,tip+.30),w(u+side*1.04,v+.32,tip+1.31),
              w(u+side*1.30,v-.23,tip+2.04),w(u+side*1.68,v-.40,tip+2.78),
              w(u+side*2.0,v-.67,tip+3.33)], .048, mineral if side==1 else warm_stain, stone)
    radius = 2.4 if i < 2 else 1.96
    radial_shape("Broken wet basalt pool rim", u, v, radius,
          [(.025,1.07),(.34,1.0),(.41,.84),(.08,.77)], wet, water, .77, seed=i)
    outline = []
    rr = random.Random(i)
    for j in range(14):
        angle = math.tau*j/14
        rad = radius*.875*rr.uniform(.85,1.15)
        outline.append(w(u+math.cos(angle)*rad,v+math.sin(angle)*rad*.77,surface_z))
    mesh("Water surface inside the basalt lip", outline, [tuple(reversed(range(14)))], pool_mat, water)

    # Short partial water sheet at the roof lip. Separate beads fall from the end.
    sheet_vertices=[]
    for j in range(23):
        t=j/22
        z=tip+.15-(3.5 if i==0 else 2.4)*t
        for k in range(9):
            q=k/8-.5
            sheet_vertices.append(w(u+q*span*(1.45-.96*t)+.053*math.sin(17*t+q*3),
                    v+.12*t+.073*math.sin(23*q+9*t),z))
    faces=[]
    for j in range(22):
        for k in range(8):
            index=j*9+k
            faces.append((index,index+1,index+10,index+9))
    sheet=mesh("Thin sheet of water peeling off the roof",sheet_vertices,faces,stream_mat,water)
    for f in sheet.data.polygons:
        f.use_smooth=True
    sheet.modifiers.new("Narrow wet surface","SOLIDIFY").thickness=.032

def ripple_band(name):
    points=[]
    segment_count=48
    for index in range(segment_count):
        a=math.tau*index/segment_count
        broken=math.sin(5*a)*.022
        radius=1+broken
        for offset in (-.024,.024):
            points.append((.80*(radius+offset)*math.cos(a),(radius+offset)*math.sin(a),0))
    faces=[(2*i,2*i+1,(2*i+3)%(segment_count*2),(2*i+2)%(segment_count*2)) for i in range(segment_count)]
    return mesh(name,points,faces,ripple,motion)

def loop(ob, linear=False):
    action = ob.animation_data.action
    for layer in action.layers:
        for strip in layer.strips:
            for fc in strip.channelbag(ob.animation_data.action_slot).fcurves:
                if linear:
                    for key in fc.keyframe_points:
                        key.interpolation = "LINEAR"
                fc.modifiers.new("CYCLES")

def proxy_drop(name, mat):
    verts = [(0,0,.94),(0,0,-.62),(.55,0,0),(0,.55,0),(-.55,0,0),(0,-.55,0)]
    faces = [(0,2,3),(0,3,4),(0,4,5),(0,5,2),(1,3,2),(1,4,3),(1,5,4),(1,2,5)]
    ob = mesh(name, verts, faces, mat, motion)
    for f in ob.data.polygons:
        f.use_smooth=True
    return ob

for series,(u,v,tip,_) in enumerate(seep_points):
    period=52
    for d in range(4):
        start=155+series*4+d*13
        stop=start+24+d%2
        shift=(d-1.5)*.17
        tangent=.09*(d%3-1)
        ob=proxy_drop(f"Falling droplet {series+1}.{d+1}",droplet if d%2==0 else silver)
        radius=.087+(d%3)*.018
        for k,(fraction,fade) in enumerate(((0,0),(.16,1),(.35,1),(.58,1),(.77,1),(.94,1),(1,0))):
            h=(tip-2.3)*(1-fraction**1.72)+surface_z
            ob.location=w(u+shift+tangent*fraction,v+.12+fraction*.17,h)
            ob.scale=(radius*fade,radius*fade,radius*fade*(1.4+fraction*2.85))
            t=start+round(fraction*(stop-start))
            for prop in ("location","scale"):
                ob.keyframe_insert(prop,frame=t)
        ob.keyframe_insert("scale",frame=start+period)
        loop(ob,True)

        for index in range(2):
            obj=ripple_band(f"Impact ripple {series+1}.{d+1}.{index+1}")
            obj.location=w(u+shift+tangent,v+.30,surface_z+.029+index*.005)
            trigger=stop+index*4
            states=((stop-1,0),(trigger,.18),(trigger+7,.62),(trigger+14,1.22),(trigger+21,0),
                    (stop-1+period,0))
            for frame,scale in states:
                obj.scale=(scale,scale,1 if scale else 0)
                obj.keyframe_insert("scale",frame=frame)
            loop(obj,True)
        for j in range(3):
            chip=proxy_drop(f"Small splash {series+1}.{d+1}.{j+1}",silver)
            angle=(math.tau/3)*j + series*.4+d*.28
            start_pos=(u+shift+tangent,v+.30)
            for offset,factor,z in ((0,0,surface_z),(4,1,surface_z+.37),(10,0,surface_z+.035),(period,0,surface_z)):
                t=offset/10 if offset<period else 0
                chip.location=w(start_pos[0]+t*.64*math.cos(angle),start_pos[1]+t*.64*math.sin(angle),z)
                chip.scale=(.061*factor,.061*factor,.10*factor)
                for prop in ("location","scale"):
                    chip.keyframe_insert(prop,frame=stop+offset)
            loop(chip,True)

# Track the user's existing return pipes without replacing their curves or material.
for original in sorted((o for o in scene.objects if o.name.startswith("Cold spring return") and o.type=="CURVE"),key=lambda o:o.name)[:2]:
    points=[original.matrix_world @ p.co.to_3d() for p in original.data.splines[0].points]
    edge=original.data.bevel_depth+.055
    route=[p+Vector((0,0,edge)) for p in points]
    lengths=[0]
    for a,b in zip(route,route[1:]):
        lengths.append(lengths[-1]+(b-a).length)
    for i in range(5):
        ob=proxy_drop("Moving coolant glint",silver)
        seed=156+i*9
        for j,pos in enumerate(route):
            frame=seed+round(lengths[j]*1.65)
            ob.location=pos
            ob.scale=(.19,.85,.055) if 0<j<len(route)-1 else (0,0,0)
            if j<len(route)-1:
                ob.rotation_euler=(route[j+1]-pos).to_track_quat("Y","Z").to_euler()
            for prop in ("location","rotation_euler","scale"):
                ob.keyframe_insert(prop,frame=frame)
        loop(ob,True)

def fill(name, position, target, energy, size, color):
    data=bpy.data.lights.new(name,"AREA")
    data.energy=energy
    data.color=color
    data.shape="DISK"
    data.size=size
    data.use_shadow=False
    o=bpy.data.objects.new(name,data)
    lights.objects.link(o)
    o.location=w(*position)
    o.rotation_euler=(Vector(w(*target))-o.location).to_track_quat("-Z","Y").to_euler()

fill("Cool water light across the cavern roof",(-.5,51.5,11.2),(0,65,18),2260,13,(.36,.69,1))
fill("Amber reflected from the roof minerals",(11,75,9.8),(9,61,17),1130,9,(1,.40,.17))
fill("Blue rim on falling water",(-12,63,8.4),(-7,61,6),1250,7,(.28,.65,1))
fill("Pool glow at CP2",(14,94,6.9),(10,91,2),570,5,(.28,.79,1))

def camera(name, coords, target, lens):
    data=bpy.data.cameras.new(name)
    data.lens=lens
    data.clip_start=.07
    obj=bpy.data.objects.new(name,data)
    lights.objects.link(obj)
    obj.location=w(*coords)
    obj.rotation_euler=(Vector(w(*target))-obj.location).to_track_quat("-Z","Y").to_euler()
    return obj

hero=camera("15 | Wet roof, basalt bridge and CP2",(-2.5,48.8,8.65),(0,79.4,7.05),21)
detail=camera("16 | Seep and rings in the cold pool",(-3.65,55.35,4.65),(-7.67,62.0,.65),31)
ceiling=camera("17 | Mineral seam on the cavern roof",(2.2,54.6,9.2),(-5.7,66.4,15.34),21)
for ob in scene.objects:
    if ob.type=="MESH" and ob.data.materials and any(
        m and m.node_tree and any(n.type=="PRINCIPLED_VOLUME" for n in m.node_tree.nodes)
        for m in ob.data.materials
    ):
        ob.display_type="WIRE"
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=="VIEW_3D":
            v=area.spaces.active
            v.region_3d.view_perspective="CAMERA"
            v.overlay.show_overlays=False
scene.camera=hero
scene.frame_set(204)
scene.render.resolution_x=1440
scene.render.resolution_y=900
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
if hasattr(scene,"eevee") and hasattr(scene.eevee,"shadow_pool_size"):
    scene.eevee.shadow_pool_size="1024"
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(output/label),compress=True)
print("WATER_PASS_SAVED",len(roof_layer.all_objects),"objects at frame",scene.frame_current,flush=True)
if "--render" in args:
    for cam,frame,name in [(hero,204,"Cooling-Water-and-Lava.png"),
                           (detail,209,"Cooling-Water-Ripples.png"),
                           (ceiling,211,"Cooling-Wet-Roof.png")]:
        if "--detail-only" in args and cam!=detail:
            continue
        scene.camera=cam
        scene.frame_set(frame)
        scene.render.filepath=str(output/name)
        bpy.ops.render.render(write_still=True)
