# Roblox Game Intelligence

A read-only Python CLI that collects a small, reproducible snapshot of publicly visible Roblox experience information and turns it into a research-ready JSON record. It is designed to support the Roblox Growth Intelligence Agent skill, not replace human gameplay review or private Creator Analytics.

## Requirements

- Python 3.10+
- No API key, Roblox login, browser automation, or paid service
- Network access to public Roblox endpoints

## Run

From the `roblox-growth-intelligence-agent/` skill folder:

```bash
python -m tools.game_intelligence.cli "https://www.roblox.com/games/PLACE_ID/slug" --output reports/game.json
```

Or use a numeric place ID:

```bash
python -m tools.game_intelligence.cli 123456789 --output reports/game.json
```

Use `--competitor` repeatedly to attach other public experiences to the same report:

```bash
python -m tools.game_intelligence.cli 123456789 \
  --competitor 987654321 \
  --competitor "https://www.roblox.com/games/456789012/another-game" \
  --output reports/market-scan.json
```

The output includes the collection timestamp, input, place/universe identifiers when resolvable, public title/description/creator/genre/created/updated metadata where available, public playing/visiting/favoriting/like counts where returned, icon and thumbnail image URLs, and collection warnings.

## Important limitations

- This tool only collects public metadata. It does not scrape private dashboards, bypass access controls, automate Roblox accounts, or collect personal player data.
- Roblox endpoints and response fields can change. Failed fields are recorded as warnings; missing values are not fabricated.
- Public counts are snapshots, not growth rates or evidence of recommendation ranking.
- A public game page cannot establish retention, PTR, bounce, cohort attribution, revenue, conversion, or player satisfaction.
- Competitors are not selected automatically by a secret algorithm. Supply candidate experiences or use the agent's research workflow to justify comparable games by player intent and core loop.
- Image URLs are references only. The tool does not download or republish assets.
- Respect Roblox Terms, rate limits, and applicable laws. Keep request volume low.

See `../../docs/GAME-INTELLIGENCE-MODULE.md` for the collection model and safe interpretation rules.
