#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCRIPT="$DIR/skills/mamba-meme-generator/scripts/mamba_toggle.py"
if command -v python3 >/dev/null 2>&1; then
  exec python3 "$SCRIPT" "$@"
elif command -v python >/dev/null 2>&1; then
  exec python "$SCRIPT" "$@"
else
  echo "[Error] Python 3 not found. Please install Python 3.9+." >&2
  exit 1
fi
