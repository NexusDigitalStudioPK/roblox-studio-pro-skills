-- Play-mode animation smoke test. Requires a real uploaded animation asset ID.
local RIG_NAME = "TargetRig"
local ANIMATION_ID = "" -- set to rbxassetid://<verified numeric ID>
local PLAY_TIMEOUT_SECONDS = 15

assert(
    ANIMATION_ID:match("^rbxassetid://%d+$") and ANIMATION_ID ~= "rbxassetid://0",
    "[ANIMATION TEST] Set a verified, non-zero animation asset ID before running."
)

local rig = workspace:FindFirstChild(RIG_NAME, true)
assert(rig and rig:IsA("Model"), "[ANIMATION TEST] Rig not found: " .. RIG_NAME)
local controller = rig:FindFirstChildOfClass("Humanoid")
    or rig:FindFirstChildOfClass("AnimationController")
assert(controller, "[ANIMATION TEST] Rig has no Humanoid/AnimationController.")
local animator = controller:FindFirstChildOfClass("Animator")
assert(
    animator,
    "[ANIMATION TEST] Existing Animator required; refusing to create or alter the rig."
)

local animation = Instance.new("Animation")
animation.AnimationId = ANIMATION_ID
local track = animator:LoadAnimation(animation)
track.Looped = false
track.Priority = Enum.AnimationPriority.Action

local function playAndWait(label: string)
    print("[ANIMATION TEST]", label)
    track:Play(0.1)
    local finished = false
    local connection = track.Stopped:Connect(function()
        finished = true
    end)
    local startedAt = os.clock()
    while not finished and os.clock() - startedAt < PLAY_TIMEOUT_SECONDS do
        task.wait(0.1)
    end
    connection:Disconnect()
    if not finished then
        track:Stop(0.1)
        error("[ANIMATION TEST] Playback timed out.")
    end
end

playAndWait("Full playback")
track:Play(0.1)
task.wait(math.max(0.1, track.Length * 0.4))
track:Stop(0.15)
task.wait(0.2)
playAndWait("Rapid re-trigger")
track:Destroy()
animation:Destroy()
print("[ANIMATION TEST] Completed. Check output and visually inspect the rig.")
