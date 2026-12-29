local Players = game:GetService("Players")
local RS = game:GetService("ReplicatedStorage")
local AssetService = game:GetService("AssetService")
local Http = game:GetService("HttpService")
local TweenService = game:GetService("TweenService")
local player = Players.LocalPlayer
local root = workspace:WaitForChild("CoolingSanctum")
local fixtures = root:WaitForChild("Fixtures")
local shared = RS:WaitForChild("CoolingSanctum")
local fx = root:WaitForChild("FX")
local palette = {
    NORMAL = Color3.fromRGB(127, 231, 255),
    HIGH = Color3.fromRGB(255, 212, 71),
    OVERLOAD = Color3.fromRGB(255, 50, 38),
}
local names = {"A", "B", "C"}

local screen = Instance.new("ScreenGui")
screen.Name = "CoolingSanctumHUD"
screen.ResetOnSpawn = false
screen.Parent = player:WaitForChild("PlayerGui")
local info = Instance.new("TextLabel")
info.Size = UDim2.new(.9, 0, 0, 66)
info.Position = UDim2.new(.05, 0, 0, 10)
info.BackgroundColor3 = Color3.fromRGB(25, 26, 32)
info.BackgroundTransparency = .15
info.TextColor3 = Color3.fromRGB(239, 248, 255)
info.Font = Enum.Font.GothamMedium
info.TextSize = 16
info.TextWrapped = true
info.Parent = screen

local function sign(part, text, offset, color)
    local panel = Instance.new("BillboardGui")
    panel.Size = UDim2.fromOffset(175, 39)
    panel.MaxDistance = 42
    panel.StudsOffsetWorldSpace = Vector3.new(0, offset, 0)
    panel.Adornee = part
    panel.Parent = part
    local label = Instance.new("TextLabel")
    label.Size = UDim2.fromScale(1, 1)
    label.BackgroundColor3 = Color3.fromRGB(26, 26, 31)
    label.BackgroundTransparency = .18
    label.TextColor3 = color
    label.TextSize = 16
    label.Font = Enum.Font.GothamBold
    label.Text = text
    label.Parent = panel
    return label
end
local gate = sign(fx.GateCrown, "CP2", .95, palette.NORMAL)
sign(fixtures.PhasePad, "PHASE", 1.45, palette.NORMAL)
sign(fixtures.AnchorPad, "ANCHOR", 1.45, palette.HIGH)
sign(fixtures.Scan, "BIA RIFT", 1.15, palette.NORMAL)
sign(fixtures.Coolant, "CẦN NƯỚC", 1.25, palette.NORMAL)
local readouts = {}
for i, name in names do
    readouts[i] = sign(fixtures["Valve" .. name], "VAN " .. name, 1.35, palette.NORMAL)
end

local function emitter(part, color, steam)
    local p = Instance.new("ParticleEmitter")
    p.Color = ColorSequence.new(color)
    p.Size = NumberSequence.new(steam and .7 or .15, 0)
    p.Transparency = NumberSequence.new(.25, 1)
    p.Lifetime = NumberRange.new(.35, steam and .95 or .7)
    p.Speed = NumberRange.new(2, steam and 6 or 4)
    p.SpreadAngle = Vector2.new(35, 35)
    p.LightEmission = steam and .1 or 1
    p.Enabled = false
    p.Rate = 0
    p.Parent = part
    return p
end
local burst = emitter(fx.GateCrown, palette.NORMAL, false)
local steamEmitter = emitter(fx.SteamVent, Color3.fromRGB(220, 229, 233), true)

local current
local hint = ""
local hintAttempt = 0
local flicker
local function redraw()
    local role = player:GetAttribute("CoolingRole") or "Đang nhận vai"
    if not current then return end
    local line = role == "Phase" and "Quét bia, ping rồi vận hành cần nước."
        or "Đối chiếu ping, chọn van có áp suất NORMAL."
    if not current.pair then line = "Đang chờ đủ hai người."
    elseif current.confirmed then line = "CP2 đã xác nhận."
    elseif current.locked then line = "Qua cầu và đứng trên bệ đúng vai tại CP2."
    elseif current.holding and role == "Phase" then line = "Giữ vị trí gần cần nước trong lúc Anchor chỉnh van."
    end
    info.Text = role .. "  |  " .. line .. (hintAttempt == current.attempt and ("\n" .. hint) or "")
end
local function apply()
    local payload = shared.Snapshot.Value
    if payload == "" then return end
    local ok, value = pcall(Http.JSONDecode, Http, payload)
    if not ok or (current and value.revision <= current.revision) then return end
    local previous = current
    current = value
    local highest = "NORMAL"
    for i, name in names do
        local state = value.states[i]
        local color = palette[state]
        local lamp = fx["Valve" .. name .. "Signal"]
        lamp.Color = color
        lamp.PointLight.Color = color
        readouts[i].Text = name .. "  " .. value.symbols[i] .. "  " .. state
        readouts[i].TextColor3 = color
        if state == "OVERLOAD" or (state == "HIGH" and highest == "NORMAL") then highest = state end
    end
    if value.confirmed then highest = "NORMAL" end
    local color = palette[highest]
    fx.GateCrown.Color = color
    gate.TextColor3 = color
    gate.Text = not value.locked and "CP2 • " .. highest
        or (value.confirmed and "CP2 • ĐÃ XÁC NHẬN")
        or "CP2 • " .. ((value.pPhase and 1 or 0) + (value.pAnchor and 1 or 0)) .. "/2"
    local light = fx.GateCrown.PointLight
    if flicker then flicker:Cancel() flicker = nil end
    light.Color = color
    light.Brightness = value.confirmed and 2.4 or 1.3
    if highest == "OVERLOAD" then
        flicker = TweenService:Create(light, TweenInfo.new(.5, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true), {Brightness = .8})
        flicker:Play()
    end
    if previous and previous.attempt == value.attempt then
        if value.steam > previous.steam then steamEmitter:Emit(12) end
        local previousOverload = table.find(previous.states, "OVERLOAD") ~= nil
        local edge = (value.confirmed and not previous.confirmed) and "CP2Confirmed"
            or (highest == "OVERLOAD" and not previousOverload and "CP2Overload")
            or (highest == "HIGH" and not table.find(previous.states, "HIGH") and "CP2Charge")
        if edge then
            burst.Color = ColorSequence.new(color)
            burst:Emit(edge == "CP2Confirmed" and 12 or 8)
            local sound = fx.GateCrown:FindFirstChild(edge)
            if sound and sound:IsA("Sound") and sound.SoundId ~= "" then sound:Play() end
        end
    end
    redraw()
end
shared.Snapshot:GetPropertyChangedSignal("Value"):Connect(apply)
shared.Hint.OnClientEvent:Connect(function(attempt, text)
    if attempt < hintAttempt then return end
    hintAttempt = attempt
    hint = text
    if shared:FindFirstChild("QA") then
        player:SetAttribute("CoolingQAHint", text)
        player:SetAttribute("CoolingQAHintAttempt", attempt)
    end
    redraw()
end)
player:GetAttributeChangedSignal("CoolingRole"):Connect(redraw)
apply()
for _, lamp in fx:GetChildren() do
    if lamp.Name:match("^GuideBroken") then
        local light = lamp:FindFirstChildOfClass("PointLight")
        if light then
            task.delay((#lamp.Name % 3) * .23, function()
                TweenService:Create(light, TweenInfo.new(1.7, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut, -1, true),
                    {Brightness = light.Brightness * .86}):Play()
            end)
        end
    end
end

local art = Instance.new("Folder")
art.Name = "BlenderArtLocal"
art.Parent = root
local sourceArt = shared:WaitForChild("ArtData")
local expected = #sourceArt:GetChildren()
local loaded, triangles = 0, 0

-- The prototype packages actual Blender mesh geometry. Each client builds its own
-- render-only batch. No asset ID or engine permission setting is required for Studio.
local function loadBatch(data)
    local mesh = AssetService:CreateEditableMesh()
    assert(mesh, "EditableMesh memory budget reached")
    local vertices, colors = {}, {}
    for i = 1, #data.v, 3 do
        table.insert(vertices, mesh:AddVertex(Vector3.new(data.v[i], data.v[i + 1], data.v[i + 2])))
    end
    for i = 1, #data.c, 3 do
        table.insert(colors, mesh:AddColor(Color3.fromRGB(data.c[i], data.c[i + 1], data.c[i + 2]), 1))
    end
    for i = 1, #data.f, 4 do
        local id = mesh:AddTriangle(vertices[data.f[i]], vertices[data.f[i + 1]], vertices[data.f[i + 2]])
        local color = colors[data.f[i + 3]]
        mesh:SetFaceColors(id, {color, color, color})
    end
    local part = AssetService:CreateMeshPartAsync(Content.fromObject(mesh), {
        CollisionFidelity = Enum.CollisionFidelity.Box,
    })
    part.Name = data.name
    part.Anchored = true
    part.CanCollide = false
    part.CanTouch = false
    part.CanQuery = false
    part.CastShadow = false
    part.Color = Color3.new(1, 1, 1)
    part.Material = data.style == "lava" and Enum.Material.Neon
        or (data.style == "rift" and Enum.Material.SmoothPlastic or Enum.Material.Slate)
    part.CFrame = CFrame.new(Vector3.new(data.center[1], data.center[2], data.center[3]))
    part.Parent = art
    return #data.f / 4
end

for _, module in sourceArt:GetChildren() do
    local ok, count = pcall(function() return loadBatch(require(module)) end)
    if ok then loaded += 1 triangles += count else warn("[COOLART] Batch failed", module.Name, count) end
    task.wait()
end
player:SetAttribute("CoolingArtLoaded", loaded)
player:SetAttribute("CoolingArtTriangles", triangles)
player:SetAttribute("CoolingArtExpected", expected)
print(("[COOLART] loaded=%d expected=%d triangles=%d"):format(loaded, expected, triangles))
