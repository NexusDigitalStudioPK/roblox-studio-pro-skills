--!strict
-- ModuleScript: ReplicatedStorage/Modules/UIWindowManager
-- Register one dedicated ScreenGui per managed window. This manager never creates, destroys or clears UI.
local GuiService = game:GetService("GuiService")
local UserInputService = game:GetService("UserInputService")

export type Options = {
    closeOnEscape: boolean?,
    focusOnOpen: boolean?,
    onOpened: (() -> ())?,
    onClosed: (() -> ())?,
}

type Entry = {
    screenGui: ScreenGui,
    frame: GuiObject,
    options: Options,
    previousSelection: GuiObject?,
}

type Internal = {
    _windows: { [string]: Entry },
    _stack: { string },
    _displayOrder: number,
    _inputConnection: RBXScriptConnection?,
}

type Manager = Internal & {
    Register: (
        self: Manager,
        name: string,
        screenGui: ScreenGui,
        frame: GuiObject,
        options: Options?
    ) -> (),
    Open: (self: Manager, name: string) -> (),
    Close: (self: Manager, name: string) -> (),
    Toggle: (self: Manager, name: string) -> (),
    CloseTop: (self: Manager) -> (),
    IsOpen: (self: Manager, name: string) -> boolean,
    GetOpenWindows: (self: Manager) -> { string },
    Unregister: (self: Manager, name: string) -> (),
    Destroy: (self: Manager) -> (),
}

local Methods: { [string]: any } = {}
local WindowManagerClass = { __index = Methods }

local function removeFromStack(stack: { string }, target: string)
    for index = #stack, 1, -1 do
        if stack[index] == target then
            table.remove(stack, index)
            return
        end
    end
end

local function isVisibleWithin(root: GuiObject, object: GuiObject): boolean
    local current: Instance? = object
    while current and current ~= root do
        if current:IsA("GuiObject") and not current.Visible then
            return false
        end
        current = current.Parent
    end
    return current == root and root.Visible
end

local function firstSelectable(root: GuiObject): GuiObject?
    for _, descendant in ipairs(root:GetDescendants()) do
        if
            descendant:IsA("GuiButton")
            and descendant.Selectable
            and isVisibleWithin(root, descendant)
        then
            return descendant
        end
    end
    return nil
end

local function focusWindow(self: Manager, name: string)
    local entry = self._windows[name]
    if not entry or not UserInputService.GamepadEnabled or entry.options.focusOnOpen == false then
        return
    end
    local target = firstSelectable(entry.frame)
    if target then
        GuiService.SelectedObject = target
    end
end

local function bringToFront(self: Manager, name: string)
    local entry = self._windows[name]
    assert(entry ~= nil, "Unknown window: " .. name)
    self._displayOrder = math.max(self._displayOrder, entry.screenGui.DisplayOrder) + 1
    entry.screenGui.DisplayOrder = self._displayOrder
    removeFromStack(self._stack, name)
    table.insert(self._stack, name)
    focusWindow(self, name)
end

function Methods.Register(
    self: Manager,
    name: string,
    screenGui: ScreenGui,
    frame: GuiObject,
    options: Options?
)
    assert(name ~= "", "Window name cannot be empty")
    assert(self._windows[name] == nil, "Window is already registered: " .. name)
    assert(frame:IsDescendantOf(screenGui), "Window frame must be inside its ScreenGui")

    for _, entry in pairs(self._windows) do
        assert(entry.screenGui ~= screenGui, "Each managed window requires a dedicated ScreenGui")
    end

    self._windows[name] = {
        screenGui = screenGui,
        frame = frame,
        options = options or {},
        previousSelection = nil,
    }
    frame.Visible = false
    screenGui.Enabled = false
end

function Methods.Open(self: Manager, name: string)
    local entry = self._windows[name]
    assert(entry ~= nil, "Unknown window: " .. name)
    if entry.screenGui.Enabled and entry.frame.Visible then
        bringToFront(self, name)
        return
    end

    entry.previousSelection = GuiService.SelectedObject
    entry.screenGui.Enabled = true
    entry.frame.Visible = true
    bringToFront(self, name)
    if entry.options.onOpened then
        entry.options.onOpened()
    end
end

function Methods.Close(self: Manager, name: string)
    local entry = self._windows[name]
    assert(entry ~= nil, "Unknown window: " .. name)
    if not entry.screenGui.Enabled and not entry.frame.Visible then
        removeFromStack(self._stack, name)
        return
    end

    entry.frame.Visible = false
    entry.screenGui.Enabled = false
    removeFromStack(self._stack, name)

    local selected = GuiService.SelectedObject
    if selected and selected:IsDescendantOf(entry.frame) then
        GuiService.SelectedObject = nil
    end

    local top = self._stack[#self._stack]
    if top then
        focusWindow(self, top)
    elseif entry.previousSelection and entry.previousSelection.Parent then
        GuiService.SelectedObject = entry.previousSelection
    end
    entry.previousSelection = nil

    if entry.options.onClosed then
        entry.options.onClosed()
    end
end

function Methods.Toggle(self: Manager, name: string)
    if self:IsOpen(name) then
        self:Close(name)
    else
        self:Open(name)
    end
end

function Methods.CloseTop(self: Manager)
    local top = self._stack[#self._stack]
    if top then
        self:Close(top)
    end
end

function Methods.IsOpen(self: Manager, name: string): boolean
    local entry = self._windows[name]
    return entry ~= nil and entry.screenGui.Enabled and entry.frame.Visible
end

function Methods.GetOpenWindows(self: Manager): { string }
    return table.clone(self._stack)
end

function Methods.Unregister(self: Manager, name: string)
    local entry = self._windows[name]
    if not entry then
        return
    end
    if self:IsOpen(name) then
        self:Close(name)
    end
    self._windows[name] = nil
    removeFromStack(self._stack, name)
end

function Methods.Destroy(self: Manager)
    if self._inputConnection then
        self._inputConnection:Disconnect()
        self._inputConnection = nil
    end
    for name in pairs(self._windows) do
        if self:IsOpen(name) then
            self:Close(name)
        end
    end
    table.clear(self._windows)
    table.clear(self._stack)
end

local function new(): Manager
    local internal: Internal = {
        _windows = {},
        _stack = {},
        _displayOrder = 100,
        _inputConnection = nil,
    }
    local manager = setmetatable(internal, WindowManagerClass) :: Manager
    manager._inputConnection = UserInputService.InputBegan:Connect(function(input, processed)
        if processed or input.KeyCode ~= Enum.KeyCode.Escape then
            return
        end
        local top = manager._stack[#manager._stack]
        local entry = if top then manager._windows[top] else nil
        if entry and entry.options.closeOnEscape ~= false then
            manager:Close(top :: string)
        end
    end)
    return manager
end

return {
    new = new,
}
