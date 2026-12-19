# Anime Attack Impact-Frame Playbook

**Source:** [@vasilev.yegor — “How to make an attack like in anime”](https://www.instagram.com/reel/Deidw81hnmg/)

**Evidence note:** Instagram's extracted page exposed the title/caption and comments, but not playable video frames. One comment specifically describes a white target with an orange silhouette before burst lines arrive. Treat that as a useful observed cue, not a verified frame-by-frame reconstruction. Build an original effect; do not copy the creator's exact artwork or another game's assets.

## Goal

Make a Roblox attack feel decisive and readable by staging a small number of high-contrast visual beats around the actual hit event. The silhouette and directional shape should communicate the hit; particles and camera effects are supporting details, not the main event.

## Signature sequence

1. **Anticipation:** briefly establish the attack direction and target. Keep the wind-up readable and tied to the ability animation.
2. **Target read:** on a confirmed hit, show a short, clean white target silhouette/outline. This is a local cosmetic cue, not a gameplay stun or damage authority.
3. **Afterimage:** offset a warm orange silhouette/ghost behind or slightly along the attack direction. It should communicate displacement and force, not become a second opaque character.
4. **Burst-line reveal:** introduce a small number of tapered radial or directional speed lines from the impact focal point. Use varied lengths and angles; avoid uniform circular particle spam.
5. **Hero impact:** play the main slash/burst shape for a short, deliberate peak. Keep the silhouette readable at normal gameplay camera distance.
6. **Breakup:** let a few fragments, sparks or thin streaks travel outward and decay.
7. **Recovery:** remove the ghost, highlight, lines, temporary geometry, sounds and tweens. Restore the normal character view without leaving duplicate geometry.

## Timing design

Use these as starting ranges for a prototype, not fixed truths. Tune against the game's animation and measured frame rate.

| Beat | Prototype window | Design intent |
|---|---:|---|
| Anticipation cue | 80–180 ms | Give the player a readable lead-in |
| White target read | 1–3 frames | Make the contact point legible |
| Orange afterimage | 70–150 ms | Sell motion and direction |
| Burst-line peak | 60–130 ms | Emphasize the impact vector |
| Hero impact shape | 90–180 ms | Deliver the main visual punctuation |
| Debris / embers tail | 180–450 ms | Add a controlled sense of aftermath |

Do not simply stack every layer at maximum opacity. The white read, orange ghost and burst lines should appear in a deliberate order or overlap only briefly. The exact order can be adjusted to match the attack animation.

## Roblox implementation plan

- Trigger the cosmetic sequence only after the server validates the hit. The client must never decide damage, hit success, stun, knockback or rewards.
- Reuse the project's existing VFX controller, remote, effect registry, pooling and cleanup utilities. Do not create duplicate remotes or a parallel VFX framework.
- Use a short-lived Highlight or an existing silhouette renderer for the white target read. Verify current property/API behavior in the installed Studio version.
- For the orange afterimage, prefer an existing ghost/afterimage module. If none exists, create a strictly cosmetic snapshot from the visible character geometry; strip scripts and gameplay components before parenting it, anchor/non-collide it, and guarantee timed cleanup. Never clone a live character with executable scripts into Workspace.
- Build burst lines with a small authored flipbook, Beam/Trail, or thin transient geometry depending on camera/world alignment. Choose one representation that fits the existing architecture.
- Keep all effect assets and IDs in the project's allowlist/config. Never accept arbitrary client-supplied asset IDs, instance paths, class names or effect parameters.
- Use animation markers (e.g. Release and Impact) where available. Do not use long chains of arbitrary wait() calls for timing-critical gameplay.
- Parent cosmetic instances to the established client-only effects container. Disable collision, touch, query and unnecessary shadows on temporary geometry.
- Use the existing sound controller: one short attack whoosh, one impact transient and at most a restrained tail. Respect SoundGroups and player volume settings.

## Visual quality rules

- Strong silhouette first; details second.
- Use a consistent attack direction and focal point.
- Give burst lines varied lengths, taper and spacing; avoid a perfect noisy sunburst unless the art direction calls for it.
- Keep the orange afterimage offset and translucent enough that the real target remains readable.
- Avoid full-screen white flashes, rapid alternating flashes, repeated high-contrast pulses, intense camera shake and excessive FOV changes.
- Never make the effect obscure the hitbox, target, incoming telegraph, UI or nearby players.
- Support High / Medium / Low quality and Reduced Motion. Low quality keeps the hero silhouette and removes decorative lines/particles. Reduced Motion removes shake and aggressive screen movement while preserving a clear hit cue.
- Do not use color alone to communicate damage or success.

## Tuning variants

- **Light strike:** white read + one orange ghost + 3–5 restrained lines; no camera shake.
- **Heavy strike:** longer anticipation, stronger orange ghost, larger hero impact and a short low-frequency impact sound; keep the same no-strobe rules.
- **Critical hit:** add a distinct shape or accent color only if the game's combat language already supports it. Do not make every normal hit look like a critical.
- **Boss / ultimate:** use a longer staged wind-up and environmental accents, but keep player control and telegraph readability intact.

## Acceptance checklist

- [ ] The hit cue occurs only after server-confirmed hit data.
- [ ] The white target read and orange ghost are visible at normal gameplay distance.
- [ ] Burst lines reinforce the actual attack direction.
- [ ] The effect does not hide the target, telegraph, UI or other players.
- [ ] No rapid flashing or full-screen strobe is present.
- [ ] The sequence works with simultaneous attacks and multiplayer replication.
- [ ] Missing character parts/attachments do not throw errors.
- [ ] Cancel, miss, respawn, player-leave and repeated-trigger paths clean up correctly.
- [ ] High / Medium / Low and Reduced Motion paths are verified.
- [ ] Temporary instances, connections, tweens and sounds return to baseline.
- [ ] Console and profiler evidence are reviewed; no performance claim is made without measurement.

## Agent completion report

Report the actual effect ID, changed paths, trigger/authority path, timing values, representation, quality-tier behavior, cleanup strategy, tests run, console findings, profiler evidence and whether the place was saved or published. If Studio is not connected, create the repository-side implementation plan/code and explicitly mark live-place validation as blocked.
