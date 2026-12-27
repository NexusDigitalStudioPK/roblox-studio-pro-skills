#!/usr/bin/env bash
# Install the 12 active skills and only the references each manifest names.
# Usage: ./install.sh [target-dir] [--force]
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="$HOME/.config/opencode/skills"
FORCE=()
for arg in "$@"; do
    if [[ "$arg" == "--force" ]]; then
        FORCE+=(--force)
    else
        TARGET="$arg"
    fi
done

if ! command -v python3 >/dev/null 2>&1; then
    echo "python3 is required to install the catalog-selected skills." >&2
    exit 1
fi

python3 "$ROOT/scripts/install_skill_pack.py" --target "$TARGET" "${FORCE[@]}"
