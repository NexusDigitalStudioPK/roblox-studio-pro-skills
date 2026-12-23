"""Low-volume collector for public Roblox experience metadata.

Only public, read-only endpoints are used. No authentication or player-level data.
"""
from __future__ import annotations

import json
import re
import time
from datetime import datetime, timezone
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

_USER_AGENT = "RobloxGrowthIntelligenceAgent/1.0 (public metadata research; low-volume)"
_PLACE_PATH = re.compile(r"/games/([0-9]+)(?:/|$)")
_DIGITS = re.compile(r"^[0-9]+$")


def parse_place_id(value: str) -> int:
    """Accept a numeric place ID or a canonical roblox.com/games URL."""
    raw = value.strip()
    if _DIGITS.fullmatch(raw):
        place_id = int(raw)
    else:
        parsed = urlparse(raw)
        if parsed.scheme not in {"http", "https"} or parsed.hostname not in {"roblox.com", "www.roblox.com"}:
            raise ValueError("Provide a numeric place ID or an https://www.roblox.com/games/... URL.")
        match = _PLACE_PATH.search(parsed.path)
        if not match:
            raise ValueError("Could not find a numeric place ID in the Roblox game URL.")
        place_id = int(match.group(1))
    if place_id <= 0:
        raise ValueError("Place ID must be a positive integer.")
    return place_id


def _get_json(url: str, timeout: float) -> Any:
    request = Request(url, headers={"User-Agent": _USER_AGENT, "Accept": "application/json"})
    try:
        with urlopen(request, timeout=timeout) as response:
            body = response.read(2_000_000)
            return json.loads(body.decode("utf-8"))
    except HTTPError as exc:
        raise RuntimeError(f"Roblox endpoint returned HTTP {exc.code} for {url}") from exc
    except (URLError, TimeoutError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise RuntimeError(f"Could not retrieve public Roblox data: {exc}") from exc


def _first_dict(value: Any) -> dict[str, Any] | None:
    if isinstance(value, list) and value and isinstance(value[0], dict):
        return value[0]
    if isinstance(value, dict):
        data = value.get("data")
        if isinstance(data, list) and data and isinstance(data[0], dict):
            return data[0]
        return value
    return None


def collect_experience(place_id: int, *, raw_input: str | None = None, timeout: float = 15.0) -> dict[str, Any]:
    """Resolve a place ID, then collect public game details and thumbnails."""
    collected_at = datetime.now(timezone.utc).isoformat()
    warnings: list[str] = []

    # Roblox's public multiget endpoint resolves place IDs to universe IDs.
    place_url = f"https://games.roblox.com/v1/games/multiget-place-details?placeIds={place_id}"
    place_data = _get_json(place_url, timeout)
    place = _first_dict(place_data)
    if not place:
        raise RuntimeError("Roblox returned no public place details for this ID.")

    universe_id = place.get("universeId") or place.get("universeID")
    if not universe_id:
        raise RuntimeError("The public place response did not include a universe ID.")

    details: dict[str, Any] = {}
    try:
        detail_data = _get_json(f"https://games.roblox.com/v1/games?universeIds={int(universe_id)}", timeout)
        details = _first_dict(detail_data) or {}
        if not details:
            warnings.append("Game details endpoint returned no record.")
    except RuntimeError as exc:
        warnings.append(str(exc))

    thumbnails: dict[str, list[dict[str, Any]]] = {"icon": [], "thumbnails": []}
    endpoints = {
        "icon": f"https://thumbnails.roblox.com/v1/games/icons?universeIds={int(universe_id)}&size=512x512&format=Png&isCircular=false",
        "thumbnails": f"https://thumbnails.roblox.com/v1/games/multithumbnail?universeIds={int(universe_id)}&count=10&size=768x432&format=Png&isCircular=false",
    }
    for key, url in endpoints.items():
        try:
            response = _get_json(url, timeout)
            rows = response.get("data", []) if isinstance(response, dict) else []
            thumbnails[key] = [
                {"image_id": row.get("id"), "image_url": row.get("imageUrl"), "state": row.get("state")}
                for row in rows if isinstance(row, dict)
            ]
        except RuntimeError as exc:
            warnings.append(f"{key} lookup unavailable: {exc}")
        time.sleep(0.15)  # modest pacing between public thumbnail requests

    fields = (
        "id", "rootPlaceId", "name", "description", "sourceName", "sourceDescription",
        "creator", "genre", "genre_l1", "genre_l2", "created", "updated",
        "placeVisits", "playing", "favoritedCount", "favorited", "maxPlayers",
        "price", "isAllGenre", "universeAvatarType", "voiceChatEnabled",
    )
    public_details = {key.strip(): details[key.strip()] for key in fields if key.strip() in details}
    creator = public_details.get("creator")
    if isinstance(creator, dict):
        public_details["creator"] = {
            key: creator.get(key) for key in ("id", "name", "type", "isRNVAccount") if key in creator
        }

    return {
        "status": "ok",
        "input": raw_input or str(place_id),
        "place_id": place_id,
        "universe_id": int(universe_id),
        "collected_at_utc": collected_at,
        "public_details": public_details,
        "public_place_details": {
            key: place.get(key) for key in ("placeId", "name", "description", "url", "universeId") if key in place
        },
        "media": thumbnails,
        "warnings": warnings,
        "source_endpoints": [place_url, f"https://games.roblox.com/v1/games?universeIds={int(universe_id)}", *endpoints.values()],
    }
