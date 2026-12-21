-- ModuleScript: ReplicatedStorage.Modules.InteractiveGuide
-- Creates a temporary visual pointer. Caller owns lifecycle and must call the returned cleanup.
local InteractiveGuide = {}

function InteractiveGuide.pointTo(character: Model, targetPart: BasePart, color: Color3?): () -> ()
    assert(character and character:IsA("Model"), "character Model required")
    assert(targetPart and targetPart:IsA("BasePart"), "target BasePart required")
    local root = character:FindFirstChild("HumanoidRootPart")
    assert(root and root:IsA("BasePart"), "character has no HumanoidRootPart")

    local tint = color or Color3.fromRGB(255, 215, 64)
    local a0 = Instance.new("Attachment")
    a0.Name = "GuideOrigin"
    a0.Parent = root
    local a1 = Instance.new("Attachment")
    a1.Name = "GuideTarget"
    a1.Parent = targetPart

    local beam = Instance.new("Beam")
    beam.Name = "TemporaryGuideBeam"
    beam.Attachment0 = a0
    beam.Attachment1 = a1
    beam.Width0 = 0.35
    beam.Width1 = 0.18
    beam.FaceCamera = true
    beam.Color = ColorSequence.new(tint)
    beam.Parent = root

    local highlight = Instance.new("Highlight")
    highlight.Name = "TemporaryGuideHighlight"
    highlight.FillColor = tint
    highlight.FillTransparency = 0.82
    highlight.OutlineColor = tint
    highlight.Adornee = targetPart
    highlight.Parent = targetPart

    local cleaned = false
    return function()
        if cleaned then
            return
        end
        cleaned = true
        for _, object in ipairs({ beam, a0, a1, highlight }) do
            if object.Parent then
                object:Destroy()
            end
        end
    end
end

return InteractiveGuide
