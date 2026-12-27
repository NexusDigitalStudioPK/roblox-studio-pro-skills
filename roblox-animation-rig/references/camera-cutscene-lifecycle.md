# Interruption-safe camera ownership

A cutscene must restore the player's previous camera state even when cancelled, the character dies, or an error occurs. One controller owns the camera at a time.

```lua
local camera = workspace.CurrentCamera
assert(camera, "CurrentCamera unavailable")

local previousType = camera.CameraType
local previousSubject = camera.CameraSubject
local previousFov = camera.FieldOfView

local function restoreCamera()
    camera.CameraType = previousType
    camera.CameraSubject = previousSubject
    camera.FieldOfView = previousFov
end

local ok, err = xpcall(function()
    camera.CameraType = Enum.CameraType.Scriptable
    -- Drive camera.CFrame from the sequence here.
    -- Stop on completion, cancellation, death or character removal.
end, debug.traceback)

restoreCamera()
if not ok then
    warn("Cutscene failed:", err)
end
```

For production, put restoration in a single cleanup function and call it from every exit path. Also restore controls, FOV, input bindings, audio ducking and UI focus. Do not let two camera scripts write CurrentCamera concurrently.

Official camera API: https://create.roblox.com/docs/workspace/camera
