#!/usr/bin/env bash
# Regenerate round 1 and round 2 into outputs-new/ (never over the shipped files), then compare with the shipped ones.
# About 2 minutes per variant on 8 CPU cores. Needs: pip install llama-cpp-python, and the GGUF file.
#   MODEL_PATH=/path/to/qwen2.5-1.5b-instruct-q4_k_m.gguf bash tools/run_generation.sh
set -euo pipefail
cd "$(dirname "$0")/.."
: "${MODEL_PATH:?set MODEL_PATH to qwen2.5-1.5b-instruct-q4_k_m.gguf}"
PY=${PY:-python3}
mkdir -p outputs-new
$PY tools/generate.py --variant control --model-path "$MODEL_PATH" --output outputs-new/round1-control.csv
$PY tools/generate.py --variant fixed   --model-path "$MODEL_PATH" --output outputs-new/round2-fixed.csv
for f in round1-control round2-fixed; do
  if cmp -s "outputs/$f.csv" "outputs-new/$f.csv"; then echo "$f: identical to the shipped file"
  else echo "$f: DIFFERENT from the shipped file (other llama.cpp build or CPU can change a few tokens). Run: diff outputs/$f.csv outputs-new/$f.csv"; fi
done
