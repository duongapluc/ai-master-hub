-- Build the place's render-only meshes once. Opaque content exists only in this play session.
local AssetService = game:GetService("AssetService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local data = ReplicatedStorage:WaitForChild("LavaheartVisualData")
local cooling = ReplicatedStorage:FindFirstChild("CoolingSanctum")
local molten = workspace:FindFirstChild("Lavaheart")
local art = Instance.new("Folder")
art.Name = "VolcanicArt"
art.Parent = workspace

local function render(data, stride, folder)
    local mesh = assert(AssetService:CreateEditableMesh(), "EditableMesh budget")
    local ok, result = pcall(function()
        local vertices, colors = {}, {}
        for i = 1, #data.v, 3 do
            vertices[#vertices + 1] = mesh:AddVertex(Vector3.new(data.v[i], data.v[i + 1], data.v[i + 2]))
        end
        for i = 1, #data.c, 3 do
            colors[#colors + 1] = mesh:AddColor(Color3.fromRGB(data.c[i], data.c[i + 1], data.c[i + 2]), 1)
        end
        for i = 1, #data.f, stride do
            local face = mesh:AddTriangle(vertices[data.f[i]], vertices[data.f[i + 1]], vertices[data.f[i + 2]])
            local a = colors[data.f[i + 3]]
            mesh:SetFaceColors(face, stride == 6 and {a, colors[data.f[i + 4]], colors[data.f[i + 5]]} or {a, a, a})
        end
        local status, content = AssetService:CreateDataModelContentAsync(Content.fromObject(mesh))
        assert(status == Enum.CreateContentResult.Success, tostring(status))
        local part = AssetService:CreateMeshPartAsync(content, {
            CollisionFidelity = Enum.CollisionFidelity.Box,
        })
        part.Name = data.name
        part.Anchored = true
        part.CanCollide = false
        part.CanTouch = false
        part.CanQuery = false
        part.CastShadow = false
        part.Material = data.style == "lava" and Enum.Material.Neon
            or (data.style == "water" and Enum.Material.Glass or Enum.Material.Slate)
        part.Transparency = data.style == "water" and .34 or 0
        part.Color = Color3.new(1, 1, 1)
        part.Position = Vector3.new(table.unpack(data.center))
        part.Parent = folder
        return part
    end)
    mesh:Destroy()
    if not ok then
        error(result)
    end
    return result
end

local function hideMatching(group, names)
    for _, object in group:GetChildren() do
        if object:IsA("BasePart") and names[object.Name] and not object.CanCollide then
            object.Transparency = 1
        end
    end
end

local function loadCatalog(catalog, parent, stride, onMesh)
    local modules = catalog:GetChildren()
    table.sort(modules, function(a, b) return a.Name < b.Name end)
    local count, triangles = 0, 0
    for _, module in modules do
        local ok, result = pcall(function()
            local profile = require(module)
            local part = render(profile, stride, parent)
            if onMesh then
                onMesh(profile, part)
            end
            return #profile.f / stride
        end)
        if ok then
            count += 1
            triangles += result
        else
            warn("[LAVAHEART_ART]", module.Name, result)
        end
        task.wait()
    end
    parent:SetAttribute("Triangles", triangles)
    parent:SetAttribute("Expected", #modules)
    parent:SetAttribute("Loaded", count)
    print(("[LAVAHEART_ART] %s %d/%d batches, %d triangles"):format(parent.Name, count, #modules, triangles))
end

if cooling then
    local base = Instance.new("Folder")
    base.Name = "BlenderArtLocal"
    base.Parent = workspace.CoolingSanctum
    loadCatalog(cooling.ArtData, base, 4)
end

loadCatalog(data, art, 6, function(profile, part)
    if profile.name == "MoltenRiver" then
        hideMatching(molten.Caldera, {Current = true})
        molten.Caldera.Lake.Color = Color3.fromRGB(52, 24, 23)
    elseif profile.name == "MoltenCascades" then
        hideMatching(molten.Falls, {Curtain = true, Foam = true, Splash = true})
    elseif profile.follow then
        local lava = workspace.TheAwakening.Lava
        local sourceCenter = part.Position
        part:SetAttribute("LavaSurfaceOffset", sourceCenter.Y)
        part.Position = Vector3.new(sourceCenter.X, lava.Position.Y + lava.Size.Y/2 + sourceCenter.Y, sourceCenter.Z)
    end
end)
