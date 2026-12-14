-- ModuleScript: ReplicatedStorage.Modules.CartoonUIFactory
local Factory = {}

function Factory.CreatePanel(parent: Instance, name: string, size: UDim2, position: UDim2, theme: {[string]: any}?): Frame
	local colors = theme or {}
	local panel = Instance.new("Frame")
	panel.Name = name
	panel.Size = size
	panel.Position = position
	panel.BackgroundColor3 = colors.Surface or Color3.fromRGB(22, 25, 34)
	panel.BorderSizePixel = 0
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 14)
	corner.Parent = panel
	local stroke = Instance.new("UIStroke")
	stroke.Color = colors.Outline or Color3.fromRGB(85, 95, 115)
	stroke.Thickness = 1
	stroke.Transparency = 0.2
	stroke.Parent = panel
	panel.Parent = parent
	return panel
end

function Factory.CreateButton(parent: Instance, name: string, text: string, size: UDim2, theme: {[string]: any}?): TextButton
	local colors = theme or {}
	local button = Instance.new("TextButton")
	button.Name = name
	button.Size = size
	button.Text = text
	button.Font = Enum.Font.GothamSemibold
	button.TextSize = 16
	button.TextColor3 = colors.Text or Color3.new(1, 1, 1)
	button.BackgroundColor3 = colors.Primary or Color3.fromRGB(65, 125, 235)
	button.AutoButtonColor = true
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 10)
	corner.Parent = button
	button.Parent = parent
	return button
end

return Factory
