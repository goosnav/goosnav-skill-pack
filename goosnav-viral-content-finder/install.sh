#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="goosnav-viral-content-finder"
SOURCE_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() { echo "Usage: $0 [--user | --repo /path/to/repository]" >&2; exit 2; }

copy_skill() {
  local root="$1" destination staging file
  local files=(
    SKILL.md agents/openai.yaml install.sh install.command install.ps1
    assets/sample.json
    references/ads.md
    references/evidence.md
    references/field-test.md
    references/routes.md
    references/tools.md
    references/virality.md
    scripts/bluesky.py
    scripts/compare.py
    scripts/test_bluesky.py
    scripts/test_compare.py
    scripts/test_youtube_feed.py
    scripts/test_youtube_search.py
    scripts/youtube_feed.py
    scripts/youtube_search.py
    scripts/validate_skill.py
  )
  destination="$root/$SKILL_NAME"
  [[ "$destination" != "$SOURCE_DIR" && "$destination" != "$SOURCE_DIR/"* ]] || {
    echo "ERROR: refusing a destination inside the source skill" >&2; exit 2;
  }
  # Keep local credentials, production files and private media out of the install.
  for file in "${files[@]}"; do
    [[ -f "$SOURCE_DIR/$file" && ! -L "$SOURCE_DIR/$file" && ! -L "$SOURCE_DIR/${file%/*}" ]] || {
      echo "ERROR: missing or linked skill file: $file" >&2; exit 1;
    }
  done
  mkdir -p "$root"
  staging="$(mktemp -d "$root/.${SKILL_NAME}.tmp.XXXXXX")"
  trap 'rm -rf "${staging:-}"' EXIT
  mkdir "$staging/assets" "$staging/agents" "$staging/references" "$staging/scripts"
  for file in "${files[@]}"; do
    cp "$SOURCE_DIR/$file" "$staging/$file"
  done
  rm -rf "$destination"
  mv "$staging" "$destination"
  trap - EXIT
  echo "Installed: $destination"
}

remove_legacy() {
  local destination="$1/$SKILL_NAME"
  [[ -e "$destination" ]] || return 0
  [[ "$destination" != "$SOURCE_DIR" ]] || { echo "Retained active source: $destination"; return; }
  rm -rf "$destination"
  echo "Removed same-name legacy copy: $destination"
}

case "${1:---user}" in
  --user)
    [[ $# -le 1 && -n "${HOME:-}" && "$HOME" != "/" && -d "$HOME" ]] || usage
    copy_skill "$HOME/.agents/skills"
    remove_legacy "$HOME/.codex/skills"
    remove_legacy "$HOME/.claude/skills"
    ;;
  --repo)
    [[ $# -eq 2 && -d "$2" ]] || usage
    root="$(cd -P "$2" && pwd)"
    [[ "$root" != "/" ]] || { echo "ERROR: refusing filesystem root" >&2; exit 2; }
    copy_skill "$root/.agents/skills"
    remove_legacy "$root/.codex/skills"
    remove_legacy "$root/.claude/skills"
    ;;
  *) usage ;;
esac
