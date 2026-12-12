"""E19 coder: codes each sampled report with an open LLM (llama-cpp, CPU, temperature 0, JSON schema).
Resumable (appends to a jsonl). Usage: python code_reports.py erowid.jsonl outdir {primary|second}"""
import os, sys, json, time
import numpy as np, pandas as pd
from huggingface_hub import hf_hub_download
from llama_cpp import Llama
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import spec


def sample(path):
    d = pd.read_json(path, lines=True)
    d["cls"] = d.substance.map(spec.substance_class)
    d = d[d.cls.notna()].sort_values("exp_id")
    rng = np.random.default_rng(spec.SEED)
    parts = []
    for c, g in d.groupby("cls"):
        parts.append(g if len(g) <= spec.CAP else g.iloc[np.sort(rng.choice(len(g), spec.CAP, replace=False))])
    s = pd.concat(parts).sort_values("exp_id").reset_index(drop=True)
    second = np.sort(np.random.default_rng(spec.SEED + 1).choice(len(s), spec.N_SECOND, replace=False))
    s["second_subset"] = False
    s.loc[second, "second_subset"] = True
    return s


def main(path, out, which):
    os.makedirs(out, exist_ok=True)
    s = sample(path)
    s[["exp_id", "substance", "cls", "second_subset"]].to_csv(f"{out}/sample.csv", index=False)
    if which == "second":
        s = s[s.second_subset]
    repo, fname, rev = spec.MODELS[which]
    m = Llama(hf_hub_download(repo, fname, revision=rev), n_ctx=2048, n_threads=4, verbose=False, seed=spec.SEED)
    fout = f"{out}/codes_{which}.jsonl"
    done = set()
    if os.path.exists(fout):
        done = {json.loads(l)["exp_id"] for l in open(fout)}
    with open(fout, "a") as f:
        for _, r in s.iterrows():
            if r.exp_id in done:
                continue
            t = time.time()
            res = m.create_chat_completion(
                messages=[{"role": "system", "content": spec.SYSTEM}, {"role": "user", "content": spec.prompt(r.text)}],
                temperature=0, max_tokens=150, seed=spec.SEED,
                response_format={"type": "json_object", "schema": spec.SCHEMA})
            raw = res["choices"][0]["message"]["content"]
            try:
                codes = {k: int(v) for k, v in json.loads(raw).items() if k in spec.FEATURES}
                ok = len(codes) == len(spec.FEATURES)
            except Exception:
                codes, ok = {}, False
            f.write(json.dumps(dict(exp_id=int(r.exp_id), cls=r.cls, ok=ok, codes=codes, raw=raw,
                                    seconds=round(time.time() - t, 2))) + "\n")
            f.flush()


if __name__ == "__main__":
    main(*sys.argv[1:4])
