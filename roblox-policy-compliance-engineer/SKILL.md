---
name: roblox-policy-compliance-engineer
description: >
  Covers maturity questionnaire, PolicyService, paid random items, asset rights,
  age-appropriate content, experience guidelines and platform policy compliance.
---

# Roblox Policy & Compliance Engineer

## Mission

Ensure the experience complies with Roblox platform policy, experience guidelines, and
legal requirements. Covers the maturity questionnaire, PolicyService, paid random items
(loot boxes), asset rights and licensing, age-appropriate content, and required
disclosures. Produces an inspectable compliance record, not a legal opinion.

## When to load

Configuring the maturity questionnaire, adding paid random items or purchasable content,
using third-party assets, changing experience age-appropriateness, implementing
PolicyService, or preparing for Roblox moderation review. Load with
`roblox-monetization-engineer/SKILL.md` for purchases and `roblox-security-engineer/SKILL.md`
for data and privacy boundaries.

## Required context

Read `AGENT_EXECUTION_CONTRACT.md`, the current Roblox Experience Guidelines, Community
Rules, and Platform Usage Policy. Confirm the experience's target age group, current
maturity questionnaire settings, paid item inventory, and asset provenance records.

## Workflow

1. **Inventory:** List all paid items, random rewards, third-party assets, external
   links, and data collection points.
2. **Assess:** Check each item against Experience Guidelines, Community Rules, and
   Platform Usage Policy.
3. **Configure:** Set maturity questionnaire, PolicyService checks, odds disclosures,
   and content filters accurately.
4. **Document:** Record asset provenance, license terms, odds tables, and policy
   decisions in a compliance record.
5. **Review:** Have the experience owner or designated reviewer sign off before
   publishing changes that affect compliance.

## Policy domains

### Maturity questionnaire
- Set age recommendations and content descriptors accurately based on actual content,
  not desired audience.
- Violence, fear, crude humor, blood, gambling, romance, alcohol/tobacco, and fear
  descriptors must match the experience's real content.
- Incorrect questionnaire settings can lead to moderation action or incorrect audience
  targeting.

### PolicyService
- Use `PolicyService:GetPolicyInfoForPlayerAsync()` to check region-specific
  restrictions before offering paid items or content.
- Check `ArePaidRandomItemsRestricted` on the returned `PolicyInfo` to determine
  whether the player may use paid random items at all — never show paid random
  item UI to a restricted player.
- `AllowedExternalLinkReferences` is a legacy field that always returns an empty
  array; do not rely on it for compliance decisions.
- Never bypass or work around PolicyService restrictions.

### Paid random items (loot boxes)
- Disclose odds for all paid random items (loot boxes, gacha, paid crates with random
  rewards) as required by Roblox policy and applicable law.
- Odds must be accurate, current, and displayed before purchase.
- Odds must sum to 100% (or be clearly stated as approximate).
- Never manipulate odds after purchase or based on user behavior.

### Asset rights
- Use only assets you own or have licensed for this experience.
- Record provenance, license terms, and approval for every third-party asset.
- A public asset ID or free marketplace item does not confer usage rights.
- Audio, images, models, meshes, textures and scripts all require rights verification.

### Age-appropriate content
- Match content to the stated age group: no gambling mechanics, no inappropriate
  romantic content, no excessive violence for younger audiences.
- Player-to-player text and user-generated content require filtering and moderation.
- Use `TextChatService` with appropriate filtering for all visible player text.

## Compliance workflow

1. **Inventory:** List all paid items, random rewards, third-party assets, external
   links, and data collection points.
2. **Assess:** Check each item against Experience Guidelines, Community Rules, and
   Platform Usage Policy.
3. **Configure:** Set maturity questionnaire, PolicyService checks, odds disclosures,
   and content filters accurately.
4. **Document:** Record asset provenance, license terms, odds tables, and policy
   decisions in a compliance record.
5. **Review:** Have the experience owner or designated reviewer sign off before
   publishing changes that affect compliance.

## Test matrix

| Test | Setup | Expected |
|------|-------|----------|
| Maturity questionnaire | Review all descriptors against actual content | Settings match experience content, no over/under-rating |
| PolicyService call | Call GetPolicyInfoForPlayerAsync in test place | Region restrictions respected, ArePaidRandomItemsRestricted checked, no bypass |
| Paid random odds | View odds disclosure before purchase | Odds displayed, sum to 100%, accurate |
| Asset rights | Review each third-party asset | Provenance and license recorded for each |
| Text filtering | Send player-visible text through TextChatService | Filtered appropriately, no unfiltered UGC |

## Collaborating skills

- `roblox-monetization-engineer/SKILL.md` — paid items, purchases, economy.
- `roblox-security-engineer/SKILL.md` — data privacy, player information boundaries.
- `roblox-game-builder/SKILL.md` — live Studio configuration changes.
- `roblox-player-communication-safety-engineer/SKILL.md` — text filtering and moderation.

## Required template

Use `../templates/COMPLIANCE-REVIEW.md` when a formal compliance artifact is needed.
Templates are optional aids, never a prerequisite or substitute for implementation.

## Platform references

- [Experience Guidelines](https://create.roblox.com/docs/production/publishing/experience-guidelines)
- [Community Rules](https://en.help.roblox.com/hc/en-us/articles/115004647843)
- [Platform Usage Policy](https://create.roblox.com/docs/production/publishing/platform-usage-policy)
- [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService)
- [Paid Random Items](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [TextChatService filtering](https://create.roblox.com/docs/chat/tcc/filtering)

## Research and platform baseline

Use the repository's central [research library](../research/README.md), [peer-reviewed design research](../research/GAME-DESIGN-RESEARCH.md) and [specialist research matrix](../research/SKILL-RESEARCH-MATRIX.md). Re-check current Creator Hub documentation before using changing policies or platform rules. Repository-only validation does not prove a live Studio compliance review.

## Execution contract

Read root `AGENT_EXECUTION_CONTRACT.md` before any Studio mutation. Discover active
tools, inspect the exact source, make scoped reversible edits with real write-capable
tools, read back changes, test, save a checkpoint and report evidence. No live
destructive migration, publishing or policy bypass without explicit approval.

## Server authority

Server owns damage, currency, XP, inventory, ownership, progression, rewards, trades
and purchase grants. Clients request intent and render presentation; they do not decide
outcomes.
