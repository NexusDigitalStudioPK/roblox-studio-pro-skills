--!strict
-- ModuleScript: ReplicatedStorage/Modules/TestHarness
-- Minimal dependency-free assertion harness for Luau modules.
-- Run it from a server Script or the Studio command bar during development.
local TestHarness = {}

type Harness = {
    equal: (actual: any, expected: any, label: string) -> (),
    notEqual: (actual: any, unexpected: any, label: string) -> (),
    truthy: (value: any, label: string) -> (),
    throws: (fn: () -> (), label: string) -> (),
    summary: () -> (number, number),
}

function TestHarness.new(): Harness
    local passed = 0
    local failed = 0

    local function report(ok: boolean, label: string, detail: string)
        if ok then
            passed += 1
        else
            failed += 1
            warn(("[FAIL] %s: %s"):format(label, detail))
        end
    end

    local harness = {}

    function harness.equal(actual: any, expected: any, label: string)
        report(
            actual == expected,
            label,
            ("expected %s, got %s"):format(tostring(expected), tostring(actual))
        )
    end

    function harness.notEqual(actual: any, unexpected: any, label: string)
        report(actual ~= unexpected, label, ("did not expect %s"):format(tostring(unexpected)))
    end

    function harness.truthy(value: any, label: string)
        report(
            value ~= nil and value ~= false,
            label,
            ("expected a truthy value, got %s"):format(tostring(value))
        )
    end

    function harness.throws(fn: () -> (), label: string)
        local ok, err = pcall(fn)
        report(
            not ok,
            label,
            err and ("unexpected success: " .. tostring(err)) or "expected an error"
        )
    end

    function harness.summary(): (number, number)
        print(("[TESTS] passed=%d failed=%d"):format(passed, failed))
        return passed, failed
    end

    return harness
end

return TestHarness
