"""Sculpt Crystal Grotto around the existing two Anchor returns."""
import bpy
from mathutils import Vector
from pathlib import Path
import hashlib
import math
import random
import sys

out=Path(sys.argv[sys.argv.index("--")+1])
digest=hashlib.sha256(Path(bpy.data.filepath).read_bytes()).hexdigest()
assert digest=="09ef4b2ad4ea834c4c999368313f1a71c4dcbc01d16aa841132845bb2e4470b2"
scene=bpy.context.scene
rng=random.Random(925761)
original=bpy.data.collections["05 Crystal Grotto"]

def child(name,parent):
    c=bpy.data.collections.new(name)
    parent.children.link(c)
    return c

root=child("LAVAHEART | Crystal Grotto art",scene.collection)
stone=child("01 Basalt pockets and cavern roof",root)
seams=child("02 Crystal-bearing basalt seams",root)
growth=child("03 Rooted crystal clusters",root)
returns=child("04 Two returns to Anchor",root)
lighting=child("05 Reflected light and review cameras",root)

def p(u,v,z):
    return Vector((91+v,92+u,z))

def mesh(name,verts,faces,m,col):
    data=bpy.data.meshes.new(name)
    data.from_pydata(verts,[],faces)
    data.update()
    o=bpy.data.objects.new(name,data)
    col.objects.link(o)
    data.materials.append(m)
    return o

def line(name,points,r,m,col):
    data=bpy.data.curves.new(name,"CURVE")
    data.dimensions="3D"
    data.bevel_depth=r
    data.bevel_resolution=2
    data.use_fill_caps=True
    s=data.splines.new("POLY")
    s.points.add(len(points)-1)
    for point,pos in zip(s.points,points):
        point.co=(*p(*pos),1)
    o=bpy.data.objects.new(name,data)
    col.objects.link(o)
    data.materials.append(m)
    return o

def material(name,color,rough=.65,metal=0,emit=0,coat=0):
    m=bpy.data.materials.new(name)
    m.diffuse_color=(*color,1)
    m.use_nodes=True
    nt=m.node_tree
    b=next(n for n in nt.nodes if n.type=="BSDF_PRINCIPLED")
    for label,value in (("Base Color",(*color,1)),("Roughness",rough),("Metallic",metal),
                        ("Emission Color",(*color,1)),("Emission Strength",emit),("Coat Weight",coat)):
        b.inputs[label].default_value=value
    return m,b,nt

basalt=[bpy.data.materials[f"Caldera | basalt strata {i}"] for i in range(4)]
wet=bpy.data.materials["Seepage | wet basalt"]
substrate=material("Grotto | exposed mineral host",(.134,.086,.079),.76,.11)[0]
mineral=material("Grotto | pale mineral in the basalt fissures",(.28,.34,.39),.45,.35,.095)[0]
navigation=material("Grotto | warm guide along the return",(.67,.29,.095),.48,.23,.65)[0]
oxidized=material("Grotto | patinated metal cue",(.27,.12,.042),.56,.57)[0]

crystal_sets=[
    ((.031,.16,.25),(.029,.39,.63),(.22,.74,.91)),
    ((.091,.049,.22),(.26,.11,.54),(.56,.37,.81)),
    ((.028,.15,.15),(.10,.37,.33),(.35,.75,.62)),
]
crystal_mats=[]
for index,(deep,body,tip) in enumerate(crystal_sets,1):
    m,b,nt=material(f"Grotto | crystal {index} with zoned interior",body,.235,.16,.28,.64)
    tex=nt.nodes.new("ShaderNodeTexCoord")
    xyz=nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tex.outputs["Generated"],xyz.inputs[0])
    ramp=nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(xyz.outputs["Z"],ramp.inputs[0])
    colors=((.04,deep),(.36,body),(.70,deep),(.97,tip))
    for i,(pos,color) in enumerate(colors):
        e=ramp.color_ramp.elements[i] if i<2 else ramp.color_ramp.elements.new(pos)
        e.position=pos
        e.color=(*color,1)
    nt.links.new(ramp.outputs[0],b.inputs["Base Color"])
    nt.links.new(ramp.outputs[0],b.inputs["Emission Color"])
    noise=nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value=7.6
    noise.inputs["Detail"].default_value=2.0
    nt.links.new(tex.outputs["Generated"],noise.inputs["Vector"])
    grain=nt.nodes.new("ShaderNodeBump")
    grain.inputs["Strength"].default_value=.19
    grain.inputs["Distance"].default_value=.026
    nt.links.new(noise.outputs["Fac"],grain.inputs["Height"])
    nt.links.new(grain.outputs[0],b.inputs["Normal"])
    crystal_mats.append(m)

for obj in original.objects:
    if obj.name.startswith(("Faceted mineral shard","Crystal Grotto crosswall","Grotto end basalt")):
        obj.hide_render=True
        obj.hide_set(True)

def rock(name,origin,height,r,mat,col,overhead=False,tilt=(0,0)):
    n=rng.randrange(7,10)
    az=rng.uniform(0,math.tau)
    outline=[rng.uniform(.78,1.24) for _ in range(n)]
    vertices=[]
    for k,(f,rad) in enumerate(((0,.23),(.25,.46),(.53,.72),(.81,.92),(1,1.15))
            if overhead else ((0,1.1),(.18,1.04),(.49,.94),(.78,.81),(1,.69))):
        u0,v0,h0=origin
        for j in range(n):
            angle=az+j*math.tau/n+k*.061
            rr=r*rad*outline[j]*rng.uniform(.9,1.12)
            vertices.append(p(u0+rr*math.cos(angle)+tilt[0]*f,
                 v0+rr*math.sin(angle)*.89+tilt[1]*f,h0+height*f+rng.uniform(-.18,.18)))
    faces=[tuple(reversed(range(n))),tuple(range(4*n,5*n))]
    for k in range(4):
        for i in range(n):
            a=k*n+i
            b=k*n+(i+1)%n
            faces.extend(((a,b,a+n),(a+n,b,b+n)))
    return mesh(name,vertices,faces,mat,col)

def columns_along_wall():
    for side in (-1,1):
        v=(18.35 if side<0 else 41.8)
        for i in range(11):
            u=25.35+i*1.76+rng.uniform(-.23,.23)
            rock("Jointed basalt sidewall",(u,v+rng.uniform(-.52,.52),-.61),
                 rng.uniform(7.9,11.4),rng.uniform(1.06,1.83),rng.choice(basalt),stone,
                 tilt=(rng.uniform(-.49,.49),rng.uniform(-.54,.54)))
    for i in range(15):
        v=18.9+i*1.61+rng.uniform(-.31,.31)
        rock("Recessed basalt strata at the back",(42.2+rng.uniform(-.34,.60),v,-.69),
             rng.uniform(8.6,12.1),rng.uniform(1.28,1.83),rng.choice(basalt),stone,
             tilt=(rng.uniform(-1.08,.51),rng.uniform(-.36,.74)))

columns_along_wall()
# Seal the former open ceiling with uneven solid basalt, leaving both portal mouths open.
rows,columns=10,8
vertices=[]
for j in range(rows+1):
    v=17.6+j*2.54
    for i in range(columns+1):
        u=23.6+i*2.56
        h=8.4+2.35*math.sin(i*math.pi/columns)+.95*math.sin(v*.53+i*.42)+rng.uniform(-.47,.59)
        vertices.append(p(u,v,h))
faces=[]
for j in range(rows):
    for i in range(columns):
        a=j*(columns+1)+i
        faces.extend(((a,a+1,a+columns+1),(a+1,a+columns+2,a+columns+1)))
roof=mesh("Continuous rough grotto ceiling",vertices,faces,basalt[3],stone)
for m in basalt[:3]:
    roof.data.materials.append(m)
for poly in roof.data.polygons:
    poly.material_index=rng.choices((0,1,2,3),(7,3,2,1))[0]
roof.modifiers.new("Vault thickness","SOLIDIFY").thickness=.85
for i in range(18):
    u=rng.uniform(30,42)
    v=rng.uniform(20,40)
    base=rng.uniform(5.6,8.6)
    rock("Basalt teeth hanging above the niches",(u,v,base),rng.uniform(2.7,4.4),
         rng.uniform(.50,1.51),rng.choice(basalt),stone,True,
         (rng.uniform(-.62,.66),rng.uniform(-.56,.56)))

# Arrange the basalt faces so each crystal starts inside the exposed mineral of a vein.
# These paths are outside the return strip and leave the front of the Rift altar reachable.
veins=[
    [(37.8,20.55,.24),(38.9,20.63,.83),(40.16,21.07,1.44),(41.28,21.53,2.31),(41.7,22.19,3.3)],
    [(40.05,24.6,.13),(40.91,25.80,.48),(41.26,27.13,1.16),(41.44,28.87,2.07),(41.4,30.49,3.14)],
    [(40.56,32.84,.36),(41.17,34.26,1.30),(40.88,35.8,2.28),(40.48,37.0,3.21),(39.65,38.30,4.23)],
    [(34.45,39.82,.19),(36.10,39.85,.58),(37.70,40.06,1.35),(39.40,40.24,2.33),(40.74,40.22,3.35)],
    [(31.05,20.06,.18),(32.10,20.33,.31),(33.20,20.12,.79),(34.44,20.03,1.03),(35.68,19.96,1.78)],
    [(36.44,38.55,.19),(37.09,38.15,.47),(37.94,38.85,.79),(38.77,38.82,1.36)],
]

def interpolate(path,t):
    q=min((len(path)-1)*t,len(path)-1)
    index=min(math.floor(q),len(path)-2)
    a,b=map(Vector,path[index:index+2])
    return a.lerp(b,q-index)

def crystal(name,base,axis,height,radius,mat_id):
    # Slightly irregular prisms with several tip faces. Dark roots and bright tips share one material.
    inward=Vector(axis).normalized()
    tangent=inward.cross(Vector((0,1,0)))
    if tangent.length<.12:
        tangent=inward.cross(Vector((1,0,0)))
    tangent.normalize()
    bitangent=inward.cross(tangent)
    n=rng.choice((5,6,6,7))
    angle=rng.uniform(0,math.tau)
    radius_factors=[rng.uniform(.89,1.19) for _ in range(n)]
    center=p(*base)
    verts=[]
    for row,(height_ratio,scale) in enumerate(((0,.69),(.23,1.04),(.72,.87),(.86,.57))):
        for i,f in enumerate(radius_factors):
            a=angle+i*math.tau/n+row*.038
            axis_off=(tangent*math.cos(a)+bitangent*math.sin(a))*radius*f*scale
            verts.append(center+inward*(height_ratio*height)+axis_off)
    verts.append(center+inward*height+bitangent*radius*.16)
    faces=[tuple(reversed(range(n)))]
    for row in range(3):
        for i in range(n):
            a=row*n+i
            b=row*n+(i+1)%n
            faces.append((a,b,b+n,a+n))
    faces.extend((3*n+i,3*n+(i+1)%n,4*n) for i in range(n))
    return mesh(name,verts,faces,crystal_mats[mat_id],growth)

def joint_backing(name,base,vein_id,j):
    """Build a broken wedge into the nearest cliff behind an elevated deposit."""
    u,v,z=base
    wallward=Vector((1,0)) if vein_id in (2,3,6) else Vector((0,-1 if vein_id in (1,5) else 1))
    side=Vector((-wallward.y,wallward.x))
    depth=(43-u if wallward.x else (v-18.45 if wallward.y<0 else 41.7-v))+.42
    width=.63+rng.uniform(0,.2)
    height=.25+rng.uniform(0,.16)
    shaft=Vector((u,v))
    vertices=[]
    for t,wscale,hscale,zshift in ((-.36,.42,.58,-.12),(.03,1,1,0),(depth*.52,.93,1.58,-.26),
                                    (depth,1.19,1.84,-.42)):
        center=shaft+wallward*t
        for k in range(7):
            a=math.tau*k/7+.12*j
            loc=center+side*(math.cos(a)*width*wscale*rng.uniform(.87,1.08))
            vertices.append(p(loc.x,loc.y,z+zshift+height*hscale*math.sin(a)))
    faces=[tuple(reversed(range(7))),tuple(range(21,28))]
    for row in range(3):
        for k in range(7):
            a=row*7+k
            b=row*7+(k+1)%7
            faces.extend(((a,b,a+7),(a+7,b,b+7)))
    return mesh(name,vertices,faces,basalt[(vein_id+j)%4],seams)

def branch_generator(path,vein_id):
    seam=line(f"Mineral seam {vein_id:02d}",path,.066,mineral,seams)
    seam["seam_index"]=vein_id
    line(f"Exposed host basalt seam {vein_id:02d}",path,.32,substrate,seams)
    exposed=[(u-(.23 if vein_id in (2,3,6) else .055),
              v+(.23 if vein_id in (1,5) else -.23 if vein_id==4 else 0),z+.06)
             for u,v,z in path]
    line(f"Thin visible mineral on seam {vein_id:02d}",exposed,.048,mineral,seams)
    for j in range(8):
        t=(j+.26)/8
        start=interpolate(path,t)
        u,v,z=start
        r=rng.uniform(.62,.91)
        if z>.52:
            joint_backing(f"Basalt seam tied into the cliff {vein_id:02d}.{j+1:02d}",(u,v,z-.13),vein_id,j)
        rock(f"Root buttress {vein_id:02d}.{j+1:02d}",(u+.025,v,z-.43),
             rng.uniform(.85,1.07),r,rng.choice((basalt[1],basalt[2],wet)),seams,
             tilt=(.01,.01))
        main=rng.uniform(.61,1.55)
        if j in (2,4,5) and vein_id in (2,3,4):
            main*=1.55
        for k in range(rng.randrange(4,7)):
            u2=u+rng.uniform(-.17,.17)
            v2=v+rng.uniform(-.17,.17)
            z2=z+rng.uniform(-.10,.04)
            h=main if k==0 else main*rng.uniform(.29,.66)
            axis=(rng.uniform(-.51,.30),rng.uniform(-.42,.57),rng.uniform(.76,1.14))
            ob=crystal(f"Vein {vein_id:02d} cluster {j+1:02d} shard {k+1:02d}",
                       (u2,v2,z2),axis,h,rng.uniform(.13,.22)*min(1.9,h+.23),
                       (vein_id+j//3+(1 if k>3 else 0))%3)
            ob["seam_index"]=vein_id
            ob["root_position"]=(u2,v2,z2)
            ob["root_host"]=f"Root buttress {vein_id:02d}.{j+1:02d}"

for i,vein in enumerate(veins,1):
    branch_generator(vein,i)

# Slightly raised flecks mark the perimeter of a shallow optional viewing alcove.
for j in range(10):
    u=rng.uniform(37.9,40.2)
    v=rng.uniform(35.2,39.8)
    rock("Mineral talus at the rear recess",(u,v,-.03),rng.uniform(.15,.38),rng.uniform(.25,.48),
         rng.choice((wet,substrate,basalt[0])),seams)

# The rock between the two real mouths is closed. Small overlapping columns avoid a flat divider.
for j in range(8):
    v=26.06+j*1.12
    rock("Natural basalt partition between the returns",(24.2+rng.uniform(-.29,.30),v,-.48),
         rng.uniform(7.9,9.55),rng.uniform(1.12,1.43),basalt[j%4],returns,
         tilt=(rng.uniform(-.35,.13),rng.uniform(-.31,.31)))
# Existing exits remain at 22.5 and 37.0. Keep the furniture confined to their jambs.
for i,v in enumerate((22.5,37.0),1):
    for side in (-1,1):
        column_v=v+side*3.0
        rock(f"Return {i} basalt jamb",(24.38,column_v,-.38),6.3,1.02,basalt[i%4],returns,
             tilt=(.18,-.26*side))
        line(f"Warm edge beside return {i}",[(24.07,column_v,-.02),(24.07,column_v,.99),
             (24.13,column_v-.17*side,1.96),(24.45,column_v-.22*side,2.65)],.061,navigation,returns)
        line(f"Bronze threshold side {i}",[(22.99,column_v,.09),(24.38,column_v,.09),
             (25.19,column_v,.09)],.055,oxidized,returns)
    for j in range(4):
        v2=v+(j-1.5)*1.1
        h=4.8+.84*math.cos((j-1.5)*.74)
        rock(f"Rock crown over return {i}",(24.58,v2,h),
             rng.uniform(3.15,4.06),1.1,basalt[(i+j)%4],returns,True,tilt=(.29,.055))
    for j in range(3):
        u=25.6+j*1.16
        v2=v+(1 if i==1 else -1)*1.55
        line(f"Stone-edge inlay toward the Anchor return {i}",[(u-.33,v2,.067),(u+.36,v2,.067)],
             .026,navigation,returns)

def light(name,pos,target,color,energy,size):
    d=bpy.data.lights.new(name,"AREA")
    d.energy=energy
    d.color=color
    d.size=size
    d.shape="DISK"
    d.use_shadow=False
    l=bpy.data.objects.new(name,d)
    lighting.objects.link(l)
    l.location=p(*pos)
    l.rotation_euler=(p(*target)-l.location).to_track_quat("-Z","Y").to_euler()

light("Warm reflected lava from the near Anchor return",(23.2,22.2,3.8),(34.35,25.9,2.1),
      (1,.40,.15),270,4.8)
light("Soft lava reflection entering the second passage",(23.3,37.3,4.1),(34.0,34.9,2.3),
      (1,.34,.13),338,5.3)
light("Muted cool bounce from crystals at the back",(38.4,28.1,6.0),(40.7,30.1,2.0),
      (.36,.62,1),505,5.5)
light("Lavender reflection under the basalt vein",(40.25,35.5,4.5),(37.5,35.7,1.15),
      (.45,.30,1),330,5.6)
light("Soft highlight on the Rift inscription",(34.5,28.7,5.5),(37.55,32.8,.7),
      (.56,.78,1),253,5.2)
for l in scene.objects:
    if l.type=="LIGHT" and l.name=="Crystal grotto reflected light":
        # Replace its strong flat fill with layered crystal bounce.
        l.data.energy=520

def camera(name,loc,target,lens):
    d=bpy.data.cameras.new(name)
    d.lens=lens
    d.clip_start=.08
    o=bpy.data.objects.new(name,d)
    lighting.objects.link(o)
    o.location=p(*loc)
    o.rotation_euler=(p(*target)-o.location).to_track_quat("-Z","Y").to_euler()
    return o

hero=camera("24 | Crystal Grotto, deep basalt and Rift altar",(27.85,22.55,4.42),(39.5,32.72,2.85),22.5)
detail=camera("25 | Crystal roots in the basalt",(32.6,36.9,3.20),(40.45,35.3,2.05),26.5)
return_cam=camera("26 | Both returns to the Anchor gallery",(38.25,29.85,6.45),(23.9,29.92,2.45),20)
scene.camera=hero
scene.frame_set(204)
scene["Crystal Grotto"]="Rooted crystal seams and two existing returns to the Anchor valve gallery"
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
bpy.ops.wm.save_as_mainfile(filepath=str(out/"Lavaheart-Cooling-Sanctum-Crystal-Grotto.blend"),compress=True)
print("GROTTO_SAVED",len(root.all_objects),len(growth.objects),"crystal prisms",flush=True)
if "--build-only" in sys.argv:
    raise SystemExit(0)
for c,name in ((hero,"Cooling-Crystal-Grotto.png"),(detail,"Cooling-Crystal-Seams.png"),
               (return_cam,"Cooling-Grotto-Anchor-Returns.png")):
    scene.camera=c
    scene.render.filepath=str(out/name)
    bpy.ops.render.render(write_still=True)
