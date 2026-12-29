-- Runs only in the separate two-client Studio test place. No network traffic outside this session.
local run=game:GetService("RunService")
if not run:IsStudio() or not run:IsRunning() then return end
local rep=game:GetService("ReplicatedStorage")
local players=game:GetService("Players")
local me=players.LocalPlayer
local rpc=rep:WaitForChild("P1Diagnostics",30)
local event=rep:WaitForChild("LavaSignal",30)
if not rpc or not event then warn("[P1QA] missing server");return end
local P=require(rep:WaitForChild("Playtest"))
local Window=require(rep:WaitForChild("FrameWindow"))
local ended,active=false,false
local lastPing,rejection
local camera,controls,original,role,epoch
local gui=Instance.new("ScreenGui")
gui.Name="P1QA";gui.ResetOnSpawn=false;gui.DisplayOrder=30;gui.Parent=me:WaitForChild("PlayerGui")
local bar=Instance.new("TextLabel");bar.Parent=gui
bar.Position=UDim2.new(.06,0,.73,0);bar.Size=UDim2.new(.88,0,0,28)
bar.BackgroundColor3=Color3.fromRGB(20,30,51);bar.TextColor3=Color3.fromRGB(112,249,225)
bar.Font=Enum.Font.GothamBold;bar.TextSize=14;bar.Text="P1 / 03 R15   •   Đang chờ đủ hai client"
local rejectionReasons={
    ["Chưa khớp. Đọc lại vết nứt và vòng neo."]="wrong-lane",
    ["Đến gần mép cầu, bên trong hai cột sáng."]="out-of-range",
}
event.OnClientEvent:Connect(function(key,data,value)
    if key=="ping" then
        lastPing=value
    elseif key=="message" and rejection and not rejection.reason then
        local state=P.qa.state()
        if state.epoch==rejection.epoch and state.serial==rejection.serial
            and state.leg==rejection.leg and state.step=="choose" and state.actor==rejection.role
            and state.role==rejection.role then
            rejection.reason=rejectionReasons[data] or "unexpected-message"
        end
    end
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
    bar.Text="P1 / 03 R15   •   Sao chép kết quả trước khi chọn End Session"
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
    error(type(why)=="function" and why() or why)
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
    local phase,anchor
    for _,p in ipairs(players:GetPlayers()) do
        local c=p.Character
        if c then phase=phase or c:FindFirstChild("P1_Phase");anchor=anchor or c:FindFirstChild("P1_Anchor") end
    end
    return phase,anchor
end
local function verifyRig()
    local a,b=models()
    assert(a and b and a.Parent~=b.Parent,"both custom R15 characters required")
    local results={}
    for _,model in ipairs({a,b}) do
        assert(model:GetAttribute("Motion03") and model:GetAttribute("Segments")==15,"missing Motion 03 rig")
        local count=0
        for _,part in ipairs(model:GetChildren()) do
            if part:IsA("BasePart") and part:GetAttribute("R15Part") then
                local weld=part:FindFirstChild("R15AppearanceMount")
                assert(weld and weld.Part0==model.Parent:FindFirstChild(part:GetAttribute("R15Part"))
                    and weld.Part1==part and not part.Anchored and not part.CanCollide
                    and not part.CanQuery and not part.CanTouch and part.Massless,"bad R15 skin mount")
                local shapes=0
                for _,piece in ipairs(part:GetChildren()) do
                    if piece:IsA("BasePart") then
                        assert(piece.Massless and not piece.CanCollide and not piece.CanTouch and not piece.CanQuery,
                            "physical GLB detail")
                        shapes+=1
                    end
                end
                assert(shapes==part:GetAttribute("ShapeCount") and shapes>0,"empty appearance segment")
                count+=1
            end
        end
        assert(count==15,"not all 15 segments visible")
        table.insert(results,string.format("%s=%d/%d",model.Name,count,model:GetAttribute("Shapes")))
    end
    return table.concat(results," ")
end
local function avatarsReady(s)
    local count=0
    for _,p in ipairs(players:GetPlayers()) do
        if p.UserId==s.slot1 or p.UserId==s.slot2 then
            local character=p.Character
            local humanoid=character and character:FindFirstChildOfClass("Humanoid")
            if humanoid and humanoid.Health>0 and character:FindFirstChild("HumanoidRootPart")
                and character:IsDescendantOf(workspace) then
                count=count+1
            end
        end
    end
    return count
end
local function verifyMode(on)
    local phase,anchor=models()
    if on then
        return phase and phase:FindFirstChild("head") and anchor and anchor:FindFirstChild("head")
    end
    return not phase and not anchor
end
local function mode(on,seconds)
    P.qa.model(on)
    waitFor(function() return verifyMode(on) end,seconds or 55,function()
        local phase,anchor=models()
        return string.format("model transition to %s | avatars=%d/2 currentCamera=%s | Phase=%s Anchor=%s",
            on and "MODEL" or "AVATAR",avatarsReady(state()),tostring(camera==workspace.CurrentCamera),
            phase and (phase:FindFirstChild("head") and "ready" or "no-head") or "missing",
            anchor and (anchor:FindFirstChild("head") and "ready" or "no-head") or "missing")
    end)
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
        waitFor(function()
            return avatarsReady(state())==2 and camera==workspace.CurrentCamera
                and camera.CameraType==Enum.CameraType.Scriptable
                and (camera.Focus.Position-camera.CFrame.Position).Magnitude>=1
        end,18,function()
            return string.format("avatar/camera readiness | avatars=%d/2 currentCamera=%s",
                avatarsReady(state()),tostring(camera==workspace.CurrentCamera))
        end)
        local started=os.clock()
        mode(true,65)
        return string.format("%s %s %d/16 IDs | avatars=2/2 models=2/2 modelWait=%.2fs",
            role,h.RigType.Name,P.qa.ids,os.clock()-started)
    end
    local q=P.qa
    if name=="rigStructure" then
        return verifyRig()
    elseif name=="rollFrames" then
        bar.Text=string.format("R15  •  frame-by-frame  •  %d/4",arg)
        return q.inspectRoll(arg,i)
    elseif name=="rigWalk" then
        verifyRig()
        local root,h=body()
        local foot=me.Character.LeftUpperLeg
        local skin=models()
        if skin.Parent~=me.Character then local _,anchor=models();skin=anchor end
        local piece=assert(skin:FindFirstChild("LeftUpperLeg"))
        local mount=assert(piece:FindFirstChild("R15AppearanceMount"))
        local origin,base=root.Position,root.CFrame:ToObjectSpace(foot.CFrame)
        local moveTo=origin+Vector3.new(0,0,-6)
        local changed=false
        h:MoveTo(moveTo)
        waitFor(function()
            local current=root.CFrame:ToObjectSpace(foot.CFrame)
            local _,angle=(base:Inverse()*current):ToAxisAngle()
            changed=changed or math.abs(angle)>.10
            return (root.Position-origin).Magnitude>4 and changed
        end,6,"R15 native stride or advance absent")
        local errorOffset=(piece.Position-(foot.CFrame*mount.C0).Position).Magnitude
        assert(errorOffset<.45,"skin failed to follow moving limb")
        h:Move(Vector3.zero,false)
        return string.format("walk %.2f studs | skin offset %.3f | speed %.0f",(root.Position-origin).Magnitude,errorOffset,h.WalkSpeed)
    elseif name=="rigHeat" then
        verifyRig()
        local a,b=models()
        waitFor(function() return a:GetAttribute("LastHeatSeconds") and b:GetAttribute("LastHeatSeconds") end,2,"heat did not finish")
        local one,two=a:GetAttribute("LastHeatSeconds"),b:GetAttribute("LastHeatSeconds")
        assert(one>=.5 and one<=.74 and two>=.5 and two<=.74,"heat duration outside render tolerance")
        local _,h=body()
        assert(h.Health==h.MaxHealth,"heat damaged player")
        return string.format("Phase %.3f s / Anchor %.3f s | speed %.0f health %.0f",one,two,h.WalkSpeed,h.Health)
    elseif name=="sync" then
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
    elseif name=="prepareMode" then
        mode(arg=="MODEL")
    elseif name=="measure" then
        local modelOn=arg=="MODEL"
        -- Both clients have reported their mode ready before the server starts this step.
        task.wait(3)
        assert(verifyMode(modelOn),"model not ready at sample start")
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
        assert(verifyMode(modelOn),"mode changed during sample")
        return string.format("%dx%d ",res.X,res.Y)..table.concat(result,"  ")..(stable and "" or " resized")..(focused and "" or " focus changed")
    elseif name=="model" then mode(true)
    elseif name=="jump" then
        local root,h=body()
        local before=snapshot()
        local role=state().role
        local rig=assert(me.Character:FindFirstChild("P1_"..role))
        local head=assert(rig:FindFirstChild("head"))
        local base=head.Position.Y
        local ground=root.Position.Y
        h.Jump=true
        waitFor(function() return root.Position.Y>ground+.55 and head.Position.Y>base+.40 end,3,"no native jump or R15 skin lift")
        waitFor(function() return h.FloorMaterial~=Enum.Material.Air and math.abs(ground-root.Position.Y)<.5 end,5,"no landing")
        task.wait(.6)
        return checkCues(before,jumpExpected)
    elseif name=="preview" then
        local jumpResult
        for j,k in ipairs({"Roll","Roll","Roll","Roll","Lift","Stun","Weak","Poison","Heat","Frost","Static"}) do
            if ended then return "cancelled" end
            bar.Text="P1 / 03 R15    •    "..i.."    /    Animation "..j.." / 11"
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
    elseif name=="badPosition" or name=="badLane" then
        if state().role~=arg then return "observer" end
        local probe=state()
        assert(probe.actor==arg and probe.step=="choose" and probe.leg==1 and probe.public,"wrong turn for QA 05")
        local outside=name=="badPosition"
        if outside then walk(sign*2.3,-17) else task.wait(.26) end
        local s=state()
        assert(s.epoch==probe.epoch and s.serial==probe.serial,"QA 05 state changed before action")
        local sample={epoch=s.epoch,serial=s.serial,leg=s.leg,role=s.role}
        rejection=sample
        q.command("act",s.public)
        waitFor(function() return sample.reason end,3,"QA 05 no rejection")
        rejection=nil
        local expected=outside and "out-of-range" or "wrong-lane"
        assert(sample.reason==expected,"QA 05 expected "..expected.." received "..sample.reason)
        if outside then walk(sign*2.3,-4) end
        return sample.reason
    elseif name=="mark" or name=="lock" or name=="choose" then
        if state().role==arg then
            task.wait(.26)
            local s=state()
            assert(s.actor==s.role,"wrong turn")
            local pick
            if name=="mark" then pick=s.private
            elseif name=="lock" then pick=s.path
            else pick=6-s.public-s.private end
            q.command("act",pick)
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
    bar.Text="P1 / 03 R15    •    C"..i.."    /    "..name
    local ok,value=pcall(op,name,i,arg)
    active=false
    rejection=nil
    if not ended then rpc:FireServer(id,ok,tostring(value):gsub("[\r\n]"," "):sub(1,300)) end
end)
rpc:FireServer(0)
task.delay(470,function() finish("Timeout. End Session and check Output.") end)
