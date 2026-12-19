# Skill Router — Roblox Studio Pro v2

Use `core/orchestrator/SKILL.md` for multi-step or cross-domain requests. Direct specialist requests may load the relevant skill with the shared execution contract.

## Existing skills — preserve and reuse
| Skill | Path | Route when |
|---|---|---|
| Game builder | `roblox-game-builder/SKILL.md` | Any actual game build, edit, bug fix or implementation |
| Game polish | `roblox-game-polish/SKILL.md` | Full experience critique, presentation, game feel and finishing passes |
| Blender creature | `roblox-blender-creature/SKILL.md` | Reference-image creature/pet modeling and optional local Hunyuan3D pipeline |
| Game polish | `roblox-game-polish/SKILL.md` | Full experience critique, presentation, game feel and finishing passes |
| Blender creature | `roblox-blender-creature/SKILL.md` | Reference-image creature/pet modeling and optional local Hunyuan3D pipeline |
| Growth intelligence | `roblox-growth-intelligence-agent/SKILL.md` | Concept, discovery, competitor research, retention, analytics and growth |
| Progression builder | `roblox-progression-builder/SKILL.md` | First-session journey, upgrades, quests, mastery, economy and rebirth |
| Gameplay systems | `roblox-gameplay-systems/SKILL.md` | Rounds, territory, combat, matchmaking, scoring and rewards |
| Character abilities | `roblox-character-abilities/SKILL.md` | Abilities, combos, hitboxes, projectiles, cooldowns and combat inputs |
| Cartoon UI | `roblox-cartoon-ui/SKILL.md` | HUD, menus, shops, inventory, quests and responsive interface |
| Custom VFX | `roblox-custom-vfx/SKILL.md` | Telegraphs, trails, impacts, auras and reward effects |
| Detailed modeling | `roblox-detailed-modeling/SKILL.md` | Props, weapons, buildings, pets, vehicles and models |
| Animation rig | `roblox-animation-rig/SKILL.md` | Rigs, animations, retargeting and cutscenes |
| Quality audit | `roblox-quality-audit/SKILL.md` | Environment, lighting, materials and visual audits |
| Reel playbooks | `roblox-reel-playbooks/SKILL.md` | Convert supplied Reel ideas into safe, testable game improvements |

## New v2 specialist skills
| Skill | Path | Route when |
|---|---|---|
| Security engineer | `roblox-security-engineer/SKILL.md` | Remotes, exploit resistance, authority boundaries and abuse |
| Automated QA | `roblox-automated-qa/SKILL.md` | Test plans, regression, multiplayer, persistence and release readiness |
| Player analytics | `roblox-player-analytics/SKILL.md` | Funnel, retention, engagement, cohorts and experiments |
| Monetization engineer | `roblox-monetization-engineer/SKILL.md` | Gamepasses, developer products, pricing and purchase flow |
| World architect | `roblox-world-architect/SKILL.md` | Map layout, routes, arenas, onboarding geography and landmarks |
| Performance engineer | `roblox-performance-engineer/SKILL.md` | FPS, memory, replication, mobile and low-end device performance |
| LiveOps manager | `roblox-liveops-manager/SKILL.md` | Events, updates, repeatable content and community challenges |
| Audio/cinematic director | `roblox-audio-cinematic-director/SKILL.md` | Sound design, music rights, camera and cinematic sequences |

## Routing recipes
- **New combat ability:** builder + abilities + security + gameplay; add animation, VFX, UI and QA as needed.
- **Retention problem:** growth intelligence + analytics + progression; builder implements after inspection.
- **Shop/purchase:** builder + monetization + security + QA + UI; inspect IDs and receipt handling first.
- **Lag/mobile issue:** performance + QA + relevant gameplay/UI/modeling skills.
- **Map redesign:** world architect + builder + quality audit + performance + QA. Broad replacement requires approval.
- **Seasonal event:** LiveOps + gameplay + progression + analytics + QA.
- **Full audit:** builder + quality audit + game polish + security + QA + performance.

Select the minimum sufficient set. The orchestrator remains accountable; delegation never transfers approval authority.
