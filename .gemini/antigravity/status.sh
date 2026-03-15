#!/bin/bash
echo "--- Antigravity Beads Status ---"
for file in tasks/BT-*.json; do
  id=$(basename "$file" .json)
  status=$(grep '"status"' "$file" | cut -d'"' -f4)
  title=$(grep '"title"' "$file" | cut -d'"' -f4)
  echo "[$file] [$status] $title"
done
