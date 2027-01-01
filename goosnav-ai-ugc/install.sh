#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="goosnav-ai-ugc"
SOURCE_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

usage() { echo "Usage: $0 [--user | --repo /path/to/repository]" >&2; exit 2; }

copy_skill() {
  local root="$1" destination staging file
  local files=(
    SKILL.md agents/openai.yaml install.sh install.command install.ps1
    assets/after-you.blend
    assets/after-you.mp4
    assets/after-you.txt
    assets/doorframe.json
    assets/over.json
    assets/pockets.json
    assets/turn.json
    references/casting.md
    references/directions.md
    references/finishing.md
    references/matching.md
    references/models.md
    references/motion.md
    references/performance.md
    references/presenter.md
    references/production.md
    references/source-study.md
    references/studio.md
    references/writing.md
    scripts/cues.py
    scripts/eleven.py
    scripts/finish.py
    scripts/mix.py
    scripts/muse.py
    scripts/omni.py
    scripts/review.py
    scripts/take.py
    scripts/test_cues.py
    scripts/test_eleven.py
    scripts/test_finish.py
    scripts/test_mix.py
    scripts/test_muse.py
    scripts/test_omni.py
    scripts/test_review.py
    scripts/test_take.py
    scripts/validate_skill.py
    scripts/video_request.py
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
