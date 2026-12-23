#!/usr/bin/env bash
# Legt alle Aufgaben aus scripts/issues.md als GitHub-Issues an, mit Label je Abschnitt.
# Voraussetzung: GitHub CLI (https://cli.github.com), einmal "gh auth login", im Repo-Ordner ausführen.
set -euo pipefail
label=""
while IFS= read -r line; do
  if [[ $line == "## "* ]]; then
    label=$(echo "${line#\#\# }" | cut -d':' -f1)
    gh label create "$label" --force >/dev/null 2>&1 || true
  elif [[ $line == "- "* ]]; then
    title="${line#- }"
    echo "Issue: [$label] $title"
    gh issue create --title "$title" --body "Abschnitt: $label (siehe scripts/issues.md)" --label "$label" >/dev/null
  fi
done < "$(dirname "$0")/issues.md"
