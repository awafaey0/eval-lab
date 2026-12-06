#!/usr/bin/env bash
# Start clean: rebuild the blank start/ files, delete anything you or the judge wrote.
# It never touches data/, outputs/, solution/answer-key/ or checks/.
#   bash tools/reset.sh
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf my-work outputs-new
rm -f judge/results/*-rehearsal*.csv judge/results/*-my-run*.csv
mkdir -p my-work
python3 tools/make_worksheets.py
cp start/eval-set.csv start/eval-set-all34.csv start/failure-tally.csv start/rubric.md my-work/
echo "Clean. Your files are in eval-lab/examples/01-support-bot/my-work/ . Open the annotator in your browser: https://awafaey0.github.io/product-builders/eval-lab/annotator/annotator.html (or eval-lab/annotator/annotator.html offline)."
