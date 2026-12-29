"""Finish the basalt passage from CP1 into Cooling Sanctum."""
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
import hashlib
import math
import random
import sys

out=Path(sys.argv[sys.argv.index("--")+1])
assert hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest()=="1be3dbb5d3d50a25208adc08bbab832e283a8093cb2e882e463bd3b0e5579e4d"
scene=bpy.context.scene
rng=random.Random(125985)
section=bpy.data.collections["01 CP1 passage"]

def collect(name, parent):
    c=bpy.data.collections.new(name)
    parent.children.link(c)
    return c

root=collect("LAVAHEART | CP1 to Cooling Sanctum finish",scene.collection)
walls=collect("01 Basalt strata and fractured vault",root)
mineral=collect("02 Mineral seams along the walls",root)
threshold=collect("03 CP1 lintel and route inlays",root)
illumination=collect("04 Warm to cool lighting and cameras",root)

def p(u,v,z):
    return Vector((91+v,92+u,z))

def mesh(name,verts,faces,material,col):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.update()
    obj=bpy.data.objects.new(name,data)
    col.objects.link(obj)
    data.materials.append(material)
    return obj

def trace(name,points,radius,material,col):
    curve=bpy.data.curves.new(name,"CURVE")
    curve.dimensions="3D"
    curve.bevel_depth=radius
    curve.bevel_resolution=2
    curve.use_fill_caps=True
    spline=curve.splines.new("POLY")
    spline.points.add(len(points)-1)
    for pt,xyz in zip(spline.points,points):
        pt.co=(*p(*xyz),1)
    obj=bpy.data.objects.new(name,curve)
    col.objects.link(obj)
    curve.materials.append(material)
    return obj

def material(name,rgb,roughness=.65,metal=0,glow=0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=(*rgb,1)
    m.use_nodes=True
    n=m.node_tree
    shader=next(x for x in n.nodes if x.type=="BSDF_PRINCIPLED")
    for label,value in (("Base Color",(*rgb,1)),("Roughness",roughness),("Metallic",metal),
                        ("Emission Color",(*rgb,1)),("Emission Strength",glow)):
        shader.inputs[label].default_value=value
    return m,shader,n

def basalt(name,rgb,wet=.14):
    m,s,n=material(name,rgb,.77)
    s.inputs["Coat Weight"].default_value=wet
    s.inputs["Coat Roughness"].default_value=.37
    coord=n.nodes.new("ShaderNodeTexCoord")
    world=n.nodes.new("ShaderNodeVectorMath")
    world.operation="MULTIPLY"
    world.inputs[1].default_value=(.22,.34,2.75)
    n.links.new(coord.outputs["Object"],world.inputs[0])
    layers=n.nodes.new("ShaderNodeTexNoise")
    layers.inputs["Scale"].default_value=.83
    layers.inputs["Detail"].default_value=4.0
    layers.inputs["Roughness"].default_value=.70
    n.links.new(world.outputs[0],layers.inputs["Vector"])
    ramp=n.nodes.new("ShaderNodeValToRGB")
    n.links.new(layers.outputs["Fac"],ramp.inputs[0])
    for i,(at,mul) in enumerate(((.16,.40),(.48,1),(.81,1.63))):
        e=ramp.color_ramp.elements[i] if i<2 else ramp.color_ramp.elements.new(at)
        e.position=at
        e.color=(*tuple(x*mul for x in rgb),1)
    n.links.new(ramp.outputs[0],s.inputs["Base Color"])
    coarse=n.nodes.new("ShaderNodeBump")
    coarse.inputs["Distance"].default_value=.15
    coarse.inputs["Strength"].default_value=.41
    n.links.new(layers.outputs["Fac"],coarse.inputs["Height"])
    grit=n.nodes.new("ShaderNodeTexNoise")
    grit.inputs["Scale"].default_value=6.1
    grit.inputs["Detail"].default_value=3.1
    n.links.new(coord.outputs["Object"],grit.inputs["Vector"])
    surface=n.nodes.new("ShaderNodeBump")
    surface.inputs["Distance"].default_value=.092
    surface.inputs["Strength"].default_value=.26
    n.links.new(grit.outputs["Fac"],surface.inputs["Height"])
    n.links.new(coarse.outputs[0],surface.inputs["Normal"])
    n.links.new(surface.outputs[0],s.inputs["Normal"])
    return m

rock=[basalt(f"Passage | folded basalt {i+1}",rgb) for i,rgb in enumerate(
      ((.074,.064,.061),(.066,.080,.084),(.087,.078,.072),(.049,.060,.070)))]
floor=[basalt("Passage | basalt paving dark",(.094,.089,.087),.24),
       basalt("Passage | basalt paving slate",(.107,.104,.099),.20)]
coldstone=basalt("Passage | dark stone at the thresholds",(.065,.076,.080),.22)
ore=material("Passage | amber iron oxide",(.25,.117,.057),.62,.22,.055)[0]
quartz=material("Passage | pale blue mineral",(.17,.35,.40),.45,.21,.12)[0]
quartz_bright=material("Passage | reflective calcite flakes",(.36,.51,.48),.34,.34,.15)[0]
copper=material("Passage | weathered copper lintel",(.36,.166,.056),.55,.67)[0]
ink=material("Passage | engraved ivory text",(.72,.76,.66),.55,.12,.42)[0]

# Give the existing structural stones new material finishes in this derivative scene.
for o in section.objects:
    if o.name.startswith("Approach paving"):
        index=int(o.name.rsplit(" ",1)[1])
        o.data.materials[0]=floor[index%2]
    elif o.type=="MESH" and o.name.startswith(("Approach retaining wall","Approach vaulted roof","Approach basalt arch")):
        o.data.materials[0]=coldstone
    elif o.type=="CURVE" and o.name.startswith(("Continuous CP1 handrail","Approach basalt arch")):
        o.data.materials[0]=copper

# A shallow continuous inner skin with fractured strata is supported by the old retaining walls.
def wall_skin(side):
    nv,nz=66,16
    points=[]
    for k in range(nz+1):
        f=k/nz
        z=.17+7.71*f
        for j in range(nv+1):
            t=j/nv
            v=-69.50+t*68.04
            z2=z+.16*math.sin(j*.47+k*.67)*math.sin(f*math.pi)
            folded=.11*math.sin(j*.79+k*.61)+.14*math.sin(j*.23+k*.43)
            u=4.39+folded+rng.uniform(-.07,.075)
            # The rail remains in front of the stone at waist height.
            if z2<1.48:
                u=max(u,4.18)
            points.append(p(side*u,v,z2))
    faces=[]
    for k in range(nz):
        for j in range(nv):
            a=k*(nv+1)+j
            # Alternate the diagonal on the rock faces to expose changing fracture direction.
            line=(a,a+1,a+nv+2,a+nv+1)
            q=((line[0],line[1],line[3]),(line[1],line[2],line[3])) if (j+k)%2 else (
                (line[0],line[1],line[2]),(line[0],line[2],line[3]))
            faces.extend(tuple(reversed(x)) for x in q) if side<0 else faces.extend(q)
    ob=mesh("Layered basalt inner wall",points,faces,rock[0],walls)
    for mm in rock[1:]:
        ob.data.materials.append(mm)
    for poly in ob.data.polygons:
        cell=poly.index//2
        f,j=divmod(cell,nv)
        poly.material_index=(f//4+int(1+math.sin(j*.20)))%4
    return ob

for side in (-1,1):
    wall_skin(side)

# Broken vault ribs above the clear standing envelope of the corridor.
nv,nu=57,14
vertices=[]
for j in range(nv+1):
    v=-70.58+j*69.1/nv
    for i in range(nu+1):
        theta=math.pi*i/nu
        u=4.43*math.cos(theta)
        height=5.90+1.93*math.sin(theta)+.18*math.sin(j*.43+i*.87)+rng.uniform(-.11,.11)
        vertices.append(p(u,v,height))
faces=[]
for j in range(nv):
    for i in range(nu):
        a=j*(nu+1)+i
        faces.extend(((a,a+nu+1,a+1),(a+1,a+nu+1,a+nu+2)))
ceiling=mesh("Continuous fractured basalt vault",vertices,faces,rock[3],walls)
for m in rock[:3]:
    ceiling.data.materials.append(m)
for f in ceiling.data.polygons:
    f.material_index=rng.choices((0,1,2,3),(61,12,16,11))[0]

def shard(name,u,v,z,w,d,h,m,col,lean=0):
    n=rng.choice((6,7,8))
    twist=rng.random()*math.tau
    factor=[rng.uniform(.81,1.12) for _ in range(n)]
    vertices=[]
    for i,(f,scale) in enumerate(((0,1),(.38,1.11),(.71,.88),(1,.51))):
        for k in range(n):
            a=twist+math.tau*k/n
            r=scale*factor[k]
            vertices.append(p(u+w*math.cos(a)*r+f*lean,v+d*math.sin(a)*r,z+h*f+rng.uniform(-.055,.055)))
    faces=[tuple(reversed(range(n))),tuple(range(3*n,4*n))]
    for i in range(3):
        for j in range(n):
            a=i*n+j
            b=i*n+(j+1)%n
            faces.extend(((a,b,a+n),(a+n,b,b+n)))
    return mesh(name,vertices,faces,m,col)

for side in (-1,1):
    for v in (-69.5,-64.0,-58.0,-51.9,-46.0,-39.5,-32.7,-27.2,-22.4,-14.4,-8.4,-3.7):
        shard("Broken basalt footing along the side",side*(4.15+rng.uniform(-.04,.17)),v+rng.uniform(-.37,.37),
              .078,rng.uniform(.24,.53),rng.uniform(.54,1.2),rng.uniform(.33,.87),
              rng.choice(rock),walls,side*.09)
        if v not in (-69.5,-58.0,-14.4):
            shard("Narrow fractured spur in the retaining wall",side*4.39,v+.90,
                  rng.uniform(2.1,3.5),rng.uniform(.28,.56),rng.uniform(.64,1.08),
                  rng.uniform(2.2,3.6),rng.choice(rock),walls,side*.18)
    for v in (-67.0,-52.4,-42.7,-34.4,-22.0,-18.2,-7.5):
        shard("Broken shoulders high in the vault",side*rng.uniform(2.85,4.15),v,5.92,
             rng.uniform(.26,.63),rng.uniform(.64,1.12),rng.uniform(1.53,2.65),rng.choice(rock),walls)


# Project the mineral ribbons onto the actual basalt faces, including the irregular backing.
def make_wall_index():
    vv=[]
    ff=[]
    for o in (*walls.objects,*mineral.objects):
        if o.type!="MESH":
            continue
        offset=len(vv)
        vv.extend(o.matrix_world@v.co for v in o.data.vertices)
        ff.extend(tuple(offset+i for i in f.vertices) for f in o.data.polygons)
    return BVHTree.FromPolygons(vv,ff)

def seam_flush(name,points,radius,mat,side,index):
    coords=[]
    for i in range(len(points)-1):
        a,b=Vector(points[i]),Vector(points[i+1])
        for j in range(9):
            _,v,z=a.lerp(b,j/9)
            origin=p(side*2.8,v,z)
            surface,_,_,d=index.ray_cast(origin,Vector((0,side,0)),2.05)
            if surface is not None:
                coords.append((surface.y-92-side*.016,v,z))
    _,v,z=points[-1]
    surface,_,_,d=index.ray_cast(p(side*2.8,v,z),Vector((0,side,0)),2.05)
    if surface is not None:
        coords.append((surface.y-92-side*.016,v,z))
    if len(coords)<2:
        return
    trace(name,coords,radius,mat,mineral)

# Stagger both side-wall seams, using warm oxide near CP1 and quartz farther along.
for side in (-1,1):
    for i,center in enumerate((-65,-56.8,-48.6,-39.7,-30.5,-20.8,-12.1,-5)):
        v0=center+(1.3 if side>0 else 0)
        height=2.46+.55*math.sin(i*1.9+side*.7)
        points=[]
        for k in range(7):
            t=k/6
            v=v0+(t-.5)*rng.uniform(4.2,6.4)
            z=height+(.87+((i+1)%3)*.41)*t+.30*math.sin(t*6.9+k*.19)
            u=side*(3.92+.08*math.sin(k*1.1+i)+rng.uniform(-.07,.09))
            points.append((u,v,z))
        metal=ore if i<3 else quartz
        for j in (0,1,3,4,5,6):
            u,v,z=points[j]
            shard("Basalt backing under the mineral seam",u+side*.41,v-.36,z-.32,
                .34,rng.uniform(.48,.71),rng.uniform(.53,.83),rock[(i+j)%4],mineral,side*.09)
        index=make_wall_index()
        seam_flush("Mineral-filled fracture along the wall",points,.039 if i<4 else .046,metal,side,index)
        for j in (1,3,5):
            u,v,z=points[j]
            seam_flush("Short mineral branch",[(u,v,z),(u+side*.041,v+.23,z+.36),
                   (u+side*.16,v+.50,z+.84)],.021,metal,side,index)
            if i>=3:
                surface,_,_,_=index.ray_cast(p(side*2.8,v+.20,z+.05),Vector((0,side,0)),2.05)
                if surface is not None:
                    shard("Small calcite edge in its fissure",surface.y-92+side*.022,v+.20,z+.04,
                          .098,.13,rng.uniform(.13,.26),quartz_bright,mineral,side*.029)
    for v in (-69.3,-63.4,-57.5,-51.5,-45.4,-39.6,-33.6,-27.5,-21.5,-15.6,-9.6,-3.5):
        trace("Thin copper datum at the walkway edge",[(side*3.44,v-.94,.127),(side*3.44,v+.94,.127)],
              .018,copper,threshold)

# The original sign remains in the entrance position with a new plaque behind it.
sign=section.objects["Sign visible from CP1"]
sign.data.materials[0]=ink
banner=[p(-3.11,-72.08,6.02),p(3.11,-72.08,6.02),p(3.35,-72.08,6.31),
        p(3.10,-72.08,6.92),p(-3.10,-72.08,6.92),p(-3.35,-72.08,6.31)]
plaque=mesh("Basalt lintel carrying the old Cooling Sanctum sign",banner,[tuple(range(len(banner)))],
            coldstone,threshold)

plaque_depth=plaque.modifiers.new("Stone lintel depth","SOLIDIFY")
plaque_depth.thickness=.20
plaque_depth.offset=0

for a,b in ((-3.04,3.04),):
    trace("Engraved upper lip in the CP1 doorway",[(a,-72.24,6.77),(b,-72.24,6.77)],.042,copper,threshold)
for side in (-1,1):
    for v in (-70.54,-1.0):
        shard("Heavy stone support outside the clear mouth",side*4.65,v,.04,.66,.84,4.56,rock[1],threshold,side*.18)
        trace("Recessed mineral stripe on the doorway jamb",[(side*4.14,v-.64,2.1),
             (side*4.17,v-.64,3.1),(side*4.34,v-.64,4.11)],.042,ore if v<0 else quartz,threshold)

# Mix pools of light so the temperature changes gradually across the full walk.
palette=[(1,.282,.073),(1,.442,.188),(.92,.636,.42),(.73,.78,.83),
         (.37,.67,1),(.20,.62,1),(.18,.74,1)]
stations=(-69,-57.6,-46.0,-34.2,-22.4,-10.6,-1.1)

def light(name,pos,target,rgb,energy,size):
    d=bpy.data.lights.new(name,"AREA")
    d.color=rgb
    d.energy=energy
    d.shape="DISK"
    d.size=size
    d.use_shadow=False
    o=bpy.data.objects.new(name,d)
    illumination.objects.link(o)
    o.location=p(*pos)
    o.rotation_euler=(p(*target)-o.location).to_track_quat("-Z","Y").to_euler()

for i,(v,rgb) in enumerate(zip(stations,palette),1):
    light(f"Passage temperature wash {i:02d}",(0,v,6.65),(0,v+3.2,.10),rgb,
          (378,399,389,371,388,412,445)[i-1],4.7)
    side=-1 if i%2 else 1
    light(f"Sweeping mineral light {i:02d}",(side*1.25,v-1.9,4.18),(-side*4.18,v+3,2.14),
          rgb,137 if i in (1,7) else 105,3.7)

for o in bpy.data.collections["09 Cameras and light"].objects:
    if o.type=="LIGHT" and o.name.startswith("Low passage lamp"):
        idx=min(range(len(stations)),key=lambda j:abs(stations[j]-(o.location.x-91)))
        o.data.color=palette[idx]
        o.data.energy=95
        o.data.use_shadow=False

lanterns=[o for o in section.objects if o.name.startswith("Inset approach lantern")]
lantern_variants=[material(f"Passage | lantern tone {i+1}",c,.38,.22,1.22)[0] for i,c in enumerate(palette)]
for o in lanterns:
    idx=min(range(len(stations)),key=lambda j:abs(stations[j]-(o.location.x-91)))
    o.data.materials[0]=lantern_variants[idx]

# Lamps by the mouth make the color echoed in the rock without glare across the floor.
light("Orange reflected from the CP1 side",(1.1,-74.5,5.0),(-2.9,-70.1,3.5),(1,.29,.07),242,5.4)
light("Cold spill arriving from the Sanctum",(0,4.3,6.7),(0,-4.1,1.35),(.24,.64,1),465,5.7)

def camera(name,location,target,lens):
    d=bpy.data.cameras.new(name)
    d.lens=lens
    d.clip_start=.08
    o=bpy.data.objects.new(name,d)
    illumination.objects.link(o)
    o.location=p(*location)
    o.rotation_euler=(p(*target)-o.location).to_track_quat("-Z","Y").to_euler()
    return o

main=camera("27 | CP1 passage warm basalt to cool hall",(-.90,-69.6,2.48),(.24,-25.6,3.13),22)
entry=camera("28 | CP1 stone lintel at the warm mouth",(-1.50,-84,5.50),(0,-68,3.35),30)
exit_cam=camera("29 | Cold approach into Cooling Sanctum",(.39,-18.5,2.92),(0,12.8,3.43),23)
scene.camera=main
scene.frame_set(204)
scene["CP1 passage finish"]="Basalt strata, mineral veins and a warm to cool sequence of lights over the current walking surface."
scene.render.resolution_x=1536
scene.render.resolution_y=960
scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"
for screen in bpy.data.screens:
    for a in screen.areas:
        if a.type=="VIEW_3D":
            a.spaces.active.region_3d.view_perspective="CAMERA"
            a.spaces.active.overlay.show_overlays=False
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/"Lavaheart-Cooling-Sanctum-CP1-Passage.blend"),compress=True)
print("CP1_PASSAGE_SAVED",len(root.all_objects),"objects",flush=True)
if "--build-only" in sys.argv:
    raise SystemExit(0)
for c,name in ((main,"Cooling-CP1-Warm-To-Cold.png"),(entry,"Cooling-CP1-Basalt-Lintel.png"),
               (exit_cam,"Cooling-CP1-Cold-Entrance.png")):
    scene.camera=c
    scene.render.filepath=str(out/name)
    bpy.ops.render.render(write_still=True)
