-- ModuleScript: ReplicatedStorage/Modules/CutscenePlayer
-- Client-only camera sequence with cleanup for skip, character respawn, and callback errors.
local Players = game:GetService("Players")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")
local Lighting = game:GetService("Lighting")

export type CutsceneBeat = {
    CFrame: CFrame,
    Duration: number,
    FieldOfView: number?,
    Subtitle: string?,
    EasingStyle: Enum.EasingStyle?,
    EasingDirection: Enum.EasingDirection?,
    OnStart: (() -> ())?,
}

local CutscenePlayer = {}

function CutscenePlayer.Play(beats: { CutsceneBeat }, skippable: boolean?): () -> ()
    assert(type(beats) == "table" and #beats > 0, "At least one cutscene beat is required")
    local player = Players.LocalPlayer
    local camera = workspace.CurrentCamera
    assert(camera, "CurrentCamera is unavailable")
    local previousType = camera.CameraType
    local previousFOV = camera.FieldOfView
    local character = player.Character
    local humanoid = character and character:FindFirstChildOfClass("Humanoid")
    local previousWalkSpeed = humanoid and humanoid.WalkSpeed
    local previousUseJumpPower = humanoid and humanoid.UseJumpPower
    local previousJumpPower = humanoid and humanoid.JumpPower
    local previousJumpHeight = humanoid and humanoid.JumpHeight

    local gui = Instance.new("ScreenGui")
    gui.Name = "TemporaryCutsceneOverlay"
    gui.IgnoreGuiInset = true
    gui.ResetOnSpawn = false
    gui.DisplayOrder = 100
    gui.Parent = player:WaitForChild("PlayerGui")

    local subtitle = Instance.new("TextLabel")
    subtitle.Name = "Subtitle"
    subtitle.AnchorPoint = Vector2.new(0.5, 1)
    subtitle.Position = UDim2.new(0.5, 0, 0.94, 0)
    subtitle.Size = UDim2.new(0.82, 0, 0, 54)
    subtitle.BackgroundTransparency = 1
    subtitle.TextColor3 = Color3.new(1, 1, 1)
    subtitle.TextStrokeTransparency = 0.2
    subtitle.TextWrapped = true
    subtitle.TextSize = 22
    subtitle.Font = Enum.Font.GothamSemibold
    subtitle.Parent = gui

    local dof = Instance.new("DepthOfFieldEffect")
    dof.Name = "TemporaryCutsceneDepthOfField"
    dof.FarIntensity = 0.18
    dof.FocusDistance = 20
    dof.Parent = Lighting

    local cancelled = false
    local activeTween: Tween? = nil
    local skipConnection: RBXScriptConnection? = nil
    local respawnConnection: RBXScriptConnection? = nil

    local function cleanup()
        if cancelled then
            return
        end
        cancelled = true
        if activeTween then
            activeTween:Cancel()
        end
        if skipConnection then
            skipConnection:Disconnect()
        end
        if respawnConnection then
            respawnConnection:Disconnect()
        end
        if workspace.CurrentCamera then
            workspace.CurrentCamera.CameraType = previousType
            workspace.CurrentCamera.FieldOfView = previousFOV
        end
        if humanoid and humanoid.Parent then
            if previousWalkSpeed ~= nil then
                humanoid.WalkSpeed = previousWalkSpeed
            end
            if previousUseJumpPower ~= nil then
                humanoid.UseJumpPower = previousUseJumpPower
            end
            if previousJumpPower ~= nil then
                humanoid.JumpPower = previousJumpPower
            end
            if previousJumpHeight ~= nil then
                humanoid.JumpHeight = previousJumpHeight
            end
        end
        if dof.Parent then
            dof:Destroy()
        end
        if gui.Parent then
            gui:Destroy()
        end
    end

    if skippable ~= false then
        skipConnection = UserInputService.InputBegan:Connect(function(input, gameProcessed)
            if gameProcessed then
                return
            end
            if input.KeyCode == Enum.KeyCode.Space or input.KeyCode == Enum.KeyCode.ButtonB then
                cleanup()
            end
        end)
    end
    respawnConnection = player.CharacterAdded:Connect(cleanup)

    camera.CameraType = Enum.CameraType.Scriptable
    if humanoid then
        humanoid.WalkSpeed = 0
        if humanoid.UseJumpPower then
            humanoid.JumpPower = 0
        else
            humanoid.JumpHeight = 0
        end
    end

    task.spawn(function()
        local ok, err = xpcall(function()
            for _, beat in ipairs(beats) do
                if cancelled then
                    break
                end
                assert(typeof(beat.CFrame) == "CFrame", "Beat CFrame missing/invalid")
                assert(
                    type(beat.Duration) == "number" and beat.Duration >= 0,
                    "Beat duration must be non-negative"
                )
                subtitle.Text = beat.Subtitle or ""
                if beat.OnStart then
                    beat.OnStart()
                end
                if cancelled then
                    break
                end
                if beat.Duration == 0 then
                    camera.CFrame = beat.CFrame
                    if beat.FieldOfView then
                        camera.FieldOfView = beat.FieldOfView
                    end
                else
                    activeTween = TweenService:Create(
                        camera,
                        TweenInfo.new(
                            beat.Duration,
                            beat.EasingStyle or Enum.EasingStyle.Sine,
                            beat.EasingDirection or Enum.EasingDirection.InOut
                        ),
                        {
                            CFrame = beat.CFrame,
                            FieldOfView = beat.FieldOfView or camera.FieldOfView,
                        }
                    )
                    activeTween:Play()
                    local state = activeTween.Completed:Wait()
                    activeTween = nil
                    if state == Enum.PlaybackState.Cancelled then
                        break
                    end
                end
            end
        end, debug.traceback)
        if not ok then
            warn("[CUTSCENE] Playback error; restoring player state:\n" .. tostring(err))
        end
        cleanup()
    end)

    return cleanup
end

return CutscenePlayer
