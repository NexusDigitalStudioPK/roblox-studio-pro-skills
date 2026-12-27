# Deterministic procedural layout

Keep the generator deterministic and separate from the live DataModel. Validate the generated layout before creating Instances.

```lua
-- Pure layout sampling: same seed and parameters produce the same choices.
local function makeRoomPlan(seed: number, count: number)
    assert(count >= 1 and count <= 100, "count out of range")
    local rng = Random.new(seed)
    local plan = table.create(count)

    for index = 1, count do
        local width = rng:NextInteger(12, 24)
        local depth = rng:NextInteger(12, 24)
        local turn = rng:NextInteger(0, 3)
        plan[index] = {
            id = index,
            width = width,
            depth = depth,
            quarterTurns = turn,
        }
    end

    return plan
end
```

This example only demonstrates deterministic parameter sampling; it is not a complete dungeon generator. A production generator must also validate:
- Connectivity from spawn to every required objective.
- No overlapping room bounds or impossible door connections.
- Reachable spawn and exit, safe spawn separation and minimum route width.
- Bounds, maximum part count and generation time.
- Stable seed plus generator version for reproducibility.
- Deterministic failure output when constraints cannot be satisfied.

Generate a plain plan first, validate it, then instantiate the accepted plan. Do not let an invalid partial plan mutate the live map.
