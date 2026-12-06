# Models and settings

## The model that produced every output

| | |
|---|---|
| Model | Qwen2.5-1.5B-Instruct |
| File | `qwen2.5-1.5b-instruct-q4_k_m.gguf` (official Qwen GGUF, 4-bit Q4_K_M), from https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF |
| sha256 | `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e` |
| Runtime | llama-cpp-python 0.3.38, CPU only (8 threads), chat template from the GGUF file |
| Settings | temperature 0, top_p 1.0, top_k 1, repeat_penalty 1.0, max_tokens 400, seed 0, n_ctx 4096 |
| Prompts | [`data/prompts.py`](data/prompts.py), one system prompt per task, the input as the user message |
| Date | 5 December 2026 |
| Command | `python eval-lab/examples/03-fail-files/tools/generate.py --task <task> --backend llama-cpp --model-path qwen2.5-1.5b-instruct-q4_k_m.gguf --output eval-lab/examples/03-fail-files/data/raw-<task>.csv` |
| License | Qwen2.5-1.5B-Instruct is released under Apache 2.0 |

Outputs are stored exactly as returned, in `data/raw-*.csv` and copied unchanged into `exercise/*.csv`. With temperature 0 and the same file and runtime, a rerun should give the same text. Different llama.cpp builds or CPUs can change a few tokens.

Why this model: it's small enough to run on a laptop CPU in a few minutes (94 outputs took about 3.5 minutes here), and it fails in natural ways. It is not a stand-in for the model you use in production. The failures show what to look for, not how often your model does it.

## The judge model (for the three judge checks only)

| | |
|---|---|
| Model | Qwen2.5-14B-Instruct, `Qwen2.5-14B-Instruct-Q4_K_M.gguf` from https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF (final runs). Earlier runs: Qwen2.5-7B-Instruct, `Qwen2.5-7B-Instruct-Q4_K_M.gguf` from https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-GGUF |
| Served by | `python -m llama_cpp.server` (llama-cpp-python 0.3.38), OpenAI-compatible, on localhost |
| Called by | the kit's [`eval-lab/scripts/judge.py`](../../scripts/judge.py), temperature 0, via [`checks/run_judges.sh`](checks/run_judges.sh) |
| Date | 5 December 2026 |

Bigger than the model being judged, still small enough for a CPU (about 15 seconds per row on 8 cores). The 7B judge couldn't follow the narrow criteria; the 14B one did better but is not clean (see the results README). Results and the full story, including prompts that failed, are in [`checks/judge-results/`](checks/judge-results/).

## Run it on your own model

See [`exercise/EXERCISE.md`, step 7](exercise/EXERCISE.md#optional-step-7-run-it-on-your-own-model). `tools/generate.py --backend openai` works with OpenAI, OpenRouter, Groq, Together, vLLM or a local Ollama (`--base-url http://localhost:11434/v1`).
