-- Local lighting plus motion smoothing for the replicated lava mesh.
local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local player = Players.LocalPlayer
local molten = workspace:FindFirstChild("Lavaheart")
local awakening = workspace:FindFirstChild("TheAwakening")
local lightRig = Instance.new("Folder")
lightRig.Name = "VolcanicLightsLocal"
lightRig.Parent = workspace

local function glow(position, color, strength, range)
    local anchor = Instance.new("Part")
    anchor.Name = "IndirectLight"
    anchor.Size = Vector3.one
    anchor.Position = position
    anchor.Transparency = 1
    anchor.Anchored = true
    anchor.CanCollide = false
    anchor.CanTouch = false
    anchor.CanQuery = false
    anchor.Parent = lightRig
    local light = Instance.new("PointLight")
    light.Brightness = strength
    light.Color = color
    light.Range = range
    light.Parent = anchor
    return light
end

local function addGrade()
    local effect = Instance.new("ColorCorrectionEffect")
    effect.Name = "LavaheartVolcanicGrade"
    effect.Contrast = .08
    effect.Saturation = -.12
    effect.Brightness = -.025
    effect.TintColor = Color3.fromRGB(255, 249, 244)
    effect.Parent = Lighting
    if molten then
        Lighting.ExposureCompensation -= .3
        local bloom = Lighting:FindFirstChild("LavaGlow")
        if bloom and bloom:IsA("BloomEffect") then
            bloom.Intensity *= .56
        end
    else
        Lighting.ClockTime = 19.45
        Lighting.Brightness = 2.35
        Lighting.ExposureCompensation = -.16
        Lighting.Ambient = Color3.fromRGB(105, 95, 111)
        Lighting.OutdoorAmbient = Color3.fromRGB(131, 132, 154)
        local bloom = Instance.new("BloomEffect")
        bloom.Name = "MoltenEmission"
        bloom.Intensity = .29
        bloom.Size = 28
        bloom.Threshold = 1.21
        bloom.Parent = Lighting
    end
end

local warm = Color3.fromRGB(251, 103, 43)
local cool = Color3.fromRGB(86, 172, 212)
addGrade()
if molten then
    glow(Vector3.new(0, 2, -14), warm, 1.1, 33)
    glow(Vector3.new(0, 2, -59), warm, 1.05, 33)
    glow(Vector3.new(0, 11, -90), cool, 1.1, 29)
else
    glow(Vector3.new(0, 4, -52), warm, .43, 14)
    glow(Vector3.new(0, 4, -12), cool, .70, 18)
    glow(Vector3.new(36, 5, 31), cool, 1.45, 22)
    glow(Vector3.new(-12, 3, 73), warm, 1.65, 30)
    glow(Vector3.new(13, 3, 78), warm, 1.4, 29)
    glow(Vector3.new(-12, 7, 151), warm, 1.2, 30)
    glow(Vector3.new(11, 8, 195), warm, 1.2, 32)
    glow(Vector3.new(0, 34, 245), cool, 1.65, 27)
    glow(Vector3.new(0, 21, 161), Color3.fromRGB(136, 160, 206), 1.9, 43)
    glow(Vector3.new(-17, 36, 203), Color3.fromRGB(122, 163, 211), 1.7, 41)
    glow(Vector3.new(8, 46, 226), Color3.fromRGB(185, 197, 220), 1.5, 39)
end

local art = workspace:WaitForChild("VolcanicArt")
while art:GetAttribute("Loaded") == nil do
    art:GetAttributeChangedSignal("Loaded"):Wait()
end
player:SetAttribute("VolcanicBatches", art:GetAttribute("Loaded"))
player:SetAttribute("VolcanicTriangles", art:GetAttribute("Triangles"))

if awakening then
    local skin = art:FindFirstChild("AwakeningLavaSkin")
    if skin then
        local surface = awakening.Lava
        local center = skin.Position
        local offset = skin:GetAttribute("LavaSurfaceOffset")
        local function align()
            skin.Position = Vector3.new(center.X, surface.Position.Y + surface.Size.Y/2 + offset, center.Z)
        end
        align()
        surface.LocalTransparencyModifier = 1
        surface:GetPropertyChangedSignal("Position"):Connect(align)
    end
end
