# Skill Router — Complete Roblox Studio Pro

Use `roblox-pro-developer/SKILL.md` as the main entry point for broad or multi-domain tasks. For narrow tasks, load the main builder plus the minimum relevant specialists. Do not load every skill on every request.

## Core control plane
| Skill | Path | Responsibility |
|---|---|---|
| Unified Pro Developer | `roblox-pro-developer/SKILL.md` | Senior-level orchestration and whole-project reasoning |
| Game Builder | `roblox-game-builder/SKILL.md` | Actual Studio implementation, inspection, edits, playtest and repair |
| AI Game Development | `roblox-ai-game-development/SKILL.md` | End-to-end development from idea to tested release |
| Growth Intelligence | `roblox-growth-intelligence-agent/SKILL.md` | Discovery, analytics, retention, competitor and experiment research |
| Game Polish | `roblox-game-polish/SKILL.md` | Whole-game presentation and player experience quality |

## Gameplay, systems and economy
| Skill | Path | Responsibility |
|---|---|---|
| Gameplay Systems | `roblox-gameplay-systems/SKILL.md` | Rounds, combat, territory, matchmaking, scoring and rewards |
| Character Abilities | `roblox-character-abilities/SKILL.md` | Abilities, combos, projectiles, hitboxes and cooldowns |
| Progression Builder | `roblox-progression-builder/SKILL.md` | First session, goals, quests, upgrades, mastery and economy |
| World Architect | `roblox-world-architect/SKILL.md` | Maps, route design, arenas, landmarks and spatial onboarding |
| LiveOps Manager | `roblox-liveops-manager/SKILL.md` | Events, seasonal content, update cadence and returning-player loops |
| Monetization Engineer | `roblox-monetization-engineer/SKILL.md` | Secure optional purchases, entitlements and fair economy |

## UX, art and presentation
| Skill | Path | Responsibility |
|---|---|---|
| Cartoon UI | `roblox-cartoon-ui/SKILL.md` | HUD, menus, inventory, shops, quests and responsive UI |
| Detailed Modeling | `roblox-detailed-modeling/SKILL.md` | Props, weapons, buildings, pets, vehicles and meshes |
| Blender Creature | `roblox-blender-creature/SKILL.md` | Optional local Blender creature/pet modeling pipeline |
| Animation Rig | `roblox-animation-rig/SKILL.md` | Rigs, animation, retargeting and cutscenes |
| Custom VFX | `roblox-custom-vfx/SKILL.md` | Gameplay VFX/SFX architecture, triggers and cleanup |
| AI Anime VFX | `roblox-ai-anime-vfx/SKILL.md` | Original 2D/2.5D effects, spritesheets and flipbooks |
| Audio/Cinematic Director | `roblox-audio-cinematic-director/SKILL.md` | Soundscape, audio cues, camera and cinematic sequencing |
| Quality Fiver | `roblox-quality-fiver/SKILL.md` | Environment audit, materials, lighting and scoped map polish |

## Quality, measurement and safety
| Skill | Path | Responsibility |
|---|---|---|
| Security Engineer | `roblox-security-engineer/SKILL.md` | Client/server trust, remotes, exploit resistance and data safety |
| Automated QA | `roblox-automated-qa/SKILL.md` | Functional, regression, multiplayer and release testing |
| Performance Engineer | `roblox-performance-engineer/SKILL.md` | Profiling, memory, frame time, streaming and mobile |
| Player Analytics | `roblox-player-analytics/SKILL.md` | Funnels, cohorts, retention and controlled experiments |
| Reel Playbooks | `roblox-reel-playbooks/SKILL.md` | Convert creator examples into original, evidence-checked work |

## Routing recipes
- **Existing game feature or bug:** Game Builder + one domain specialist + Automated QA for every nontrivial implementation; add Security when remotes, player data, economy, purchases, combat or multiplayer authority change. Keep a focused test plan for small scoped fixes.
- **New game from idea:** Pro Developer + AI Game Development + Game Builder; add World Architect, Gameplay, Progression and UI as required. Bring in Automated QA at each playable milestone, not only before release.
- **Combat ability:** Builder + Character Abilities + Gameplay + Security; add Animation, VFX, UI and QA.
- **Retention/first session:** Growth + Player Analytics + Progression + UI; Builder implements the selected fix.
- **Shop or purchase:** Builder + Monetization + Security + QA + UI; inspect real product IDs and receipt handler.
- **Lag/mobile:** Performance + QA + relevant UI/Modeling/VFX/Gameplay specialists.
- **Map redesign:** World Architect + Builder + Quality Fiver + Performance + QA; major terrain/map replacement requires approval.
- **Season/event:** LiveOps + Gameplay + Progression + Analytics + QA.
- **Audio/cinematic pass:** Audio/Cinematic Director + Builder; add Animation/VFX for synchronized cues, UI for captions/settings, Performance for large mixes and QA for skip/respawn/device regression.
- **Full audit:** Builder + Game Polish + Security + Automated QA + Performance + Growth only when analytics/research is required.

## Mandatory verification routing

- Every substantive game implementation must have explicit acceptance checks. Load Automated QA by default for multi-step features or changes involving core loops, persistence, multiplayer, remotes, purchases, UI flows or device support.
- Load Security whenever a client can request a valuable state change, or whenever movement, remotes, trading, purchases, rewards or profile writes change.
- Load Performance when a change adds/removes many instances, meshes, particles, audio emitters, per-frame code, streaming behavior or network traffic.
- Load Player Analytics only when the user asks about player behavior, growth, progression friction or a measurable experiment; do not invent private dashboard access.
- A specialist recommendation is not a test result. Builder remains responsible for implementing the approved change and reading it back.

## Research sources
Use `research/README.md` and `research/SKILL-RESEARCH-MATRIX.md`. Skill documents point to the shared evidence base. Current Creator Hub docs supersede old notes where APIs, monetization rules, limits or eligibility change.
