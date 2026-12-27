```lua
local Debris = game:GetService("Debris")

local function emitBurst(template: ParticleEmitter, attachment: Attachment, count: number)
    assert(count >= 1 and count <= 200, "burst count out of bounds")
    local emitter = template:Clone()
    emitter.Parent = attachment
    emitter:Emit(count)

    local lifetime = emitter.Lifetime.Max
    Debris:AddItem(emitter, lifetime + 0.5)
end
```

- A ParticleEmitter must be parented to a BasePart or Attachment.
- Use `Emit(count)` for a burst; use `Enabled` and `Rate` for sustained effects.
- Beams require two attachments; validate both attachments and their parent parts before enabling.
- Trails require two attachments and should be disabled/cleared during cleanup.
- Use Debris or an explicit effect manager to bound lifetime.
- Avoid cloning emitters per frame. Pool only when lifecycle and reset behavior are verified.
- Profile burst overlap, not just one isolated effect.

API: https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter
