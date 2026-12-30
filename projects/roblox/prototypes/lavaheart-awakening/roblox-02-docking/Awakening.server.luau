-- The Awakening owns the route after CP2; Cooling remains the checkpoint owner.
local Players = game:GetService("Players")
local Http = game:GetService("HttpService")
local Tween = game:GetService("TweenService")
local root = workspace:WaitForChild("TheAwakening")
local snapshot = game.ReplicatedStorage:WaitForChild("CoolingSanctum"):WaitForChild("Snapshot")
local fixtures, deck, track = root.Fixtures, root.LiftDeck, root.TrackBase
local gate, lava, warning = root.ExitGate, root.Lava, root.Warning
local low = track.Position
local high = root.UpperLanding.Position
local displacement = high - low
local axis = displacement.Unit
local up = (Vector3.yAxis - axis * axis:Dot(Vector3.yAxis)).Unit
local rail = Instance.new("PrismaticConstraint")
local function attachment(part, direction)
    local mount = Instance.new("Attachment")
    -- Build both axes together so the rail locks the cabin in its level pose.
    mount.CFrame = part.CFrame:ToObjectSpace(CFrame.fromMatrix(part.Position, direction, up))
    mount.Parent = part
    return mount
end
rail.Attachment0 = attachment(track, axis)
rail.Attachment1 = attachment(deck, axis)
rail.ActuatorType = Enum.ActuatorType.Servo
rail.LimitsEnabled = true
rail.LowerLimit = 0
rail.UpperLimit = displacement.Magnitude
rail.Speed = 6
rail.ServoMaxForce = 180000
rail.TargetPosition = 0
rail.Parent = track
deck.Anchored = false
if deck:CanSetNetworkOwnership() then deck:SetNetworkOwner(nil) end

local enabled, attempt = false, nil
local trip, direction, dock = 0, nil, "Lower"
local finished, arrival, wave, lavaTween = false, nil, nil, nil
local activePrompts = {fixtures.Route.Prompt, deck.Launch.Prompt, fixtures.CallLower.Prompt, fixtures.CallUpper.Prompt}
local lowLava = lava.Position
local function publishLift(label)
    root:SetAttribute("LiftState", label)
end

local function currentParty()
    local members = {}
    if #Players:GetPlayers() ~= 2 then return members end
    for _, p in Players:GetPlayers() do
        local role = p:GetAttribute("CoolingRole")
        local char = p.Character
        local h = char and char:FindFirstChildOfClass("Humanoid")
        local torso = char and char:FindFirstChild("HumanoidRootPart")
        if (role == "Phase" or role == "Anchor") and h and h.Health > 0 and torso then
            members[role] = {player = p, torso = torso, humanoid = h}
        end
    end
    return members
end
local function over(part, member, gap)
    if not member then return false end
    local point = part.CFrame:PointToObjectSpace(member.torso.Position)
    return math.abs(point.X) <= part.Size.X/2 and math.abs(point.Z) <= part.Size.Z/2
        and point.Y > part.Size.Y/2 + .5 and point.Y < part.Size.Y/2 + gap
end
local function closeEnough(p, part, prompt)
    local seats = currentParty()
    local role = p:GetAttribute("CoolingRole")
    local seat = seats[role]
    return enabled and seats.Phase and seats.Anchor and seat and seat.player == p
        and (seat.torso.Position - (part:IsA("Attachment") and part.WorldPosition or part.Position)).Magnitude <= prompt.MaxActivationDistance
end

local function reset()
    trip += 1
    direction, dock = nil, "Lower"
    rail.TargetPosition = 0
    deck.CFrame = CFrame.new(low)
    deck.AssemblyLinearVelocity = Vector3.zero
    deck.AssemblyAngularVelocity = Vector3.zero
    publishLift("Lower")
    if lavaTween then lavaTween:Cancel() end
    lava.Position = lowLava
    warning.Transparency = .82
    finished, arrival, wave = false, nil, nil
    root:SetAttribute("ExitConfirmed", false)
    root:SetAttribute("RoutePing", false)
    root:SetAttribute("Wave", "Chờ")
    gate.CanCollide, gate.CanQuery, gate.Transparency = true, true, 0
end

local function sync()
    if snapshot.Value == "" then return end
    local state = Http:JSONDecode(snapshot.Value)
    local access = state.confirmed == true and state.pair == true
    if state.attempt ~= attempt or (enabled and not access) then
        attempt = state.attempt
        reset()
    end
    enabled = access
    root:SetAttribute("EnabledFromCP2", enabled)
    for _, prompt in activePrompts do prompt.Enabled = access end
end

local function travel(to, riders)
    if direction or dock == to then return end
    trip += 1
    local thisTrip, thisAttempt = trip, attempt
    direction = to
    rail.TargetPosition = to == "Upper" and displacement.Magnitude or 0
    publishLift("To" .. to)
    task.spawn(function()
        local deadline = os.clock() + 14
        while thisTrip == trip and thisAttempt == attempt do
            local goal = to == "Upper" and high or low
            if riders then
                local seats = currentParty()
                if not seats.Phase or not seats.Anchor
                    or seats.Phase.player.Character ~= riders.Phase or seats.Anchor.player.Character ~= riders.Anchor then
                    break
                end
            end
            if (deck.Position-goal).Magnitude < .65 then
                dock, direction = to, nil
                publishLift(to)
                return
            end
            if os.clock() >= deadline then break end
            task.wait(.1)
        end
        if thisTrip ~= trip or thisAttempt ~= attempt then return end
        -- Return to the departure dock and keep recall available on a failed trip.
        rail.TargetPosition = dock == "Upper" and displacement.Magnitude or 0
        publishLift("Returning")
        task.wait(6)
        if thisTrip ~= trip or thisAttempt ~= attempt then return end
        local at = dock == "Upper" and high or low
        if (deck.Position-at).Magnitude >= .65 then
            deck.CFrame = CFrame.new(at)
            deck.AssemblyLinearVelocity = Vector3.zero
            deck.AssemblyAngularVelocity = Vector3.zero
        end
        direction = nil
        publishLift(dock)
    end)
end

fixtures.Route.Prompt.Triggered:Connect(function(p)
    if p:GetAttribute("CoolingRole") == "Phase" and closeEnough(p, fixtures.Route, fixtures.Route.Prompt) then
        root:SetAttribute("RoutePing", true)
    end
end)
deck.Launch.Prompt.Triggered:Connect(function(p)
    if p:GetAttribute("CoolingRole") ~= "Anchor" or not closeEnough(p, deck.Launch, deck.Launch.Prompt) then return end
    local seats = currentParty()
    if over(deck, seats.Phase, 4.7) and over(deck, seats.Anchor, 4.7) then
        travel(dock == "Lower" and "Upper" or "Lower", {Phase = seats.Phase.player.Character, Anchor = seats.Anchor.player.Character})
    end
end)
local function recall(point, target)
    point.Prompt.Triggered:Connect(function(p)
        if not closeEnough(p, point, point.Prompt) then return end
        local seats = currentParty()
        if not over(deck, seats.Phase, 4.7) and not over(deck, seats.Anchor, 4.7) then travel(target) end
    end)
end
recall(fixtures.CallLower, "Lower")
recall(fixtures.CallUpper, "Upper")

local function waves(seconds)
    local cycle, tick = math.floor(seconds/29), seconds%29
    local stage = tick < 5 and "Cảnh báo" or tick < 18 and "Lava dâng" or "Lava hạ"
    local id = stage .. cycle
    if wave == id then return end
    wave = id
    root:SetAttribute("Wave", stage)
    warning.Transparency = stage == "Cảnh báo" and 0 or .82
    if lavaTween then lavaTween:Cancel() end
    local heights = {2.1, 4.2, 5.7}
    local height = stage == "Lava dâng" and heights[cycle%3+1] or lowLava.Y
    lavaTween = Tween:Create(lava, TweenInfo.new(4, Enum.EasingStyle.Sine), {Position = Vector3.new(lowLava.X,height,lowLava.Z)})
    lavaTween:Play()
end

reset()
snapshot.Changed:Connect(sync)
sync()
root:SetAttribute("ServerReady", true)
print("[AWA] server ready, CP2 gate comes from Cooling")
while task.wait(.1) do
    if not enabled then continue end
    local seats = currentParty()
    if not seats.Phase or not seats.Anchor then continue end
    if not arrival and (seats.Phase.torso.Position.Z >= 128 or seats.Anchor.torso.Position.Z >= 128) then arrival = os.clock() end
    if arrival and not finished then
        waves(os.clock()-arrival)
        for _, seat in seats do
            local v=seat.torso.Position
            if v.Z>=126 and v.Z<=273 and math.abs(v.X)<44 and v.Y-2.7 <= lava.Position.Y+.04 then
                seat.humanoid.Health = 0
            end
        end
    end
    if not finished and over(fixtures.PhasePad, seats.Phase, 4.45) and over(fixtures.AnchorPad, seats.Anchor, 4.45) then
        finished = true
        gate.CanCollide, gate.CanQuery, gate.Transparency = false, false, 1
        root:SetAttribute("ExitConfirmed", true)
        root:SetAttribute("Wave", "Cổng cuối đã mở")
        if lavaTween then lavaTween:Cancel() end
    end
end
