local RunService = game:GetService("RunService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local AssetService = game:GetService("AssetService")
local Forge = require(ReplicatedStorage.ForgeRules)
local layout = require(ReplicatedStorage.LavaheartLayout)
local awakening = workspace:WaitForChild("TheAwakening")
local area = awakening:WaitForChild("ForgeRoutes")
local me = Players.LocalPlayer
local ember = Color3.fromRGB(255,136,41)
local cyan = Color3.fromRGB(114,218,225)
local lightRed = Color3.fromRGB(255,96,53)
local basalt = Color3.fromRGB(56,47,49)

local function label(parent, caption, width, height)
    local g = Instance.new("BillboardGui")
    g.MaxDistance = 40
    g.StudsOffset = Vector3.new(0,height or 2.1,0)
    g.Size = UDim2.fromOffset(width or 190,32)
    g.Parent = parent
    local t = Instance.new("TextLabel")
    t.BackgroundColor3 = Color3.fromRGB(24,20,25)
    t.BackgroundTransparency = .13
    t.TextColor3 = cyan
    t.Size = UDim2.fromScale(1,1)
    t.TextSize = 14
    t.Font = Enum.Font.GothamSemibold
    t.Text = caption
    t.Parent = g
    return t
end
label(area.LongMarker,"ĐƯỜNG VÒNG · 4 HỐC NÉ",194)
label(area.ShortcutMarker,"ĐƯỜNG TẮT · VAN XẢ ÁP",198)
local rolling=label(area["Rock warning"],"ĐÁ LĂN",148)
local vent=label(area["Vent lamp"],"XẢ ÁP",176)
local weightA=label(area.WeightA,"ANCHOR · GIỮ ĐỐI TRỌNG A",211,1.45)
label(area.WeightB,"ANCHOR · GIỮ ĐỐI TRỌNG B",211,1.45)
label(area.PinB,"PHASE · BÀN ĐẠP CHỐT B",200,1.45)

local folder=Instance.new("Folder")
folder.Name="ForgeLocalFX"
folder.Parent=workspace
local function FXPart(name, color, size)
    local p=Instance.new("Part")
    p.Name=name
    p.Size=size
    p.Anchored=true
    p.CastShadow=false
    p.CanCollide=false
    p.CanTouch=false
    p.CanQuery=false
    p.Color=color
    p.Transparency=1
    p.Parent=folder
    return p
end

local rock=FXPart("Basalt boulder",basalt,Vector3.one*Forge.rockRadius*2)
rock.Shape=Enum.PartType.Ball
rock.Material=Enum.Material.Basalt
task.spawn(function()
    local ok, newRock=pcall(function()
        local m=assert(AssetService:CreateEditableMesh())
        local palette={
            m:AddColor(Color3.fromRGB(35,29,32),1),
            m:AddColor(Color3.fromRGB(72,56,57),1),
            m:AddColor(Color3.fromRGB(115,71,58),1),
            m:AddColor(Color3.fromRGB(175,66,31),1),
        }
        local r=Random.new(174)
        local rings={}
        for ring=0,6 do
            local row={}
            local phi=.035+ring/6*(math.pi-.07)
            for i=0,9 do
                local theta=(i+ring*.17)/10*math.pi*2
                local d=Forge.rockRadius*r:NextNumber(.84,1.03)
                table.insert(row,m:AddVertex(Vector3.new(math.sin(phi)*math.cos(theta)*d,math.cos(phi)*d,math.sin(phi)*math.sin(theta)*d)))
            end
            table.insert(rings,row)
        end
        for j=1,6 do
            for i=1,10 do
                local ni=i%10+1
                local a,b,c,d=rings[j][i],rings[j+1][i],rings[j+1][ni],rings[j][ni]
                local first=m:AddTriangle(a,c,b)
                local second=m:AddTriangle(a,d,c)
                local color=palette[r:NextInteger(1,3)]
                m:SetFaceColors(first,{color,color,color})
                local seam=r:NextNumber()<.16 and palette[4] or color
                m:SetFaceColors(second,{color,seam,color})
            end
        end
        return AssetService:CreateMeshPartAsync(Content.fromObject(m))
    end)
    if not ok then return end
    newRock.Name=rock.Name
    newRock.Anchored=true
    newRock.CanCollide=false
    newRock.CanTouch=false
    newRock.CanQuery=false
    newRock.CastShadow=false
    newRock.CFrame=rock.CFrame
    newRock.Transparency=rock.Transparency
    newRock.Parent=folder
    rock:Destroy()
    rock=newRock
end)
local drops, waves, soot = {},{},{}
local r=Random.new(43)
for i=1,16 do
    local p=FXPart("Molten spatter",i%3==0 and Color3.fromRGB(255,82,34) or ember,Vector3.one*.2)
    p.Material=Enum.Material.Neon
    p.Shape=Enum.PartType.Ball
    local theta=i/16*math.pi*2
    table.insert(drops,{part=p,dir=Vector3.new(math.cos(theta),0,math.sin(theta)),
        speed=r:NextNumber(4,12),rise=r:NextNumber(8,16),size=r:NextNumber(.11,.33)})
end
for i=1,24 do
    local p=FXPart("Impact wave crest",i<=12 and ember or Color3.fromRGB(193,55,21),Vector3.new(1,.065,.16))
    p.Material=Enum.Material.Neon
    table.insert(waves,p)
end
for i=1,4 do
    local p=FXPart("Dense vapor",Color3.fromRGB(117,100,104),Vector3.one*.2)
    p.Shape=Enum.PartType.Ball
    table.insert(soot,p)
end
local function hideSplash()
    for _,d in drops do d.part.Transparency=1 end
    for _,p in waves do p.Transparency=1 end
    for _,p in soot do p.Transparency=1 end
end
local crust={}
for i=1,29 do
    local x=r:NextNumber(-36,36)
    local z=r:NextNumber(141,243)
    local p=FXPart("Pahoehoe cooled crust", Color3.fromRGB(r:NextInteger(30,49),28,29),
        Vector3.new(r:NextNumber(1.4,5.8),.21,r:NextNumber(1.5,5.7)))
    p.Material=Enum.Material.Basalt
    p.Shape=Enum.PartType.Ball
    table.insert(crust,{part=p,x=x,z=z,angle=r:NextNumber(-3,3)})
end
local tickUI=0
local wasNear=false
RunService.PreRender:Connect(function(dt)
    local root=me.Character and me.Character:FindFirstChild("HumanoidRootPart")
    local epoch=area:GetAttribute("Clock")
    local pos=root and layout.toLocal(root.Position)
    local near=pos and pos.Z>129 and pos.Z<252 and epoch
    if not near then
        if wasNear then
            rock.Transparency=1
            hideSplash()
            for _,p in crust do p.part.Transparency=1 end
        end
        wasNear=false
        return
    end
    wasNear=true
    local now=workspace:GetServerTimeNow()
    local elapsed=now-epoch
    local beat=elapsed%Forge.rockPeriod
    local ventBeat=elapsed%Forge.ventPeriod
    local lavaY=awakening.Lava.Position.Y
    local rockPoint,angle=Forge.rockAt(beat,lavaY)
    rock.Transparency=elapsed>=0 and beat<Forge.rockEnd and 0 or 1
    rock.CFrame=layout.frame(CFrame.new(rockPoint)*CFrame.Angles(-angle,angle*.17,.12))
    local splash=(elapsed-Forge.rockEnd)%Forge.rockPeriod
    if elapsed>=Forge.rockEnd and splash<.94 then
        local at=Vector3.new(-26,lavaY+.18,149)
        for _,d in drops do
            local t=splash-(d.size-.11)*.38
            local h=d.rise*t-15*t*t
            d.part.Transparency=t>=0 and h>=0 and math.clamp(t*.66,0,.93) or 1
            d.part.Size=Vector3.new(d.size,d.size*(1.3+math.abs(d.rise-30*t)*.068),d.size)
            d.part.Position=layout.toWorld(at+d.dir*(d.speed*t)+Vector3.new(0,h,0))
        end
        for i,p in waves do
            local theta=i%12*math.pi/6
            local delay=i<=12 and 0 or .12
            if splash<delay then p.Transparency=1;continue end
            local radius=1.07+(splash-delay)*(i<=12 and 9.7 or 7.4)
            p.Size=Vector3.new(radius*.51,.045,.09+(.94-splash)*.13)
            p.CFrame=layout.frame(CFrame.new(at+Vector3.new(math.cos(theta)*radius,-.033,math.sin(theta)*radius))*CFrame.Angles(0,math.pi/2-theta,0))
            p.Transparency=math.clamp(splash*1.13,0,.99)
        end
        for i,p in soot do
            local t=splash-i*.045
            p.Transparency=t>0 and math.clamp(.70+t*.34,.70,1) or 1
            p.Position=layout.toWorld(at+Vector3.new(i*.26,t*4.6,i*.5))
            p.Size=Vector3.one*(.9+math.max(0,t)*1.9)
        end
    else
        hideSplash()
    end
    tickUI+=dt
    if tickUI<.12 then return end
    tickUI=0
    for i,p in crust do
        p.part.Transparency=0
        p.part.CFrame=layout.frame(CFrame.new(p.x+.27*math.sin(elapsed*.25+i),lavaY+.16,p.z)*CFrame.Angles(0,p.angle,0))
    end
    local nextRock=elapsed<0 and -elapsed or Forge.rockPeriod-beat
    rolling.Text=beat<Forge.rockRun and elapsed>=0 and "ĐÁ ĐANG LĂN" or string.format("ĐÁ SAU %.1f s",nextRock)
    rolling.TextColor3=(nextRock<.75 or (beat<Forge.rockRun and elapsed>=0)) and lightRed or cyan
    local active=(area:GetAttribute("PhaseWindowEnd") or 0)-now
    local canVent=Forge.ventIsOpen(ventBeat) and elapsed>=0
    area["Vent lamp"].Color=canVent and cyan or lightRed
    vent.TextColor3=canVent and cyan or lightRed
    local refused=(area:GetAttribute("LastWarning") or 0)
    if area:GetAttribute("LatchedB") then
        vent.Text="CẦU B ĐÃ KHÓA"
    elseif active>0 then
        vent.Text=string.format("PHASE · CHẠY TỚI BÀN ĐẠP %.1f s",active)
    elseif now-refused<.75 then
        vent.Text="ÁP SUẤT CAO · CHỜ XẢ"
    else
        vent.Text=canVent and "XẢ AN TOÀN · BẤM E" or "ÁP SUẤT CAO"
    end
    weightA.Text=area:GetAttribute("LatchedA") and "CẦU A ĐÃ KHÓA" or "ANCHOR · GIỮ ĐỐI TRỌNG A"
end)
