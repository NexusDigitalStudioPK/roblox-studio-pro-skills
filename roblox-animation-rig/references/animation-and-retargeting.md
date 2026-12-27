```lua
-- Server or client context according to the animation's purpose/replication.
local function playAnimation(humanoid: Humanoid, animation: Animation): AnimationTrack?
    local animator = humanoid:FindFirstChildOfClass("Animator")
    if not animator then
        warn("Character has no Animator")
        return nil
    end

    local ok, trackOrError = pcall(function()
        return animator:LoadAnimation(animation)
    end)
    if not ok then
        warn("Animation load failed:", trackOrError)
        return nil
    end

    local track = trackOrError :: AnimationTrack
    track.Priority = Enum.AnimationPriority.Action
    track.Looped = false
    track:Play(0.1)
    return track
end
```

- Confirm the Animation instance references an approved uploaded asset; never invent IDs.
- Verify rig compatibility and joint/bone mapping after import.
- Use AnimationTrack markers for timed cosmetic events; server gameplay outcomes must be validated independently.
- Use the correct animation priority so locomotion, actions and emotes do not unintentionally override each other.
- Stop tracks and disconnect marker listeners when the owning character/controller is destroyed.
- Test replication with multiple clients, not only the authoring client.

Official API: https://create.roblox.com/docs/reference/engine/classes/Animator
