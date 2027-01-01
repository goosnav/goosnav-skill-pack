#!/usr/bin/env bash
unset CDPATH
set -euo pipefail

SKILL_NAME="casanova"
SOURCE_DIR="$(cd -P -- "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
files=(
  SKILL.md agents/openai.yaml install.sh install.command install.ps1
  references/voice.md references/threads.md scripts/validate_skill.py
)

usage() { echo "Usage: $0 [--user | --repo /path/to/repository]" >&2; exit 2; }
case "${1:---user}" in
  --user) [[ $# -le 1 && -d "${HOME:-}" ]] || usage; base="$HOME" ;;
  --repo) [[ $# -eq 2 && -d "$2" ]] || usage; base="$2" ;;
  *) usage ;;
esac
base="$(cd -P -- "$base" && pwd)"
[[ "$base" != "/" ]] || { echo "ERROR: refusing filesystem root" >&2; exit 2; }

# Refuse to replace the source or write through a linked install tree.
safe_target() {
  local parent="$base/$1" target="$base/$1/skills/$SKILL_NAME"
  [[ ! -L "$parent" && ! -L "$parent/skills" && ! -L "$target" &&
     "$target" != "$SOURCE_DIR" && "$target" != "$SOURCE_DIR/"* && "$SOURCE_DIR" != "$target/"* ]]
}

safe_target .agents || { echo "ERROR: linked or overlapping destination" >&2; exit 2; }
root="$base/.agents/skills"
destination="$root/$SKILL_NAME"
[[ ! -e "$destination" || -d "$destination" ]] || { echo "ERROR: expected a skill directory" >&2; exit 2; }
# Copy only shipped files, even if someone saved conversations beside them.
for file in "${files[@]}"; do
  [[ -f "$SOURCE_DIR/$file" && ! -L "$SOURCE_DIR/$file" && ! -L "$SOURCE_DIR/${file%/*}" ]] || {
    echo "ERROR: missing or linked skill file: $file" >&2; exit 1;
  }
done
mkdir -p "$root"
staging="$(mktemp -d "$root/.${SKILL_NAME}.tmp.XXXXXX")"
trap 'rm -rf "$staging"' EXIT
mkdir "$staging/agents" "$staging/references" "$staging/scripts"
for file in "${files[@]}"; do
  cp "$SOURCE_DIR/$file" "$staging/$file"
done
rm -rf "$destination"
mv "$staging" "$destination"
trap - EXIT
echo "Installed: $destination"

for parent in .codex .claude; do
  legacy="$base/$parent/skills/$SKILL_NAME"
  if safe_target "$parent" && [[ -d "$legacy" ]]; then
    rm -rf "$legacy"
    echo "Removed same-name legacy copy: $legacy"
  fi
done
