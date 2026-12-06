#!/usr/bin/env python3
"""Regenerate the support-set outputs with the same model file and settings as the shipped ones.
Model: Qwen2.5-1.5B-Instruct Q4_K_M (see ../03-fail-files/MODELS.md for the download link and sha256).
Settings: llama-cpp-python, n_ctx 4096, temperature 0, top_p 1.0, top_k 1, repeat_penalty 1.0, max_tokens 400, seed 0.
Usage (from eval-lab/examples/01-support-bot/):
  python tools/generate.py --variant control --model-path /path/to/qwen2.5-1.5b-instruct-q4_k_m.gguf --output outputs/round1-control.csv
  python tools/generate.py --variant fixed   --model-path ...                                        --output outputs/round2-fixed.csv
control = data/system-prompt-control.txt (round 1). fixed = control + data/prompt-fix-paragraph.txt (round 2)."""
import argparse, csv, json, os, pathlib, time
from llama_cpp import Llama
R = pathlib.Path(__file__).resolve().parent.parent
p = argparse.ArgumentParser()
p.add_argument("--variant", choices=["control", "fixed"], required=True)
p.add_argument("--model-path", default=os.environ.get("MODEL_PATH", "qwen2.5-1.5b-instruct-q4_k_m.gguf"))
p.add_argument("--output", required=True)
p.add_argument("--inputs", default=str(R / "data/inputs.csv"))
p.add_argument("--threads", type=int, default=os.cpu_count())
a = p.parse_args()
base = (R / "data/system-prompt-control.txt").read_text()
system = base if a.variant == "control" else base.rstrip() + "\n\n" + (R / "data/prompt-fix-paragraph.txt").read_text().strip()
rows = list(csv.DictReader(open(a.inputs, encoding="utf-8")))
llm = Llama(model_path=a.model_path, n_ctx=4096, n_threads=a.threads, seed=0, verbose=False)
with open(a.output, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id", "dims", "input", "output"]); w.writeheader()
    for i, r in enumerate(rows, 1):
        t = time.time()
        o = llm.create_chat_completion(messages=[{"role": "system", "content": system}, {"role": "user", "content": r["input"]}],
                                       temperature=0, top_p=1.0, top_k=1, repeat_penalty=1.0, max_tokens=400, seed=0)["choices"][0]["message"]["content"]
        w.writerow(dict(id=r["id"], dims=r["dims"], input=r["input"], output=o)); f.flush()
        print(f"{a.variant} {i}/{len(rows)} {r['id']} {time.time()-t:.1f}s", flush=True)
