# Game Intelligence Module: collection and interpretation contract

**Status:** v1 public-metadata collector  
**Collection mode:** read-only, unauthenticated, low-volume  
**Purpose:** create a repeatable evidence packet for a human/agent-led game and market audit.

## What the module does

1. Accepts a Roblox game URL or numeric place ID.
2. Validates that URL inputs use the Roblox game URL host/path.
3. Resolves the place ID to a universe ID through a public Roblox endpoint.
4. Retrieves public experience details where available.
5. Retrieves public icon and thumbnail image URLs.
6. Emits a timestamped JSON record with exact source endpoints and warnings.
7. Optionally repeats the collection for user-supplied competitor candidates.

## What the module does not do

It does not log in, access Creator Dashboard, read private analytics, collect user-level records, scrape private APIs, simulate engagement, automate game sessions, vote, favorite, join servers, or manipulate discovery. It does not autonomously declare competitors from popularity alone.

## Agent procedure after collection

The agent must:

- Verify each candidate is genuinely comparable by player intent, genre, core loop, session structure, audience, and progression—not merely by broad category or concurrent player count.
- Inspect the public experience page and available media directly. The JSON image URLs are references; visual claims require actually viewing the images.
- Record the collection timestamp and distinguish snapshot counts from trends.
- Treat description, creator, genre, created/updated dates, playing/visits/favorites and visible media as public observations only.
- Mark missing fields as unavailable, never fill them from guesses.
- Compare packaging with a rubric: promise clarity, audience specificity, visual readability, gameplay proof, differentiation, and promise-to-experience consistency.
- Ask for gameplay footage or a first-session walkthrough before making claims about onboarding, core-loop quality, controls, pacing, or fun.
- Ask for owner-provided Creator Analytics before diagnosing PTR, first-play bounce, retention, acquisition attribution, qualified sessions, or monetization.
- Produce an evidence ledger and a competitor matrix. Explain why each comparator belongs in the set and state where it differs.
- End with a ranked list of testable opportunities, not a claim that any competitor's public metrics reveal Roblox ranking weights.

## Suggested output structure

1. Scope and collection timestamp
2. Target experience snapshot
3. Candidate comparables and rationale
4. Packaging comparison (title, icon, thumbnails, description)
5. Market patterns and unmet player needs (labelled hypotheses)
6. Missing evidence
7. Highest-leverage experiments
8. Risks, confidence, and decision rules

## Public-data interpretation guardrails

- Concurrent players are a momentary snapshot and vary by time, region, update cycle, and external events.
- Visits and favorites are cumulative counters; they are not current active users, retention, conversion, or revenue.
- Like ratios, where visible, are subject to selection and exposure bias.
- A polished icon or thumbnail is not proof of click-through performance.
- Public metadata cannot prove that an experience is being recommended by RFY.
- Similarity is a player-intent question, not a count-ranking exercise.

## Endpoint resilience and responsible use

The collector uses public Roblox endpoints without credentials. Endpoints and schemas can change; all unavailable fields must remain null/absent with a warning. Keep scans small, avoid frequent polling, and respect Roblox Terms and service protections. Do not attempt to work around rate limits or access controls. The collector records endpoint URLs to make provenance auditable.

## Manual validation checklist

- [ ] Confirm the resolved title and place ID match the intended experience.
- [ ] Open the public game page and verify the title/creator.
- [ ] View the icon and thumbnails before commenting on their visual content.
- [ ] Confirm competitor candidates share player intent and loop.
- [ ] Capture the date/time for any public count comparisons.
- [ ] Keep private analytics and gameplay claims marked as unknown until evidence is supplied.
