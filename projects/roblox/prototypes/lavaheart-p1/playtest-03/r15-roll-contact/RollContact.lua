-- Playback and support geometry for the 144 original 60 Hz Motion 03 samples.
local Roll={}
local Encoding=game:GetService("EncodingService")
local Rep=game:GetService("ReplicatedStorage")
local Players=game:GetService("Players")
local N=144
local indexNames={
    "LowerTorso","UpperTorso","Head",
    "LeftUpperArm","LeftLowerArm","LeftHand","LeftUpperLeg","LeftLowerLeg","LeftFoot",
    "RightUpperArm","RightLowerArm","RightHand","RightUpperLeg","RightLowerLeg","RightFoot",
}
local groups={"foot","hip","back","shoulder","hand","head","other"}

function Roll.load(key)
    local result={}
    for i=1,4 do
        local mod=Rep:WaitForChild("Roll03"..key..i)
        local data=Encoding:Base64Decode(buffer.fromstring(require(mod)))
        assert(buffer.len(data)==N*#indexNames*14,"incomplete 60 Hz clip")
        local frames={}
        local offset=0
        for n=1,N do
            local frame={}
            for _,name in ipairs(indexNames) do
                local p,q={},{}
                for j=1,3 do p[j]=buffer.readi16(data,offset)/4096;offset+=2 end
                for j=1,4 do q[j]=buffer.readi16(data,offset)/32760;offset+=2 end
                frame[name]=CFrame.new(p[1],p[2],p[3],q[1],q[2],q[3],q[4])
            end
            frames[n]=frame
        end
        result[i]=frames
    end
    return result
end

function Roll.region(name,depth)
    if name:match("Foot$") then return "foot" end
    if name:match("Hand$") then return "hand" end
    if name=="LowerTorso" then return "hip" end
    if name=="Head" then return "head" end
    if name:match("UpperArm$") then return "shoulder" end
    if name=="UpperTorso" and depth>=-.18 then return "back" end
    return "other"
end

local function bottom(cf,size,shape)
    local x=cf.RightVector.Y*size.X
    local y=cf.UpVector.Y*size.Y
    local z=cf.LookVector.Y*size.Z
    if shape==Enum.PartType.Ball then
        return cf.Y-math.sqrt(x*x+y*y+z*z)
    end
    if shape==Enum.PartType.Cylinder then
        return cf.Y-math.abs(x)-math.sqrt(y*y+z*z)
    end
    return cf.Y-math.abs(x)-math.abs(y)-math.abs(z)
end

function Roll.measure(items,targets,ground)
    local m={}
    for _,g in ipairs(groups) do m[g]=math.huge end
    for name,item in pairs(items) do
        local target=targets and targets[name]
        for _,piece in ipairs(item.contacts) do
            local cf=target and target*piece.rest or piece.part.CFrame
            local y=bottom(cf,piece.radius,piece.shape)-ground
            m[piece.group]=math.min(m[piece.group],y)
        end
    end
    local primary,gap
    for _,g in ipairs(groups) do
        if not gap or m[g]<gap then primary,gap=g,m[g] end
    end
    return m,primary,gap
end

function Roll.ground(root,humanoid)
    local params=RaycastParams.new()
    local chars={}
    for _,p in ipairs(Players:GetPlayers()) do
        if p.Character then table.insert(chars,p.Character) end
    end
    params.FilterType=Enum.RaycastFilterType.Exclude
    params.FilterDescendantsInstances=chars
    params.RespectCanCollide=true
    local ray=workspace:Raycast(root.Position+Vector3.new(0,.35,0),
        Vector3.new(0,-(humanoid.HipHeight+root.Size.Y/2+1.3),0),params)
    if not ray or ray.Normal.Y<.96 then return nil end
    return ray.Position.Y
end

local function smooth(v)
    v=math.clamp(v,0,1)
    return v*v*(3-2*v)
end

function Roll.targets(rig,root,clip,frame,ground,blend)
    local track=rig.outfit.rolls[clip]
    local i=math.floor(frame)
    local a,b=track[i],track[math.min(i+1,N)]
    local direction=root.CFrame.LookVector
    local center=Vector3.new(root.Position.X,ground,root.Position.Z)
    local base=CFrame.lookAt(center,center+Vector3.new(direction.X,0,direction.Z))
    local targets={}
    for name,item in pairs(rig.items) do
        local posed=base*a[name]:Lerp(b[name],frame-i)
        if blend<1 then posed=(item.body.CFrame*item.rest):Lerp(posed,blend) end
        targets[name]=posed
    end
    -- Data is grounded for the source proportions. Match against the live
    -- fitted geometry again to account for R15 scale and interpolated rotation.
    local m,_,gap=Roll.measure(rig.items,targets,ground)
    local correction=math.clamp(gap,.009,.024)-gap
    if blend<1 then correction=math.max(correction,0)*(blend==0 and 0 or 1) end
    for name,f in pairs(targets) do targets[name]=f+Vector3.new(0,correction,0) end
    local neck=math.max(0,.034-(m.head+correction))*blend
    targets.Head=targets.Head+Vector3.new(0,neck,0)
    return targets
end

function Roll.playback(rig,root,clip,t,ground)
    local last=(N-1)/60
    local frame=1+math.clamp(t,0,last)*60
    local amount=smooth(t/.18)*(1-smooth((t-last)/.34))
    return Roll.targets(rig,root,clip,frame,ground,amount)
end

function Roll.apply(rig,targets,root)
    -- Native R15 joints can animate between the pose update and physics.
    -- Keep only the nonphysical appearance relative to the stable root.
    local reference=root.CFrame
    for name,item in pairs(rig.items) do
        if item.weld.Part0~=root then item.weld.Part0=root end
        item.weld.C0=reference:ToObjectSpace(targets[name])
    end
end

function Roll.reset(rig)
    for _,item in pairs(rig.items) do
        if item.weld.Part0~=item.body then item.weld.Part0=item.body end
        item.weld.C0=item.rest
    end
end

function Roll.encode(rows)
    local raw=buffer.create(N*8)
    for i,m in ipairs(rows) do
        local p=(i-1)*8
        buffer.writei16(raw,p,math.round(m.gap*1000))
        buffer.writei16(raw,p+2,math.round(m.head*1000))
        buffer.writei16(raw,p+4,math.round(m.hip*1000))
        buffer.writeu8(raw,p+6,table.find(groups,m.primary))
        local mask=0
        for n,g in ipairs(groups) do
            if m.near[g] then mask+=2^(n-1) end
        end
        buffer.writeu8(raw,p+7,mask)
    end
    return buffer.tostring(Encoding:Base64Encode(raw))
end
return Roll
