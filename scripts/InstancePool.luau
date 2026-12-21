--!strict
-- ModuleScript: ReplicatedStorage/Modules/InstancePool
-- Reviewed starter template for object/instance pooling and budget-constrained updates.

export type Pool<T> = {
    acquire: () -> T?,
    release: (item: T) -> (),
    activeCount: () -> number,
    poolCount: () -> number,
}

local InstancePool = {}

function InstancePool.new<T>(factory: () -> T, reset: (item: T) -> (), maxActive: number): Pool<T>
    local available: { T } = {}
    local active: { [T]: boolean } = {}
    local currentActiveCount = 0

    local pool = {}

    function pool.acquire(): T?
        if currentActiveCount >= maxActive then
            return nil
        end

        local item = table.remove(available)
        if not item then
            item = factory()
        end

        active[item] = true
        currentActiveCount += 1
        return item
    end

    function pool.release(item: T)
        if not active[item] then
            return
        end

        active[item] = nil
        currentActiveCount -= 1
        reset(item)
        table.insert(available, item)
    end

    function pool.activeCount(): number
        return currentActiveCount
    end

    function pool.poolCount(): number
        return #available
    end

    return pool
end

return InstancePool
