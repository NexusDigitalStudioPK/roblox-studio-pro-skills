#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="$(mktemp -d)"
trap 'rm -rf "$TARGET"' EXIT

bash "$ROOT/install.sh" "$TARGET" >/dev/null

FIRST_COUNT="$(find "$TARGET" -mindepth 1 -maxdepth 1 -type d -name 'roblox-*' | wc -l | tr -d ' ')"
if [[ "$FIRST_COUNT" != "24" ]]; then
  echo "Installer smoke test failed: expected 24 skills, got $FIRST_COUNT" >&2
  exit 1
fi

for required in AGENT_EXECUTION_CONTRACT.md manifest.json scripts references docs; do
  if [[ ! -e "$TARGET/$required" ]]; then
    echo "Installer smoke test failed: missing $required" >&2
    exit 1
  fi
done

bash "$ROOT/install.sh" "$TARGET" --force >/dev/null
FORCE_COUNT="$(find "$TARGET" -mindepth 1 -maxdepth 1 -type d -name 'roblox-*' | wc -l | tr -d ' ')"
if [[ "$FORCE_COUNT" != "24" ]]; then
  echo "Installer force smoke test failed: expected 24 skills, got $FORCE_COUNT" >&2
  exit 1
fi

echo "Installer smoke test passed: 24 skills and shared files; clean and force installs verified."
