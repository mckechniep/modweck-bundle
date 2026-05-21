#!/usr/bin/env bash
# modweck-bundle installer
#
# Installs a curated set of Claude Code agents, skills, and commands into ~/.claude/.
# Safe by default: skips any file or directory that already exists.
#
# Usage:
#   ./install.sh             # install (skip anything that already exists)
#   ./install.sh --dry-run   # show what would happen, change nothing
#
# Hooks are NEVER auto-merged into your settings.json. They're staged to a
# sidecar file and the script prints merge instructions at the end.

set -euo pipefail

DRY_RUN=0
for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=1 ;;
    -h|--help)
      sed -n '2,16p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *) echo "Unknown flag: $arg" >&2; exit 1 ;;
  esac
done

# Colors (skip if not a TTY)
if [ -t 1 ]; then
  C_GREEN=$'\033[32m'; C_YELLOW=$'\033[33m'; C_BLUE=$'\033[34m'
  C_DIM=$'\033[2m'; C_BOLD=$'\033[1m'; C_RESET=$'\033[0m'
else
  C_GREEN=''; C_YELLOW=''; C_BLUE=''; C_DIM=''; C_BOLD=''; C_RESET=''
fi

SRC_DIR="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.claude"

installed_count=0
skipped_count=0

note()    { echo "${C_DIM}  $*${C_RESET}"; }
ok()      { echo "${C_GREEN}  + $*${C_RESET}"; installed_count=$((installed_count+1)); }
skip()    { echo "${C_YELLOW}  ~ $*${C_RESET} ${C_DIM}(already exists, skipped)${C_RESET}"; skipped_count=$((skipped_count+1)); }
section() { echo; echo "${C_BOLD}${C_BLUE}$*${C_RESET}"; }

# Copy a single file if destination doesn't exist
copy_file() {
  local src="$1" dst="$2"
  if [ -e "$dst" ]; then
    skip "$(basename "$dst")"
    return 0
  fi
  if [ "$DRY_RUN" -eq 1 ]; then
    ok "would copy $(basename "$dst")"
  else
    mkdir -p "$(dirname "$dst")"
    cp "$src" "$dst"
    ok "$(basename "$dst")"
  fi
}

# Copy a directory if destination doesn't exist (atomic - all or nothing per skill)
copy_dir() {
  local src="$1" dst="$2"
  if [ -e "$dst" ]; then
    skip "$(basename "$dst")/"
    return 0
  fi
  if [ "$DRY_RUN" -eq 1 ]; then
    ok "would copy $(basename "$dst")/ (entire directory)"
  else
    mkdir -p "$(dirname "$dst")"
    cp -r "$src" "$dst"
    ok "$(basename "$dst")/"
  fi
}

echo "${C_BOLD}modweck-bundle installer${C_RESET}"
echo "Source: $SRC_DIR"
echo "Target: $DEST"
if [ "$DRY_RUN" -eq 1 ]; then
  echo "${C_YELLOW}Dry-run mode — no files will be written.${C_RESET}"
fi

# ---------- Agents ----------
section "Agents (~/.claude/agents/)"
for f in "$SRC_DIR"/agents/*.md; do
  copy_file "$f" "$DEST/agents/$(basename "$f")"
done

# ---------- Skills ----------
section "Skills (~/.claude/skills/)"
for d in "$SRC_DIR"/skills/*/; do
  name="$(basename "$d")"
  copy_dir "${d%/}" "$DEST/skills/$name"
done

# ---------- Commands ----------
section "Commands (~/.claude/commands/)"
for f in "$SRC_DIR"/commands/*.md; do
  copy_file "$f" "$DEST/commands/$(basename "$f")"
done

# ---------- Rules ----------
section "Rules (~/.claude/rules/ — always loaded at session start)"
for subdir in "$SRC_DIR"/rules/*/; do
  sub="$(basename "$subdir")"
  for f in "$subdir"*.md; do
    [ -e "$f" ] || continue
    copy_file "$f" "$DEST/rules/$sub/$(basename "$f")"
  done
done

# ---------- Hooks (staged, never auto-merged) ----------
section "Hooks (staged for review — not auto-merged)"
HOOKS_SRC="$SRC_DIR/hooks/modweck-hooks.json"
HOOKS_STAGED="$DEST/modweck-hooks.json"
SETTINGS="$DEST/settings.json"

if [ "$DRY_RUN" -eq 1 ]; then
  note "would stage hooks at: $HOOKS_STAGED"
else
  if [ -e "$HOOKS_STAGED" ]; then
    skip "modweck-hooks.json (already staged)"
  else
    mkdir -p "$DEST"
    cp "$HOOKS_SRC" "$HOOKS_STAGED"
    ok "modweck-hooks.json (staged at ~/.claude/modweck-hooks.json)"
  fi
fi

echo
if [ -f "$SETTINGS" ]; then
  echo "${C_YELLOW}${C_BOLD}!! Manual merge required for hooks${C_RESET}"
  echo "  You already have a settings.json. To enable the auto-format/lint/typecheck hooks:"
  echo "  1. Open ~/.claude/settings.json"
  echo "  2. Open ~/.claude/modweck-hooks.json"
  echo "  3. Merge the \"hooks\" block from #2 into #1 (under the top-level \"hooks\" key)"
  echo "  4. If you don't have jq, just copy-paste in a text editor."
  echo "  ${C_DIM}(or, if you'd rather, ask Claude to do the merge for you next session)${C_RESET}"
else
  echo "${C_GREEN}No existing settings.json found.${C_RESET}"
  echo "  To activate the hooks, copy the staged file into place:"
  echo "  ${C_BOLD}cp ~/.claude/modweck-hooks.json ~/.claude/settings.json${C_RESET}"
fi

# ---------- Summary ----------
echo
echo "${C_BOLD}Summary${C_RESET}"
echo "  ${C_GREEN}Installed:${C_RESET} $installed_count"
echo "  ${C_YELLOW}Skipped:${C_RESET}   $skipped_count"
echo
echo "Read the README for what each piece does and how to use it:"
echo "  $SRC_DIR/README.md"
