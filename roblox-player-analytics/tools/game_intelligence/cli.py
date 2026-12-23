"""Command-line interface for public Roblox experience snapshots."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .collector import collect_experience, parse_place_id


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Collect a read-only snapshot of public Roblox experience metadata."
    )
    parser.add_argument("experience", help="Roblox game URL or numeric place ID")
    parser.add_argument(
        "--competitor", action="append", default=[], metavar="URL_OR_PLACE_ID",
        help="Comparable experience URL or place ID; may be supplied more than once.",
    )
    parser.add_argument("--output", help="Write JSON to this path; stdout if omitted")
    parser.add_argument("--timeout", type=float, default=15.0, help="HTTP timeout in seconds (default: 15)")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.timeout <= 0 or args.timeout > 60:
        print("Error: --timeout must be greater than 0 and at most 60 seconds.", file=sys.stderr)
        return 2

    inputs = [args.experience, *args.competitor]
    records: list[dict[str, Any]] = []
    for raw in inputs:
        try:
            place_id = parse_place_id(raw)
            records.append(collect_experience(place_id, raw_input=raw, timeout=args.timeout))
        except (ValueError, RuntimeError) as exc:
            records.append({"input": raw, "status": "error", "error": str(exc)})

    payload = {
        "schema_version": "1.0",
        "report_type": "roblox_public_experience_snapshot",
        "experiences": records,
        "interpretation_notice": (
            "Public metadata only. This report does not contain private Creator Analytics, "
            "ranking weights, retention, PTR, bounce, revenue, or causal growth evidence."
        ),
    }
    rendered = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.output:
        target = Path(args.output)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(rendered + "\\n", encoding="utf-8")
    else:
        print(rendered)

    return 1 if any(item.get("status") == "error" for item in records) else 0


if __name__ == "__main__":
    raise SystemExit(main())
