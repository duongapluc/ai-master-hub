-- Local two-client Studio run only. This script has no gameplay privileges or game state access.
local run=game:GetService("RunService")
if not run:IsStudio() or not run:IsRunning() then return end
local players=game:GetService("Players")
local rep=game:GetService("ReplicatedStorage")
local rpc=Instance.new("RemoteEvent")
rpc.Name="P1Diagnostics"
local ready,party,received,pending={},{},{},{}
local lines={}
local seq=0
local done=false
local function log(line)
    print("[P1QA] "..line)
    table.insert(lines,line)
end
local function endRun(ok,why)
    if done then return end
    done=true
    if not ok then
        local message=tostring(why):gsub("[\r\n]"," "):sub(1,340)
        log("STOP | "..message)
    end
    log(ok and "COMPLETE | scripted checks only" or "INCOMPLETE | see the last checkpoint")
    log("Audio playback and subjective visual quality: NOT VERIFIED")
    local report=table.concat(lines,"\n")
    rpc:FireAllClients(-1,"finish",report)
    -- This opt-in route is used only when launched by a StudioTestService plugin.
    task.delay(2,function()
        local service=game:GetService("StudioTestService")
        local got,arg=pcall(function() return service:GetTestArgs() end)
        if got and arg=="Lavaheart-P1-03-QA" then service:EndTest(report) end
    end)
end
rpc.OnServerEvent:Connect(function(p,id,ok,val)
    if done then return end
    if id==0 then ready[p]=true;return end
    if id~=seq or pending[p]~=id or received[p] or type(ok)~="boolean" then return end
    if type(val)~="string" or #val>360 or val:find("[\r\n]") then return end
    received[p]={ok,val}
end)
rpc.Parent=rep
local function await(fn,timeout,reason)
    local deadline=os.clock()+timeout
    while not fn() do
        assert(not done,"cancelled")
        assert(os.clock()<deadline,reason)
        task.wait(.08)
    end
end
local function step(name,who,timeout,param)
    assert(not done and #players:GetPlayers()==2,"requires exactly two clients")
    seq=seq+1
    local current=seq
    received={};pending={}
    print("[P1QA] BEGIN "..name)
    for i,p in ipairs(party) do
        if not who or i==who then
            pending[p]=current
            rpc:FireClient(p,current,name,i,param)
        end
    end
    await(function()
        for p in pairs(pending) do if not received[p] then return false end end
        return true
    end,timeout or 9,name.." timed out")
    local ans={}
    for i,p in ipairs(party) do
        if pending[p] then
            if not received[p][1] then error(name.." C"..i.." | "..received[p][2],0) end
            ans[i]=received[p][2]
            -- Fail closed if either script is outdated or the evidence is absent.
            local expected
            if name=="fall" and i==1 then expected="Lift=0 Effort=0 Land=1"
            elseif name=="jump" or name=="preview" then expected="Lift=1 Effort=1 Land=1" end
            if expected and ans[i]~=expected then
                error(name.." C"..i.." | invalid cue report | expected "..expected.." | received "..ans[i],0)
            end
        end
    end
    return ans
end
local function both(key,t,arg) return step(key,nil,t,arg) end
local function single(i,key,arg) return step(key,i,10,arg)[i] end
local function sync(stage,leg,actor)
    local a=both("sync",10,{stage,leg,actor})
    assert(a[1]==a[2],"clients disagree on epoch / serial / leg / stage")
    return a[1]
end
local function checkRejection(command,expected,actor,leg,before)
    local result=both(command,22,actor)
    local who=result[1]==expected and 1 or result[2]==expected and 2
    assert(who and result[3-who]=="observer","QA 05 invalid rejection report | expected "..expected)
    assert(sync("choose",leg,actor)==before,"QA 05 changed the choose state")
    log("QA 05 | "..expected.." | C"..who.." "..actor.." | both unchanged "..before)
end
local function bridge(leg,fall)
    local first=leg==1 and "Phase" or "Anchor"
    local second=leg==1 and "Anchor" or "Phase"
    sync("signal",leg,first)
    both("approach")
    both("mark",8,first)
    local before=sync("choose",leg,second)
    if fall then
        checkRejection("badPosition","out-of-range",second,leg,before)
        checkRejection("badLane","wrong-lane",second,leg,before)
    end
    both("choose",8,second)
    if leg==2 then
        sync("lock",2,"Anchor")
        both("lock",8,"Anchor")
    end
    if fall then
        local effect=both("fall",12)
        sync("signal",1,"Phase")
        log("Fall during lift | reset, roles retained | C1 "..effect[1])
        return
    end
    sync("walk",leg,"")
    both("cross",20,leg)
    single(1,"enter",leg)
    task.wait(.56)
    sync("walk",leg,"")
    single(2,"enter",leg)
    if leg==1 then sync("signal",2,"Anchor") else sync("won",2,"") end
    log(leg==1 and "Relay | waited for both, Anchor now starts" or "CP1 | both crossed, one arrival insufficient")
    if leg==1 then
        local heat=both("rigHeat",8)
        log("R15 natural Relay heat | C1 "..heat[1].." | C2 "..heat[2])
    end
end
local function test()
    await(function()
        local ps=players:GetPlayers()
        assert(#ps<=2,"more than two clients")
        if #ps==2 and ready[ps[1]] and ready[ps[2]] then party=ps;return true end
    end,85,"start Server & Clients with exactly 2 clients; verify both HUDs")
    log("Lavaheart P1 / 03 QA R2  |  two Studio clients connected")
    log("R15 Motion 03 revision | floor contact 144 frames per direction")
    local start=both("start",100)
    assert(start[1]:match("^%a+")~=start[2]:match("^%a+"),"roles are not distinct")
    log("Base avatar, not custom rig | C1 "..start[1].." | C2 "..start[2])
    sync("signal",1,"Phase")
    local rig=both("rigStructure",10)
    log("R15 custom segments and mounts | C1 "..rig[1].." | C2 "..rig[2])
    for clip=1,4 do
        local frames=both("rollFrames",90,clip)
        log("Roll "..clip.." inspected | C1 "..frames[1].." | C2 "..frames[2])
    end
    local walk=both("rigWalk",12)
    log("R15 native stride | C1 "..walk[1].." | C2 "..walk[2])
    both("fx",10)
    log("Both clients | private clue fields, moving bubbles, reduced VFX")
    log("FPS / P95 ms / frames >50ms  [3 x 5s per client]")
    for _,mode in ipairs({"MODEL","AVATAR"}) do
        both("prepareMode",65,mode)
        local sample=both("measure",45,mode)
        for i,v in ipairs(sample) do log("C"..i.." "..mode.."  "..v) end
    end
    both("model",65)
    bridge(1,true)
    local jump=both("jump",13)
    log("Jump requests | C1 "..jump[1].." | C2 "..jump[2])
    local preview=both("preview",54)
    log("11 previews | jump requests | C1 "..preview[1].." | C2 "..preview[2])
    single(1,"ping","wait")
    both("heard",6,"wait")
    single(2,"ping","go")
    both("heard",6,"go")
    log("Wait / go | sent and received both ways")
    bridge(1,false)
    bridge(2,false)
    single(1,"vote")
    both("oneVote")
    single(2,"vote")
    both("newRound")
    sync("signal",1,"Phase")
    log("Replay | two votes required, new round synchronized")
end
task.delay(450,function() endRun(false,"watchdog timeout") end)
local ok,why=pcall(test)
endRun(ok,why)
