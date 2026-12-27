# Terrain, lighting and world implementation

- Terrain editing uses Roblox Terrain's voxel-based APIs/tools. Confirm the current voxel resolution and API contract before implementing bulk writes.
- Keep terrain operations region-scoped. Back up or snapshot affected regions before destructive changes.
- Use supported Lighting properties, Atmosphere and post-processing effects. Roblox does not expose arbitrary custom runtime shader code.
- Instance streaming changes which Workspace descendants are available to clients. Important interactions must tolerate streaming in/out and reacquire instances safely.
- Build with a greybox first; measure traversal, spawn exposure, route readability and collision before decoration.
- Use CollectionService tags or attributes for discoverable groups where the existing project already uses them.
- Foliage should use reusable assets/instances with measured draw, memory and replication cost. Avoid one Heartbeat connection per leaf.
- Avoid large global Lighting/Terrain changes without approval.

Official references:
- https://create.roblox.com/docs/environment/terrain
- https://create.roblox.com/docs/environment/atmosphere
- https://create.roblox.com/docs/environment/post-processing-effects
- https://create.roblox.com/docs/workspace/streaming
