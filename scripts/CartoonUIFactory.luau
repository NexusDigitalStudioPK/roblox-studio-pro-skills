-- ModuleScript: ReplicatedStorage/Modules/CartoonUIFactory
-- Reusable, reduced-motion-aware stylized UI components.
-- Preview refresh only replaces this module's owned WorldModel/Camera.
local GuiService = game:GetService("GuiService")
local TweenService = game:GetService("TweenService")
local UserInputService = game:GetService("UserInputService")

export type Theme = {
    Surface: Color3?,
    SurfaceAlt: Color3?,
    Primary: Color3?,
    PrimaryDark: Color3?,
    Secondary: Color3?,
    Danger: Color3?,
    DangerDark: Color3?,
    Disabled: Color3?,
    Ink: Color3?,
    FontDisplay: Enum.Font?,
    FontBody: Enum.Font?,
    Corner: UDim?,
    Stroke: number?,
}

local Factory = {}
local OWNED_ATTRIBUTE = "CreatedByRobloxSkillUIFactory"

local function addStroke(
    parent: GuiObject,
    color: Color3,
    thickness: number,
    mode: Enum.ApplyStrokeMode?
)
    local stroke = Instance.new("UIStroke")
    stroke.Color = color
    stroke.Thickness = thickness
    stroke.ApplyStrokeMode = mode or Enum.ApplyStrokeMode.Border
    stroke.Parent = parent
    return stroke
end

local function addCorner(parent: GuiObject, radius: UDim)
    local corner = Instance.new("UICorner")
    corner.CornerRadius = radius
    corner.Parent = parent
    return corner
end

local function addGlossBar(parent: GuiObject)
    local shine = Instance.new("Frame")
    shine.Name = "GlossShine"
    shine.Size = UDim2.new(0.94, 0, 0.34, 0)
    shine.Position = UDim2.new(0.5, 0, 0.06, 0)
    shine.AnchorPoint = Vector2.new(0.5, 0)
    shine.BackgroundColor3 = Color3.new(1, 1, 1)
    shine.BackgroundTransparency = 0.72
    shine.BorderSizePixel = 0
    shine.ZIndex = parent.ZIndex + 1
    shine.Parent = parent
    addCorner(shine, UDim.new(0.4, 0))
    return shine
end

function Factory.shake(target: GuiObject)
    if GuiService.ReducedMotionEnabled then
        return
    end
    local origin = target.Position
    task.spawn(function()
        for _, dx in ipairs({ -6, 6, -4, 4, 0 }) do
            if not target.Parent then
                return
            end
            target.Position = origin + UDim2.fromOffset(dx, 0)
            task.wait(0.03)
        end
        if target.Parent then
            target.Position = origin
        end
    end)
end

function Factory.createCapButton(
    parent: Instance,
    labelText: string,
    size: UDim2,
    fill: Color3,
    lip: Color3,
    theme: Theme,
    onClick: () -> ()
): TextButton
    local ink = theme.Ink or Color3.fromRGB(32, 28, 24)
    local base = Instance.new("TextButton")
    base.Name = labelText .. "Btn"
    base.Size = size
    base.BackgroundColor3 = lip
    base.Text = ""
    base.AutoButtonColor = false
    base.Selectable = true
    base.Parent = parent
    addCorner(base, theme.Corner or UDim.new(0, 12))
    addStroke(base, ink, theme.Stroke or 2)

    local cap = Instance.new("Frame")
    cap.Name = "Cap"
    cap.Size = UDim2.new(1, 0, 1, -5)
    cap.BackgroundColor3 = fill
    cap.ZIndex = base.ZIndex + 1
    cap.Parent = base
    addCorner(cap, theme.Corner or UDim.new(0, 12))
    addGlossBar(cap)

    local label = Instance.new("TextLabel")
    label.Name = "Label"
    label.Size = UDim2.fromScale(0.88, 0.74)
    label.AnchorPoint = Vector2.new(0.5, 0.5)
    label.Position = UDim2.fromScale(0.5, 0.5)
    label.BackgroundTransparency = 1
    label.Font = theme.FontDisplay or Enum.Font.GothamBold
    label.Text = labelText
    label.TextColor3 = Color3.new(1, 1, 1)
    label.TextScaled = true
    label.ZIndex = cap.ZIndex + 2
    label.Parent = cap
    addStroke(label, ink, 2.5, Enum.ApplyStrokeMode.Contextual)
    local constraint = Instance.new("UITextSizeConstraint")
    constraint.MinTextSize = 12
    constraint.MaxTextSize = 30
    constraint.Parent = label

    local uiScale = Instance.new("UIScale")
    uiScale.Parent = base
    local info = TweenInfo.new(0.1, Enum.EasingStyle.Back, Enum.EasingDirection.Out)
    local function setVisual(scale: number, yOffset: number)
        if GuiService.ReducedMotionEnabled then
            uiScale.Scale = 1
            cap.Position = UDim2.fromOffset(0, 0)
            return
        end
        TweenService:Create(uiScale, info, { Scale = scale }):Play()
        TweenService:Create(cap, info, { Position = UDim2.fromOffset(0, yOffset) }):Play()
    end

    base.MouseEnter:Connect(function()
        setVisual(1.04, -1)
    end)
    base.MouseLeave:Connect(function()
        setVisual(1, 0)
    end)
    base.MouseButton1Down:Connect(function()
        setVisual(0.96, 3)
    end)
    base.MouseButton1Up:Connect(function()
        setVisual(1.04, -1)
    end)
    base.SelectionGained:Connect(function()
        setVisual(1.04, -1)
    end)
    base.SelectionLost:Connect(function()
        setVisual(1, 0)
    end)
    base.Activated:Connect(onClick)
    return base
end

function Factory.createWindow(
    parent: Instance,
    name: string,
    titleText: string,
    size: UDim2,
    theme: Theme,
    onClose: () -> ()
): (Frame, Frame)
    local ink = theme.Ink or Color3.fromRGB(32, 28, 24)
    local shadow = Instance.new("Frame")
    shadow.Name = name .. "_Shadow"
    shadow.Size = size
    shadow.AnchorPoint = Vector2.new(0.5, 0.5)
    shadow.Position = UDim2.new(0.5, 0, 0.5, 8)
    shadow.BackgroundColor3 = ink
    shadow.BackgroundTransparency = 0.55
    shadow.BorderSizePixel = 0
    shadow:SetAttribute(OWNED_ATTRIBUTE, true)
    shadow.Parent = parent
    addCorner(shadow, UDim.new(0, 22))

    local panel = Instance.new("Frame")
    panel.Name = name
    panel.Size = size
    panel.AnchorPoint = Vector2.new(0.5, 0.5)
    panel.Position = UDim2.fromScale(0.5, 0.5)
    panel.BackgroundColor3 = theme.Surface or Color3.fromRGB(28, 32, 42)
    panel.BorderSizePixel = 0
    panel.ZIndex = 2
    panel.Parent = parent
    addCorner(panel, UDim.new(0, 22))
    addStroke(panel, ink, (theme.Stroke or 2) + 1)

    local well = Instance.new("Frame")
    well.Name = "ContentWell"
    well.Size = UDim2.new(1, -28, 1, -56)
    well.Position = UDim2.new(0.5, 0, 0, 42)
    well.AnchorPoint = Vector2.new(0.5, 0)
    well.BackgroundColor3 = theme.SurfaceAlt or Color3.fromRGB(40, 45, 58)
    well.ZIndex = 3
    well.Parent = panel
    addCorner(well, UDim.new(0, 16))
    addStroke(well, ink, 2)

    local ribbon = Instance.new("Frame")
    ribbon.Name = "HeaderRibbon"
    ribbon.Size = UDim2.new(0.55, 0, 0, 50)
    ribbon.Position = UDim2.new(0.5, 0, 0, -24)
    ribbon.AnchorPoint = Vector2.new(0.5, 0)
    ribbon.BackgroundColor3 = theme.Secondary or Color3.fromRGB(240, 185, 65)
    ribbon.ZIndex = 6
    ribbon.Parent = panel
    addCorner(ribbon, UDim.new(0, 16))
    addStroke(ribbon, ink, (theme.Stroke or 2) + 1)
    addGlossBar(ribbon)

    local title = Instance.new("TextLabel")
    title.Name = "Title"
    title.Size = UDim2.fromScale(0.9, 0.8)
    title.Position = UDim2.fromScale(0.5, 0.5)
    title.AnchorPoint = Vector2.new(0.5, 0.5)
    title.BackgroundTransparency = 1
    title.Font = theme.FontDisplay or Enum.Font.GothamBold
    title.Text = titleText
    title.TextColor3 = Color3.new(1, 1, 1)
    title.TextScaled = true
    title.ZIndex = 8
    title.Parent = ribbon
    addStroke(title, ink, 2.5, Enum.ApplyStrokeMode.Contextual)

    local danger = theme.Danger or Color3.fromRGB(210, 70, 70)
    local dangerDark = theme.DangerDark or Color3.fromRGB(130, 35, 35)
    local close = Factory.createCapButton(
        panel,
        "X",
        UDim2.fromOffset(48, 48),
        danger,
        dangerDark,
        theme,
        onClose
    )
    close.Name = "CloseBtn"
    close.Position = UDim2.new(1, -12, 0, -14)
    close.AnchorPoint = Vector2.new(0.5, 0.5)
    close.ZIndex = 9

    return panel, well
end

function Factory.renderModelPreview(viewport: ViewportFrame, modelTemplate: Model): Model
    assert(viewport and viewport:IsA("ViewportFrame"), "ViewportFrame required")
    assert(modelTemplate and modelTemplate:IsA("Model"), "Model template required")
    local oldWorld = viewport:FindFirstChild("SkillPreviewWorld")
    if oldWorld and oldWorld:GetAttribute(OWNED_ATTRIBUTE) == true then
        oldWorld:Destroy()
    end
    local oldCamera = viewport:FindFirstChild("SkillPreviewCamera")
    if oldCamera and oldCamera:GetAttribute(OWNED_ATTRIBUTE) == true then
        oldCamera:Destroy()
    end

    local world = Instance.new("WorldModel")
    world.Name = "SkillPreviewWorld"
    world:SetAttribute(OWNED_ATTRIBUTE, true)
    world.Parent = viewport
    local clone = modelTemplate:Clone()
    local boundsCFrame, boundsSize = clone:GetBoundingBox()
    clone:PivotTo(clone:GetPivot() + -boundsCFrame.Position)
    clone.Parent = world

    local maxDim = math.max(boundsSize.X, boundsSize.Y, boundsSize.Z, 0.1)
    local camera = Instance.new("Camera")
    camera.Name = "SkillPreviewCamera"
    camera:SetAttribute(OWNED_ATTRIBUTE, true)
    camera.FieldOfView = 35
    local distance = (maxDim * 0.5) / math.tan(math.rad(camera.FieldOfView * 0.5)) * 1.35
    camera.CFrame = CFrame.lookAt(Vector3.new(distance, distance * 0.35, distance), Vector3.zero)
    camera.Parent = viewport
    viewport.CurrentCamera = camera
    viewport.Ambient = Color3.fromRGB(200, 200, 210)
    viewport.LightColor = Color3.fromRGB(255, 250, 240)
    return clone
end

function Factory.setModalOpen(
    modal: GuiObject,
    open: boolean,
    firstFocus: GuiObject?,
    restoreTarget: GuiObject?
)
    modal.Visible = open
    if UserInputService.GamepadEnabled then
        GuiService.SelectedObject = if open then firstFocus else restoreTarget
    end
end

return Factory
