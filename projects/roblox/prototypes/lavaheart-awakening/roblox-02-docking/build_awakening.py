
"""Make a standalone, local CP2 → The Awakening copy from Hub inputs."""
import hashlib
import json
import math
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

here = Path(__file__).parent
source = Path(sys.argv[1])
assert hashlib.sha256(source.read_bytes()).hexdigest() == "16e07794883f36557068bf091c964060efff1226f3ae9a00917b640db7db082d"
visual_source = Path(sys.argv[2]) if len(sys.argv) > 2 else here.parent/"roblox-01"
layout = json.loads((visual_source/"layout.json").read_text(encoding="utf-8"))
tree = ET.parse(source)

def prop(p, tag, name, value):
    ET.SubElement(p, tag, name=name).text = str(value)

def item(parent, kind, name):
    obj = ET.SubElement(parent, "Item", {"class":kind})
    prop(ET.SubElement(obj,"Properties"),"string","Name",name)
    return obj

def child(parent, name):
    return next(o for o in parent.findall("Item") if o.findtext("Properties/string[@name='Name']")==name)

def vector(p, name, values):
    n=ET.SubElement(p,"Vector3",name=name)
    for key,value in zip("XYZ",values):
        ET.SubElement(n,key).text=str(value)

identity=(1,0,0,0,1,0,0,0,1)
def part(parent, name, xyz, size, rgb, solid=True, neon=False, alpha=0, rotation=identity):
    obj=item(parent,"Part",name)
    p=obj[0]
    for key,value in (("Anchored",True),("CanCollide",solid),("CanTouch",False),("CanQuery",solid),("CastShadow",False)):
        prop(p,"bool",key,str(value).lower())
    prop(p,"float","Transparency",alpha)
    prop(p,"token","Material",288 if neon else 784)
    prop(p,"Color3uint8","Color3uint8",0xff000000 | rgb[0]<<16 | rgb[1]<<8 | rgb[2])
    vector(p,"size",size)
    n=ET.SubElement(p,"CoordinateFrame",name="CFrame")
    for key,value in zip(("X","Y","Z","R00","R01","R02","R10","R11","R12","R20","R21","R22"),(*xyz,*rotation)):
        ET.SubElement(n,key).text=str(value)
    return obj

def prompt(parent, text, distance=7.5):
    p=item(parent,"ProximityPrompt","Prompt")[0]
    for tag,key,value in (("string","ActionText",text),("float","HoldDuration",.14),
        ("float","MaxActivationDistance",distance),("bool","RequiresLineOfSight","false"),
        ("bool","Enabled","false")):
        prop(p,tag,key,value)

root=tree.getroot()
workspace=child(root,"Workspace")
cooling=child(workspace,"CoolingSanctum")
old=child(cooling,"Colliders")
old.remove(child(old,"PreviewEnd"))
assert child(child(cooling,"Gate"),"Door") is not None
world=item(workspace,"Model","TheAwakening")
routes=item(world,"Folder","Route")
fixtures=item(world,"Folder","Fixtures")
trims=item(world,"Folder","Guides")

basalt=(60,57,60)
teal=(79,182,187)
amber=(255,163,57)
cyan=(120,231,255)
green=(123,213,153)
violet=(132,92,189)
lift_length = 8.4
dock_clearance = .08
lower_dock_edge = layout["liftLow"][2] - lift_length / 2 - dock_clearance
upper_dock_edge = layout["liftHigh"][2] + lift_length / 2 + dock_clearance
def edge(rgb,a,b,width):
    # Rounded coordinates in Blender order are converted to right/up/forward Roblox axes.
    d=[q-p for p,q in zip(a,b)]
    length=math.sqrt(sum(v*v for v in d)); forward=[x/length for x in d]
    horizontal=math.hypot(forward[0],forward[2])
    right=[forward[2]/horizontal,0,-forward[0]/horizontal]
    up=[forward[1]*right[2],forward[2]*right[0]-forward[0]*right[2],-forward[1]*right[0]]
    matrix=tuple(value for i in range(3) for value in (right[i],up[i],forward[i]))
    def at(lateral,height):
        return [(a[i]+b[i])/2 + lateral*right[i] + height*up[i] for i in range(3)]
    return (length, matrix, at)

def floor(row):
    name=row["name"]
    tint=teal if name.startswith("Long route") else amber if any(word in name for word in ("dock","lift","hortcut")) else violet if name.startswith("Ancient") else green
    if row["kind"]=="ramp":
        a,b=row["start"],row["end"]
        lower_approach = name.startswith("Approach to the two-person lift")
        upper_departure = name.startswith("Shortcut from")
        if lower_approach:
            b=[15,8.4,174.55]
        if upper_departure:
            a=[19.5,20.8,212.0]
        length,matrix,at=edge(tint,a,b,row["width"])
        depth=row["depth"]
        if lower_approach or upper_departure:
            # Even the diagonal corners must stay behind the flat dock edge.
            half_length = (length + .10) / 2
            z_reach = (abs(matrix[6]) * row["width"] / 2
                       + abs(matrix[7]) * depth / 2
                       + abs(matrix[8]) * half_length)
            center_z = at(0,-depth/2)[2]
            if lower_approach:
                assert center_z + z_reach <= lower_dock_edge, name
            if upper_departure:
                assert center_z - z_reach >= upper_dock_edge, name
        part(routes,name,at(0,-depth/2),(row["width"],depth,length+.10),basalt,rotation=matrix)
        for side in (-1,1):
            part(trims,name+f" Signal{side}",at(side*(row["width"]/2-.19),.035),(.13,.065,length),
                 tint,solid=False,neon=True,rotation=matrix)
    else:
        x,y,z=row["top"]
        length=row["length"]
        if name.startswith("Lower dock"):
            begin,end=z-length/2,lower_dock_edge
            z,length=(begin+end)/2,end-begin
        elif name.startswith("Upper dock"):
            begin,end=upper_dock_edge,z+length/2
            z,length=(begin+end)/2,end-begin
        part(routes,name,(x,y-row["depth"]/2,z),(row["width"],row["depth"],length),basalt)

for row in layout["route"]:
    floor(row)

def marker(name, at, rgb, height=.15):
    x,y,z=at
    return part(fixtures,name,(x,y+.14,z),(.85,height,.85),rgb,solid=False,neon=True)

lower, upper = list(layout["liftLow"]), list(layout["liftHigh"])
lower[1]-=.33
upper[1]-=.33
deck=part(world,"LiftDeck",lower,(6.6,.66,lift_length),(105,84,62))
for label, landing, edge_z, offset in (
    ("LowerDockThreshold", lower, lower_dock_edge, -.18),
    ("UpperDockThreshold", upper, upper_dock_edge, .18),
):
    part(trims,label,(landing[0],landing[1]+.36,edge_z+offset),(5.6,.035,.12),
         amber,solid=False,neon=True)
part(world,"TrackBase",lower,(.1,.1,.1),basalt,solid=False,alpha=1)
part(world,"UpperLanding",upper,(.1,.1,.1),basalt,solid=False,alpha=1)
launch=item(deck,"Attachment","Launch")
vector(launch[0],"Position",(0,1.0,0))
prompt(launch,"Khởi hành khi đủ hai vai")
m=marker("CallLower",layout["fixtures"]["anchorConsole"],amber)
prompt(m,"Gọi cabin trống về bến dưới")
m=marker("CallUpper",(19.8,21.0,211.4),amber)
prompt(m,"Gọi cabin trống về bến trên")
m=marker("Route",layout["fixtures"]["phaseSign"],cyan)
prompt(m,"Ping tuyến")
marker("LongSign",(-7.4,8.43,162),teal)
marker("Refuge2",(6.6,25.5,219),green)
marker("Lookout",(-25.6,26.85,233.9),violet)
for role,at in layout["pads"].items():
    x,y,z=at
    part(fixtures,role+"Pad",(x,y-.04,z),(3.2,.12,3.2),cyan if role=="Phase" else amber,solid=False,neon=True)
x,y,z=layout["fixtures"]["gate"]
part(world,"ExitGate",(x,y-5.1,z),(8.2,10.2,1.25),(43,57,61))
part(world,"Warning",(0,6.3,144),(.8,.55,.8),(255,68,28),solid=False,neon=True,alpha=.82)
part(world,"Lava",(-1,-5.1,199),(88,.27,148),(255,91,26),solid=False,neon=True)
for x in (-23,23):
    p=part(trims,f"LavaLight{x}",(x,4,160),(.2,.2,.2),(255,105,40),solid=False,alpha=1)
    light=item(p,"PointLight","MoltenLight")[0]
    prop(light,"float","Brightness","1.1")
    prop(light,"float","Range","25")
    c=ET.SubElement(light,"Color3",name="Color")
    for key,value in (("R",1),("G",.34),("B",.11)):
        ET.SubElement(c,key).text=str(value)

def src(parent, kind, name, filename):
    prop(item(parent,kind,name)[0],"ProtectedString","Source",filename.read_text(encoding="utf-8"))
src(child(root,"ServerScriptService"),"Script","AwakeningController",here/"Awakening.server.luau")
src(child(child(root,"StarterPlayer"),"StarterPlayerScripts"),"LocalScript","AwakeningPresentation",visual_source/"Awakening.client.luau")
art=child(child(child(root,"ReplicatedStorage"),"CoolingSanctum"),"ArtData")
src(art,"ModuleScript","AwakeningArt",visual_source/"AwakeningArt.luau")

# Carve the door envelope in the presentation mesh of the stitched copy.
# Authored floors under Y=.22 and both sides of the opening survive this clipping.
def opening(module):
    field=module.find("Properties/ProtectedString[@name='Source']")
    text=field.text
    def get(name):
        return re.search(r"\b"+name+r"=\{([^}]*)\}",text).group(1)
    def array(name, convert):
        return [convert(x) for x in get(name).split(",") if x.strip()]
    center=array("center",float)
    flat=array("v",float)
    base=[tuple(center[i]+flat[j+i] for i in range(3)) for j in range(0,len(flat),3)]
    raw=array("f",int)
    output, index, faces = [], {}, []
    planes=((0,-4.2,1),(0,4.2,-1),(1,.22,1),(1,6.6,-1),(2,109.05,1),(2,126,-1))
    def half(poly,dim,limit,side):
        if not poly: return []
        ans=[]
        old=poly[-1]
        da=side*(old[dim]-limit)
        for new in poly:
            db=side*(new[dim]-limit)
            if (da>=0)!=(db>=0):
                t=da/(da-db)
                ans.append(tuple(a+t*(b-a) for a,b in zip(old,new)))
            if db>=0: ans.append(new)
            old,da=new,db
        return ans
    for j in range(0,len(raw),4):
        a,b,c,color=raw[j:j+4]
        tri=[base[k-1] for k in (a,b,c)]
        outside=[]
        for i,value,side in planes:
            outside.append(half(tri,i,value,-side))
            tri=half(tri,i,value,side)
            if not tri: break
        for poly in outside:
            idx=[]
            for point in poly:
                k=tuple(round(v-center[i],3) for i,v in enumerate(point))
                if k not in index:
                    output.append(k)
                    index[k]=len(output)
                idx.append(index[k])
            for k in range(1,len(idx)-1):
                face=(idx[0],idx[k],idx[k+1])
                if len(set(face))==3: faces.append((*face,color))
    for name,rows in (("v",output),("f",faces)):
        t="{\n"+"".join(",".join(map(str,row))+",\n" for row in rows)+"}"
        text=re.sub(r"\b"+name+r"=\{[^}]*\}",name+"="+t,text,count=1)
    field.text=text
    return len(raw)//4,len(faces)

log=[]
for module in art.findall("Item"):
    name=module.findtext("Properties/string[@name='Name']")
    if name.startswith("CP2_"):
        log.append((name,*opening(module)))
assert len(log)>0
print("CP2 visual batches",log)
print("Route parts",len(layout["route"]))
path=here/"Lavaheart-CP2-The-Awakening-Docking-R2.rbxlx"
tree.write(path,encoding="utf-8",xml_declaration=True)
print(path.name,path.stat().st_size)
