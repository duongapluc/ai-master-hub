local Players = game:GetService("Players")
local p=Players.LocalPlayer
local world=workspace:WaitForChild("TheAwakening")
local function label(part,text,offset)
    local board=Instance.new("BillboardGui")
    board.Adornee=part
    board.Size=UDim2.fromOffset(168,32)
    board.StudsOffsetWorldSpace=Vector3.new(0,offset,0)
    board.MaxDistance=36
    board.Parent=part
    local t=Instance.new("TextLabel")
    t.Size=UDim2.fromScale(1,1)
    t.Text=text
    t.TextColor3=Color3.fromRGB(230,245,249)
    t.BackgroundColor3=Color3.fromRGB(27,26,32)
    t.BackgroundTransparency=.16
    t.TextSize=16
    t.Font=Enum.Font.GothamMedium
    t.Parent=board
    return t
end
local f=world.Fixtures
label(f.Route,"TẦNG NGHỈ 1 · CHỌN ĐƯỜNG",1.5)
label(f.LongSign,"ĐƯỜNG VÒNG",1.4)
label(f.CallLower,"THANG NÂNG HAI NGƯỜI",1.6)
label(f.Refuge2,"TẦNG NGHỈ 2",1.5)
label(f.Lookout,"GÁC ĐÁ CỔ",1.6)
label(f.PhasePad,"PHASE",1.3)
label(f.AnchorPad,"ANCHOR",1.3)
local sign=label(world.Warning,"ĐỢT LAVA",2)
local screen=Instance.new("ScreenGui")
screen.Name="AwakeningHUD"
screen.ResetOnSpawn=false
screen.Parent=p:WaitForChild("PlayerGui")
local info=Instance.new("TextLabel")
info.Size=UDim2.new(.84,0,0,36)
info.Position=UDim2.new(.08,0,0,94)
info.TextSize=16
info.Font=Enum.Font.GothamMedium
info.TextColor3=Color3.fromRGB(230,245,249)
info.BackgroundColor3=Color3.fromRGB(34,28,30)
info.BackgroundTransparency=.12
info.Parent=screen
local function draw()
    sign.Text=world:GetAttribute("Wave") or "Chờ"
    local root=p.Character and p.Character:FindFirstChild("HumanoidRootPart")
    info.Visible=world:GetAttribute("EnabledFromCP2")==true and root~=nil and root.Position.Z>=112
    info.Text=world:GetAttribute("ExitConfirmed") and "THE AWAKENING · Đã mở cổng cuối"
        or ("THE AWAKENING  |  "..sign.Text..(world:GetAttribute("RoutePing") and "  |  Phase đã ping tuyến" or ""))
end
for _,name in {"EnabledFromCP2","ExitConfirmed","Wave","RoutePing"} do world:GetAttributeChangedSignal(name):Connect(draw) end
draw()
print("[AWA] client ready")
while task.wait(.35) do draw() end
