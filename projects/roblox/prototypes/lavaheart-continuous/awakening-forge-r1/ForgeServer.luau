local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Forge = require(ReplicatedStorage.ForgeRules)
local layout = require(ReplicatedStorage.LavaheartLayout)
local awakening = workspace:WaitForChild("TheAwakening")
local stage = ReplicatedStorage:WaitForChild("LavaheartStage")
local area = awakening:WaitForChild("ForgeRoutes")
local epoch: number? = nil
local lockA, lockB = false, false
local phasePassEnd = 0
local previousRock: Vector3? = nil
local previousIndex = -1
local previousPhase, previousAnchor = nil, nil

local function party()
    if #Players:GetPlayers() ~= 2 or stage.Value ~= "Cooling"
        or awakening:GetAttribute("EnabledFromCP2") ~= true or awakening:GetAttribute("ExitConfirmed") then return nil end
    local seats = {}
    for _, player in Players:GetPlayers() do
        local role = player:GetAttribute("CoolingRole")
        local avatar = player.Character
        local humanoid = avatar and avatar:FindFirstChildOfClass("Humanoid")
        local root = avatar and avatar:FindFirstChild("HumanoidRootPart")
        if (role ~= "Phase" and role ~= "Anchor") or not root or not humanoid or humanoid.Health <= 0 then return nil end
        seats[role] = {player=player, root=root, humanoid=humanoid, point=layout.toLocal(root.Position)}
    end
    if not seats.Phase or not seats.Anchor then return nil end
    return seats
end

local function on(pad, seat)
    local p = pad.CFrame:PointToObjectSpace(seat.root.Position)
    return math.abs(p.X) <= pad.Size.X/2+.15 and math.abs(p.Z) <= pad.Size.Z/2+.15 and p.Y > .5 and p.Y < 4.6
end

local function setSpan(key, open)
    local attribute = "Span"..key.."Open"
    if area:GetAttribute(attribute) == open then return end
    local span, wall = area["Span"..key], area["Shutter"..key]
    span.CanCollide = open
    span.Transparency = open and 0 or 1
    wall.CanCollide = not open
    wall.Transparency = open and 1 or 0
    area:SetAttribute(attribute, open)
end

local function reset()
    lockA, lockB, phasePassEnd = false, false, 0
    setSpan("A",false)
    setSpan("B",false)
    area:SetAttribute("LatchedA",false)
    area:SetAttribute("LatchedB",false)
    area:SetAttribute("PhaseWindowEnd",0)
end

local function allowed(player, fixture)
    local seats = party()
    if not seats or seats.Phase.player ~= player then return nil end
    if (seats.Phase.root.Position-fixture.Position).Magnitude > fixture.Prompt.MaxActivationDistance+.15 then return nil end
    return seats
end

area.PinA.Prompt.Triggered:Connect(function(player)
    local seats = allowed(player,area.PinA)
    if not seats or lockA or not on(area.WeightA,seats.Anchor)
        or seats.Phase.point.X < 27.15 or seats.Phase.point.Y < 10 then return end
    lockA = true
    area:SetAttribute("LatchedA",true)
    setSpan("A",true)
    print("[Forge] Latched A")
end)

area.Bleed.Prompt.Triggered:Connect(function(player)
    local seats = allowed(player,area.Bleed)
    if not seats or not lockA or lockB or not epoch or not on(area.WeightB,seats.Anchor) then return end
    local now = workspace:GetServerTimeNow()
    if now < phasePassEnd then return end
    if not Forge.ventIsOpen((now-epoch)%Forge.ventPeriod) then
        area:SetAttribute("LastWarning",now)
        return
    end
    phasePassEnd = now+Forge.phaseWindow
    area:SetAttribute("PhaseWindowEnd",phasePassEnd)
    setSpan("B",true)
    print("[Forge] Vented B")
end)

area:SetAttribute("RockPeriod",Forge.rockPeriod)
area:SetAttribute("VentPeriod",Forge.ventPeriod)
reset()
while task.wait(.05) do
    local seats = party()
    if not seats then
        local ended = awakening:GetAttribute("ExitConfirmed")
        if previousPhase and not ended then reset() end
        previousPhase, previousAnchor = nil, nil
        if epoch and (ended or awakening:GetAttribute("EnabledFromCP2")~=true) then
            epoch, previousRock, previousIndex = nil, nil, -1
            area:SetAttribute("Clock",nil)
        end
        continue
    end
    if previousPhase~=seats.Phase.root or previousAnchor~=seats.Anchor.root then
        reset()
        previousPhase, previousAnchor = seats.Phase.root, seats.Anchor.root
    end
    local now = workspace:GetServerTimeNow()
    if not epoch and (seats.Phase.point.Z>=155 or seats.Anchor.point.Z>=155) then
        epoch = now+2
        area:SetAttribute("Clock",epoch)
    end
    setSpan("A",lockA or on(area.WeightA,seats.Anchor))
    local holdingB=on(area.WeightB,seats.Anchor)
    if not lockB and now<phasePassEnd and holdingB and on(area.PinB,seats.Phase) then
        lockB=true
        area:SetAttribute("LatchedB",true)
        print("[Forge] Phase reached the far-side latch pad")
    end
    setSpan("B",lockB or (now<phasePassEnd and holdingB))
    if not epoch or now<epoch then continue end
    local index, beat = math.floor((now-epoch)/Forge.rockPeriod),(now-epoch)%Forge.rockPeriod
    local current = Forge.rockAt(beat,awakening.Lava.Position.Y)
    local a = previousIndex==index and previousRock or current
    previousRock, previousIndex = current,index
    if beat>Forge.rockRun or not a then continue end
    for _, seat in seats do
        if math.abs(seat.point.X+26)<3.55 and math.abs(seat.point.Y-current.Y)<3.15
            and Forge.distanceXZSegment(seat.point,a,current)<Forge.rockRadius+1.53 then
            print("[Forge] Boulder hit "..seat.player:GetAttribute("CoolingRole"))
            seat.humanoid.Health=0
        end
    end
end
