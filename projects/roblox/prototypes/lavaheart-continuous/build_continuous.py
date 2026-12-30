"""Join the two tested Volcanic Art places at the rear of the CP1 temple."""
import hashlib
import sys
from copy import deepcopy
from pathlib import Path
import xml.etree.ElementTree as E

folder = Path(__file__).resolve().parent
base = Path(sys.argv[1])
OUT = "Lavaheart-Cavern-Continuous.rbxlx"
ORIGIN_Z = -188
files = (
    ("Lavaheart-Molten-Crossing-Volcanic-Art-V3.rbxlx", "c4d6327d506b6df5b00b8fcc81a15e5317eca1e26581c1b07f4592be36d5c6da"),
    ("Lavaheart-Cooling-Awakening-Volcanic-Art-V3.rbxlx", "a648535f9eb388a8141e4ed19624a398da35e01a1e41f89730fb3e200edf0e4f"),
)

def read(file, expected):
    path = base / file
    assert hashlib.sha256(path.read_bytes()).hexdigest() == expected, file
    return E.parse(path)

def name(item):
    return item.findtext("Properties/string[@name='Name']", item.get("class"))

def child(root, name_to_find):
    return next(x for x in root.findall("Item") if name(x) == name_to_find)

def prop(parent, cls, field, value):
    E.SubElement(parent, cls, name=field).text = str(value)

def new(parent, cls, label):
    item = E.SubElement(parent, "Item", {"class":cls})
    properties = E.SubElement(item, "Properties")
    prop(properties,"string","Name",label)
    return item, properties

def source(parent, label):
    return child(parent,label).find("Properties/ProtectedString[@name='Source']")

def change(field, old, new_value):
    assert field.text.count(old)==1, old
    field.text=field.text.replace(old,new_value)

def place_part(parent, label, xyz, size, color):
    item,p = new(parent,"Part",label)
    for key,value in (("Anchored","true"),("CanCollide","true"),("CanQuery","true"),("CanTouch","false")):
        prop(p,"bool",key,value)
    prop(p,"token","Material",784)
    prop(p,"Color3uint8","Color3uint8",0xff000000 | color[0]<<16 | color[1]<<8 | color[2])
    prop(p,"float","Transparency",0)
    size_node=E.SubElement(p,"Vector3",name="size")
    for k,v in zip("XYZ",size): E.SubElement(size_node,k).text=str(v)
    cf=E.SubElement(p,"CoordinateFrame",name="CFrame")
    for k,v in zip(("X","Y","Z","R00","R01","R02","R10","R11","R12","R20","R21","R22"),(*xyz,1,0,0,0,1,0,0,0,1)):
        E.SubElement(cf,k).text=str(v)
    return item

def world_transform(model):
    # Model is authored at +Z along the route. Turn around and join its -74
    # entrance with the -114.5 rear edge of the Molten temple.
    for item in model.iter("Item"):
        for value in item.findall("Properties/CoordinateFrame"):
            if value.get("name") not in ("CFrame","WorldPivotData"):
                continue
            value.find("X").text=str(-float(value.findtext("X")))
            value.find("Z").text=str(ORIGIN_Z-float(value.findtext("Z")))
            for row in (0,2):
                for col in range(3):
                    node=value.find(f"R{row}{col}")
                    node.text=str(-float(node.text))

early, later = (read(*f) for f in files)
p1,p23=early.getroot(),later.getroot()
workspace=child(p1,"Workspace")
for name_to_copy in ("CoolingSanctum","TheAwakening"):
    model=deepcopy(child(child(p23,"Workspace"),name_to_copy))
    world_transform(model)
    workspace.append(model)
temple = child(child(workspace,"Lavaheart"),"Temple")
floor = child(temple,"Floor").find("Properties/CoordinateFrame")
floor_size = child(temple,"Floor").find("Properties/Vector3[@name='size']")
assert float(floor.findtext("Z"))-float(floor_size.findtext("Z"))/2 == -115
connection, props = new(workspace,"Model","CP1Connection")
place_part(connection,"Gate",(0,3.5,-114.45),(8.68,7,.55),(52,46,53))
place_part(connection,"LeftJamb",(-12,3.5,-114.45),(15.3,7,.65),(45,41,48))
place_part(connection,"RightJamb",(12,3.5,-114.45),(15.3,7,.65),(45,41,48))
place_part(connection,"Lintel",(0,7.2,-114.45),(8.72,.65,.78),(57,53,65))

rs, second_rs = child(p1,"ReplicatedStorage"),child(p23,"ReplicatedStorage")
rs.append(deepcopy(child(second_rs,"CoolingSanctum")))
for module in child(second_rs,"LavaheartVisualData").findall("Item"):
    child(rs,"LavaheartVisualData").append(deepcopy(module))
_, stage = new(rs,"StringValue","LavaheartStage")
prop(stage,"string","Value","Molten")
_, layout = new(rs,"ModuleScript","LavaheartLayout")
prop(layout,"ProtectedString","Source",f"""local origin = CFrame.new(0,0,{ORIGIN_Z}) * CFrame.Angles(0,math.pi,0)
return {{
    toWorld = function(point) return origin:PointToWorldSpace(point) end,
    toLocal = function(point) return origin:PointToObjectSpace(point) end,
    frame = function(frame) return origin * frame end,
}}
""")
server_storage, _ = new(p1,"ServerStorage","ServerStorage")
new(server_storage,"BindableFunction","BeginCooling")

p1_server, p23_server=child(p1,"ServerScriptService"),child(p23,"ServerScriptService")
p1_client=child(child(p1,"StarterPlayer"),"StarterPlayerScripts")
p23_client=child(child(p23,"StarterPlayer"),"StarterPlayerScripts")
for copy_name in ("CoolingController","AwakeningController"):
    p1_server.append(deepcopy(child(p23_server,copy_name)))
rule=deepcopy(child(p23_server,"Rules"))
rule.find("Properties/string[@name='Name']").text="CoolingRules"
p1_server.append(rule)
for copy_name in ("CoolingPresentation","AwakeningPresentation"):
    p1_client.append(deepcopy(child(p23_client,copy_name)))

molten=source(p1_server,"LavaheartServer")
change(molten,'local rng = Random.new()', '''local stage = ReplicatedStorage:WaitForChild("LavaheartStage")
local handoff = game:GetService("ServerStorage"):WaitForChild("BeginCooling")
local door = workspace.CP1Connection.Gate
local handedOff = false
local rng = Random.new()''')
change(molten,"local function reset(ready, newPair, reason, replay)",'''local function setCP1Door(open)
    door.CanCollide, door.CanQuery = not open, not open
    door.Transparency = open and 1 or 0
end
local function reset(ready, newPair, reason, replay)
    setCP1Door(false)''')
change(molten,"local function handle(p, action, epoch, serial, value)","local function handle(p, action, epoch, serial, value)\n    if handedOff then return end")
change(molten,"local function add(p)","local function add(p)\n    if handedOff then return end")
change(molten,"if r and connected[p] and p.Character == c then","if not handedOff and r and connected[p] and p.Character == c then")
change(molten,"local function remove(p)","local function remove(p)\n    if handedOff then return end")
change(molten,"local function tickWorld(dt)","local function tickWorld(dt)\n    if handedOff then return end")
change(molten,'''    if state.step == "won" then
        if a and (a.Position.Y < -1.4 or a.Position.Z > -46) then''','''    if state.step == "won" then
        local function inPassage(root)
            return root and math.abs(root.Position.X) < 4.1 and root.Position.Y > 0
                and root.Position.Z <= -116 and root.Position.Z >= -131
        end
        if inPassage(a) and inPassage(b) then
            local phase = slots[state.phaseSlot]
            local anchor = slots[3-state.phaseSlot]
            handedOff = true
            if handoff:Invoke(phase, anchor) then
                table.clear(connected)
                table.clear(slots)
                table.clear(queue)
                table.clear(lastAction)
                table.clear(lastPing)
                reserved = nil
                stage.Value = "Cooling"
                print("[LavaheartRoute] CP1 handoff confirmed for both roles")
                return
            end
            handedOff = false
        end
        if a and (a.Position.Y < -1.4 or a.Position.Z > -46) then''')
change(molten,'        if one then lower(1) end','        if one then lower(1) else setCP1Door(true) end')

cool=source(p1_server,"CoolingController")
change(cool,"local Rules = require(script.Parent.Rules)",'''local Rules = require(script.Parent.CoolingRules)
local route = require(RS.LavaheartLayout)
local beginCooling = game:GetService("ServerStorage"):WaitForChild("BeginCooling")
local active = false
local memberIds = {}''')
change(cool,"Players.CharacterAutoLoads = false\n","")
change(cool,"or Vector3.new(role == \"Phase\" and -1.5 or 1.5, 3.3, -69)",
       'or route.toWorld(Vector3.new(role == "Phase" and -1.5 or 1.5, 3.3, -69))')
change(cool,"CFrame.lookAt(pos, pos + Vector3.zAxis)","CFrame.lookAt(pos, pos - Vector3.zAxis)")
start=cool.text.index("local function memberAdded")
end=cool.text.index("local function canUse",start)
cool.text=cool.text[:start]+'''local function recordMember(player, role)
    party[role], roles[player] = player, role
    player:SetAttribute("CoolingRole", role)
    playerConnections[player] = {player.CharacterAdded:Connect(function(character)
        characterAdded(player, character)
    end)}
end

beginCooling.OnInvoke = function(phase, anchor)
    if active or phase == anchor or phase.Parent ~= Players or anchor.Parent ~= Players then return false end
    for _, player in {phase, anchor} do
        local ch = player.Character
        local hum = ch and ch:FindFirstChildOfClass("Humanoid")
        if not hum or hum.Health <= 0 or not ch:FindFirstChild("HumanoidRootPart") then return false end
    end
    active = true
    Players.CharacterAutoLoads = false
    for role, player in {Phase = phase, Anchor = anchor} do
        memberIds[player.UserId] = role
        recordMember(player, role)
        chars[player], charAttempts[player] = player.Character, attempt
        characterAdded(player, player.Character)
    end
    publish()
    return true
end

local function memberAdded(player)
    if not active or playerConnections[player] then return end
    local role = memberIds[player.UserId]
    if not role or party[role] then
        player:SetAttribute("CoolingRole", "Spectator")
        return
    end
    recordMember(player, role)
    restartPair(false)
end

'''+cool.text[end:]

awak=source(p1_server,"AwakeningController")
change(awak,'local low = track.Position','''local route = require(game.ReplicatedStorage.LavaheartLayout)
local deckRotation = deck.CFrame.Rotation
local low = track.Position''')
change(awak,'deck.CFrame = CFrame.new(low)','deck.CFrame = CFrame.new(low) * deckRotation')
change(awak,'deck.CFrame = CFrame.new(at)','deck.CFrame = CFrame.new(at) * deckRotation')
change(awak,'(seats.Phase.torso.Position.Z >= 128 or seats.Anchor.torso.Position.Z >= 128)',
       '(route.toLocal(seats.Phase.torso.Position).Z >= 128 or route.toLocal(seats.Anchor.torso.Position).Z >= 128)')
change(awak,'local v=seat.torso.Position','local v=route.toLocal(seat.torso.Position)')

ui1=source(p1_client,"Lavaheart")
change(ui1,'local panel = make("Frame",gui,', '''local stage = ReplicatedStorage:WaitForChild("LavaheartStage")
stage.Changed:Connect(function()
    gui.Enabled = stage.Value == "Molten"
end)
local panel = make("Frame",gui,''')
change(ui1,'elseif done then status = "CP1 • Chơi lại sẽ bốc thăm vai mới.  "..s.votes.."/2"',
       'elseif done then status = "CP1 đã xác nhận. Cả hai đi qua cửa sau để vào Cooling Sanctum."')
change(ui1,'replay.Visible = done and not waiting','replay.Visible = false')
change(ui1,'local function receive(kind, data, value)','local function receive(kind, data, value)\n    if stage.Value ~= "Molten" then return end')
ui2=source(p1_client,"CoolingPresentation")
change(ui2,'screen.ResetOnSpawn = false','''screen.ResetOnSpawn = false
local stage = RS:WaitForChild("LavaheartStage")
local function showCooling()
    screen.Enabled = stage.Value == "Cooling"
end
stage.Changed:Connect(showCooling)
showCooling()''')
ui3=source(p1_client,"AwakeningPresentation")
change(ui3,'local p=Players.LocalPlayer','local p=Players.LocalPlayer\nlocal route=require(game.ReplicatedStorage.LavaheartLayout)')
change(ui3,'root.Position.Z>=112','route.toLocal(root.Position).Z>=112')

art=source(p1_server,"VolcanicArt")
change(art,"local cooling = ReplicatedStorage:FindFirstChild","local route = require(ReplicatedStorage.LavaheartLayout)\nlocal cooling = ReplicatedStorage:FindFirstChild")
change(art,'            if onMesh then','''            if stride == 4 or profile.name == "SanctumSeepage" or profile.follow then
                part.CFrame = route.frame(part.CFrame)
            end
            if onMesh then''')
lights=source(p1_client,"VolcanicPresentation")
change(lights,'local player = Players.LocalPlayer','''local player = Players.LocalPlayer
local stage = game.ReplicatedStorage.LavaheartStage
local route = require(game.ReplicatedStorage.LavaheartLayout)''')
change(lights,"addGrade()\nif molten then","addGrade()\ndo")
change(lights,'else\n    glow(Vector3.new(0, 4, -52)', '''end
do
    local function glow(point, color, strength, range)
        return glowOnRoute(route.toWorld(point), color, strength, range)
    end
    glow(Vector3.new(0, 4, -52)''')
change(lights,"local warm =", "local glowOnRoute = glow\nlocal warm =")
change(lights,'local art = workspace:WaitForChild("VolcanicArt")','''local function showStage()
    if stage.Value == "Cooling" then
        Lighting.ClockTime = 19.45
        Lighting.Brightness = 2.35
        Lighting.Ambient = Color3.fromRGB(105, 95, 111)
        Lighting.OutdoorAmbient = Color3.fromRGB(131, 132, 154)
        Lighting.ExposureCompensation = -.16
    end
end
stage.Changed:Connect(showStage)
showStage()

local art = workspace:WaitForChild("VolcanicArt")''')

result=folder/OUT
early.write(result,encoding="utf-8",xml_declaration=True)
print(OUT,hashlib.sha256(result.read_bytes()).hexdigest())
