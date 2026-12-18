# Progression Economy Simulator

A zero-dependency, read-only Python CLI that calculates milestone earning time from creator-supplied economy assumptions. It helps identify unreachable milestones, first-goal friction, and large pacing jumps before balance changes are shipped.

## Run

From the `roblox-growth-intelligence-agent/` skill folder with Python 3.10+:

    python -m tools.progression_intelligence.cli templates/progression-economy.example.json --output reports/progression-simulation.json

The template contains synthetic placeholders. Replace them with values observed in the actual game before interpreting results. Do not treat the example rates, costs, session lengths, or guardrails as recommendations.

## Input model

- evidence.type: OBSERVATION for measured values or HYPOTHESIS for explicit assumptions.
- evidence.description: where the values came from, including date range/version when possible.
- scenarios: player-pace assumptions including currency earned per active hour, recurring currency spent per hour, average session length, and sessions per week.
- starting_balance: optional initial currency balance available at the start of each independently simulated track (default 0). Tracks are evaluated separately, not concurrently.
- milestones: ordered costs within a track. Tracks are independent paths; order within each track follows the array order.
- guardrails: optional review thresholds chosen by the developer from real playtest goals, not universal Roblox benchmarks.

The simulator subtracts the starting balance from cumulative milestone costs, then calculates incremental and cumulative active hours, sessions, and active weeks needed to afford each milestone. It subtracts recurring currency sinks from earnings before calculating milestone affordability. It flags non-positive net earning rates, unreachable milestones, first-goal guardrail breaches, and large adjacent milestone pacing discontinuities.

## Limitations

This is arithmetic over assumptions, not an economy optimizer or player simulator. It assumes zero starting balance unless explicitly provided and treats each track as an independent path. It does not model random reward variance, player skill differences, branching choices within a track, real-time idle income, item supply/demand, player trading, inflation from multi-player markets, dynamic prices, retention, revenue, or Roblox discovery. It cannot identify whether a goal is fun or meaningful. Use actual economy code and observed analytics; test changes in a controlled way. For branching paths, create separate tracks. Keep the progression design and human playtest review authoritative.

## Tests

Run:

    python -m unittest discover -s tests -v
