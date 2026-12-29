#!/usr/bin/env bash
# Install every primary (top-level) skill in this pack. No arguments needed:
#
#   ./install-all.sh              # install all primary skills for the current user
#   ./install-all.sh --repo PATH  # install all primary skills into a specific repo
#
set -euo pipefail

PACK_ROOT="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Default to a per-user install; --repo PATH is the only option.
INSTALL_ARGS=(--user)
if [[ $# -ge 1 ]]; then
  case "$1" in
    --user)
      [[ $# -eq 1 ]] || { echo "Usage: $0 [--repo /path/to/repository]" >&2; exit 2; }
      ;;
    --repo)
      [[ $# -eq 2 && -d "$2" ]] || { echo "ERROR: --repo requires an existing repository directory" >&2; exit 2; }
      REPO_ROOT="$(cd -P "$2" && pwd)"
      [[ "$REPO_ROOT" != "/" ]] || { echo "ERROR: refusing to install into the filesystem root" >&2; exit 2; }
      INSTALL_ARGS=(--repo "$REPO_ROOT")
      ;;
    *)
      echo "Usage: $0 [--repo /path/to/repository]" >&2; exit 2
      ;;
  esac
fi

installers=()
while IFS= read -r installer; do
  installers+=("$installer")
done < <(find "$PACK_ROOT" -mindepth 2 -maxdepth 2 -type f -name install.sh -print | LC_ALL=C sort)

[[ ${#installers[@]} -gt 0 ]] || {
  echo "ERROR: no skill directories containing install.sh were found" >&2
  exit 1
}

# Each per-skill installer already refuses unsafe destinations; set -e aborts the
# whole run if any one fails.
for installer in "${installers[@]}"; do
  skill_name="$(basename "$(cd -P "$(dirname "$installer")" && pwd)")"
  echo "Installing $skill_name"
  bash "$installer" "${INSTALL_ARGS[@]}"
done

# Retire only a pristine copy from a previous pack install, outside skill discovery.
# Leave linked, customized, synced and previously archived copies alone.
archive_retired_skill() {
  local base="$1" name="$2" replacement="$3" old reference backup links
  old="$base/.agents/skills/$name"
  reference="$PACK_ROOT/archive/$name"
  backup="$base/.agents/archive/$name"
  [[ -d "$old" ]] || return 0
  if [[ ! -L "$base/.agents" && ! -L "$base/.agents/skills" && ! -L "$base/.agents/archive" &&
        -f "$base/.agents/skills/$replacement/SKILL.md" &&
        ! -e "$backup" && ! -L "$backup" && -f "$reference/SKILL.md" && ! -L "$old" ]] &&
      links="$(find "$old" "$reference" -type l -print)" && [[ -z "$links" ]] &&
      diff -qr "$reference" "$old" >/dev/null; then
    mkdir -p "$base/.agents/archive"
    mv "$old" "$backup"
    echo "Archived retired skill: $backup"
  else
    echo "Retained existing $old. Use $replacement for new work." >&2
  fi
}
base="${INSTALL_ARGS[1]:-$HOME}"
archive_retired_skill "$base" goosnav-software-productization goosnav-software-productization-2-0
archive_retired_skill "$base" goosnav-fieldwork goosnav-labs-webdesign

echo "Installed ${#installers[@]} primary skills. Supplemental skills under extra-skills are opt-in."
