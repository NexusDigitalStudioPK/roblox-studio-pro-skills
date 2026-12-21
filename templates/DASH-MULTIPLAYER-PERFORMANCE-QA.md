# Dash Multiplayer and Performance QA

| Scenario | Expected movement | Expected presentation | Performance evidence | Result |
|---|---|---|---|---|
| Single player dash | | | | |
| Repeated dash | | | | |
| Multiple players dashing | | | | |
| Afterimage-heavy avatar/accessories | | | | |
| Low-end/mobile graphics | | | | |
| High frame rate / low frame rate | | | | |
| High latency / correction | | | | |
| Blocked by wall/ledge | | | | |
| Air dash / slope / landing | | | | |
| Stun/death/respawn/round reset | | | | |
| Reduced motion enabled | | | | |
| Crowded combat and overlapping VFX | | | | |

## Render-cost record

- Device/graphics level:
- MicroProfiler captures:
- Visible afterimage count:
- Transparent body-part count:
- Trail/Beam segments:
- Particle count:
- Memory/churn observations:
- Frame time baseline and after:
- Highest-cost layer:
- Fix and retest:

## Authority/cancellation

- [ ] Server validates cooldown and movement state.
- [ ] Server bounds maximum displacement/velocity.
- [ ] Client prediction cannot teleport or bypass collision.
- [ ] Camera modifiers reset on every cancellation path.
- [ ] Cosmetic clones/trails/audio cleaned on death and respawn.
- [ ] No animation timestamp authorizes movement/collision.
- [ ] Duplicate dash request handling follows the existing network contract.

Status: PASS / FAIL / BLOCKED / NOT RUN
