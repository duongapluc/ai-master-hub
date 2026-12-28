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
    local head={CFrame={}};local proxy={FindFirstChild=function()return head end}
    local bubble={Position={Y=0}}
    local myworld={Lavaheart={Boil={FindFirstChild=function()return bubble end}},
        CurrentCamera={ViewportSize=vec(800,600,0)}}
    function myworld:FindFirstChild() if showing then return proxy end end
    run.Heartbeat:Connect(function() if not reduced then bubble.Position.Y=math.sin(t*3) end end)
    local q={ids=0,count={},state=function()return snapshots[p] end,
        reduced=function(value)reduced=value end,model=function(value)showing=value end}
    local function cue(k) q.count[k]=(q.count[k] or 0)+1 end
    function q.preview(i)
        head.CFrame={}
        local k=({"Roll","Roll","Roll","Roll","Lift","Stun","Weak","Poison","Heat","Frost","Static"})[i]
        if i==5 then cue("Land") end
        cue(k)
    end
    function q.command(key,v)
        local s=snapshots[p]
        remote.OnServerEvent:emit(p,key,s.epoch,s.serial,v)
    end
    function h:MoveTo(to)
        schedule(.25,function()
            if to.Z==-6 then root.Position=vec(0,-4,-5)
            else root.Position=vec(to.X,3,to.Z) end
        end)
    end
    function h:Move()end
    setmetatable(h,{__newindex=function(self,k,v)
        if k=="Jump" then
            local old=root.Position
            root.Position=vec(old.X,old.Y+2,old.Z)
            cue("Lift");cue("Effort")
            schedule(.5,function()
                root.Position=old
                cue("Land")
                if config=="dupe" and index==2 then cue("Land") end
            end)
        else rawset(self,k,v) end
    end})
    function c:FireServer(...) relay.OnServerEvent:emit(p,...)end
    local r={P1Diagnostics=c,LavaSignal=ev,Playtest=2,FrameWindow=3}
    r.WaitForChild=function(self,k)return self[k] end
    local rs=setmetatable({PreRender={Wait=function()tasks.wait(.1);return .1 end}},{__index=studio})
    local s={ReplicatedStorage=r,Players={LocalPlayer=p},RunService=rs,UserInputService={WindowFocusReleased=sig()}}
    cs.game={GetService=function(_,key)return s[key] end}
    cs.require=function(k)
        if k==1 then return {GetControls=function()return {Disable=inert,Enable=inert} end} end
        if k==2 then return {qa=q} end
        return dofile("src/shared/FrameWindow.lua")
    end
    cs.UDim2={new=inert,fromOffset=inert};cs.workspace=myworld;cs.Vector3={new=makeV,zero=vec(0,0,0)};cs.CFrame={new=cf,lookAt=cf}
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
if config=="extra" then testClient(3) end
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
local key=({reversed="COMPLETE | scripted",ok="COMPLETE | scripted",missing="start Server & Clients",dupe="physical jump cues",extra="more than two clients"})[config]
if config=="ok" or config=="reversed" then assert(not report:match("INCOMPLETE"),report) end
assert(report:find(key,1,true),report)
if config=="reversed" then assert(report:find("C1 Anchor",1,true)) end
if config=="ok" or config=="reversed" then
    for _,v in ipairs({"C1 MODEL","C2 MODEL","C1 AVATAR","C2 AVATAR","Wrong lane rejected","reset, roles retained","two votes required"}) do assert(report:find(v,1,true),v) end
end
print("QA MOCK PASS "..config.." (synthetic, no Studio)")
