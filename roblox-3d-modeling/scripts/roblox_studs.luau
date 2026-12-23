-- Roblox Studio Command Bar helper: add a stud overlay to selected MeshParts.
-- Upload assets/studs_overlay.png through Studio and set the resulting asset ID below.
-- Dry-run is the default. Inspect the selected model before enabling APPLY_CHANGES.

local Selection = game:GetService("Selection")

local STUDS_ID = "rbxassetid://REPLACE_WITH_UPLOADED_ASSET_ID"
local STUD_SIZE = 1.2
local APPLY_CHANGES = false

local selected = Selection:Get()
local target = selected[1]
if not target then
    warn("Select one Model or MeshPart in Explorer first.")
    return
end

if not target:IsA("Model") and not target:IsA("MeshPart") then
    warn("Selection must be a Model or MeshPart.")
    return
end

if STUDS_ID == "rbxassetid://REPLACE_WITH_UPLOADED_ASSET_ID" then
    warn("Upload the included overlay and set STUDS_ID before applying.")
    return
end

if STUD_SIZE <= 0 then
    warn("STUD_SIZE must be greater than zero.")
    return
end

local meshParts = {}
if target:IsA("MeshPart") then
    table.insert(meshParts, target)
end
for _, descendant in target:GetDescendants() do
    if descendant:IsA("MeshPart") then
        table.insert(meshParts, descendant)
    end
end

if #meshParts == 0 then
    warn("The selected target contains no MeshParts.")
    return
end

print(
    string.format(
        "Roblox Blender Creature: %d MeshPart(s) selected; apply=%s",
        #meshParts,
        tostring(APPLY_CHANGES)
    )
)

if not APPLY_CHANGES then
    print("DRY RUN ONLY. Review the target, asset ID, and faces before setting APPLY_CHANGES=true.")
    return
end

for _, part in meshParts do
    for _, child in part:GetChildren() do
        if child:IsA("Texture") and child:GetAttribute("RobloxSkillStudOverlay") == true then
            child:Destroy()
        end
    end

    for _, face in Enum.NormalId:GetEnumItems() do
        local texture = Instance.new("Texture")
        texture.Name = "RobloxSkillStudOverlay"
        texture.Face = face
        texture.Texture = STUDS_ID
        texture.StudsPerTileU = STUD_SIZE
        texture.StudsPerTileV = STUD_SIZE
        texture:SetAttribute("RobloxSkillStudOverlay", true)
        texture.Parent = part
    end
end

print(string.format("Applied stud overlay to %d MeshPart(s).", #meshParts))
