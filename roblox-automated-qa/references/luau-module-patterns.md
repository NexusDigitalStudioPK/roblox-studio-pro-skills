# Typed Luau module pattern

Keep deterministic rules in a ModuleScript with a narrow contract; keep Instances and service calls at the edge.

```lua
-- ReplicatedStorage/Shared/UpgradeRules.lua
--!strict

export type UpgradeConfig = {
    baseCost: number,
    growth: number,
    maxLevel: number,
}

local UpgradeRules = {}

function UpgradeRules.cost(config: UpgradeConfig, currentLevel: number): number
    assert(currentLevel >= 0 and currentLevel < config.maxLevel, "level out of range")
    return math.floor(config.baseCost * (config.growth ^ currentLevel))
end

return UpgradeRules
```

Test the pure function with boundary values (level 0, max-1, max, negative, malformed config) before wiring it to UI or remotes. Keep validation at the server boundary even when a pure module validates internal assumptions.

References:
- https://create.roblox.com/docs/luau/type-checking
- https://create.roblox.com/docs/scripting/modular-code
