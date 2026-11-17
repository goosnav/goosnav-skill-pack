#!/usr/bin/env bash
set -euo pipefail
SKILL_NAME="goosnav-intake-review"
SOURCE_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$SOURCE_DIR/scripts/install_skill.py" "$@"
