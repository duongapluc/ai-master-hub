-- Character cosmetics remain attached to the existing client presentation.
local AssetService = game:GetService("AssetService")
local Forge = {}
local templates = {}

local style = {
    A = {base="272539", stripe="514564", accent="79e7ff", shell="233747", trim="45596c"},
    B = {base="362523", stripe="693b30", accent="ffbb69", shell="4b3631", trim="8b654e"},
}
local identity = CFrame.identity

local function shape(kind, color, size, frame, glow)
    return {kind,color,glow or false,size,{frame:GetComponents()}}
end

local function segment(from, to)
    local difference = to-from
    local at = (from+to)/2
    return CFrame.lookAt(at,to)*CFrame.Angles(0,math.pi/2,0), difference.Magnitude
end

local function hairMesh(key)
    local mesh = assert(AssetService:CreateEditableMesh(), "Hair mesh budget unavailable")
    local palette = style[key]
    local dark = mesh:AddColor(Color3.fromHex(palette.base),1)
    local mid = mesh:AddColor(Color3.fromHex(palette.stripe),1)
    local function tri(a,b,c,color)
        local f=mesh:AddTriangle(a,b,c)
        mesh:SetFaceColors(f,{color,color,color})
    end
    local function loft(sections)
        local rings={}
        for _, sec in sections do
            local ring={}
            for i=0,7 do
                local angle=i*math.pi/4
                local v=Vector3.new(sec[1]+sec[4]*math.cos(angle),sec[2]+sec[5]*math.sin(angle),sec[3])
                table.insert(ring,mesh:AddVertex(v))
            end
            table.insert(rings,ring)
        end
        for _, side in {1,#rings} do
            local section=sections[side]
            local center=mesh:AddVertex(Vector3.new(section[1],section[2],section[3]))
            for i=1,8 do
                local j=i%8+1
                tri(center,rings[side][i],rings[side][j],dark)
                tri(center,rings[side][j],rings[side][i],dark)
            end
        end
        for r=1,#rings-1 do
            for i=1,8 do
                local j=i%8+1
                local color=(i==2 or i==3) and mid or dark
                tri(rings[r][i],rings[r+1][j],rings[r+1][i],color)
                tri(rings[r][i],rings[r][j],rings[r+1][j],color)
                tri(rings[r][i],rings[r+1][i],rings[r+1][j],color)
                tri(rings[r][i],rings[r+1][j],rings[r][j],color)
            end
        end
    end
    loft({{0,.96,.58,.53,.23},{-.015,1.085,.26,.67,.32},{-.035,1.04,-.31,.68,.37},{0,.87,-.59,.56,.31},{0,.82,-.71,.45,.24}})
    if key=="A" then
        for i=0,5 do
            local x=(i-2.5)*.185
            loft({{x+.14,1.055,.56,.111,.16},{x+.085,1.265,.29,.135,.13},
                {x-.04,1.245,-.21,.136,.15},{x-.07,1.055,-.60,.105,.15},{x-.11,.79,-.71,.024,.047}})
        end
        loft({{-.47,.88,.41,.17,.17},{-.60,.86,.10,.13,.22},{-.54,.71,-.49,.12,.24},{-.34,.52,-.65,.035,.08}})
    else
        for i=0,6 do
            local x=(i-3)*.17
            loft({{x-.10,1.015,.55,.115,.13},{x-.05,1.24,.30,.12,.20},{x+.02,1.22,-.23,.13,.20},
                {x+.07,1.10,-.52,.10,.14},{x+.09,.92,-.69,.018,.035}})
        end
        loft({{.44,.89,.43,.18,.12},{.57,.80,.02,.16,.14},{.42,.68,-.55,.13,.14},{.31,.57,-.62,.035,.035}})
    end
    return AssetService:CreateMeshPartAsync(Content.fromObject(mesh),{CollisionFidelity=Enum.CollisionFidelity.Box})
end

for _,key in {"A","B"} do
    task.spawn(function()
        local ok, part = pcall(hairMesh,key)
        if ok then templates[key]=part else warn("[Forge] Hair mesh fallback: "..tostring(part)) end
    end)
end

function Forge.decorate(rig, create, scale)
    local p=style[rig.key]
    local template=templates[rig.key]
    if template then
        local hair=template:Clone()
        hair.Name="SweptHair"
        hair.Size=hair.Size*scale
        hair.Anchored=true
        hair.CastShadow=false
        hair.CanCollide=false
        hair.CanTouch=false
        hair.CanQuery=false
        hair.Parent=rig.model
        -- EditableMesh vertices retain their authored local origin.
        table.insert(rig.parts,hair)
        table.insert(rig.bones,{key="sweptHair",parent="head",offset=identity,chunks={{#rig.parts,identity}}})
    else
        local locks={shape("Ball",p.base,{1.28,.72,1.23},CFrame.new(0,1.00,-.05))}
        for i=-2,2 do
            local warp=i*.19
            local frame,len=segment(Vector3.new(warp+.13,1.22,.41),Vector3.new(warp-.12,.88,-.656))
            table.insert(locks,shape("Cylinder",i%2==0 and p.base or p.stripe,{len,.20,.23},frame))
        end
        create(rig,{"sweptHair","head",{0,0,0},locks},nil)
    end

    local gear={}
    local function add(kind,color,size,x,y,z,ax,ay,az,emissive)
        table.insert(gear,shape(kind,color,size,CFrame.new(x,y,z)*CFrame.Angles(ax or 0,ay or 0,az or 0),emissive))
    end
    add("Block",p.shell,{.92,.91,.35},0,.66,-.58,-.08)
    add("Block",p.trim,{.77,.58,.16},0,.66,-.81,-.08)
    add("Block",p.accent,{.15,.29,.05},0,.74,-.917,-.08,0,.785,true)
    for _,side in {-1,1} do
        add("Block",p.base,{.17,.86,.16},side*.36,.68,-.86,-.08,0,side*.055)
        add("Block",p.trim,{.19,.16,.20},side*.36,.38,-.90,.17)
    end
    if rig.role=="Phase" then
        add("Cylinder",p.trim,{.76,.20,.20},-.53,.65,-.76,0,0,math.pi/2)
        add("Cylinder",p.accent,{.34,.10,.104},-.54,.63,-.86,0,0,math.pi/2,true)
        add("Block","212731",{.32,.15,.22},.35,1.21,-.66,0,0,-.08)
    else
        for _,x in {-.51,.51} do
            add("Cylinder","493635",{.68,.26,.26},x,.61,-.74,0,0,math.pi/2)
            add("Cylinder",p.trim,{.11,.28,.28},x,.34,-.74,0,0,math.pi/2)
            add("Cylinder",p.trim,{.12,.28,.28},x,.88,-.74,0,0,math.pi/2)
        end
        add("Block",p.base,{.78,.19,.48},0,.22,-.69)
    end
    create(rig,{"fieldkit","body",{0,0,0},gear},nil)
end

local function custom(path, time)
    local at=math.clamp(time,0,#path-1)
    local i=math.floor(at)+1
    local a,b=path[i],path[math.min(i+1,#path)]
    local alpha=at%1
    return function(_,slot)
        return slot and a.r[slot]:Lerp(b.r[slot],alpha) or identity
    end,a.dy+(b.dy-a.dy)*alpha
end

local function smooth(value)
    value=math.clamp(value,0,1)
    return value*value*(3-2*value)
end

function Forge.motion(rig, dt, air, vy, speed, clip, time)
    if clip then
        local path=rig.clips[clip]
        if path then return custom(path,math.clamp(time or 0,0,3)*(#path-1)/3) end
    end
    rig.move=rig.move or 0
    rig.move += (speed-rig.move)*(1-math.exp(-12*dt))
    local move=rig.move
    rig.stride=(rig.stride+dt*(5+move*9)*move)%(math.pi*2)
    if air then
        rig.airtime=(rig.wasAir and rig.airtime or 0)+dt
        rig.land=nil
    elseif rig.wasAir then
        rig.land=0
    elseif rig.land then
        rig.land+=dt
        if rig.land>.32 then rig.land=nil end
    end
    rig.wasAir=air
    rig.age=(rig.age or 0)+dt
    local recovery=rig.land and math.sin(math.pi*math.clamp(rig.land/.32,0,1)) or 0
    local offset=air and 0 or -recovery*.14+(1-move)*math.sin(rig.age*3.2)*.018-move*.04*math.cos(2*rig.stride)
    local tuck=air and smooth((rig.airtime or 0)/.19)*(1-.45*smooth((-vy-7)/25)) or 0
    local reach=air and smooth(-vy/30) or 0
    local lean=(rig.role=="Anchor" and .12 or .17)*move
    return function(n)
        local side=string.find(n,"-",1,true) and -1 or 1
        local phase=rig.stride+(side<0 and math.pi or 0)
        local swing=math.sin(phase)
        local drive=math.max(0, math.sin(phase-.5))
        if n=="root" then return CFrame.Angles(lean+.13*tuck+.28*recovery,.11*math.sin(rig.stride)*move,.044*math.cos(rig.stride)*move) end
        if n=="body" then return CFrame.Angles(.06*tuck+.09*recovery,-.17*math.sin(rig.stride)*move,.055*math.sin(rig.age*2)*(1-move)) end
        if n=="head" then return CFrame.Angles(-lean*.63+.06*reach,.09*math.sin(rig.age)* (1-move),-.031*math.cos(rig.stride)) end
        if n:sub(1,3)=="leg" then return CFrame.Angles(air and (-.11-.66*tuck+side*.17) or (.39+move*.35)*swing*move-.31*recovery,0,side*.033) end
        if n:sub(1,4)=="knee" then return CFrame.Angles(air and (.2+.88*tuck-.20*reach) or drive*(.38+move*.70)*move+.55*recovery,0,0) end
        if n:sub(1,4)=="foot" then return CFrame.Angles(air and (-.22*tuck+.28*reach) or (-.24*drive+.18*swing)*move-.22*recovery,0,0) end
        if n:sub(1,3)=="arm" then return CFrame.Angles(air and (-.31-.58*tuck+.40*reach) or -swing*(.47+.22*move)*move-.24*recovery,0,side*(.09+.18*reach)) end
        if n:sub(1,5)=="elbow" then return CFrame.Angles(air and -.48-.47*tuck or -.17-.47*move-.29*drive*move,0,0) end
        return identity
    end,offset
end
return Forge
