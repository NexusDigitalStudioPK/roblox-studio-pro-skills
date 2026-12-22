-- Read-only environment audit. The historical filename is retained for compatibility;
-- this script never applies fixes or edits the live place.
local MAX_ITEMS = 20000
local scanned = 0
local unanchoredExplicitStatic = {}
local highTransparencyParts = 0

for _, item in ipairs(workspace:GetDescendants()) do
    scanned += 1
    if scanned > MAX_ITEMS then
        warn("[AUDIT] Scan cap reached; report is partial.")
        break
    end
    if item:IsA("BasePart") then
        if item:GetAttribute("AuditStaticGeometry") == true and not item.Anchored then
            table.insert(unanchoredExplicitStatic, item:GetFullName())
        end
        if item.Transparency >= 1 and item.CanCollide then
            highTransparencyParts += 1
        end
    end
end

local lighting = game:GetService("Lighting")
local effectCounts =
    { Atmosphere = 0, BloomEffect = 0, ColorCorrectionEffect = 0, SunRaysEffect = 0 }
for _, item in ipairs(lighting:GetChildren()) do
    if effectCounts[item.ClassName] ~= nil then
        effectCounts[item.ClassName] += 1
    end
end

print(
    string.format(
        "[READ-ONLY AUDIT] Scanned=%d | Explicit static parts unanchored=%d | Invisible collidable parts=%d",
        scanned,
        #unanchoredExplicitStatic,
        highTransparencyParts
    )
)
for _, path in ipairs(unanchoredExplicitStatic) do
    warn("[REVIEW STATIC PART]", path)
end
for name, count in pairs(effectCounts) do
    print(string.format("[LIGHTING] %s=%d", name, count))
end
print("[READ-ONLY AUDIT] No instances or properties were changed.")
