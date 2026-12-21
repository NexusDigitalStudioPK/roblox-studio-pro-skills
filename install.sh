#!/usr/bin/env bash
# Installs the Roblox Studio Pro Skills pack into an agent skills directory.
# Usage: ./install.sh [target-dir] [--force]
# Default target: "$HOME/.config/opencode/skills"
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="${1:-$HOME/.config/opencode/skills}"
FORCE=0
if [[ "${1:-}" == "--force" ]]; then
    TARGET="$HOME/.config/opencode/skills"
    FORCE=1
elif [[ "${2:-}" == "--force" ]]; then
    FORCE=1
fi

if [[ ! -f "$ROOT/manifest.json" ]]; then
    echo "manifest.json not found. Run this from a full repository checkout." >&2
    exit 1
fi

if command -v python3 >/dev/null 2>&1; then
    mapfile -t SKILLS < <(python3 -c 'import json,sys; [print(s["path"]) for s in json.load(open(sys.argv[1]))["skills"]]' "$ROOT/manifest.json")
else
    mapfile -t SKILLS < <(grep -o '"path": "[^"]*"' "$ROOT/manifest.json" | sed 's/"path": "//; s/"$//')
fi

mkdir -p "$TARGET"
copied=0
skipped=0
for skill in "${SKILLS[@]}"; do
    src="$ROOT/$skill"
    dst="$TARGET/$skill"
    if [[ ! -d "$src" ]]; then
        echo "warning: missing skill folder $skill" >&2
        continue
    fi
    if [[ -e "$dst" && "$FORCE" -ne 1 ]]; then
        echo "warning: skipping existing $skill (use --force to overwrite)" >&2
        skipped=$((skipped + 1))
        continue
    fi
    rm -rf "$dst"
    cp -R "$src" "$dst"
    copied=$((copied + 1))
done

for shared in AGENT_EXECUTION_CONTRACT.md manifest.json scripts references docs; do
    [[ -e "$ROOT/$shared" ]] || continue
    rm -rf "${TARGET:?}/$shared"
    cp -R "$ROOT/$shared" "$TARGET/$shared"
done

echo "Installed $copied skill(s), skipped $skipped, into: $TARGET"
echo "Shared files installed: AGENT_EXECUTION_CONTRACT.md, manifest.json, scripts/, references/, docs/ (where present)"
