-- Edit-time template for a Motor6D-rigged prop. Does nothing until enabled.
local APPLY_CHANGES = false
local RIG_NAME = "TargetChest"
local ROOT_PART_NAME = "Base"
local MOVING_PART_NAME = "Lid"

if not APPLY_CHANGES then
    print("[KEYFRAME BUILDER] Dry run. Set APPLY_CHANGES=true after verifying exact rig/names.")
    return
end

local rig = workspace:FindFirstChild(RIG_NAME, true)
assert(rig and rig:IsA("Model"), "Rig not found: " .. RIG_NAME)
assert(rig:FindFirstChild(ROOT_PART_NAME, true), "Root part not found: " .. ROOT_PART_NAME)
assert(rig:FindFirstChild(MOVING_PART_NAME, true), "Moving part not found: " .. MOVING_PART_NAME)

local sequence = Instance.new("KeyframeSequence")
sequence.Name = RIG_NAME .. "_OpenAnim"
sequence.Priority = Enum.AnimationPriority.Action
sequence.Loop = false

local function addPose(timeSeconds: number, pitchDegrees: number, easing: Enum.PoseEasingStyle)
    local keyframe = Instance.new("Keyframe")
    keyframe.Time = timeSeconds
    local rootPose = Instance.new("Pose")
    rootPose.Name = ROOT_PART_NAME
    rootPose.Parent = keyframe
    local movingPose = Instance.new("Pose")
    movingPose.Name = MOVING_PART_NAME
    movingPose.CFrame = CFrame.Angles(math.rad(pitchDegrees), 0, 0)
    movingPose.EasingStyle = easing
    movingPose.EasingDirection = Enum.PoseEasingDirection.Out
    movingPose.Parent = rootPose
    keyframe.Parent = sequence
end

addPose(0.00, 0, Enum.PoseEasingStyle.Linear)
addPose(0.08, 6, Enum.PoseEasingStyle.Cubic)
addPose(0.28, -98, Enum.PoseEasingStyle.Cubic)
addPose(0.42, -90, Enum.PoseEasingStyle.Linear)
sequence.Parent = rig
print(
    "[KEYFRAME BUILDER] Added editable KeyframeSequence to",
    rig:GetFullName(),
    "Use Animation Editor / publishing workflow to create a playable asset."
)
