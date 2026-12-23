"""CLI for evidence-labelled Roblox progression economy simulations."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .economy import ConfigError, simulate_progression


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Simulate milestone pacing from creator-supplied Roblox economy assumptions."
    )
    parser.add_argument("config", help="Path to a progression economy JSON configuration.")
    parser.add_argument("--output", help="Write report JSON to this path; stdout if omitted.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    source = Path(args.config)
    try:
        config = json.loads(source.read_text(encoding="utf-8"))
        report = simulate_progression(config)
    except FileNotFoundError:
        print(f"Error: configuration file not found: {source}", file=sys.stderr)
        return 2
    except json.JSONDecodeError as exc:
        print(f"Error: invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}", file=sys.stderr)
        return 2
    except (OSError, UnicodeError, ConfigError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        target = Path(args.output)
        try:
            if target.resolve() == source.resolve():
                print("Error: output path must not overwrite the input configuration.", file=sys.stderr)
                return 2
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(rendered + "\n", encoding="utf-8")
        except OSError as exc:
            print(f"Error: could not write report: {exc}", file=sys.stderr)
            return 2
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
