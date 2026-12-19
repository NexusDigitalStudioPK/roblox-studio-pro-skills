# VFX Recipes, Audio Stacks & Performance Budgets

These are starting templates, not universal Roblox performance limits. Profile the actual game on target devices and tune budgets from measurements.

## Effect recipe cards

### Melee impact
- Telegraph: short weapon trail tied to animation markers.
- Peak: compact contact burst plus a small ground/radial cue.
- Tail: 2–4 secondary particles, then cleanup.
- Sound: low transient body + crisp contact detail; avoid clipping.

### Area attack
- Telegraph: visible boundary exactly matching the server hitbox/radius.
- Peak: directional or radial impact.
- Tail: fade the boundary; no persistent damaging parts.
- Sound: warning cue, release whoosh, impact body, short decay.

### Sakura / nature magic
- Charge: orbiting petal cluster and curved ribbon.
- Release: directional petal stream or crescent.
- Impact: blossom sigil and restrained radial burst.
- Tail: varied petals descend and fade; no endless world decoration.

### Level-up / reward reveal
- Anticipation: brief UI or world cue.
- Reveal: readable burst and one hero silhouette.
- Tail: concise sound resolve; never obscure the reward or required controls.

## Budget worksheet

For each effect, record:
- Max simultaneous emitters, particles, beams/trails, lights and transparent parts.
- Maximum lifetime and total active instances.
- Sound voices and max audible range.
- Camera movement / FOV change.
- High, Medium, Low and Reduced Motion behavior.
- Mobile GPU/CPU frame-time evidence.

Start conservative: a few emitters, short lifetimes, no shadows, no collision/query, limited transparent overdraw, and no full-screen white flash. Reduce decorative layers before removing gameplay-critical cues.

## Audio stack

1. Pre-cue: quiet and short.
2. Charge: rising tonal layer or controlled rumble.
3. Release: directional whoosh.
4. Impact: body + crisp transient + material detail.
5. Tail: short decay.

Use only verified, permitted audio assets. Never scrape Reel audio, invent asset IDs, or assume an unreviewed Toolbox asset is licensed or safe. Route through existing SoundGroups and respect player volume settings.

## QA gates

- Synchronize with animation markers and server-confirmed outcomes.
- Telegraph radius/duration must match authoritative gameplay.
- Test hit, miss, cancel, interruption, cooldown rejection and simultaneous effects.
- Test low quality, mobile, reduced motion, respawn, player leave and cleanup.
- Track only instances created by the feature; do not assert that shared Workspace folders are empty.
