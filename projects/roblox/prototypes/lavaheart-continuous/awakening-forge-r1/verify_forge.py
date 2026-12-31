"""Verify the route dimensions and that the baseline services are unchanged."""
from pathlib import Path
import json
import math
import xml.etree.ElementTree as ET
from build_forge import BASE, OUT, HERE, SHA, hashlib

def prop(obj,key):
    return obj.find(f"Properties/*[@name='{key}']").text

base=ET.parse(BASE)
forge=ET.parse(OUT)
assert hashlib.sha256(BASE.read_bytes()).hexdigest()==SHA
keep=("LavaheartServer","CoolingController","AwakeningController","LavaheartLayout",
      "Rules","CoolingRules","VolcanicArt","VolcanicPresentation","MoltenRiver","AwakeningLavaSkin")
def scripts(tree):
    return {prop(x,"Name"):prop(x,"Source") for x in tree.iter("Item")
            if x.get("class") in ("Script","LocalScript","ModuleScript")}
a,b=scripts(base),scripts(forge)
for src in keep:
    assert a[src]==b[src],src
assert "ForgeCharacter.motion" in b["Showcase"] and "b[1]~='hair'" in b["Showcase"]
parts=json.loads((HERE/"forge-layout.json").read_text(encoding="utf-8"))
by={p["name"]:p for p in parts}
bays=[p for p in parts if p["name"].startswith("Bay ") and p["name"].endswith(" landing")]
assert len(bays)==4
assert all(p["pos"][0]<-30.9 and p["size"][0]>=5 for p in bays)
assert all(by[k]["solid"] for k in ("West entry ledge","Rock run","West reunion","Forge dock link","ShutterA","ShutterB"))
intervals=[b["pos"][2]-a["pos"][2] for a,b in zip(bays,bays[1:])]
assert min(intervals)==max(intervals)==11
reachable=2*math.hypot(11/2,5.05)/16
assert reachable<1.0
print("Base SHA and 10 scripts preserved. Route has 4 recesses at 11 studs apart.")
print(f"Estimated bay-to-bay run at 16 studs/s is {reachable:.2f} s before turning and latency.")
print("Forge shutters and supports are in the intended static collider set.")
