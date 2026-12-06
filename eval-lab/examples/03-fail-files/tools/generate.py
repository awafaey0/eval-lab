#!/usr/bin/env python3
"""Generate model outputs for a Fail Files task.

Two backends:
  --backend llama-cpp  a local GGUF file via llama-cpp-python (how the shipped outputs were made)
  --backend openai     any OpenAI-compatible endpoint: OpenAI, OpenRouter, Groq, Together,
                       a local Ollama (http://localhost:11434/v1) or vLLM server

Examples:
  # Your own model through Ollama (no key needed; any value works)
  OPENAI_API_KEY=ollama python eval-lab/examples/03-fail-files/tools/generate.py --task support \
      --backend openai --base-url http://localhost:11434/v1 --model qwen2.5:1.5b

  # Any hosted provider
  export OPENAI_API_KEY=...; python eval-lab/examples/03-fail-files/tools/generate.py --task extract \
      --backend openai --model gpt-4o-mini

Writes eval-lab/examples/03-fail-files/runs/<task>-<model>.csv with blank label/reason/bucket columns,
the same shape as the exercise worksheets. Outputs are written exactly as returned.
"""
import argparse, csv, datetime, json, os, pathlib, sys, time

HERE = pathlib.Path(__file__).resolve().parent
FF = HERE.parent
sys.path.insert(0, str(FF / "data"))
from prompts import SYSTEMS  # noqa: E402


def load_inputs(task):
    rows = list(csv.DictReader(open(FF / "data" / f"inputs-{task}.csv", encoding="utf-8")))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--task", required=True, choices=sorted(SYSTEMS))
    ap.add_argument("--backend", choices=["llama-cpp", "openai"], default="openai")
    ap.add_argument("--model", help="model name for the openai backend")
    ap.add_argument("--model-path", help="GGUF path for the llama-cpp backend")
    ap.add_argument("--base-url", default=os.environ.get("OPENAI_BASE_URL"))
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--max-tokens", type=int, default=400)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--output")
    a = ap.parse_args()

    system = SYSTEMS[a.task]
    rows = load_inputs(a.task)[: a.limit]

    if a.backend == "llama-cpp":
        from llama_cpp import Llama
        if not a.model_path:
            sys.exit("--model-path is required for --backend llama-cpp")
        llm = Llama(model_path=a.model_path, n_ctx=4096, n_threads=os.cpu_count(), seed=a.seed, verbose=False)
        model_name = pathlib.Path(a.model_path).name

        def complete(user):
            r = llm.create_chat_completion(
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                temperature=a.temperature, top_p=1.0, top_k=1 if a.temperature == 0 else 40,
                repeat_penalty=1.0, max_tokens=a.max_tokens, seed=a.seed)
            return r["choices"][0]["message"]["content"]
    else:
        from openai import OpenAI
        if not a.model:
            sys.exit("--model is required for --backend openai")
        client = OpenAI(base_url=a.base_url) if a.base_url else OpenAI()
        model_name = a.model

        def complete(user):
            r = client.chat.completions.create(
                model=a.model, temperature=a.temperature, max_tokens=a.max_tokens, seed=a.seed,
                messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
            return r.choices[0].message.content or ""

    out = pathlib.Path(a.output) if a.output else FF / "runs" / f"{a.task}-{model_name.replace('/', '_')}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    meta = dict(model=model_name, backend=a.backend, temperature=a.temperature, max_tokens=a.max_tokens,
                seed=a.seed, date=datetime.date.today().isoformat())
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "dims", "input", "output", "label", "reason", "bucket"])
        w.writeheader()
        for i, row in enumerate(rows, 1):
            t = time.time()
            text = complete(row["input"])
            w.writerow(dict(id=row["id"], dims=row["dims"], input=row["input"], output=text, label="", reason="", bucket=""))
            f.flush()
            print(f"[{i}/{len(rows)}] {row['id']} {time.time()-t:.1f}s", file=sys.stderr)
    (out.with_suffix(".meta.json")).write_text(json.dumps(meta, indent=2))
    print(f"Wrote {out} ({len(rows)} rows). Settings: {json.dumps(meta)}")


if __name__ == "__main__":
    main()
