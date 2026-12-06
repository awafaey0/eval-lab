#!/usr/bin/env bash
# Replay everything that needs no model: scores, tally, code checks, scoreboard. About 1 second.
#   bash tools/replay.sh
set -euo pipefail
cd "$(dirname "$0")/.."
python3 tools/score.py > /dev/null
echo "Wrote results/SCOREBOARD.md, results/per-trace.csv, results/tally-first20.md"
sed -n 1,16p results/SCOREBOARD.md
