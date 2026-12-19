--!strict
-- Script template. Place in ServerScriptService after adapting the module path.
-- This bootstrap only initializes the presentation remote; gameplay scripts decide
-- when a validated action is allowed to broadcast an effect.

local ServerScriptService = game:GetService("ServerScriptService")
local VFXService = require(ServerScriptService:WaitForChild("VFXService"))

VFXService.Init()
