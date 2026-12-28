-- Runs only in the separate two-client Studio test place. No network traffic outside this session.
local run=game:GetService("RunService")
if not run:IsStudio() or not run:IsRunning() then return end
local rep=game:GetService("ReplicatedStorage")
local me=game:GetService("Players").LocalPlayer
local rpc=rep:WaitForChild("P1Diagnostics",30)
local event=rep:WaitForChild("LavaSignal",30)
if not rpc or not event then warn("[P1QA] missing server");return end
local P=require(rep:WaitForChild("Playtest"))
local Window=require(rep:WaitForChild("FrameWindow"))
local ended,active=false,false
local lastPing,notices=nil,0
local camera,controls,original,role,epoch
local gui=Instance.new("ScreenGui")
gui.Name="P1QA";gui.ResetOnSpawn=false;gui.DisplayOrder=30;gui.Parent=me:WaitForChild("PlayerGui")
local bar=Instance.new("TextLabel");bar.Parent=gui
bar.Position=UDim2.new(.06,0,.73,0);bar.Size=UDim2.new(.88,0,0,28)
bar.BackgroundColor3=Color3.fromRGB(20,30,51);bar.TextColor3=Color3.fromRGB(112,249,225)
bar.Font=Enum.Font.GothamBold;bar.TextSize=14;bar.Text="P1 / 03 R2   •   Đang chờ đủ hai client"
event.OnClientEvent:Connect(function(key,_,value)
    if key=="ping" then lastPing=value elseif key=="message" then notices=notices+1 end
end)
local function finish(text)
    if ended then return end
    ended=true
    if controls then pcall(function() controls:Enable() end) end
    if camera and original then
        camera.CFrame=original[1];camera.Focus=original[2];camera.CameraType=original[3]
    end
    if P.qa then pcall(function() P.qa.model(true);P.qa.reduced(false) end) end
    bar.Position=UDim2.new(.04,0,.04,0);bar.Size=UDim2.new(.92,0,0,32)
    bar.Text="P1 / 03 R2   •   Sao chép kết quả trước khi chọn End Session"
    local scroll=Instance.new("ScrollingFrame")
    scroll.Size=UDim2.new(.92,0,.90,-34);scroll.Position=UDim2.new(.04,0,.04,34)
    scroll.BackgroundColor3=Color3.fromRGB(17,24,39);scroll.BorderSizePixel=0
    scroll.ScrollBarThickness=9;scroll.CanvasSize=UDim2.new()
    scroll.AutomaticCanvasSize=Enum.AutomaticSize.Y;scroll.Parent=gui
    local b=Instance.new("TextBox");b.MultiLine=true;b.ClearTextOnFocus=false;b.TextEditable=false
    b.Size=UDim2.new(1,-28,0,70);b.Position=UDim2.fromOffset(8,8);b.AutomaticSize=Enum.AutomaticSize.Y
    b.Font=Enum.Font.Code;b.TextSize=14;b.TextWrapped=true
    b.TextXAlignment=Enum.TextXAlignment.Left;b.TextYAlignment=Enum.TextYAlignment.Top
    b.BackgroundColor3=Color3.fromRGB(17,24,39);b.TextColor3=Color3.fromRGB(235,242,252)
    b.Text=text;b.Parent=scroll
    print("[P1QA] "..text)
end
local function waitFor(check,timeout,why)
    local limit=os.clock()+timeout
    repeat
        assert(not ended,"cancelled")
        if check() then return end
        task.wait(.045)
    until os.clock()>=limit
    error(why)
end
local function body()
    local c=assert(me.Character,"character unavailable")
    return assert(c:FindFirstChild("HumanoidRootPart"),"root"),assert(c:FindFirstChildOfClass("Humanoid"),"humanoid")
end
local function state() return P.qa.state() end
local function count(k) return P.qa.count[k] or 0 end

-- Count requests before asset lookup, even when AudioIds is still empty.
-- Each interval uses its own baseline on this client, never a lifetime count.
local measured={"Lift","Effort","Land"}
local jumpExpected={Lift=1,Effort=1,Land=1}
local fallExpected={Lift=0,Effort=0,Land=1}
local function snapshot()
    return {Lift=count("Lift"),Effort=count("Effort"),Land=count("Land")}
end
local function checkCues(before,expected)
    local errors,summary={},{}
    for _,key in ipairs(measured) do
        local actual=count(key)-before[key]
        table.insert(summary,key.."="..actual)
        if actual~=expected[key] then
            table.insert(errors,string.format("%s expected=%d actual=%d",key,expected[key],actual))
        end
    end
    if #errors>0 then error(table.concat(errors,", "),0) end
    return table.concat(summary," ")
end
local function models()
    return workspace:FindFirstChild("P1_Phase"),workspace:FindFirstChild("P1_Anchor")
end
local function mode(on)
    P.qa.model(on)
    waitFor(function()
        local a,b=models()
        return (on and a and b) or (not on and not a and not b)
    end,4,"model transition")
end
local function walk(x,d)
    local root,h=body()
    local target=Vector3.new(x,root.Position.Y,-d)
    h:MoveTo(target)
    waitFor(function()
        return Vector3.new(root.Position.X-x,0,root.Position.Z+d).Magnitude<1.25
    end,6,"waypoint not reached")
    h:Move(Vector3.zero,false);task.wait(.27)
end
local function op(name,i,arg)
    local sign=i==1 and -1 or 1
    if name=="start" then
        waitFor(function() return P.qa and P.qa.state() and P.qa.state().step=="signal" and me.Character and me.Character:FindFirstChild("HumanoidRootPart") and workspace.CurrentCamera end,10,"no signal or HUD")
        local root,h=body()
        role,epoch=state().role,state().epoch
        assert(role=="Anchor" or role=="Phase","missing role")
        controls=require(me.PlayerScripts:WaitForChild("PlayerModule",3)):GetControls()
        controls:Disable()
        camera=workspace.CurrentCamera;original={camera.CFrame,camera.Focus,camera.CameraType}
        camera.CameraType=Enum.CameraType.Scriptable
        camera.CFrame=CFrame.lookAt(Vector3.new(0,10,32),Vector3.new(0,4,-12))
        camera.Focus=CFrame.new(0,4,-12)
        mode(true)
        return role.." "..h.RigType.Name.." "..P.qa.ids.."/16 IDs"
    end
    local q=P.qa
    if name=="sync" then
        waitFor(function()
            local s=state()
            return s.step==arg[1] and s.leg==arg[2] and s.actor==arg[3]
        end,6,"state did not reach "..arg[1])
        local s=state()
        assert(s.private and s.private>=1 and s.private<=3 and not s.hazard and not s.safe,"invalid clue fields")
        if s.step=="signal" then assert(not s.path and not s.public,"early clue") end
        if s.step=="choose" then assert(not s.path and s.public,"early route") end
        return table.concat({s.epoch,s.serial,s.step,s.leg},"/")
    elseif name=="fx" then
        local ball=workspace.Lavaheart.Boil:FindFirstChild("Bubble")
        local function moving()
            local y=ball.Position.Y
            waitFor(function() return math.abs(ball.Position.Y-y)>.04 end,2.3,"bubble static")
        end
        moving();q.reduced(true);task.wait(.2);local y=ball.Position.Y;task.wait(.6)
        assert(math.abs(y-ball.Position.Y)<.001,"VFX toggle ignored")
        q.reduced(false);moving()
    elseif name=="measure" then
        mode(arg=="MODEL")
        task.wait(3)
        local w=Window.new()
        local result={}
        local res=camera.ViewportSize
        local stable=true
        local focused=true
        local input=game:GetService("UserInputService")
        local lost=input.WindowFocusReleased:Connect(function() focused=false end)
        while #result<3 do
            local dt=run.PreRender:Wait()
            if ended then lost:Disconnect();return "cancelled" end
            if res~=camera.ViewportSize then stable=false end
            local report=w:add(dt)
            if report then
                table.insert(result,string.format("%.1f/%.1f/%d",report.fps,report.p95,report.slow))
                print(string.format("[P1QA] C%d %s n=%d dt=%.3f %s",i,arg,report.frames,report.seconds,result[#result]))
            end
        end
        lost:Disconnect()
        local a,b=models()
        assert((arg=="MODEL" and a and b) or (arg=="AVATAR" and not a and not b),"mode changed during sample")
        return string.format("%dx%d ",res.X,res.Y)..table.concat(result,"  ")..(stable and "" or " resized")..(focused and "" or " focus changed")
    elseif name=="model" then mode(true)
    elseif name=="jump" then
        local root,h=body()
        local before=snapshot()
        local ground=root.Position.Y
        h.Jump=true
        waitFor(function() return root.Position.Y>ground+.55 end,3,"no upward motion")
        waitFor(function() return h.FloorMaterial~=Enum.Material.Air and math.abs(ground-root.Position.Y)<.5 end,5,"no landing")
        task.wait(.6)
        return checkCues(before,jumpExpected)
    elseif name=="preview" then
        local jumpResult
        for j,k in ipairs({"Roll","Roll","Roll","Roll","Lift","Stun","Weak","Poison","Heat","Frost","Static"}) do
            if ended then return "cancelled" end
            bar.Text="P1 / 03 R2    •    "..i.."    /    Animation "..j.." / 11"
            local a,b=models()
            local aa,bb=a:FindFirstChild("head"),b:FindFirstChild("head")
            local ca,cb=aa.CFrame,bb.CFrame
            local n=count(k)
            local before=j==5 and snapshot()
            q.preview(j)
            task.wait(.94)
            assert(aa.CFrame~=ca and bb.CFrame~=cb,"no motion "..j)
            task.wait(2.25)
            if j==5 then
                jumpResult=checkCues(before,jumpExpected)
            else
                assert(count(k)==n+1,"cue count "..k)
            end
        end
        return assert(jumpResult,"jump preview was not sampled")
    elseif name=="ping" then q.command("ping",arg)
    elseif name=="heard" then waitFor(function() return lastPing==arg end,3,"missing ping")
    elseif name=="approach" then
        local d=state().leg==1 and -4 or 42
        camera.CFrame=CFrame.lookAt(Vector3.new(0,19,-d+14),Vector3.new(0,0,-d-16))
        camera.Focus=CFrame.new(0,0,-d-16)
        walk(sign*2.3,d)
    elseif name=="mark" or name=="lock" or name=="choose" or name=="badLane" then
        if state().role==arg then
            task.wait(.26)
            local s=state()
            assert(s.actor==s.role,"wrong turn")
            local pick
            if name=="mark" then pick=s.private
            elseif name=="badLane" then pick=s.public
            elseif name=="lock" then pick=s.path
            else pick=6-s.public-s.private end
            local before=notices
            q.command("act",pick)
            if name=="badLane" then waitFor(function() return notices>before end,3,"no rejection") end
        end
    elseif name=="fall" then
        waitFor(function() return state().step=="lift" end,3,"no lift")
        local root,h=body()
        local before=snapshot()
        if i==1 then
            h:MoveTo(Vector3.new(root.Position.X,root.Position.Y,-6))
            waitFor(function() return root.Position.Y<.75 or state().epoch>epoch end,3,"no fall")
            assert(state().step=="lift" or state().epoch>epoch,"fell after lift")
            h:Move(Vector3.zero,false)
        end
        waitFor(function() return state().epoch>epoch and state().step=="signal" end,5,"no reset")
        assert(role==state().role,"role changed on reset")
        epoch=state().epoch
        -- Only C1 walked off the edge. Both clients receive the round reset.
        -- A new epoch alone does not establish landing. Wait for the return
        -- to the starting bank and allow delayed duplicate cues to arrive.
        if i==1 then
            waitFor(function()
                return root.Position.Z>11 and root.Position.Y>0 and h.FloorMaterial~=Enum.Material.Air
            end,1.6,"return to ground not observed after fall")
            task.wait(.85)
            return checkCues(before,fallExpected)
        end
    elseif name=="cross" then
        local x=(state().path-2)*10+sign*1.65
        local d=(arg-1)*46
        walk(x,d-4)
        walk(x,d+15)
        walk(x,d+31.25)
    elseif name=="enter" then walk(sign*2.2,arg==1 and 38 or 88)
    elseif name=="vote" then q.command("act","replay")
    elseif name=="oneVote" then
        waitFor(function() return state().step=="won" and state().votes==1 end,4,"one-vote guard")
    elseif name=="newRound" then
        waitFor(function() return state().epoch>epoch and state().leg==1 end,5,"no replay")
    else error("unknown check") end
    return "ok"
end
rpc.OnClientEvent:Connect(function(id,name,i,arg)
    if id==-1 then finish(i);return end
    if active or ended then return end
    active=true
    bar.Text="P1 / 03 R2    •    C"..i.."    /    "..name
    local ok,value=pcall(op,name,i,arg)
    active=false
    if not ended then rpc:FireServer(id,ok,tostring(value):gsub("[\r\n]"," "):sub(1,300)) end
end)
rpc:FireServer(0)
task.delay(270,function() finish("Timeout. End Session and check Output.") end)
