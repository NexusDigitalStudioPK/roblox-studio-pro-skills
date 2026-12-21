---
name: roblox-performance-optimization
description: >
  Profiles and fixes Roblox frame-rate and memory problems by measurement:
  CPU vs GPU bound, MicroProfiler, draw calls, part and instance counts,
  streaming, overdraw, GC spikes, connection leaks and pooling, with mobile
  budgets. Use for low FPS, stutter, a first-use hitch, or before claiming an
  optimization.
---

# Roblox Performance Optimization

Read `../AGENT_EXECUTION_CONTRACT.md` first. Never claim a performance improvement without before/after measurements using the same method.

## Measure first

1. Reproduce the problem in the actual place on a comparable device or emulator.
2. Record baseline: average FPS, frame time, spikes, memory, instance count, and the scenario (location, player count, actions).
3. Use Studio's MicroProfiler and performance stats to classify:
   - **CPU-bound:** script activity, physics, replication, animation, many connections.
   - **GPU-bound:** overdraw, transparency, lights/shadows, high-poly meshes, particle spam.
   - **Memory/GC:** growing instance counts, leaked connections, large tables rebuilt per frame.
4. Fix the largest measured cost first, then re-measure. Do not micro-optimize unmeasured code.

## Common causes and fixes

| Symptom | Likely cause | Fix |
|---|---|---|
| Steady low FPS, high script time | Per-frame loops over many instances | Event-driven updates, cache references, throttle |
| Spikes every few seconds | GC from per-frame allocations | Reuse tables/objects, avoid string concat in loops |
| FPS drops over time | Leaked connections or instances | Disconnect on cleanup; track owners |
| First-use hitch | Instance creation / asset load | Preload, pool, warm up |
| Mobile-only drops | Overdraw and lights | Reduce transparency layers, shadows, particle rate |
| Physics cost | Many unanchored parts / complex collisions | Anchor static geometry, simple collision fidelity |

## Patterns

```lua
-- Pool + bounded update loop (example)
local RunService = game:GetService("RunService")

local pool: { Part } = {}
local active: { [Part]: boolean } = {}
local MAX_ACTIVE = 40
local BUDGET_MS = 1

local function acquire(): Part?
	if #active >= MAX_ACTIVE then
		return nil
	end
	local part = table.remove(pool) or Instance.new("Part")
	part.Anchored = true
	part.CanCollide = false
	part.CanTouch = false
	part.CanQuery = false
	active[part] = true
	return part
end

local function release(part: Part)
	active[part] = nil
	part.Parent = nil
	table.insert(pool, part)
end

-- Budget work per frame instead of doing everything at once.
local queue: { () -> () } = {}
RunService.Heartbeat:Connect(function(delta)
	local frameStart = os.clock()
	while #queue > 0 and (os.clock() - frameStart) * 1000 < BUDGET_MS do
		local task = table.remove(queue, 1)
		if task then
			task()
		end
	end
end)
```

## Server and network budgets

- Bound replicated instances and remote payload sizes; batch updates.
- Use `StreamingEnabled` deliberately for large worlds, and test spawn/streaming boundaries.
- Avoid `FireAllClients` with large tables; send IDs.
- Cap particles, lights, concurrent effects and sound instances per player.

## Assets and rendering

- Turn off `CanQuery`, `CanTouch`, `CastShadow` where not needed on decorative parts.
- Prefer a few merged meshes or Texture/SurfaceAppearance over many small parts.
- Reduce transparent overlapping surfaces (worst on mobile).
- Use LODs/meshes for distant detail, and avoid full Workspace descendant scans every frame.

## Verify

- Same scenario, same device/emulator, same method; report before/after numbers and variance.
- Check that functionality and visuals did not regress.
- State what remains slow and what was not tested (other devices, network conditions).

## Acceptance checks

- Baseline and after measurements exist with the method and scenario recorded.
- The fix targets the measured bottleneck, not a guess.
- No per-frame unbounded loops or leaked connections were introduced.
- Mobile/low-end behavior is considered and tested where possible.
- The report separates measured improvements from expectations.

## Peer skills

- `../roblox-game-polish/SKILL.md` — routed specialist dependency.
- `../roblox-custom-vfx/SKILL.md` — routed specialist dependency.
- `../roblox-testing-qa/SKILL.md` — routed specialist dependency.

## Starter templates

- `../scripts/InstancePool.luau` — bounded object pooling starter.

## Sources

- Roblox performance optimization documentation: https://create.roblox.com/docs/performance-optimization
- Roblox scripting documentation: https://create.roblox.com/docs/scripting
