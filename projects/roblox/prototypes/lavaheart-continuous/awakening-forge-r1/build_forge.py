"""Build a separate local Lavaheart place and a Blender layout from the same geometry."""
from pathlib import Path
import hashlib
import json
import math
import random
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "Lavaheart-Cavern-Continuous.rbxlx"
SHA = "679b22356d645b68f20c357a2280034dbd7b2256c01994e9a9ee7ffb5d084210"
OUT = HERE / "Lavaheart-The-Awakening-Forge-R1.rbxlx"
rng = random.Random(2881)
parts = []
rock = ["24232b", "34313a", "433637", "514143", "392e36"]
cool = "78d8e9"
amber = "ff9c36"
deck = "48404a"


def part(name, pos, size, color=deck, *, solid=False, kind="Block", ax=0, ay=0, az=0, glow=False, fixture=None):
    parts.append(dict(name=name, pos=pos, size=size, hex=color, solid=solid, kind=kind, ax=ax, ay=ay,
                      az=az, glow=glow, fixture=fixture))


def beam(name, start, end, width, height, color, *, solid=False, glow=False):
    # Start and end specify top centerline. Pitched alignment keeps the top and side joints coherent.
    dx, dy, dz = (b-a for a,b in zip(start,end))
    pitch = -math.atan2(dy, math.hypot(dx,dz))
    yaw = math.atan2(dx,dz)
    pos = tuple((a+b)/2 for a,b in zip(start,end))
    part(name,(pos[0],pos[1]-height/2,pos[2]),(width,height,math.dist(start,end)+.22),
         color,solid=solid,ax=pitch,ay=yaw,glow=glow)


def height(z):
    return 8.4+(z-162)*.33


part("West entry ledge",(-16.5,7.9,164.7),(13.8,1,5.5),solid=True)
beam("West entry transition",(-21.8,8.4,164.7),(-27.0,height(164.7),164.7),5.1,.72,"4c444b",solid=True)
beam("Rock run",(-26,height(162),162),(-26,height(214),214),6,1.25,"31303a",solid=True)
part("West crown",(-25.5,25.0,218),(9.2,1.25,8.4),solid=True)
part("West reunion",(-16.7,24.9,220),(12.1,1,6.7),solid=True)
for i,z in enumerate((173,184,195,206),1):
    y=height(z)
    part(f"Bay {i} landing",(-31.05,y-.5,z),(5.1,1,4.9),solid=True)
    part(f"Bay {i} outer wall",(-33.55,y+1.15,z),(.7,3.35,5.3),"343d49",solid=True)
    part(f"Bay {i} wall light",(-33.1,y+1.8,z),(.15,.24,2.6),cool,glow=True)
    part(f"Bay {i} plate",(-31.3,y+.03,z),(3.2,.08,3.1),"3d6371")
    for d in (-1,1):
        part(f"Bay {i} basalt gatepost",(-32.0,y+1.45,z+d*2.25),(.85,3.4,.9),"5c4d45",az=.1*d)
        part("Bay bolt",(-31.4,y+2.18,z+d*2.2),(.27,.23,.31),"b6a086")
    for j in range(3):
        part("Bay number",(-33.07,y+1.27,z+(j-1)*.41),(.08,.26,.16),cool,glow=j<i)
for z in range(163,214,2):
    y=height(z)
    for side in (-1,1):
        part("Rock run rail marker",(-26+side*2.69,y+.05,z),(.095,.07,.72),amber,glow=z%6==1,ax=-.319)
    if z%4==3:
        part("Embedded traction strip",(-26,y+.03,z),(5.1,.08,.115),"61555b",ax=-.319)
    if z%6==1:
        part("Dike support",(-22.0,y-2.75,z),(2.8,4.7,2.6),rng.choice(rock),az=-.42,ay=.53)
for x in (-30,-22):
    part("Boulder cradle basalt", (x,27.3,215),(1.1,5.1,2.3),"45393d",az=.16)
part("Boulder release lintel",(-26,30.3,215),(9,1.1,2.3),"45393d")
part("Rock warning",(-22.5,10.9,165.7),(.32,.32,1.65),amber,glow=True)
part("Boulder marker",(-26,27.7,214),(.1,.1,.1),"2a2630",fixture="marker")

part("Forge foothold",(14.3,7.9,158),(7.0,1,7.2),solid=True)
part("Forge spine",(30.75,7.9,159.4),(7.5,1,9.1),solid=True)
part("Forge receiver deck",(29.8,7.9,175.2),(8.0,1,5.6),solid=True)
part("Forge dock link",(23.0,7.9,174.8),(8,1,4.3),solid=True)
part("SpanA",(22.45,8.04,158),(9.30,.72,3.65),"796559",fixture="span")
part("SpanB",(30.8,8.04,168.23),(3.8,.72,9.5),"796559",fixture="span")
part("ShutterA",(18.03,10.75,158),(.24,4.7,4.3),"695247",solid=True)
part("ShutterB",(30.8,10.75,163.99),(4.35,4.7,.24),"695247",solid=True)
part("WeightA",(15.7,8.47,159.45),(2.75,.13,2.55),amber,glow=True)
part("WeightB",(28.75,8.47,160.75),(2.55,.13,2.65),amber,glow=True)
part("PinA",(28.1,9.4,156.25),(.74,1.95,.7),cool,fixture=("Gài chốt A", "Phase · Sang đảo đối trọng"))
part("Bleed",(32.5,9.4,162.25),(.77,1.95,.76),cool,fixture=("Xả áp B", "Phase · Đợi đèn xanh"))
part("PinB",(30.8,8.47,174.08),(3.5,.13,2.65),cool,glow=True)
part("Vent lamp",(33.25,10.95,162.75),(.31,.46,1.0),cool,glow=True)
part("ShortcutMarker",(10.6,8.8,156.0),(.22,.22,.22),amber,glow=True,fixture="marker")
part("LongMarker",(-11,8.8,166),(.22,.22,.22),cool,glow=True,fixture="marker")
for side in (-1,1):
    beam("Lift guide rail",(15+side*3.6,7.55,181.15),(18.55+side*3.6,19.95,204.7),.29,.37,"936653")
for i in range(5):
    t=i/4
    x=15+3.55*t
    z=181.15+23.55*t
    y=7.38+12.4*t
    part("Lift rail cross brace",(x,y,z),(8.1,.34,.50),"655052")
    if i%2==0:
        part("Lift bedrock pier",(x,y*.39,z),(1.60,y*1.18,1.26),"393039",kind="Column",az=math.pi/2+.09)
for z in (155.1,161.0,173.0,177.5):
    for x in (27.1,33.5):
        part("Forged edge rail",(x,9.35,z),(.14,.16,1.8),"b59576")
        part("Forged rail post",(x,8.9,z),(.14,1.05,.16),"745a52")
for j in range(3):
    x=33.3+j*.45
    beam("Vent riser",(x,2.2,163.8),(x,12.4,163.8),.32,.41,"8c6457")
    for y in (5.0,7.6,10.15,12.25):
        part("Clamped pipe joint",(x,y,163.8),(.52,.17,.55),"bd936f",ay=1.57)
    beam("Vent deposit",(x,11.96,163.8),(x-1.9,11.96,163.8),.18,.27,"7c5549")
for x,z in [(11,155.6),(17.55,160.8),(27.6,155.3),(33.5,156.4),(33.7,176.3),(25.8,175.8)]:
    for j in range(3):
        part("Soot stained flange",(x,7.6-j*.55,z),(1.3-j*.23,.55,1.4-j*.09),
             ("826653","4b3d3a","302b33")[j],ay=.25*j)
    part("Guide beacon",(x,9.07,z),(.21,.48,.21),amber,glow=True)

# Outer basalt dikes and talus. Route furniture is collision-free and leaves eye-height sightlines.
for side in (-1,1):
    for j in range(20):
        z=144+j*5.7
        x=side*rng.uniform(39,46)
        start=rng.uniform(-5,-.1)
        top=rng.uniform(22,52)
        for k in range(2):
            width=rng.uniform(3.2,7.3)
            part("Jointed basalt pillar",(x+side*k*3.2,(top+start)/2,z+rng.uniform(-1.5,1.5)),
                 (width,top-start,rng.uniform(3.0,6.85)),rng.choice(rock),kind="Column",
                 ay=rng.uniform(-.18,.18),az=math.pi/2+side*rng.uniform(-.23,.17))
        if j%2==0:
            part("Cantilevered roof block",(side*rng.uniform(26,40),rng.uniform(40,54),z),
                 (rng.uniform(7,15),rng.uniform(10,18),rng.uniform(5,12)),rng.choice(rock),
                 kind="Obsidian",ax=rng.uniform(-.5,.5),ay=rng.uniform(0,3))
        if j%2==1:
            part("Roof tooth",(side*rng.uniform(22,35),rng.uniform(33,45),z),
                 (rng.uniform(2.0,5.1),rng.uniform(5,13),rng.uniform(2.3,5.7)),rng.choice(rock),
                 kind="Tooth",az=rng.uniform(-.25,.25))
for i in range(12):
    x=(i%3-1)*16.5+rng.uniform(-3,3)
    z=141+(i//3)*34
    part("Basalt ceiling vault",(x,rng.uniform(54,61),z),(rng.uniform(16,23),rng.uniform(8,13),rng.uniform(19,32)),
         rng.choice(rock),kind="Obsidian",ax=rng.uniform(-.25,.25),ay=rng.uniform(-.5,.5))
for j in range(14):
    x=-42+j*6.5
    top=rng.uniform(29,60)
    part("Rear lava tube wall",(x,top/2-2,rng.uniform(257,265)),(7.5,top+4,rng.uniform(8,15)),
         rng.choice(rock),kind="Column",az=math.pi/2+rng.uniform(-.18,.18))
for j in range(55):
    side=rng.choice((-1,1))
    x=side*rng.uniform(31,44)
    pos=(x,rng.uniform(-3,3.9),rng.uniform(144,254))
    part("Broken basalt at lava level",pos,(rng.uniform(1.5,6.8),rng.uniform(.8,4.8),rng.uniform(2.1,7.2)),
         rng.choice(rock),kind="Obsidian",ax=rng.uniform(-.45,.45),ay=rng.uniform(-3,3))
for j in range(22):
    x=rng.choice((-1,1))*rng.uniform(37.3,42)
    y=rng.uniform(3,21)
    z=rng.uniform(145,246)
    part("Heat gleam in joint",(x,y,z),(.12,rng.uniform(.85,3.3),.13),rng.choice(("b9270d","ff6325","d04516")),
         glow=True,az=rng.uniform(-.23,.23))
for pos in [(-34,5,160),(-35,10,184),(-35,15,202),(34,6,163),(32,9,185),(30,12,204),(-31,20,218)]:
    part("Lava bounce",pos,(.24,.24,.24),"ff6a23",fixture="light")


def prop(parent, kind, key, value):
    node=ET.SubElement(parent,kind,name=key)
    node.text=str(value)
    return node


def item(parent, kind, name, ref):
    node=ET.SubElement(parent,"Item",{"class":kind,"referent":ref})
    fields=ET.SubElement(node,"Properties")
    prop(fields,"string","Name",name)
    return node,fields


def name(node):
    return node.findtext("Properties/string[@name='Name']")


def named(ar, label):
    return next(a for a in ar.findall("Item") if name(a)==label)


def value(node,key):
    return node.find(f"Properties/*[@name='{key}']")


def angles(a,b,c):
    x,y,z=map(math.cos,(a,b,c))
    i,j,k=map(math.sin,(a,b,c))
    return (y*z+j*i*k,-y*k+j*i*z,j*x,x*k,x*z,-i,-j*z+y*i*k,j*k+y*i*z,y*x)


def xml_part(root, p, index):
    ref=f"RBXFORGE{index}"
    kind=p["kind"]
    typ="WedgePart" if kind=="Tooth" else "Part"
    node,f=item(root,typ,p["name"],ref)
    for key,val in {"Anchored":True,"CanCollide":p["solid"],"CanQuery":p["solid"],
                    "CanTouch":False,"CastShadow":p["solid"]}.items():
        prop(f,"bool",key,str(val).lower())
    if typ=="Part":
        prop(f,"token","shape",{"Block":1,"Column":2,"Obsidian":0}.get(kind,1))
    prop(f,"float","Transparency",1 if p["fixture"] in ("light","marker","span") else 0)
    prop(f,"token","Material",288 if p["glow"] else (816 if p["solid"] else 272))
    prop(f,"Color3uint8","Color3uint8",0xff000000|int(p["hex"],16))
    size=ET.SubElement(f,"Vector3",name="size")
    cframe=ET.SubElement(f,"CoordinateFrame",name="CFrame")
    x,y,z=p["pos"]
    for key,val in zip("XYZ",(-x,y,-188-z)):
        ET.SubElement(cframe,key).text=str(val)
    a=angles(p["ax"],p["ay"],p["az"])
    for key,val in zip((f"R{i}{j}" for i in range(3) for j in range(3)),(-a[0],-a[1],-a[2],a[3],a[4],a[5],-a[6],-a[7],-a[8])):
        ET.SubElement(cframe,key).text=str(round(val,8))
    dims=p["size"] if kind!="Column" else (p["size"][1],p["size"][0],p["size"][2])
    for key,val in zip("XYZ",dims):
        ET.SubElement(size,key).text=str(val)
    if isinstance(p["fixture"],tuple):
        _,f=item(node,"ProximityPrompt","Prompt",ref+"PROMPT")
        for key,text in zip(("ActionText","ObjectText"),p["fixture"]):
            prop(f,"string",key,text)
        prop(f,"float","MaxActivationDistance",4.65)
        prop(f,"float","HoldDuration",0)
        prop(f,"bool","RequiresLineOfSight","false")
    if p["fixture"]=="light":
        _,f=item(node,"PointLight","Indirect lava",ref+"LIGHT")
        color=ET.SubElement(f,"Color3",name="Color")
        for key,val in zip("RGB",(1,.30,.1)):
            ET.SubElement(color,key).text=str(val)
        prop(f,"float","Brightness",1.35)
        prop(f,"float","Range",19)
        prop(f,"bool","Shadows","false")


def source(root, label, cls, file):
    _,f=item(root,cls,label,"RBXFSource"+label)
    prop(f,"ProtectedString","Source",(HERE/file).read_text(encoding="utf-8"))
    if cls!="ModuleScript":
        prop(f,"bool","Disabled","false")


def main():
    content=BASE.read_bytes()
    assert hashlib.sha256(content).hexdigest()==SHA, "Place baseline differs"
    tree=ET.ElementTree(ET.fromstring(content))
    root=tree.getroot()
    world=next(x for x in root.findall("Item") if x.get("class")=="Workspace")
    awaken=named(world,"TheAwakening")
    for child in named(awaken,"Route").findall("Item")+named(awaken,"Guides").findall("Item"):
        old=name(child)
        if old.startswith(("Long route","Approach to the two-person lift")):
            for key,val in (("CanCollide","false"),("CanTouch","false"),("CanQuery","false"),("Transparency","1")):
                field=value(child,key)
                if field is None:
                    field=prop(child.find("Properties"),"float" if key=="Transparency" else "bool",key,val)
                field.text=val
    area,_=item(awaken,"Folder","ForgeRoutes","RBXFORGE_ROOT")
    for i,p in enumerate(parts):
        xml_part(area,p,i)
    sr=next(x for x in root.findall("Item") if x.get("class")=="ServerScriptService")
    rs=next(x for x in root.findall("Item") if x.get("class")=="ReplicatedStorage")
    st=next(x for x in root.findall("Item") if x.get("class")=="StarterPlayer")
    spc=next(x for x in st.findall("Item") if x.get("class")=="StarterPlayerScripts")
    source(rs,"ForgeRules","ModuleScript","ForgeRules.luau")
    source(rs,"ForgeCharacter","ModuleScript","ForgeCharacter.luau")
    source(sr,"ForgeServer","Script","ForgeServer.luau")
    source(spc,"ForgePresentation","LocalScript","ForgePresentation.luau")
    original=value(named(rs,"Showcase"),"Source")
    original.text=original.text.replace("local me=Players.LocalPlayer","local me=Players.LocalPlayer\nlocal ForgeCharacter=require(Rep:WaitForChild('ForgeCharacter'))")
    original.text=original.text.replace("local p=Instance.new(\"Part\")\n        p.Name=bone.key", "local p=Instance.new(\"Part\")\n        p.Name=bone.key",1)
    original.text=original.text.replace("if not equipment(b[1]) then create(rig,b,i) end",
        "if not equipment(b[1]) and b[1]~='hair' then create(rig,b,i) end")
    original.text=original.text.replace("    local function hide(p)","    ForgeCharacter.decorate(rig, create, scale)\n    local function hide(p)",1)
    start=original.text.index("    local path=rig.clips[clip or 5]")
    end=original.text.index("        if n==\"root\" then",start)
    original.text=original.text[:start]+"""    local pose, lift = ForgeCharacter.motion(rig, dt, air, v.Y, speed, clip, t)
    local base=root.CFrame*CFrame.new(0,-y+lift,0)*CFrame.Angles(0,math.pi,0)
    local result={}
    for _,bone in ipairs(rig.bones) do
        local n,j=bone.key,bone.slot
        local r=pose(n,j)
"""+original.text[end:]
    aw_ui=value(named(spc,"AwakeningPresentation"),"Source")
    aw_ui.text=aw_ui.text.replace('label(f.LongSign,"ĐƯỜNG VÒNG",1.4)','')
    tree.write(OUT,encoding="utf-8")
    assert BASE.read_bytes()==content
    (HERE/"forge-layout.json").write_text(json.dumps(parts,ensure_ascii=False,indent=2),encoding="utf-8")
    print(f"Built {OUT.name} with {len(parts)} bounded geometry entries.")


if __name__=="__main__":
    main()
