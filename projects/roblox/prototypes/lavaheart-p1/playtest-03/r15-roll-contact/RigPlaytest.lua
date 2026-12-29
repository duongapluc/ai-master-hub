-- Isolated Studio controls, measurements and local motion rehearsal.
local Players=game:GetService("Players")
local Rep=game:GetService("ReplicatedStorage")
local Run=game:GetService("RunService")
local Window=require(Rep:WaitForChild("FrameWindow"))
local Playtest={}
local names={"Lộn trước","Lộn sau","Lộn trái","Lộn phải","Nhảy","Choáng","Suy yếu","Nhiễm độc","Quá nóng","Rét run","Nhiễm điện"}
local cues={"Roll","Roll","Roll","Roll","Lift","Stun","Weak","Poison","Heat","Frost","Static"}
local gain = {Lift=.35,Land=.75,Effort=.46,Stun=.71,Weak=.45,Poison=.36,Heat=.53,Frost=.77,Static=.47}
local function timeline(i,t)
    if i==5 then return {{.55,"Lift"},{.625,"Effort"},{1.625,"Land"}} end
    return {{i<5 and .60 or .41,cues[i]}}
end
function Playtest.start(o)
    local count={}
    local sound=o.sound
    o.sound=function(k,...)
        count[k]=(count[k] or 0)+1
        return sound(k,...)
    end
    local frame=o.make("Frame",o.gui,{Name="Playtest",BackgroundTransparency=.12,BorderSizePixel=0,
        BackgroundColor3=o.ink,Size=UDim2.fromOffset(420,68),Position=UDim2.fromOffset(8,8),AnchorPoint=Vector2.new(0,0)})
    frame.Position=UDim2.new(.5,0,1,-9)
    frame.AnchorPoint=Vector2.new(.5,1)
    local scale=o.make("UIScale",frame,{Scale=1})
    o.round(frame,10)
    local stats=o.label(frame,"Đang đo khung hình…",6,1,407,23,13)
    local toggle=o.label(frame,"R15 · 03",8,26,91,34,13,true)
    local cycle=o.label(frame,"›  Lộn trước",105,26,171,34,14,true)
    local demo=o.label(frame,"XEM THỬ",282,26,130,34,13,true)
    local function fit()
        local c=workspace.CurrentCamera
        if c then scale.Scale=math.clamp((c.ViewportSize.X-18)/420,.55,1) end
    end
    fit();o.gui:GetPropertyChangedSignal("AbsoluteSize"):Connect(fit)
    local selected,playing,started,hotAt,enabled=1,nil,0,nil,true
    local window=Window.new()
    local schedule={}
    local broken=false
    local mover,inspectRoll
    local function stopPreview()
        playing=nil;schedule={};demo.Text="XEM THỬ"
    end
    local function fail()
        broken=true;stopPreview();toggle.Text="AVATAR";enabled=false;toggle.Active=false;window=Window.new()
        o.notify("Rig R15 chưa tải được. Xem lỗi trong Output.")
    end
    local ok,err=pcall(function()
        local visuals=require(Rep:WaitForChild("Showcase"))
        mover,inspectRoll=visuals.start({
            state=o.state,reduced=o.reduced,failed=fail,
            preview=function() return playing,os.clock()-started end,
            hot=function()
                if hotAt and os.clock()-hotAt<.65 then return (os.clock()-hotAt)*4 end
            end
        })
    end)
    if not ok then warn("[P1] "..tostring(err));fail() end
    local function flipModel()
        if not mover or broken then return end
        enabled=not enabled;mover(enabled);stopPreview()
        toggle.Text=enabled and "R15 · 03" or "AVATAR"
        window=Window.new();stats.Text="Đang đo lại…"
    end
    toggle.Activated:Connect(flipModel)
    cycle.Activated:Connect(function()
        stopPreview();selected=selected%#names+1
        cycle.Text="›  "..names[selected]
    end)
    local function runPreview()
        if playing then stopPreview();return end
        local state=o.state()
        if not enabled or not state or state.step=="wait" or state.reconnect then
            o.notify("Cần đủ cặp và bật R15 03.");return
        end
        if not (state.step=="won" or (state.leg==1 and state.step=="signal")) then
            o.notify("Xem động tác ở đầu lượt hoặc sau CP1.");return
        end
        started=os.clock();playing=selected;schedule=timeline(playing)
        demo.Text="DỪNG"
        print("[P1][local demo] "..names[selected])
    end
    demo.Activated:Connect(runPreview)
    Playtest.qa={
        state=o.state,command=o.command,count=count,ids=o.configured,
        model=function(on)
            assert(not broken and mover, "visual layer unavailable")
            if enabled~=on then flipModel() end
        end,
        reduced=function(on) if o.reduced()~=on then o.fx() end end,
        inspectRoll=function(index,client)
            assert(not playing and inspectRoll,"roll viewer is not ready")
            return inspectRoll(index,client)
        end,
        preview=function(index)
            assert(not playing and names[index],"preview busy or invalid")
            selected=index
            cycle.Text="›  "..names[index]
            runPreview()
            assert(playing==index,"preview not started")
        end,
    }
    local bound,hook
    local function bind(c)
        if Players.LocalPlayer.Character~=c then return end
        if hook then hook:Disconnect();hook=nil end
        bound=c
        local h=c:WaitForChild("Humanoid",12)
        if not h or bound~=c then return end
        local airborne=false
        hook=h.StateChanged:Connect(function(_,nextState)
            if nextState==Enum.HumanoidStateType.Jumping then
                if not airborne then o.sound("Lift",.34);o.sound("Effort",.42) end
                airborne=true
            elseif nextState==Enum.HumanoidStateType.Freefall then airborne=true
            elseif nextState==Enum.HumanoidStateType.Landed and airborne then
                airborne=false;o.sound("Land",.73)
            elseif nextState==Enum.HumanoidStateType.Dead then airborne=false end
        end)
    end
    Players.LocalPlayer.CharacterAdded:Connect(bind)
    if Players.LocalPlayer.Character then task.spawn(bind,Players.LocalPlayer.Character) end
    Run.PreRender:Connect(function(dt)
        if playing then
            local t=os.clock()-started
            if t>=3 then stopPreview()
            else
                while schedule[1] and schedule[1][1]<=t do
                    local cue=table.remove(schedule,1)[2]
                    o.sound(cue,gain[cue] or .55)
                end
            end
        end
        local report=window:add(dt)
        if not report then return end
        local state=o.state()
        local detail=string.format("%.0f FPS  ·  P95 %.1f ms  ·  >50 ms: %d  ·  Âm %d/16",
            report.fps,report.p95,report.slow,o.configured)
        stats.Text=detail
        print(string.format("[P1][client] %s mode=%s epoch=%s stage=%s n=%d dt=%.2f %s",
            state and state.role or "?",toggle.Text,state and state.epoch or 0,state and state.step or "?",report.frames,report.seconds,detail))
    end)
    return function(state)
        print(string.format("[P1][state] role=%s epoch=%d serial=%d leg=%d stage=%s",state.role,state.epoch,state.serial,state.leg,state.step))
        if state.cue=="relay" and not o.reduced() then hotAt=os.clock();o.sound("Heat",.18) end
        if state.cue=="reset" or state.step=="wait" or state.reconnect then hotAt=nil;stopPreview() end
        if playing and state.step~="signal" and state.step~="won" then stopPreview() end
    end
end
return Playtest
