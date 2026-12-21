--!strict
-- Read-only by default. This template reports likely candidates only.
-- No geometry, lighting, anchoring, collision or UI changes are made.
local APPLY_FIXES = false -- Explicitly review and opt in before adding any mutation.
local TARGET_ROOT = workspace
local MAX_REPORTS = 80

local findings = 0
local function report(message: string, instance: Instance)
	if findings >= MAX_REPORTS then
		return
	end
	findings += 1
	warn("[QualityAudit] " .. message .. " | " .. instance:GetFullName())
end

for _, instance in ipairs(TARGET_ROOT:GetDescendants()) do
	if instance:IsA("BasePart") then
		if instance.Size.X <= 0 or instance.Size.Y <= 0 or instance.Size.Z <= 0 then
			report("Non-positive part dimension", instance)
		end
		if instance.Transparency < 0 or instance.Transparency > 1 then
			report("Transparency outside expected range", instance)
		end
		-- Unanchored is not inherently a defect: vehicles, doors and physics props may move.
		if not instance.Anchored and not instance:IsDescendantOf(workspace.Terrain) then
			-- Deliberately informational, not an automatic finding or fix.
		end
	end
end

print(string.format("[QualityAudit] Complete. Candidate reports: %d. APPLY_FIXES=%s", findings, tostring(APPLY_FIXES)))
if APPLY_FIXES then
	warn(
		"[QualityAudit] No generic fixes are implemented in this template. Add a narrowly scoped, reviewed fix for an explicitly approved target."
	)
end
