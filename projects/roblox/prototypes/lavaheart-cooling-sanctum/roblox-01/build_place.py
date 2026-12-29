
"""Package a clean, local Roblox place and a separate QA copy."""
from pathlib import Path
import argparse
import math
import json
import xml.etree.ElementTree as ET

HERE = Path(__file__).parent
arg = argparse.ArgumentParser()
arg.add_argument("--red-rules", action="store_true", help="Generate deliberately failing QA fixture")
opt = arg.parse_args()

def node(parent, kind, name, value):
    result = ET.SubElement(parent, kind, name=name)
    result.text = str(value)
    return result

def item(parent, kind, name):
    p = ET.SubElement(ET.SubElement(parent, "Item", {"class": kind}), "Properties")
    node(p, "string", "Name", name)
    return p

def group(parent, kind, name):
    p = ET.SubElement(parent, "Item", {"class": kind})
    node(ET.SubElement(p, "Properties"), "string", "Name", name)
    return p

def vector(parent, name, size, tag="Vector3"):
    p = ET.SubElement(parent, tag, name=name)
    for key, v in zip("XYZ", size):
        ET.SubElement(p, key).text = str(v)

def color(parent, key, rgb):
    p = ET.SubElement(parent, "Color3", name=key)
    for c, v in zip("RGB", rgb):
        ET.SubElement(p, c).text = str(v / 255)

def boolprop(parent, key, value):
    node(parent, "bool", key, str(value).lower())

def part(parent, name, xyz, size, rgb, *, collide=True, alpha=0, neon=False, yaw=0, light=None, prompt=None):
    obj = group(parent, "Part", name)
    p = obj[0]
    boolprop(p, "Anchored", True)
    boolprop(p, "CanCollide", collide)
    boolprop(p, "CanTouch", False)
    boolprop(p, "CanQuery", collide)
    boolprop(p, "CastShadow", False)
    node(p, "float", "Transparency", alpha)
    node(p, "token", "Material", 288 if neon else 784)
    vector(p, "size", size)
    cf = ET.SubElement(p, "CoordinateFrame", name="CFrame")
    co, si = math.cos(yaw), math.sin(yaw)
    for key, v in zip(("X","Y","Z","R00","R01","R02","R10","R11","R12","R20","R21","R22"),
                      (*xyz,co,0,si,0,1,0,-si,0,co)):
        ET.SubElement(cf, key).text = str(v)
    node(p, "Color3uint8", "Color3uint8", 0xff000000 | rgb[0] << 16 | rgb[1] << 8 | rgb[2])
    if light:
        q = item(obj, "PointLight", "PointLight")
        color(q, "Color", rgb)
        node(q, "float", "Brightness", light[0])
        node(q, "float", "Range", light[1])
        boolprop(q, "Shadows", False)
    if prompt:
        q = item(obj, "ProximityPrompt", "Prompt")
        node(q, "string", "ActionText", prompt)
        node(q, "string", "ObjectText", name)
        node(q, "float", "HoldDuration", .14)
        node(q, "float", "MaxActivationDistance", 6.5)
        boolprop(q, "RequiresLineOfSight", False)
        boolprop(q, "ClickablePrompt", True)
    return obj

def script(parent, kind, name, filename, source=None):
    p = item(parent, kind, name)
    node(p, "ProtectedString", "Source", (HERE / filename).read_text(encoding="utf-8") if source is None else source)

def build(qa):
    root = ET.Element("roblox", {"version":"4"})
    ET.SubElement(root, "External").text = "null"
    ET.SubElement(root, "External").text = "nil"
    world = group(group(root, "Workspace", "Workspace"), "Model", "CoolingSanctum")
    lights = item(root, "Lighting", "Lighting")
    color(lights, "Ambient", (96, 95, 111))
    color(lights, "OutdoorAmbient", (104, 100, 113))
    node(lights, "float", "Brightness", 1.65)
    node(lights, "token", "Technology", 1)
    collision = group(world, "Folder", "Colliders")
    fixtures = group(world, "Folder", "Fixtures")
    bridge = group(world, "Folder", "Bridge")
    gate = group(world, "Folder", "Gate")
    fx = group(world, "Folder", "FX")
    basalt, basalt2, lava = (40,37,39), (54,48,49), (255,90,31)
    cyan, teal, amber = (127,231,255), (42,127,143), (255,179,71)
    def deck(name, left, right, begin, end):
        part(collision, name, ((left+right)/2,-.85,(begin+end)/2), (right-left,1.7,end-begin), basalt)
    deck("CP1Passage", -4.35, 4.35, -74, 0)
    deck("Entrance", -24, 24, 0, 14)
    deck("PhaseGallery", -24, -6, 14, 48)
    deck("AnchorGallery", 6, 24, 14, 48)
    deck("Confluence", -24, 24, 48, 65)
    deck("CP2Terrace", -24, 24, 85, 110)
    deck("CrystalGrotto", 24, 43, 19, 41)
    for side in (-1, 1):
        part(collision, f"CP1Wall{side}", (side*4.52,3.5,-37), (.34,7,74), basalt, alpha=1)
        part(collision, f"ChamberWall{side}", (side*24.3,4,56), (.6,8,112), basalt, alpha=1) if side == -1 else None
    for z, depth in ((9.5,19),(30.5,9),(76,70)):
        part(collision, f"EastWall{z}", (24.3,4,z), (.6,8,depth), basalt, alpha=1)
    part(collision, "GrottoOuter", (43.3,4,30), (.6,8,22), basalt, alpha=1)
    for z in (18.7,41.3):
        part(collision, f"GrottoEnd{z}", (33.5,4,z), (19,8,.6), basalt, alpha=1)
    for x in (-15,15):
        part(collision, f"GateWall{x}", (x,4,109.3), (18,8,.65), basalt, alpha=1)
    part(collision, "PreviewEnd", (0,3,110.5), (48,6,.7), basalt, alpha=1)

    for i, z in enumerate((67,71,75,79,83), 1):
        part(bridge, f"Basalt{i}", (0,-.31,z), (8.4,.7,4.02), basalt2, collide=False, alpha=1)
    part(gate, "Door", (0,3.6,109.1), (12.0,7.2,.64), basalt2)
    part(fx, "Lava", (0,-3.55,75), (47,.12,22), lava, collide=False, neon=True)
    part(fx, "GateCrown", (0,7.4,108.52), (9,.25,.26), cyan, collide=False, neon=True, light=(1.3,16))
    part(fx, "SteamVent", (20,1.15,48.2), (1,.4,1), basalt2, collide=False)
    for n,z in enumerate((-57,-13),1):
        part(fx, f"GuideBroken{n}", (3.85,3.8,z), (.22,.3,.22), lava, collide=False, neon=True, light=(.55,7))
    for role, x, rgb in (("Phase",-2.8,cyan),("Anchor",2.8,amber)):
        part(fixtures, role+"Pad", (x,.18,96), (3.5,.13,3.5), rgb, collide=False, neon=True)
    part(fixtures, "Scan", (-15.8,2,19.7), (.55,1.0,.65), teal, collide=False, neon=True, prompt="Quét bia")
    part(fixtures, "Coolant", (-13.4,2.25,51.7), (.55,.8,.55), cyan, collide=False, neon=True, prompt="Vận hành cần nước")
    for name, z in zip("ABC", (20.1,31.4,42.5)):
        part(fixtures, "Valve"+name, (14.6,2.2,z-1.2), (.45,.7,.45), basalt2, collide=False,
             alpha=.55, prompt="Xác nhận van")
        part(fx, "Valve"+name+"Signal", (15.15,3.7,z), (.4,.28,.4), cyan, collide=False, neon=True, light=(.65,7))
    for i, z in enumerate((-65,-55,-45,-35,-25,-15,-5,8,52,58,63,88,94,102),1):
        rgb = tuple(round(a+(b-a)*min(1,(i-1)/10)) for a,b in zip(lava,cyan))
        width = 3.35 if z < 0 else (3.8 if 85 < z else 5.2)
        for side in (-1,1):
            x=side*width
            for k in (-1,1):
                part(fx, f"Guide{i}_{side}_{k}", (x+k*.29,.09,z-.2), (.13,.06,.78), rgb,
                     collide=False, neon=True, yaw=-k*.68)
        if i%3==1:
            part(fx, f"GuideLight{i}", (0,4.7,z), (.15,.15,.15), rgb, collide=False, alpha=1, light=(.6,12))

    shared = group(group(root, "ReplicatedStorage", "ReplicatedStorage"), "Folder", "CoolingSanctum")
    item(shared, "StringValue", "Snapshot")
    item(shared, "RemoteEvent", "Hint")
    art = group(shared, "Folder", "ArtData")
    for file in sorted((HERE / "art").glob("*.luau")):
        script(art, "ModuleScript", file.stem, file)
    servers = group(root, "ServerScriptService", "ServerScriptService")
    script(servers, "ModuleScript", "Rules", "Rules.luau",
           source="return {layout=function() return nil end, valveOK=function() return false end, canCP2=function() return false end}" if opt.red_rules else None)
    script(servers, "Script", "CoolingController", "Controller.server.luau")
    starter = group(group(root, "StarterPlayer", "StarterPlayer"), "StarterPlayerScripts", "StarterPlayerScripts")
    script(starter, "LocalScript", "CoolingPresentation", "Presentation.client.luau")
    if qa:
        storage = group(root, "ServerStorage", "ServerStorage")
        item(storage, "BindableFunction", "CoolingQAState")
        manifest = json.loads((HERE / "art-manifest.json").read_text(encoding="utf-8"))
        script(storage, "ModuleScript", "CoolingQAArtSpec", None,
            source=f'return {{batches={len(manifest["batches"])},triangles={manifest["triangles"]}}}')
        item(shared, "RemoteEvent", "QA")
        script(servers, "ModuleScript", "RulesSpec", "RulesSpec.luau")
        script(servers, "Script", "CoolingQAServer", "QA.server.luau")
        script(starter, "LocalScript", "CoolingQAClient", "QA.client.luau")
    name = "Cooling-Sanctum-P2-Studio-QA-R3.rbxlx" if qa else "Cooling-Sanctum-P2-Studio.rbxlx"
    if opt.red_rules:
        name = "Cooling-Sanctum-RED-QA.rbxlx"
    path = HERE / name
    ET.ElementTree(root).write(path, encoding="utf-8", xml_declaration=True)
    print(path.name, path.stat().st_size)

if not opt.red_rules:
    build(False)
build(True)
