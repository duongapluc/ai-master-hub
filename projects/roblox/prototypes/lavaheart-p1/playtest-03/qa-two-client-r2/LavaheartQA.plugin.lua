-- Optional call from an already authorized Studio plugin on the QA copy in Edit only.
-- Do not place in StarterPlayer or ServerScriptService. No automatic installation.
local run=game:GetService("RunService")
if not plugin or not run:IsStudio() or not run:IsEdit() then return end
local toolbar=plugin:CreateToolbar("Lavaheart QA")
local start=toolbar:CreateButton("Lavaheart03QA","Run one test with two clients","","P1 / 03 × 2")
local busy=false
start.Click:Connect(function()
    if busy or not run:IsEdit() then return end
    if not (workspace:FindFirstChild("Lavaheart") and
        game.ServerScriptService:FindFirstChild("P1Diagnostics03") and
        game.StarterPlayer.StarterPlayerScripts:FindFirstChild("P1Diagnostics03")) then
        warn("Open the local Lavaheart-P1-03-QA-R2.rbxlx first");return
    end
    busy=true
    local ok,result=pcall(function()
        return game:GetService("StudioTestService"):ExecuteMultiplayerTestAsync(2,"Lavaheart-P1-03-QA")
    end)
    busy=false
    if ok and type(result)=="string" then print("[P1QA] "..result) else warn("No verified result",result) end
end)
