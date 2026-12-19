# Environment Audit Playbooks

These are inspection procedures. Automated findings are candidates, not proof of defects.

## Geometry and physics

1. Capture the baseline and identify intended player routes.
2. Inspect overlapping surfaces, seams, floating trim and z-fighting from actual camera angles.
3. Check anchored/unanchored parts in context. Doors, vehicles, moving platforms and physics props may intentionally move.
4. Inspect constraints, welds, collision groups, CanCollide/CanTouch/CanQuery and network ownership where relevant.
5. Record exact hierarchy path, screenshot/reproduction, expected behavior and proposed minimal fix.
6. Change only approved targets; test the same routes and interactions afterward.

## Lighting and atmosphere

1. Record Lighting properties and existing post-processing instances.
2. Capture representative indoor, outdoor, bright, dark and transition areas.
3. Check visibility of enemies, objectives, UI and interactables before adding atmosphere.
4. Adjust one category at a time (time-of-day, ambient, fog, post effects, local lights).
5. Avoid a universal neon/cinematic preset. Preserve the game's established palette and readability.
6. Compare before/after at the same camera positions and on low-quality settings.

## Materials and visual hierarchy

- Check material scale, texture repetition, roughness/metalness consistency and color contrast.
- Prioritize silhouette and focal hierarchy over decorative detail.
- Look for excessive material variety, overuse of Neon, z-fighting and unreadable transparency.
- Confirm the art direction at gameplay distance, not only close-up.

## Performance

- Profile actual target devices and representative scenes.
- Inspect particle bursts, transparent overdraw, shadow-casting lights, high part counts, expensive loops and streaming behavior.
- Reduce decorative detail first; preserve gameplay-critical information.
- Record frame-time/profiler evidence and device conditions. Do not claim an optimization from visual intuition alone.

## Onboarding and UI

- Follow a new-player path from spawn to first meaningful action.
- Check objective clarity, button labels, text size, safe areas, UI scale, controller navigation and touch targets.
- Confirm tutorial recovery/skip behavior and that markers do not obscure controls.
- Test with multiple display sizes and input modes.

## Before/after evidence template

For every repair record:
- Exact place and target hierarchy path.
- Baseline screenshot/camera and reproduction steps.
- Observed defect vs heuristic suspicion.
- Proposed change and possible side effects.
- Approval/checkpoint.
- Same-angle after screenshot and relevant playtest.
- Console/performance evidence.
- Rollback path and unresolved limitations.

## Stop conditions

Stop and report rather than widening scope when:
- The suspected defect is not reproducible.
- A repair could affect persistence, combat, physics assemblies or large portions of the map.
- The baseline or correct target place is uncertain.
- Three focused repair passes fail to resolve the issue.
- The Studio session or required testing device is unavailable.
