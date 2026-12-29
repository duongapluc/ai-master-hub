-- This scenario uses two real local test clients. Their test input still passes
-- through the production ProximityPrompts and distance/role checks.
local Players = game:GetService("Players")
local Http = game:GetService("HttpService")
local RS = game:GetService("ReplicatedStorage")
local shared = RS:WaitForChild("CoolingSanctum")
local world = workspace:WaitForChild("CoolingSanctum")
local remote = shared:WaitForChild("QA")
local state = game:GetService("ServerStorage"):WaitForChild("CoolingQAState")
local received, metrics, visuals, hints = {}, {}, {}, {}
local expected = require(game:GetService("ServerStorage").CoolingQAArtSpec)
remote.OnServerEvent:Connect(function(player, event, key, a, b, c, x, y)
    if event == "UseFixture" and type(key) == "string" then
        state:Invoke(player, key)
    elseif event == "Ready" then
        if type(key) == "number" and type(a) == "number" and type(b) == "number" and type(c) == "number" then
            received[player] = {mesh = key, safe = a, expected = b, triangles = c}
        end
    elseif event == "Hint" and type(key) == "string" and type(a) == "boolean" then
        hints[key] = hints[key] or {}
        hints[key][player] = {seen = a}
    elseif event == "Frame" and type(key) == "string" and type(a) == "number" and type(b) == "number" and b > 0
        and type(c) == "number" and type(x) == "number" and type(y) == "number" then
        metrics[key] = metrics[key] or {}
        metrics[key][player] = {n = a, seconds = b, p95 = c, width = x, height = y}
        if key == "CP2Active" and a > 0 and b >= 4.9 then
            local role = player:GetAttribute("CoolingRole") or "Unknown"
            print(("[COOLQA] FPS,%s,%s,%d,%.4f,%.2f,%.2f,%d,%d"):format(key, role, a,b,a/b,c*1000,x,y))
        end
    elseif event == "Visual" and type(key) == "string" and type(a) == "number" and type(b) == "number" and type(c) == "number" then
        visuals[key] = visuals[key] or {}
        visuals[key][player] = Color3.new(a, b, c)
    end
end)

local function log(text)
    print("[COOLQA] " .. text)
end
local function waitFor(label, limit, predicate)
    local deadline = os.clock() + limit
    repeat
        local result = predicate()
        if result then return result end
        task.wait(.06)
    until os.clock() > deadline
    error("Timeout " .. label)
end
local function snap()
    if shared.Snapshot.Value == "" then return {} end
    return Http:JSONDecode(shared.Snapshot.Value)
end
local function place(player, x, z, y)
    local char = player.Character
    assert(char and char:FindFirstChild("HumanoidRootPart"), "missing QA character")
    local position = Vector3.new(x, y or 3.15, z)
    local root = char.HumanoidRootPart
    char:PivotTo(CFrame.lookAt(position, position + Vector3.zAxis))
    root.AssemblyLinearVelocity = Vector3.zero
    root.AssemblyAngularVelocity = Vector3.zero
end
local function press(player, name, x, z)
    place(player, x, z)
    task.wait(.45)
    remote:FireClient(player, "Prompt", name)
end
local function nearSpawn(player)
    local character = player.Character
    local hrp = character and character:FindFirstChild("HumanoidRootPart")
    return hrp and hrp.Position.Z < -65 and hrp.Position.Y > 1.5
end
local function rays(expect, include)
    local params = RaycastParams.new()
    params.FilterType = Enum.RaycastFilterType.Include
    params.FilterDescendantsInstances = {include}
    for _, z in {67,71,75,79,83} do
        local hit = workspace:Raycast(Vector3.new(0,8,z), Vector3.new(0,-12,0), params)
        assert((hit ~= nil) == expect, "Bridge ray mismatch at " .. z)
    end
end

local function run()
    log("RULES " .. require(script.Parent.RulesSpec))
    waitFor("two clients and mesh reports", 85, function()
        local pair = Players:GetPlayers()
        return #pair == 2 and received[pair[1]] and received[pair[2]]
    end)
    local pair = state:Invoke()
    local phase, anchor = pair.phase, pair.anchor
    assert(phase and anchor and phase ~= anchor and #Players:GetPlayers() == 2)
    local seats = {Phase = phase, Anchor = anchor}
    log("CONNECTED exactly=2")
    for role, plr in seats do
        local row = received[plr]
        log(("ART,%s,%d,%d,%d,%d"):format(role,row.mesh,row.safe,row.expected,row.triangles))
        assert(row.expected == expected.batches and row.mesh == expected.batches and row.safe == row.mesh
            and row.triangles == expected.triangles, "art batch missing or has collision on " .. role)
    end
    local function startFrames(marker)
        remote:FireClient(phase, "Frame", marker)
        remote:FireClient(anchor, "Frame", marker)
    end
    local function finishFrames(marker)
        local ok = pcall(waitFor, marker .. " metrics", 12, function()
            local result = metrics[marker]
            return result and result[phase] and result[anchor]
        end)
        if not ok then log("METRICS INCOMPLETE " .. marker) end
        for role, player in seats do
            local row = metrics[marker] and metrics[marker][player]
            if row and row.n > 0 and row.seconds >= 4.9 then
                log(("FPS,%s,%s,%d,%.4f,%.2f,%.2f,%d,%d"):format(marker,role,row.n,row.seconds,
                    row.n/row.seconds,row.p95*1000,row.width,row.height))
            else
                log("METRICS NO FRAMES " .. marker .. " " .. role)
            end
        end
    end
    startFrames("Corridor")
    rays(false, world.Bridge)
    assert(world.Gate.Door.CanCollide and not snap().confirmed)
    finishFrames("Corridor")
    log("PASS bridge dry-collider 0 of 5 before locks and CP2 gate blocks")

    local old = snap().attempt
    place(phase, -2, 74, -11)
    place(anchor, 2, 74, -11)
    waitFor("single team reset at CP1", 15, function()
        return snap().attempt == old + 1 and nearSpawn(phase) and nearSpawn(anchor)
    end)
    task.wait(.5)
    assert(snap().attempt == old + 1 and phase:GetAttribute("CoolingRole") == "Phase"
        and anchor:GetAttribute("CoolingRole") == "Anchor")
    log("PASS concurrent pre-CP2 fall gives one reset and both return to CP1 with roles retained")

    local function expectHint(marker, expectAnchor)
        remote:FireClient(phase,"Hint",marker)
        remote:FireClient(anchor,"Hint",marker)
        local result = waitFor(marker,4,function()
            local set = hints[marker]
            return set and set[phase] and set[anchor] and set
        end)
        assert(result[phase].seen and result[anchor].seen == expectAnchor, "hint privacy/ping mismatch")
    end
    press(phase,"Scan",-15.8,19.0)
    waitFor("Phase scanned",5,function() return snap().scanned end)
    expectHint("Scan private", false)
    press(phase,"Scan",-15.8,19.0)
    waitFor("Phase ping",5,function() return snap().result=="Ping" end)
    expectHint("Ping received", true)
    log("PASS clue visible to Phase only until intentional ping")
    press(phase,"Coolant",-13.4,51.5)
    waitFor("Phase holding",5,function() return snap().holding end)
    local correct = state:Invoke().channel
    assert(correct >= 1 and correct <= 3)
    local wrong = correct % 3 + 1
    local keys = {"ValveA","ValveB","ValveC"}
    local z = {18.9,30.2,41.3}
    startFrames("Overload")
    press(anchor,keys[wrong],14.6,z[wrong])
    waitFor("red overload",4,function() return snap().states[wrong]=="OVERLOAD" end)
    remote:FireClient(phase,"Visual","Overload")
    remote:FireClient(anchor,"Visual","Overload")
    waitFor("steam after warning",3,function() return snap().steam == 1 end)
    local seen = waitFor("visible gate state",3,function()
        local v = visuals.Overload
        return v and v[phase] and v[anchor] and v
    end)
    for _, p in seats do
        assert(seen[p].R > .95 and seen[p].G < .25, "gate red missing on one client")
    end
    finishFrames("Overload")
    assert(not snap().locked and snap().attempt == old+1)
    log("PASS wrong valve warns red on both clients then vents and retries in place")
    place(anchor,14.6,z[correct])
    task.wait(.45)
    remote:FireClient(anchor,"Solve")
    waitFor("bridge locked after correct collaboration",5,function() return snap().locked end)
    rays(true, world.Bridge)
    for _, part in world.Bridge:GetChildren() do assert(part.CanCollide and part.CanQuery) end
    log("PASS correct valve with Phase near coolant opens five real bridge colliders")

    place(phase,-1.5,62)
    place(anchor,1.5,62)
    task.wait(.45)
    -- Walk with each local Humanoid across the newly collidable bridge.
    remote:FireClient(phase,"Move",Vector3.new(-1.5,3,89))
    remote:FireClient(anchor,"Move",Vector3.new(1.5,3,89))
    waitFor("both characters physically cross bridge",8,function()
        local a,b=phase.Character.HumanoidRootPart.Position,anchor.Character.HumanoidRootPart.Position
        return a.Z > 86 and b.Z > 86 and a.Y > 1.5 and b.Y > 1.5
    end)
    log("PASS two real characters cross with bridge collision")
    place(phase,-2.8,96)
    waitFor("Phase pad occupied",4,function() return snap().pPhase end)
    assert(not snap().confirmed and world.Gate.Door.CanCollide)
    place(phase,-2.8,92)
    waitFor("Phase departure clears pad",4,function() return not snap().pPhase end)
    place(anchor,2.8,96)
    waitFor("Anchor pad occupied",4,function() return snap().pAnchor end)
    assert(not snap().confirmed and world.Gate.Door.CanCollide)
    log("PASS Phase then Anchor with no overlap does not confirm CP2")
    place(phase,-2.8,96)
    waitFor("CP2 confirmed",4,function() return snap().confirmed end)
    assert(not world.Gate.Door.CanCollide and not world.Gate.Door.CanQuery)
    log("PASS simultaneous live pair confirms CP2 and releases gate")
    startFrames("CP2")
    finishFrames("CP2")
    local previousCharacter = phase.Character
    place(phase, 1, 77, -11)
    waitFor("respawn at confirmed checkpoint",12,function()
        local char = phase.Character
        local root = char and char:FindFirstChild("HumanoidRootPart")
        return char ~= previousCharacter and root and root.Position.Z > 94 and root.Position.Z < 103
    end)
    assert(snap().confirmed and snap().attempt == old+1)
    log("PASS respawn at CP2 after confirmation")
    log("COMPLETE two-client gameplay QA; press K in each focused client for the CP2Active measurement")
end
task.spawn(function()
    local ok, message = xpcall(run, debug.traceback)
    if not ok then warn("[COOLQA] FAIL " .. tostring(message)) end
end)
