# Funnel Analytics & Drop-Off Optimization (Roblox)

## Goal
Find where new players stop progressing, especially by device cohort (for example console), then fix the highest-friction step using measured evidence. Roblox Funnel events unlock the Funnel page in Creator Hub Analytics. Funnel steps can track onboarding, progression and shop flows. Official references:
- https://create.roblox.com/docs/production/analytics/funnel-events
- https://create.roblox.com/docs/reference/engine/classes/AnalyticsService
- https://create.roblox.com/docs/production/game-design/onboarding
- https://create.roblox.com/docs/production/analytics/analytics-dashboard

## 1. Audit before instrumenting
Inspect the actual first-session journey and list 3–8 meaningful milestones, for example:
1. Player joined.
2. Tutorial started / first instruction presented.
3. First required input completed.
4. First core-loop action completed.
5. First meaningful reward received.
6. First upgrade or customization used.
7. Tutorial completed / player enters normal play.

Use milestones that represent real player progress, not every button hover or tiny UI interaction. Avoid excessive steps that make the funnel noisy or create unnecessary event volume.

## 2. Instrument with Roblox AnalyticsService
For a linear first-time onboarding funnel, Roblox provides `AnalyticsService:LogOnboardingFunnelStepEvent(player, step, stepName, customFields)`. Log step 1 when the player actually joins/starts the flow, then log later steps only when the player genuinely completes them.

Server-side example (adapt to the existing project; do not create a competing onboarding system):

```lua
local Players = game:GetService("Players")
local AnalyticsService = game:GetService("AnalyticsService")

local function logOnboarding(player, step, stepName)
    -- Only call after the corresponding milestone is genuinely reached.
    local ok, err = pcall(function()
        AnalyticsService:LogOnboardingFunnelStepEvent(
            player,
            step,
            stepName
        )
    end)

    if not ok then
        warn(("Onboarding funnel event failed (%s): %s"):format(stepName, tostring(err)))
    end
end

Players.PlayerAdded:Connect(function(player)
    logOnboarding(player, 1, "Player Joined")
end)

-- Call from trusted server-side gameplay handlers:
-- logOnboarding(player, 2, "Tutorial Started")
-- logOnboarding(player, 3, "First Core Action")
-- logOnboarding(player, 4, "First Reward")
-- logOnboarding(player, 5, "Tutorial Completed")
```

For recurring flows (such as repeated upgrade/shop sessions), use `AnalyticsService:LogFunnelStepEvent` with one stable funnel name and a unique `funnelSessionId` per flow instance. Roblox documents that repeated steps in the same funnel session are ignored, and skipped steps automatically complete earlier steps; design event calls carefully so you do not accidentally create false completion.

## 3. Event correctness and security
- Emit an event after the server confirms the milestone, not merely when a client button is clicked.
- Never trust a client-provided step number, reward, or arbitrary funnel name. The server maps validated gameplay outcomes to fixed event names and step numbers.
- Make milestone logging idempotent in your own flow so respawns, duplicate RemoteEvents or repeated touches do not falsely progress the funnel.
- Do not create a RemoteEvent solely to let clients claim arbitrary analytics completion.
- Keep funnel names and step numbers stable across releases. If you change the funnel structure, annotate the release/date and analyze only the correct date range.
- Keep names concise and meaningful; do not include player names, IDs, chat text or personal data in custom fields.

## 4. Analyze the Funnel page
In Creator Hub > Analytics > Funnels:
- Select the correct funnel and a date range after the instrumentation version was released.
- Identify the largest absolute and percentage drop-off between adjacent steps.
- Check sample size; tiny cohorts are directional, not proof.
- Segment using available player/device filters. The first step determines the funnel's cohort attribution, so interpret device breakdown as the device at funnel entry.
- If players switch devices during a funnel, do not assume later steps reattribute the cohort.
- A funnel with no events for over 180 days may expire its saved step and count returning users as new for that funnel; account for this in long-running analysis.

## 5. Diagnose console separately
If console players drop off more than mobile/desktop:
- Reproduce the exact journey with a gamepad/console emulator where available.
- Audit every required action for gamepad focus, selection order, confirm/back behavior, scrolling, text entry, modal dismissal and focus restoration.
- Check whether the player must scroll through a long list, move a cursor precisely, click tiny targets, type text, or use a mouse-only control.
- Check safe-area, font size, button scale, contrast, navigation hints, loading time and camera/control prompts.
- Do not infer that the tutorial itself is too long until you observe the failure point.
- Provide equivalent gamepad actions for every required mouse/touch interaction.
- Make optional help skippable after essential controls are understood; do not skip teaching a mechanic that is required to play.

## 6. Fix the measured leak
Create a hypothesis for the single largest meaningful leak:
- Step and affected cohort.
- Evidence and confidence.
- Likely friction to reproduce.
- Smallest proposed design/code change.
- Primary metric (completion to next step or funnel completion).
- Guardrails (crashes, exploit/security, completion quality, session duration, support feedback).
- Rollback condition.

Examples: add a visible gamepad focus outline; reduce required navigation depth; replace a text-heavy instruction with a contextual in-world prompt; make the next action obvious; reduce an unnecessary wait; or let players try the core action sooner. Choose based on observed friction, not generic best practices.

## 7. Test and measure
- Test a clean first-time account and returning account separately.
- Test desktop, mobile and console/gamepad flows where supported.
- Test respawn, reconnect, skipped steps, optional tutorial paths and duplicate events.
- Verify no rewards or progression are granted just because an analytics event was logged.
- Compare equivalent cohorts before/after. Change one major variable at a time where practical.
- Report actual counts, conversion rates, date range and sample size. Do not promise a particular retention or CCU lift.

## Done when
The funnel is correctly instrumented, the largest drop-off is supported by data, a targeted change has been tested on the affected device cohort, and the report distinguishes measured results from hypotheses.
