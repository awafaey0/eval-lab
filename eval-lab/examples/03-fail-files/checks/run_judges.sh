#!/usr/bin/env bash
# Run the three judge criteria with the kit's eval-lab/scripts/judge.py against any OpenAI-compatible endpoint.
# The shipped results in checks/judge-results/ were made with Qwen2.5-14B-Instruct (Q4_K_M GGUF)
# served locally by llama-cpp-python (python -m llama_cpp.server), temperature 0.
#   OPENAI_BASE_URL=http://127.0.0.1:8765/v1 OPENAI_API_KEY=local JUDGE_MODEL=qwen2.5-14b-instruct-q4_k_m bash eval-lab/examples/03-fail-files/checks/run_judges.sh
set -euo pipefail
cd "$(dirname "$0")/../../../.."
mkdir -p eval-lab/examples/03-fail-files/checks/judge-results
run() { python eval-lab/scripts/judge.py --input "eval-lab/examples/03-fail-files/exercise/$1.csv" --criterion-file "eval-lab/examples/03-fail-files/checks/$2.md" \
          --model "${JUDGE_MODEL:?set JUDGE_MODEL}" --output "eval-lab/examples/03-fail-files/checks/judge-results/$2.csv" --label-col none; }
run support judge-uncovered-question
run meeting judge-opposite-of-agreed
run meeting judge-brainstorm-became-plan
