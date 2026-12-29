-- This LocalScript appears only in the QA copy.
local player = game:GetService("Players").LocalPlayer
local RS = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local shared = RS:WaitForChild("CoolingSanctum")
local remote = shared:WaitForChild("QA")
local world = workspace:WaitForChild("CoolingSanctum")
local fixtures = world:WaitForChild("Fixtures")
local views = {
    Corridor = {Vector3.new(1,3,-67), Vector3.new(0,2,-42)},
    Overload = {Vector3.new(12,5,33), Vector3.new(17,2,48)},
    CP2 = {Vector3.new(-2,4,80), Vector3.new(0,4,106)},
    CP2Active = {Vector3.new(-2,4,80), Vector3.new(0,4,106)},
}
local function trigger(name)
    local prompt = fixtures:WaitForChild(name):WaitForChild("Prompt")
    if prompt.Enabled then remote:FireServer("UseFixture", name) end
end
local manualSampling = false
local function measure(marker)
    local camera = workspace.CurrentCamera
    if not camera then warn("[COOLFPS] no camera", marker) return end
    local restoreType = camera.CameraType
    camera.CameraType = Enum.CameraType.Scriptable
    camera.CFrame = CFrame.lookAt(views[marker][1], views[marker][2])
    task.wait(1)
    local samples = {}
    local connection = RunService.PreRender:Connect(function(delta)
        if delta > 0 then table.insert(samples, delta) end
    end)
    local begin = os.clock()
    task.wait(5)
    local elapsed = os.clock() - begin
    connection:Disconnect()
    table.sort(samples)
    local size = camera.ViewportSize
    camera.CameraType = restoreType
    local p95 = samples[math.ceil(.95 * #samples)] or 0
    print(("[COOLFPS] %s frames=%d wall=%.4f p95=%.6f viewport=%dx%d"):format(marker,#samples,elapsed,p95,size.X,size.Y))
    remote:FireServer("Frame", marker, #samples, elapsed, p95, size.X, size.Y)
end
remote.OnClientEvent:Connect(function(kind, marker)
    if kind == "Prompt" then
        trigger(marker)
    elseif kind == "Hint" then
        task.wait(.16)
        local hint = player:GetAttribute("CoolingQAHint")
        remote:FireServer("Hint", marker, type(hint) == "string" and #hint > 0)
    elseif kind == "Solve" then
        local hint = player:GetAttribute("CoolingQAHint")
        local snapshot = game:GetService("HttpService"):JSONDecode(shared.Snapshot.Value)
        assert(hint and player:GetAttribute("CoolingQAHintAttempt") == snapshot.attempt, "missing ping for current attempt")
        for index, symbol in snapshot.symbols do
            if string.find(hint, symbol, 1, true) and snapshot.states[index] == "NORMAL" then
                trigger(({"ValveA","ValveB","ValveC"})[index])
                break
            end
        end
    elseif kind == "Move" then
        local character = player.Character
        local humanoid = character and character:FindFirstChildOfClass("Humanoid")
        if humanoid then
            local controls = require(player.PlayerScripts:WaitForChild("PlayerModule")):GetControls()
            controls:Disable()
            humanoid:MoveTo(marker)
            local connection
            connection = humanoid.MoveToFinished:Connect(function()
                connection:Disconnect()
                controls:Enable()
            end)
        end
    elseif kind == "Frame" then
        measure(marker)
    elseif kind == "Visual" then
        local gate = world.FX.GateCrown
        task.wait(.14)
        remote:FireServer("Visual", marker, gate.Color.R, gate.Color.G, gate.Color.B)
    end
end)
local deadline = os.clock() + 65
repeat task.wait(.2) until player:GetAttribute("CoolingArtExpected") ~= nil or os.clock() >= deadline
local art = world:FindFirstChild("BlenderArtLocal")
local good, total = 0, 0
if art then
    for _, item in art:GetChildren() do
        if item:IsA("MeshPart") then
            total += 1
            if item.Anchored and not item.CanCollide and not item.CanTouch and not item.CanQuery then good += 1 end
        end
    end
end
remote:FireServer("Ready", total, good, player:GetAttribute("CoolingArtExpected") or -1,
    player:GetAttribute("CoolingArtTriangles") or -1)

game:GetService("UserInputService").InputBegan:Connect(function(input, processed)
    if processed or manualSampling or input.KeyCode ~= Enum.KeyCode.K then return end
    local ok, snapshot = pcall(game:GetService("HttpService").JSONDecode, game:GetService("HttpService"), shared.Snapshot.Value)
    if not ok or not snapshot.confirmed then return end
    manualSampling = true
    measure("CP2Active")
    manualSampling = false
end)
