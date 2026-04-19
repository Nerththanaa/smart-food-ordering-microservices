#!/usr/bin/env bash
for f in *.pid; do
  [ -f "$f" ] || continue
  kill $(cat "$f") 2>/dev/null || true
  rm -f "$f"
done
echo "Stopped services."
