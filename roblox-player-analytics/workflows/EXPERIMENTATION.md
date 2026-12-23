# Workflow: Growth Experiments

## Hypothesis template
Because [observed evidence], we believe [player problem] is caused by [hypothesis]. If we [specific change] for [target cohort], then [primary metric] will improve by [meaningful threshold chosen from baseline] without worsening [guardrails].

## Experiment record
ID/owner; build version; problem/evidence; cohort/source; control/treatment; one major variable; primary and secondary metrics; guardrails; sample/duration rationale; seasonality/release caveats; stop conditions; pre-written decision rule.

## Methods
- Randomized A/B only when assignment and sample are valid.
- Staged rollout if randomization is unavailable.
- Before/after cautiously, annotating traffic mix, seasonality and platform changes.
- Qualitative usability tests for onboarding; not population-level proof.
- Competitor audit for positioning hypotheses; not causal proof.

## Examples
1. Thumbnail promise accuracy: change one thumbnail to show real core gameplay; primary current PTR; guardrails first-play bounce and D1.
2. Onboarding: add contextual first objective; primary first-play bounce/funnel completion; guardrails time-to-first-action and D1.
3. Mid-term goal: add persistent quest chain; primary D2–7 play days; guardrails complaints and progression completion.
4. Co-play: improve party flow and optional cooperative objective; primary intentional co-play days; guardrails solo experience and reports.
5. Offer clarity: show exact contents and price of optional cosmetic bundle; primary conversion/spend days; guardrails refunds, complaints and nonpayer retention.

## Result decisions
- Ship: primary outcome improves and guardrails remain healthy.
- Iterate: promising but implementation/sample insufficient.
- Rollback: guardrail harm or clear negative result.
- Inconclusive: insufficient evidence.

Report absolute and relative effect, sample size, uncertainty, source/cohort, guardrails and next action. Do not declare winners from tiny samples.