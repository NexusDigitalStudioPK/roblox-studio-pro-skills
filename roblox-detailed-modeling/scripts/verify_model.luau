-- Read-only model / Tool verifier. Run in Studio Command Bar or execute_luau.
-- This script does not anchor, unanchor, weld, or change collision settings.
local TARGET_NAME = "TargetAsset"
local ORIGINAL_NAME: string? = nil

local target = workspace:FindFirstChild(TARGET_NAME, true)
assert(target, "[MODEL AUDIT] Target not found: " .. TARGET_NAME)

local function getSize(instance: Instance): Vector3?
    if instance:IsA("Model") then
        return instance:GetExtentsSize()
    elseif instance:IsA("BasePart") then
        return instance.Size
    end
    return nil
end

local size = getSize(target)
if size then
    print(
        string.format(
            "[MODEL AUDIT] %s | Extents %.3f x %.3f x %.3f studs",
            target:GetFullName(),
            size.X,
            size.Y,
            size.Z
        )
    )
else
    warn("[MODEL AUDIT] Target is not a Model or BasePart:", target.ClassName)
end

local partCount, meshCount, attachmentCount, jointCount = 0, 0, 0, 0
for _, item in ipairs(target:GetDescendants()) do
    if item:IsA("BasePart") then
        partCount += 1
        if item:IsA("MeshPart") then
            meshCount += 1
        end
        print(
            string.format(
                "[PART] %s | Anchored=%s CanCollide=%s CanTouch=%s Massless=%s",
                item:GetFullName(),
                tostring(item.Anchored),
                tostring(item.CanCollide),
                tostring(item.CanTouch),
                tostring(item.Massless)
            )
        )
    elseif item:IsA("Attachment") then
        attachmentCount += 1
    elseif item:IsA("JointInstance") or item:IsA("WeldConstraint") then
        jointCount += 1
    end
end

if target:IsA("Tool") then
    local handle = target:FindFirstChild("Handle")
    if not handle or not handle:IsA("BasePart") then
        warn("[MODEL AUDIT] Tool has no BasePart named Handle.")
    else
        print("[TOOL] Handle:", handle:GetFullName(), "| Grip:", tostring(target.Grip))
    end
end

if ORIGINAL_NAME then
    local original = workspace:FindFirstChild(ORIGINAL_NAME, true)
    if original and original:IsA("Model") and target:IsA("Model") then
        local delta = (original:GetExtentsSize() - target:GetExtentsSize()).Magnitude
        print(string.format("[PARITY] Extents delta vs %s: %.3f studs", ORIGINAL_NAME, delta))
    else
        warn("[PARITY] Original/target must both be Models for extents comparison.")
    end
end

print(
    string.format(
        "[MODEL AUDIT COMPLETE] Parts=%d MeshParts=%d Attachments=%d Joints=%d",
        partCount,
        meshCount,
        attachmentCount,
        jointCount
    )
)
