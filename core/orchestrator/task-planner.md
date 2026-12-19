# Task Planner

## Intake
Capture the user outcome, target place identity, player segment/device if known, constraints/budget, approval-sensitive actions and evidence source/confidence.

## Problem statement
Use: "Players currently [observable behavior] during [context], which prevents [desired outcome]. Evidence: [source, window, sample size]." Avoid unsupported claims about player feelings or Roblox's private recommendation systems.

## Priority model
Score each candidate from 1–5: player impact (P), evidence confidence (E), reach/frequency (R), reversibility (V), implementation effort (I; higher = harder) and risk (K; higher = riskier).

Priority = (P × E × R × V) / (I × K)

This is a discussion heuristic, not a scientific metric or predicted uplift. If evidence confidence is 1, prefer diagnosis or a small experiment over a broad feature.

## Implementation brief
1. Outcome and player problem.
2. Evidence labels: verified / owner-provided / observed / hypothesis / unknown.
3. Exact scope and exclusions.
4. Existing systems to reuse.
5. Specialist skills and execution order.
6. Server/client/data/UI boundaries.
7. Acceptance criteria.
8. Happy path, edge cases, multiplayer and device tests.
9. Analytics event and guardrail plan, if relevant.
10. Approval requirement, risk and rollback.
11. Evidence required for completion.

## Definition of ready
Target identified, scope bounded, dependencies known, acceptance criteria testable and approval requirements clear.

## Definition of done
The agreed change is implemented in the intended environment, acceptance tests ran, relevant regressions were checked, memory was updated and limitations disclosed. If Studio is disconnected, repository artifacts may be done while live-game work remains blocked.
