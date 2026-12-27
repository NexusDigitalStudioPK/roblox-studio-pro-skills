#!/usr/bin/env python3
"""Validate skill-routing evaluation cases and ensure referenced skills exist."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "tests" / "evals" / "skill-routing.json"


def main() -> int:
    try:
        payload = json.loads(EVALS.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read {EVALS.relative_to(ROOT)}: {exc}")
        return 1

    cases = payload.get("cases")
    if not isinstance(cases, list) or len(cases) < 5:
        print("ERROR: expected at least five evaluation cases")
        return 1

    try:
        catalog = json.loads((ROOT / "configs" / "skill-catalog.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read active skill catalog: {exc}")
        return 1
    available = {item["slug"] for item in catalog.get("skills", [])}
    seen: set[str] = set()
    errors: list[str] = []
    for case in cases:
        case_id = case.get("id")
        if not isinstance(case_id, str) or not case_id or case_id in seen:
            errors.append(f"missing or duplicate eval id: {case_id!r}")
            continue
        seen.add(case_id)
        if not isinstance(case.get("prompt"), str) or not case["prompt"].strip():
            errors.append(f"{case_id}: missing prompt")
        expected = case.get("expected_skills")
        if not isinstance(expected, list) or not expected:
            errors.append(f"{case_id}: expected_skills must be a non-empty list")
        else:
            missing = sorted(set(expected) - available)
            if missing:
                errors.append(f"{case_id}: unknown skill(s): {', '.join(missing)}")
        for field in ("must_include", "must_not"):
            if not isinstance(case.get(field), list) or not case[field]:
                errors.append(f"{case_id}: {field} must be a non-empty list")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"Evaluation validation passed: {len(cases)} routing cases.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
