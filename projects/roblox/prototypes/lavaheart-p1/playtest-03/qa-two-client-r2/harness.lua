-- Appended to the bundle's session.lua setup in a test process. No Studio or real framerate.
local t=0
local scheduled={}
local function schedule(delay,fn)
    table.insert(scheduled,{at=t+delay,co=coroutine.create(fn)})
end
local tasks={wait=function(d)return coroutine.yield(d or .04) end,delay=schedule}
local function sig()
    local s={}
    function s:Connect(f) self.fn=f;return {Disconnect=inert} end
    function s:dispatch(...)
        if not self.fn then return end
        local args={...}
        schedule(.03,function()self.fn(table.unpack(args)) end)
    end
    return s
end
local relay={OnServerEvent=signal()}
local clients={}
local report,timeout=nil,false
local events={}
function relay:FireClient(p,...) clients[p].OnClientEvent:dispatch(...) end
function relay:FireAllClients(i,k,d)
    report=d
    for _,a in pairs(clients) do a.OnClientEvent:dispatch(i,k,d) end
end
local function qaEnv()
    local env=setmetatable({task=tasks,os={clock=function()return t end},print=inert},{__index=base})
    env.Instance={new=function(k) return k=="RemoteEvent" and relay or obj() end}
    env.Enum=setmetatable({},{__index=function()return {} end})
    return env
end
local sr=qaEnv()
local studio={IsStudio=function()return true end,IsRunning=function()return true end}
local ss={Players=players,RunService=studio,ReplicatedStorage=services.ReplicatedStorage,
    StudioTestService={GetTestArgs=inert}}
sr.game={GetService=function(_,k)return ss[k] end}
local scriptRoot=arg[2].."/"
schedule(0,assert(loadfile(scriptRoot.."Diagnostics.server.lua","t",sr)))
local config=arg[1]
local function inject(key,index)
    return config==key.."_"..index
end
local function testClient(index)
    local p=person()
    p.WaitForChild=function(self,k)return self[k]end
    p.PlayerScripts=obj({PlayerModule=1})
    local root=p.Character.HumanoidRootPart
    local h=p.Character.Humanoid
    h.FloorMaterial="Rock";h.RigType={Name="R15"}
    local c={OnClientEvent=sig()}
    local ev={OnClientEvent=signal()}
    clients[p]=c;events[p]=ev
    local function makeV(x,y,z)return {X=x,Y=y,Z=z,Magnitude=math.sqrt(x*x+y*y+z*z)}end
    local cs=qaEnv()
    local showing,reduced=true,false
    local modelReadyAt
    local head={CFrame={}};local proxy={FindFirstChild=function()return head end}
    local bubble={Position={Y=0}}
    local myworld={Lavaheart={Boil={FindFirstChild=function()return bubble end}},
        CurrentCamera={ViewportSize=vec(800,600,0)}}
    function myworld:FindFirstChild(k)
        if showing and (k~="P1_Anchor" or not (inject("model_delay",index) or inject("model_missing",index))
            or (modelReadyAt and t>=modelReadyAt and not inject("model_missing",index))) then return proxy end
    end
    run.Heartbeat:Connect(function() if not reduced then bubble.Position.Y=math.sin(t*3) end end)
    -- Seed the counters to ensure that each test measures increments, not lifetime totals.
    local q={ids=0,count={Lift=5,Effort=9,Land=4},state=function()
        local s=snapshots[p]
        if s and inject("drift",index) then return setmetatable({serial=s.serial+1},{__index=s}) end
        if s and inject("early",index) then return setmetatable({path=1},{__index=s}) end
        return s
    end,
        reduced=function(value)reduced=value end,model=function(value)
            showing=value
            if value and not modelReadyAt then modelReadyAt=t+6 end
        end}
    local function cue(k) q.count[k]=(q.count[k] or 0)+1 end
    function q.preview(i)
        if not inject("frozen",index) then head.CFrame={} end
        local k=({"Roll","Roll","Roll","Roll","Lift","Stun","Weak","Poison","Heat","Frost","Static"})[i]
        if i~=5 then cue(k);return end
        for _,key in ipairs({"Lift","Effort","Land"}) do
            if not inject("preview_missing_"..key,index) then cue(key) end
            if inject("preview_duplicate_"..key,index) then cue(key) end
        end
    end
    function q.command(key,v)
        local s=snapshots[p]
        local pos=root.Position
        local movedForProbe=false
        if key=="act" and s.step=="choose" and v==s.public and pos.Z<=11 then
            if config=="bad_lane_silent" then return end
            if config=="bad_lane_out_of_range" then
                movedForProbe=true
                root.Position=vec(0,3,20)
            end
            if config=="bad_lane_other" then
                events[p].OnClientEvent:emit("message","unrelated message")
                return
            end
        end
        remote.OnServerEvent:emit(p,key,s.epoch,s.serial,v)
        if movedForProbe then root.Position=pos end
    end
    function h:MoveTo(to)
        schedule(.25,function()
            if to.Z==-6 then
                root.Position=vec(0,-4,-5)
                h.FloorMaterial="Air"
                if config=="fall_lift" or config=="fall_combined" then cue("Lift") end
                if config=="fall_effort" then cue("Effort") end
                schedule(.29,function()
                    if config~="fall_no_ground" then h.FloorMaterial="Rock" end
                    if config~="fall_missing" then cue("Land") end
                    if config=="fall_duplicate" or config=="fall_combined" then cue("Land") end
                    if config=="fall_late_duplicate" then schedule(.53,function() cue("Land") end) end
                end)
            else root.Position=vec(to.X,3,to.Z) end
        end)
    end
    function h:Move()end
    setmetatable(h,{__newindex=function(self,k,v)
        if k=="Jump" then
            local old=root.Position
            root.Position=vec(old.X,old.Y+2,old.Z)
            if not inject("jump_missing_Lift",index) then cue("Lift") end
            if not inject("jump_missing_Effort",index) then cue("Effort") end
            schedule(.5,function()
                root.Position=old
                if not inject("jump_missing_Land",index) then cue("Land") end
                if inject("jump_duplicate_Land",index) then cue("Land") end
            end)
        else rawset(self,k,v) end
    end})
    function c:FireServer(id,ok,value)
        if config=="missing_report" and index==2 and value=="Lift=1 Effort=1 Land=1" then value="ok" end
        relay.OnServerEvent:emit(p,id,ok,value)
    end
    cs.Enum.Material={Air="Air"}
    local r={P1Diagnostics=c,LavaSignal=ev,Playtest=2,FrameWindow=3}
    r.WaitForChild=function(self,k)return self[k] end
    local rs=setmetatable({PreRender={Wait=function()tasks.wait(.1);return .1 end}},{__index=studio})
    local s={ReplicatedStorage=r,Players={LocalPlayer=p,GetPlayers=function()
        local group={}
        for _,seen in ipairs(players:GetPlayers()) do
            local ch=seen.Character
            local view=ch and setmetatable({IsDescendantOf=function(_,world) return world==myworld end},{__index=ch})
            group[#group+1]={UserId=seen.UserId,Character=view}
        end
        return group
    end},RunService=rs,UserInputService={WindowFocusReleased=sig()}}
    cs.game={GetService=function(_,key)return s[key] end}
    cs.require=function(k)
        if k==1 then return {GetControls=function()return {Disable=inert,Enable=inert} end} end
        if k==2 then return {qa=q} end
        return dofile("src/shared/FrameWindow.lua")
    end
    cs.UDim2={new=inert,fromOffset=inert};cs.workspace=myworld;cs.Vector3={new=makeV,zero=vec(0,0,0)};cs.CFrame={
        new=function(x,y,z) return {Position=Vector3.new(x,y,z)} end,
        lookAt=function(eye) return {Position=Vector3.new(eye.X,eye.Y,eye.Z)} end,
    }
    schedule(.08,assert(loadfile(scriptRoot.."Diagnostics.client.lua","t",cs)))
end
local send=remote.FireClient
function remote:FireClient(p,kind,data)
    send(self,p,kind,data)
    if events[p] then events[p].OnClientEvent:emit(kind,data) end
end
function remote:FireAllClients(...)
    for _,ev in pairs(events) do ev.OnClientEvent:emit(...) end
end
if config=="reversed" then
    draws=11
end
testClient(1)
if config~="missing" then testClient(2) end
-- Only simulate an extra entry in GetPlayers(), never start a third client.
if config=="extra" then table.insert(players.list,{UserId=-3}) end
for stepNum=1,15000 do
    t=stepNum*.02
    run.Heartbeat:emit(.02)
    for i=#scheduled,1,-1 do
        local call=scheduled[i]
        if call.at<=t then
            local ok,nextTime=coroutine.resume(call.co)
            assert(ok,tostring(nextTime))
            if coroutine.status(call.co)=="dead" then table.remove(scheduled,i)
            else call.at=t+nextTime end
        end
    end
    if report and not timeout then timeout=t+.2 end
    if timeout and t>=timeout then break end
end
assert(report,"no report")
print("BEGIN_MOCK_REPORT")
print(report)
