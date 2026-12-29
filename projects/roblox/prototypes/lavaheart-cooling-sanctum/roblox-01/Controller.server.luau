-- Standalone Cooling Sanctum. All gameplay decisions live in this server.
local Players = game:GetService("Players")
local Http = game:GetService("HttpService")
local RunService = game:GetService("RunService")
local RS = game:GetService("ReplicatedStorage")
local World = workspace:WaitForChild("CoolingSanctum")
local Fixtures = World:WaitForChild("Fixtures")
local Shared = RS:WaitForChild("CoolingSanctum")
local Snapshot = Shared.Snapshot
local Hint = Shared.Hint
local Rules = require(script.Parent.Rules)
local random = Random.new()
local roles = {}
local party = {}
local chars = {}
local charAttempts = {}
local deathConnections = {}
local playerConnections = {}
local state = {}
local attempt = 0
local revision = 0
local recipeIndex = random:NextInteger(1, 3)
local layout = Rules.layout(recipeIndex)
local resetting = false
local readyAt = 0
local lastPrompt = {}
local steamToken = 0
local pads = {Phase = Fixtures.PhasePad, Anchor = Fixtures.AnchorPad}
local valves = {Fixtures.ValveA, Fixtures.ValveB, Fixtures.ValveC}
local letters = {"A", "B", "C"}

Players.CharacterAutoLoads = false

local function liveRoot(player)
    local character = player and player.Character
    local humanoid = character and character:FindFirstChildOfClass("Humanoid")
    if character ~= chars[player] or charAttempts[player] ~= attempt or not humanoid or humanoid.Health <= 0 then return nil end
    return character:FindFirstChild("HumanoidRootPart")
end

local function near(player, part, range)
    local root = liveRoot(player)
    return root ~= nil and (root.Position - part.Position).Magnitude <= range
end

local function publish()
    revision += 1
    local meters = table.clone(layout.meters)
    if state.overload then meters[state.overload] = "OVERLOAD" end
    Snapshot.Value = Http:JSONEncode({
        attempt = attempt, revision = revision, pair = party.Phase ~= nil and party.Anchor ~= nil,
        scanned = state.scanned, holding = state.holding, locked = state.locked,
        confirmed = state.confirmed, states = meters, symbols = layout.symbols, steam = state.steam,
        pPhase = state.pPhase, pAnchor = state.pAnchor, result = state.result,
    })
end

local function setBridge(isOpen)
    for _, part in World.Bridge:GetChildren() do
        part.Transparency = isOpen and 0 or 1
        part.CanCollide = isOpen
        part.CanTouch = false
        part.CanQuery = isOpen
    end
end

local function setGate(isOpen)
    local panel = World.Gate.Door
    panel.CanCollide = not isOpen
    panel.CanQuery = not isOpen
    panel.Transparency = isOpen and 1 or 0
end

local function clearAttempt(newRecipe)
    attempt += 1
    steamToken += 1
    if newRecipe then recipeIndex = recipeIndex % 3 + 1 end
    layout = Rules.layout(recipeIndex)
    state = {
        scanned = false, holding = false, locked = false, confirmed = false,
        steam = 0, pPhase = false, pAnchor = false, result = "Ready",
    }
    table.clear(lastPrompt)
    setBridge(false)
    setGate(false)
    Fixtures.Scan.Prompt.ActionText = "Quét bia"
    for index, valve in valves do
        valve.Prompt.ObjectText = "Van " .. letters[index] .. " • " .. layout.symbols[index]
    end
    publish()
end

local function placeCharacter(player, generation)
    local role = roles[player]
    if not role or player.Parent ~= Players or generation ~= attempt then return end
    local char, root
    for try = 1, 2 do
        if player.Parent ~= Players or generation ~= attempt then return end
        local success = pcall(function() player:LoadCharacterAsync() end)
        if player.Parent ~= Players or generation ~= attempt then return end
        if success then
            char = player.Character
            root = char and char:WaitForChild("HumanoidRootPart", 5)
            local humanoid = char and char:FindFirstChildOfClass("Humanoid")
            if generation ~= attempt or player.Parent ~= Players then return end
            if root and humanoid and humanoid.Health > 0 and player.Character == char then break end
            root = nil
        end
        if try == 1 then task.wait(.55) end
    end
    if not root then warn("[CoolingSanctum] Character unavailable after retry", role) return end
    chars[player] = char
    charAttempts[player] = generation
    local pos = state.confirmed and (pads[role].Position + Vector3.new(0, 3.3, 2.4))
        or Vector3.new(role == "Phase" and -1.5 or 1.5, 3.3, -69)
    char:PivotTo(CFrame.lookAt(pos, pos + Vector3.zAxis))
    root.AssemblyLinearVelocity = Vector3.zero
    root.AssemblyAngularVelocity = Vector3.zero
end

local function restartPair(newRecipe)
    if resetting then return end
    resetting = true
    clearAttempt(newRecipe)
    local generation = attempt
    local remaining = 0
    for _, role in {"Phase", "Anchor"} do
        if party[role] then remaining += 1 end
    end
    if remaining == 0 then resetting = false return end
    for _, role in {"Phase", "Anchor"} do
        local player = party[role]
        if player then
            chars[player] = nil
            task.spawn(function()
                placeCharacter(player, generation)
                remaining -= 1
                if remaining == 0 and attempt == generation then resetting = false end
            end)
        end
    end
end

local function respawnConfirmed(player, character)
    if not state.confirmed or chars[player] ~= character then return end
    chars[player] = nil
    charAttempts[player] = nil
    local generation = attempt
    task.delay(1.25, function() placeCharacter(player, generation) end)
end

local function characterAdded(player, character)
    task.defer(function()
        local humanoid = character:WaitForChild("Humanoid", 8)
        if not humanoid or player.Character ~= character or not roles[player] then return end
        if deathConnections[player] then deathConnections[player]:Disconnect() end
        deathConnections[player] = humanoid.Died:Connect(function()
            if chars[player] ~= character or resetting then return end
            if state.confirmed then respawnConfirmed(player, character) else restartPair(true) end
        end)
    end)
end

local function memberAdded(player)
    if playerConnections[player] then return end
    playerConnections[player] = { player.CharacterAdded:Connect(function(character) characterAdded(player, character) end) }
    local preferred = random:NextInteger(1, 2) == 1 and "Phase" or "Anchor"
    local other = preferred == "Phase" and "Anchor" or "Phase"
    local role = (not party[preferred] and preferred) or (not party[other] and other)
    if not role then player:SetAttribute("CoolingRole", "Spectator") return end
    party[role] = player
    roles[player] = role
    player:SetAttribute("CoolingRole", role)
    if not resetting then
        -- Joining the two-player test before interaction shares the same attempt.
        publish()
        task.spawn(placeCharacter, player, attempt)
    else
        local generation = attempt
        task.spawn(function()
            while resetting and attempt == generation and player.Parent == Players do task.wait(.1) end
            if chars[player] == nil then placeCharacter(player, attempt) end
        end)
    end
end

local function canUse(player, role, fixture)
    if resetting or state.confirmed or roles[player] ~= role or party[role] ~= player then return false end
    if not party.Phase or not party.Anchor or not liveRoot(party.Phase) or not liveRoot(party.Anchor) then return false end
    if not near(player, fixture, fixture.Prompt.MaxActivationDistance) then return false end
    local now = os.clock()
    if now < (lastPrompt[player] or 0) then return false end
    lastPrompt[player] = now + .18
    return true
end

local function valveAction(player, index)
    if state.locked or not canUse(player, "Anchor", valves[index]) then return end
    if Rules.valveOK(layout, index, state.scanned, state.holding and near(party.Phase, Fixtures.Coolant, 7)) then
        steamToken += 1
        state.overload = nil
        state.locked = true
        setBridge(true)
        state.result = "Bridge locked"
        publish()
        return
    end
    local generation = attempt
    steamToken += 1
    local token = steamToken
    state.overload = index
    state.result = "Warning " .. letters[index]
    publish()
    task.delay(.48, function()
        if generation == attempt and token == steamToken then
            state.steam += 1
            state.result = "Steam " .. letters[index]
            publish()
        end
    end)
    task.delay(1.6, function()
        if generation == attempt and token == steamToken then
            state.overload = nil
            state.result = "Retry"
            publish()
        end
    end)
end

local function onPad(player, zone)
    local root = liveRoot(player)
    if not root then return false end
    local localPos = zone.CFrame:PointToObjectSpace(root.Position)
    return math.abs(localPos.X) <= 1.7 and math.abs(localPos.Z) <= 1.7 and localPos.Y > .85 and localPos.Y < 4.4
end

clearAttempt(false)
local function scan(player)
    if not canUse(player, "Phase", Fixtures.Scan) then return end
    if state.scanned then
        Hint:FireClient(party.Anchor, attempt, "Ping Phase " .. layout.clue)
        state.result = "Ping"
    else
        state.scanned = true
        Fixtures.Scan.Prompt.ActionText = "Ping ký hiệu"
        Hint:FireClient(player, attempt, "Bia Rift " .. layout.clue)
        state.result = "Scanned"
    end
    publish()
end
local function operateCoolant(player)
    if state.locked or not state.scanned or not canUse(player, "Phase", Fixtures.Coolant) then return end
    state.holding = not state.holding
    state.result = state.holding and "Coolant held" or "Coolant released"
    publish()
end
Fixtures.Scan.Prompt.Triggered:Connect(scan)
Fixtures.Coolant.Prompt.Triggered:Connect(operateCoolant)
for index, valve in valves do
    valve.Prompt.Triggered:Connect(function(player) valveAction(player, index) end)
end

Players.PlayerAdded:Connect(memberAdded)
Players.PlayerRemoving:Connect(function(player)
    local role = roles[player]
    roles[player] = nil
    chars[player] = nil
    charAttempts[player] = nil
    if deathConnections[player] then deathConnections[player]:Disconnect() deathConnections[player] = nil end
    if playerConnections[player] then
        for _, connection in playerConnections[player] do connection:Disconnect() end
        playerConnections[player] = nil
    end
    if role and party[role] == player then
        party[role] = nil
        resetting = false
        restartPair(true)
    end
end)
for _, player in Players:GetPlayers() do memberAdded(player) end

RunService.Heartbeat:Connect(function()
    local now = os.clock()
    if resetting or now < readyAt then return end
    readyAt = now + .08
    for _, player in party do
        local root = liveRoot(player)
        if root and root.Position.Y < -8 then
            if state.confirmed then
                respawnConfirmed(player, player.Character)
            else
                restartPair(true)
                return
            end
        end
    end
    local changed = false
    if state.holding and not state.locked and not near(party.Phase, Fixtures.Coolant, 7) then
        state.holding = false
        state.result = "Coolant released"
        changed = true
    end
    if state.locked and not state.confirmed then
        local phaseHere = onPad(party.Phase, pads.Phase)
        local anchorHere = onPad(party.Anchor, pads.Anchor)
        changed = changed or phaseHere ~= state.pPhase or anchorHere ~= state.pAnchor
        state.pPhase, state.pAnchor = phaseHere, anchorHere
        local sameAttempt = charAttempts[party.Phase] == attempt and charAttempts[party.Anchor] == attempt
        if Rules.canCP2(state.locked, phaseHere, anchorHere, liveRoot(party.Phase) ~= nil, liveRoot(party.Anchor) ~= nil, sameAttempt) then
            state.confirmed = true
            state.result = "CP2 confirmed"
            setGate(true)
            changed = true
        end
    end
    if changed then publish() end
end)

-- Only the QA place contains this server-only BindableFunction.
local qa = game:GetService("ServerStorage"):FindFirstChild("CoolingQAState")
if qa then
    qa.OnInvoke = function(player, action)
        if player and action then
            if action == "Scan" then scan(player) return end
            if action == "Coolant" then operateCoolant(player) return end
            for index, fixture in valves do
                if fixture.Name == action then valveAction(player, index) return end
            end
            return
        end
        local correct = 0
        for i = 1, 3 do
            if Rules.valveOK(layout, i, true, true) then correct = i end
        end
        return {phase = party.Phase, anchor = party.Anchor, channel = correct}
    end
end
