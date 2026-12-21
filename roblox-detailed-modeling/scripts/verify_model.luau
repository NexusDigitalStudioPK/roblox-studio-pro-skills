--!strict
-- Read-only Roblox Studio model verifier.
-- Put this Script in ServerScriptService, set TARGET_PATH to the actual hierarchy,
-- run once in Studio, inspect Output, then remove the diagnostic script.
-- It does not anchor, weld, resize, or modify the target.

local TARGET_PATH = { "Workspace", "ImportedAsset" }
local function resolvePath(path: { string }): Instance?
    local current: Instance = game
    for _, name in ipairs(path) do
        local nextInstance = current:FindFirstChild(name)
        if not nextInstance then
            warn("[ModelVerify] Missing path segment:", name, "under", current:GetFullName())
            return nil
        end
        current = nextInstance
    end
    return current
end

local function inspect(instance: Instance)
    print("[ModelVerify] Target:", instance:GetFullName(), "Class:", instance.ClassName)
    if instance:IsA("Model") then
        local ok, pivot, size = pcall(function()
            return instance:GetPivot(), instance:GetExtentsSize()
        end)
        if ok then
            print("[ModelVerify] Pivot:", pivot, "Extents:", size)
        end
    end
    local parts, meshes, attachments, scripts = 0, 0, 0, 0
    for _, descendant in ipairs(instance:GetDescendants()) do
        if descendant:IsA("BasePart") then
            parts += 1
            if descendant:IsA("MeshPart") then
                meshes += 1
            end
            if descendant.Size.Magnitude <= 0 then
                warn("[ModelVerify] Non-positive part size:", descendant:GetFullName())
            end
        elseif descendant:IsA("Attachment") then
            attachments += 1
        elseif descendant:IsA("LuaSourceContainer") then
            scripts += 1
        end
    end
    print(
        string.format(
            "[ModelVerify] BaseParts=%d MeshParts=%d Attachments=%d Scripts=%d",
            parts,
            meshes,
            attachments,
            scripts
        )
    )
    if parts == 0 then
        warn("[ModelVerify] No BaseParts found.")
    end
    if instance:IsA("Tool") then
        print("[ModelVerify] Tool Grip:", instance.Grip)
        local handle = instance:FindFirstChild("Handle")
        if not handle or not handle:IsA("BasePart") then
            warn("[ModelVerify] Tool has no BasePart Handle.")
        end
    end
end

local target = resolvePath(TARGET_PATH)
if target then
    inspect(target)
end
