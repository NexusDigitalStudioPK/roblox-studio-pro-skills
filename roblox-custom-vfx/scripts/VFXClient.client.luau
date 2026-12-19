--!strict
-- LocalScript template. Put in StarterPlayerScripts and adapt module path.
-- Client renders only server-approved cosmetic packets; it never requests outcomes.

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Players = game:GetService("Players")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local VFXController = require(script.Parent:WaitForChild("VFXController"))

local folder = ReplicatedStorage:WaitForChild("VFXRemotes")
local event = folder:WaitForChild("PlayEffect") :: RemoteEvent

event.OnClientEvent:Connect(function(packet)
	-- Respect reduced motion where supported; retain essential gameplay telegraphs.
	local ok, reducedMotion = pcall(function()
		return game:GetService("GuiService").ReducedMotionEnabled
	end)
	if ok and reducedMotion == true and packet.effectId ~= "AbilityImpact" then
		return
	end
	VFXController.Play(packet)
end)
