# Shared skill contracts and deduplication policy

## Purpose
Keep specialist files focused on domain decisions. Shared operating rules have one canonical owner so corrections do not drift across 41 skill files.

## Canonical ownership
| Concern | Canonical source | Specialist files should contain |
|---|---|---|
| Specialist mission/scope | Skill frontmatter description + specialist router | Domain-specific responsibility; no repeated generic mission boilerplate |
| Deliverable shape, evidence labels and execution loop | AGENT_EXECUTION_CONTRACT.md | A short link plus domain-specific artifacts and acceptance criteria |
| Research provenance, freshness and source interpretation | research/README.md + research/SKILL-RESEARCH-MATRIX.md | Domain-specific sources and interpretation only |
| Studio discovery, edit lifecycle, save/publish approval, evidence and reporting | AGENT_EXECUTION_CONTRACT.md | A short link and domain-specific Studio steps |
| Server/client trust and exploit boundaries | core/SECURITY-CONTRACT.md | Domain threat cases and system-specific invariants |
| Test levels, regression, multiplayer and evidence labels | core/QA-CONTRACT.md | Domain-specific test cases and acceptance thresholds |
| Performance measurement and device comparisons | core/PERFORMANCE-CONTRACT.md | Domain-specific budgets and profiling targets |

| Skill selection and dependency loading | SKILL_ROUTER.md + configs/skill-catalog.json | Narrow triggers and collaboration boundaries |

Create any missing canonical file before migrating prose. Never add a broken link.

## What counts as duplication
A repeated heading is a signal, not proof. Same headings with distinct domain content are acceptable. The audit distinguishes repeated heading occurrences within one file, headings shared across files, exact same-file duplicate sections and exact cross-file boilerplate. Defects include copied generic instructions, identical checklists with only names changed, conflicting shared rules, and specialists reproducing the full execution contract.

## Interpreting the audit

The specialist files intentionally repeat headings such as Architecture and Test matrix because each subskill has its own implementation architecture and acceptance checks. Do not flatten these sections or optimize their count to zero. Review section bodies and subskill boundaries.

The latest reviewed CI artifact for this branch scanned 41 skill files and reported **zero exact duplicate section groups** (zero same-file and zero cross-file). Re-run the audit after skill edits; this is a snapshot, not a permanent guarantee.

## Safe migration procedure
1. Run python scripts/audit_skill_duplication.py and preserve its report.
2. Inspect every repeated-heading group and exact-content fingerprint; do not delete based on heading count alone.
3. Compare candidate sections semantically and identify the canonical owner.
4. Move only truly shared material into its canonical contract. Preserve domain-specific examples, constraints and acceptance criteria.
5. Replace duplicated generic prose with a concise relative link and the specialist's local responsibility.
6. Update catalog/router only when ownership or dependencies change.
7. Run all validators and tests; inspect the diff for lost requirements.
8. Record before/after counts, duplicate fingerprints, word counts and reviewer notes.

## Guardrails
- Never auto-delete sections based on heading frequency.
- Never flatten specialist detail into a generic mega-skill.
- Optimize for authoritative shared rules and distinct domain expertise, not a target heading count.
- A duplicate audit is diagnostic, not a quality score.
