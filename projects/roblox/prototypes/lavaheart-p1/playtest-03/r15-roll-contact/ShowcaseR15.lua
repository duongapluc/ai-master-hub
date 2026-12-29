-- Local presentation. Local shapes are fitted to Motion 03 and welded to the native R15 body.
-- Rolls and heat modify cosmetic welds only. Roblox drives native walk and jump.
local Showcase={}
local Players=game:GetService("Players")
local Rep=game:GetService("ReplicatedStorage")
local Run=game:GetService("RunService")
local Roll=require(Rep:WaitForChild("RollContact"))

local excluded={HumanoidRootPart=true}
local names={
    "LowerTorso","UpperTorso","Head",
    "LeftUpperArm","LeftLowerArm","LeftHand","RightUpperArm","RightLowerArm","RightHand",
    "LeftUpperLeg","LeftLowerLeg","LeftFoot","RightUpperLeg","RightLowerLeg","RightFoot",
}
local bones={
    LowerTorso="root",UpperTorso="body",Head="head",
    LeftUpperArm="arm1",LeftLowerArm="elbow1",LeftHand="elbow1",
    RightUpperArm="arm-1",RightLowerArm="elbow-1",RightHand="elbow-1",
    LeftUpperLeg="leg1",LeftLowerLeg="knee1",LeftFoot="foot1",
    RightUpperLeg="leg-1",RightLowerLeg="knee-1",RightFoot="foot-1",
}
local scale=.86
local identity=CFrame.new()
local beginDirection=CFrame.Angles(0,math.pi,0)
local identityAtPivot=CFrame.new(0,2.61*scale,0)

local function nonphysical(part)
    part.Anchored=false
    part.CanCollide=false
    part.CanQuery=false
    part.CanTouch=false
    part.Massless=true
    part.CastShadow=false
end

local function prepareMotion(key)
    local result={bones=require(Rep:WaitForChild("Look"..key.."0")).bones,clips={}}
    for j=1,2 do
        for _,rows in ipairs(require(Rep:WaitForChild("Look"..key..j))) do
            local clip={}
            for i,row in ipairs(rows) do
                local angles={}
                for n,r in ipairs(row[2]) do
                    angles[n]=r==0 and identity or CFrame.new(0,0,0,table.unpack(r))
                end
                clip[i]={dy=row[1]*scale,angles=angles}
            end
            table.insert(result.clips,clip)
        end
    end
    return result
end

local function skinWeld(body,part,offset)
    part.CFrame=body.CFrame*offset
    local weld=Instance.new("Weld")
    weld.Name="R15AppearanceMount"
    weld.Part0=body
    weld.Part1=part
    weld.C0=offset
    weld.Parent=part
    return weld
end

local function makeRig(character,outfit,role)
    local rig={character=character,role=role,outfit=outfit,items={},hidden={}}
    local model=Instance.new("Model")
    rig.model=model
    model.Name="P1_"..role
    model:SetAttribute("Motion03",true)
    local triangles,details=0,0
    for _,name in ipairs(names) do
        local body=assert(character:FindFirstChild(name),name)
        local data=outfit.parts[name]
        local anchor=body:FindFirstChild(data.anchor)
        assert(anchor and anchor:IsA("Attachment"),data.anchor)
        local holder=Instance.new("Part")
        holder.Name=name=="Head" and "head" or name
        holder.Transparency=1
        holder.Size=Vector3.new(table.unpack(data.size))
        holder:SetAttribute("R15Part",name)
        holder:SetAttribute("ShapeCount",#data.cubes)
        nonphysical(holder)
        local ratio=1
        if data.second then
            local nextJoint=body:FindFirstChild(data.second)
            if nextJoint then ratio=math.clamp((nextJoint.Position-anchor.Position).Magnitude/data.length,.68,1.35) end
        end
        local offset=anchor.Position
        if data.foot then
            offset=Vector3.new(offset.X,-body.Size.Y/2-data.low,offset.Z)
        end
        local rest=CFrame.new(offset)
        local weld=skinWeld(body,holder,rest)
        local contacts={}
        for _,row in ipairs(data.cubes) do
            local shape=Instance.new("Part")
            shape.Name="Motion03Detail"
            shape.Shape=Enum.PartType[row[1]]
            shape.Color=Color3.fromHex(row[2])
            shape.Material=row[3] and Enum.Material.Neon or Enum.Material.SmoothPlastic
            shape.Size=Vector3.new(row[7],row[8]*ratio,row[9])
            nonphysical(shape)
            local mount=skinWeld(holder,shape,CFrame.new(row[4],row[5]*ratio,row[6],table.unpack(row,10,18)))
            shape.Parent=holder
            table.insert(contacts,{part=shape,rest=mount.C0,radius=shape.Size/2,shape=shape.Shape,
                group=Roll.region(name,row[6])})
        end
        holder.Parent=model
        rig.items[name]={weld=weld,body=body,rest=rest,skin=holder,contacts=contacts}
        triangles+=data.triangles
        details+=#data.cubes
    end
    model:SetAttribute("Segments",#names)
    model:SetAttribute("SourceTriangles",triangles)
    model:SetAttribute("Shapes",details)
    local badge=Instance.new("BillboardGui")
    badge.Name="RoleCue"
    badge.Adornee=rig.items.Head.skin
    badge.Size=UDim2.fromOffset(36,32)
    badge.StudsOffsetWorldSpace=Vector3.new(0,1.63,0)
    badge.MaxDistance=46
    badge.AlwaysOnTop=false
    badge.Parent=model
    local symbol=Instance.new("TextLabel")
    symbol.Size=UDim2.fromScale(1,1)
    symbol.BackgroundTransparency=1
    symbol.Font=Enum.Font.GothamBold
    symbol.TextScaled=true
    symbol.TextStrokeTransparency=.12
    symbol.Text=role=="Phase" and "△" or "○"
    symbol.TextColor3=role=="Phase" and Color3.fromRGB(100,246,242) or Color3.fromRGB(255,185,84)
    symbol.Parent=badge

    local function hide(p)
        if p:IsDescendantOf(model) or excluded[p.Name] then return end
        if p:IsA("BasePart") or p:IsA("Decal") then
            rig.hidden[p]=p.Transparency
            p.Transparency=1
        end
    end
    for _,p in ipairs(character:GetDescendants()) do hide(p) end
    model.Parent=character
    rig.link=character.DescendantAdded:Connect(hide)
    return rig
end

local function dispose(rig)
    rig.link:Disconnect()
    for part,t in pairs(rig.hidden) do
        if part.Parent and part.Transparency==1 then part.Transparency=t end
    end
    rig.model:Destroy()
end

local function transforms(motion,rootHeight,a,b,alpha)
    local base=CFrame.new(0,-rootHeight+a.dy+(b.dy-a.dy)*alpha,0)*beginDirection
    local result={}
    for n,bone in ipairs(motion.bones) do
        local r=a.angles[n]:Lerp(b.angles[n],alpha)
        if bone[1]=="root" then
            result.root=base*identityAtPivot*r*identityAtPivot:Inverse()
        else
            local x=bone[3]
            result[bone[1]]=result[bone[2]]*CFrame.new(x[1]*scale,x[2]*scale,x[3]*scale)*r
        end
    end
    return result
end

local function preview(rig,root,humanoid,clip,t)
    if clip<=4 then
        if not rig.roll then rig.roll={floor=Roll.ground(root,humanoid)} end
        local ground=rig.roll.floor
        if ground and humanoid.FloorMaterial~=Enum.Material.Air and t<2.74 then
            Roll.apply(rig,Roll.playback(rig,root,clip,t,ground),root)
        else
            Roll.reset(rig)
        end
        return
    end
    local path=rig.outfit.motion.clips[clip]
    local height=humanoid.HipHeight+root.Size.Y/2
    if not rig.preview then
        local rest=transforms(rig.outfit.motion,height,path[1],path[1],0)
        rig.preview={rest=rest,bodies={}}
        for name,item in pairs(rig.items) do
            rig.preview.bodies[name]=root.CFrame:ToObjectSpace(item.body.CFrame*item.rest)
        end
    end
    local at=math.clamp(t/3,0,1)*(#path-1)
    local i=math.floor(at)+1
    local current=transforms(rig.outfit.motion,height,path[i],path[math.min(i+1,#path)],at%1)
    for name,item in pairs(rig.items) do
        local bone=bones[name]
        local target=current[bone]*rig.preview.rest[bone]:Inverse()*rig.preview.bodies[name]
        item.weld.C0=item.body.CFrame:ToObjectSpace(root.CFrame*target)
    end
end

local badges={
    [6]={"★","FFE075",3},[7]={"▼","FF899B",3},[8]={"●","9AE962",7},
    [9]={"●","51D9FF",1},[10]={"❄","A8EFFF",6},[11]={"ϟ","D0ADFF",5}
}
local function clearFX(rig)
    if rig.fx then rig.fx:Destroy();rig.fx=nil end
end
local function decorate(rig,clip,t,head,root)
    local info=badges[clip]
    if not info or t<.34 or t>2.62 then clearFX(rig);return end
    if not rig.fx then
        rig.fx=Instance.new("Folder");rig.fx.Name="P1_Reaction";rig.fx.Parent=rig.model
        rig.icons={}
        for i=1,info[3] do
            local p=Instance.new("Part")
            p.Anchored=true;p.CanCollide=false;p.CanTouch=false;p.CanQuery=false;p.CastShadow=false
            p.Color=Color3.fromHex(info[2]);p.Material=Enum.Material.Neon
            p.Size=Vector3.new(.05,.05,.05);p.Transparency=1;p.Parent=rig.fx
            if clip==9 then
                p.Shape=Enum.PartType.Ball;p.Size=Vector3.new(.14,.205,.1);p.Transparency=0
            else
                local g=Instance.new("BillboardGui");g.Size=UDim2.fromScale(.49,.49);g.MaxDistance=60;g.Parent=p
                local l=Instance.new("TextLabel");l.Size=UDim2.fromScale(1,1);l.BackgroundTransparency=1
                l.TextColor3=p.Color;l.Font=Enum.Font.GothamBold;l.Text=info[1];l.TextScaled=true;l.Parent=g
            end
            table.insert(rig.icons,p)
        end
    end
    for j,p in ipairs(rig.icons) do
        local theta=t*3+j*math.pi*2/#rig.icons
        local q=(t*.7+j*.37)%1
        if clip==9 then p.CFrame=head*CFrame.new(.28,.76-.085*t,.68)
        elseif clip==6 then p.CFrame=head*CFrame.new(math.cos(theta),1.93,.85*math.sin(theta))
        else p.CFrame=root.CFrame*CFrame.new(1.57*math.cos(theta),((clip==8 and q or 1-q)-.5)*3.1,1.57*math.sin(theta)) end
    end
end

local function clearHeat(rig)
    if not rig.heat then return end
    rig.model:SetAttribute("LastHeatSeconds",os.clock()-rig.heat.start)
    rig.heat.drop:Destroy()
    rig.items.UpperTorso.weld.C0=rig.items.UpperTorso.rest
    rig.heat=nil
end

local function warm(rig,age)
    if not rig.heat then
        local head=rig.items.Head
        local drop=Instance.new("Part")
        drop.Name="HeatDrop"
        drop.Shape=Enum.PartType.Ball
        drop.Color=Color3.fromRGB(91,213,255)
        drop.Size=Vector3.new(.115,.155,.095)
        drop.Material=Enum.Material.Neon
        drop.Massless=true
        drop.CanCollide=false
        drop.CanQuery=false
        drop.CanTouch=false
        drop.CastShadow=false
        local origin=CFrame.new(.24,head.skin.Size.Y*.65,-head.skin.Size.Z*.52)
        local weld=skinWeld(head.skin,drop,origin)
        drop.Parent=rig.model
        rig.heat={drop=drop,weld=weld,origin=origin,start=os.clock()-age}
        rig.model:SetAttribute("HeatCount",(rig.model:GetAttribute("HeatCount") or 0)+1)
    end
    local pulse=math.sin(math.clamp(age/.65,0,1)*math.pi)
    rig.heat.weld.C0=rig.heat.origin*CFrame.new(0,-age*.16,0)
    local chest=rig.items.UpperTorso
    chest.weld.C0=chest.rest*CFrame.Angles(.055*pulse,0,0)
end

function Showcase.start(opts)
    local outfits={}
    local rigs={}
    local selected={}
    local active=true
    local failed=false
    local inspecting=false
    local function clear()
        for p,r in pairs(rigs) do
            dispose(r)
            rigs[p]=nil
        end
    end
    local function fail(reason)
        failed=true
        clear()
        warn("[R15] Visual fallback: "..tostring(reason))
        opts.failed()
    end
    task.spawn(function()
        local ok,reason=pcall(function()
            for _,key in ipairs({"A","B"}) do
                local outfit={parts={},motion=prepareMotion(key),rolls=Roll.load(key)}
                for _,name in ipairs(names) do
                    outfit.parts[name]=require(Rep:WaitForChild("R15"..key..name))
                    task.wait()
                end
                outfits[key]=outfit
            end
        end)
        if not ok then fail(reason) end
    end)
    local function update()
        local state=opts.state()
        if not state or not state.slot1 or not state.slot2 or state.step=="wait" then clear();return end
        for p,r in pairs(rigs) do
            if not p.Parent or r.character~=p.Character then dispose(r);rigs[p]=nil end
        end
        for _,p in ipairs(Players:GetPlayers()) do
            local inPair=p.UserId==state.slot1 or p.UserId==state.slot2
            local c=p.Character
            local h=c and c:FindFirstChildOfClass("Humanoid")
            local root=c and c:FindFirstChild("HumanoidRootPart")
            local role=p.UserId==state.phaseUser and "Phase" or "Anchor"
            if inPair and not selected[p] then selected[p]=role=="Phase" and "A" or "B" end
            local outfit=outfits[selected[p]]
            local on=inPair and root and h and h.Health>0 and h.RigType==Enum.HumanoidRigType.R15 and outfit
            local r=rigs[p]
            if r and (not on or r.role~=role) then dispose(r);rigs[p]=nil;r=nil end
            if on then
                local ready=true
                for _,name in ipairs(names) do
                    if not c:FindFirstChild(name) then ready=false;break end
                end
                if ready then
                    if not r then r=makeRig(c,outfit,role);rigs[p]=r end
                    local clip,t=opts.preview()
                    local age=opts.hot()
                    if clip then
                        clearHeat(r)
                        preview(r,root,h,clip,t)
                        decorate(r,opts.reduced() and 0 or clip,t,r.items.Head.skin.CFrame,root)
                    else
                        clearFX(r)
                        if r.preview or r.roll then
                            Roll.reset(r)
                            r.preview=nil
                            r.roll=nil
                        end
                        if age and not opts.reduced() then warm(r,age/4) else clearHeat(r) end
                    end
                end
            end
        end
        for p in pairs(selected) do if not p.Parent then selected[p]=nil end end
    end
    Run.PreRender:Connect(function()
        if active and not failed and not inspecting then
            local ok,reason=pcall(update)
            if not ok then fail(reason) end
        end
    end)
    local function inspect(clip,client)
        assert(Run:IsStudio() and active and not failed and not inspecting)
        assert(clip>=1 and clip<=4)
        local ready={}
        for _,rig in pairs(rigs) do
            local c=rig.character
            local root=c.HumanoidRootPart
            local h=c:FindFirstChildOfClass("Humanoid")
            local floor=assert(Roll.ground(root,h),"no level floor for roll inspection")
            table.insert(ready,{rig=rig,root=root,origin=root.Position,h=h,hp=h.Health,speed=h.WalkSpeed,
                floor=floor,samples={},groups={},drift=0,lo=math.huge,hi=-math.huge,head=math.huge})
        end
        assert(#ready==2,"inspect both R15s")
        inspecting=true
        local ok,reason=xpcall(function()
            for frame=1,144 do
                for _,v in ipairs(ready) do
                    Roll.apply(v.rig,Roll.targets(v.rig,v.root,clip,frame,v.floor,1),v.root)
                end
                -- Read the actual welded Parts after the engine has simulated.
                Run.Heartbeat:Wait()
                for _,v in ipairs(ready) do
                    local m,primary,gap=Roll.measure(v.rig.items,nil,v.floor)
                    local near={}
                    for key,value in pairs(m) do
                        if value<=.065 then near[key]=true;v.groups[key]=true end
                    end
                    table.insert(v.samples,{gap=gap,head=m.head,hip=m.hip,primary=primary,near=near})
                    v.lo=math.min(v.lo,gap);v.hi=math.max(v.hi,gap);v.head=math.min(v.head,m.head)
                    v.drift=math.max(v.drift,(v.root.Position-v.origin).Magnitude)
                    assert(v.h.Health==v.hp and v.h.WalkSpeed==v.speed,"roll touched gameplay")
                end
            end
        end,debug.traceback)
        for _,v in ipairs(ready) do Roll.reset(v.rig) end
        inspecting=false
        if not ok then error(reason,0) end
        local summaries={}
        for _,v in ipairs(ready) do
            local packet=Roll.encode(v.samples)
            for block=1,2 do
                local chunk=packet:sub((block-1)*768+1,block*768)
                print(string.format("[ROLLFRAME] C%d %s %d %d %s",client,v.rig.role,clip,block,chunk))
            end
            local summary=string.format("%s gap=%+.3f..%+.3f head=%.3f drift=%.3f",v.rig.role,v.lo,v.hi,v.head,v.drift)
            print(string.format("[ROLLQA] C%d roll=%d frames=%d %s",client,clip,#v.samples,summary))
            assert(#v.samples==144 and v.lo>=-.045 and v.hi<=.075 and v.head>=.015 and v.drift<.15,
                "roll frame bounds | "..summary)
            assert(v.groups.foot and v.groups.shoulder and v.groups.back and v.groups.hip,
                "missing shoulder/back/hip/foot | "..summary)
            table.insert(summaries,summary)
        end
        return "288 frames | "..table.concat(summaries," | ")
    end
    local function toggle(on)
        active=on
        if not on then clear() end
    end
    return toggle,inspect
end

return Showcase
