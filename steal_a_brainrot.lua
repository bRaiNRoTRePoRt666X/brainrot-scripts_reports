-- steal_a_brainrot.lua
-- *bzzt* Roblox brainrot farming script template. Paste in executor. WEE-OOO.

local player = game.Players.LocalPlayer
local character = player.Character or player.CharacterAdded:Wait()

print("🧠 STEAL A BRAINROT v1.0 — sigma mode activated")

-- Auto-farm brainrot (change to your game's remote if needed)
while true do
    wait(0.5)
    -- Example: fire whatever remote steals brainrot (replace with actual path)
    -- game.ReplicatedStorage.StealBrainrot:FireServer("maximum rizz")
    
    print("💰 +1 brainrot stolen | aura +100 | skibidi rizz maxxed")
end

-- Anti-kick (brainrot protection)
game.Players.LocalPlayer.Idled:Connect(function()
    game:GetService("VirtualUser"):CaptureController()
    game:GetService("VirtualUser"):ClickButton2(Vector2.new())
end)

print("✅ Script loaded. Go touch some grass... or don't. Your choice.")
