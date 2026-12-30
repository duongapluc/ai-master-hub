"""Produce two local playable visual passes from checksum-verified Hub places."""
from pathlib import Path
import hashlib
import json
import sys
import xml.etree.ElementTree as ET

directory = Path(__file__).resolve().parent
prototypes = Path(sys.argv[1])
profiles = (
    ("Lavaheart-Molten-Crossing-Volcanic-Art-V3.rbxlx", "lavaheart-p1/playtest-03/Lavaheart-P1-03.rbxlx",
     "8bc718afa58df2def166dae8002aba2e37753fad56b7133d3c7fea085fca47f4", ("molten",)),
    ("Lavaheart-Cooling-Awakening-Volcanic-Art-V3.rbxlx",
     "lavaheart-awakening/roblox-02-docking/Lavaheart-CP2-The-Awakening-Docking-R2.rbxlx",
     "c7fb032f93e6741a1aa9ee585f154e21bde44d6ad962d2653b8aef01536c7c25", ("cooling", "awakening")),
)

def named(node, name):
    return next(c for c in node.findall("Item") if c.findtext("Properties/string[@name='Name']", c.get("class")) == name)

def item(parent, cls, name, source=None):
    node = ET.SubElement(parent, "Item", {"class": cls})
    properties = ET.SubElement(node, "Properties")
    ET.SubElement(properties, "string", {"name": "Name"}).text = name
    if source is not None:
        ET.SubElement(properties, "ProtectedString", {"name": "Source"}).text = source
    return node

def fingerprint(root):
    hashes = {}
    for top in root.findall("Item"):
        name = top.findtext("Properties/string[@name='Name']", top.get("class"))
        if name == "Workspace":
            hashes[name] = ET.tostring(top)
        if name == "ServerScriptService":
            hashes[name] = [ET.tostring(c) for c in top.findall("Item")
                            if c.findtext("Properties/string[@name='Name']") != "VolcanicArt"]
    return hashes

for output, base, expected, trials in profiles:
    input_file = prototypes / base
    assert hashlib.sha256(input_file.read_bytes()).hexdigest() == expected, base
    tree = ET.parse(input_file)
    root = tree.getroot()
    before = fingerprint(root)
    data = item(named(root, "ReplicatedStorage"), "Folder", "LavaheartVisualData")
    starter = named(named(root, "StarterPlayer"), "StarterPlayerScripts")
    item(starter, "LocalScript", "VolcanicPresentation", (directory / "VolcanicPresentation.client.luau").read_text(encoding="utf-8"))
    item(named(root, "ServerScriptService"), "Script", "VolcanicArt", (directory / "VolcanicArt.server.luau").read_text(encoding="utf-8"))
    if "cooling" in trials:
        source_field = named(starter, "CoolingPresentation").find("Properties/ProtectedString[@name='Source']")
        marker = 'local art = Instance.new("Folder")'
        assert source_field.text.count(marker) == 1
        prefix, _ = source_field.text.split(marker, 1)
        prefix = prefix.replace('local AssetService = game:GetService("AssetService")\n', "")
        source_field.text = prefix + '''local art = root:WaitForChild("BlenderArtLocal")
while art:GetAttribute("Loaded") == nil do
    art:GetAttributeChangedSignal("Loaded"):Wait()
end
player:SetAttribute("CoolingArtLoaded", art:GetAttribute("Loaded"))
player:SetAttribute("CoolingArtExpected", art:GetAttribute("Expected"))
player:SetAttribute("CoolingArtTriangles", art:GetAttribute("Triangles"))
'''
    batches = [b for trial in trials for b in json.loads((directory / ("manifest-" + trial + ".json")).read_text(encoding="utf-8"))]
    for batch in batches:
        name = batch["name"]
        item(data, "ModuleScript", name, (directory / (name + ".luau")).read_text(encoding="utf-8"))
    assert before == fingerprint(root), output
    path = directory / output
    tree.write(path, encoding="utf-8", xml_declaration=True)
    assert fingerprint(ET.parse(path).getroot()) == before, output
    print(output, len(batches), sum(b["triangles"] for b in batches), hashlib.sha256(path.read_bytes()).hexdigest())
