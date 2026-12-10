"""Ejecuta E4. Escribe una línea JSONL por llamada en results/E4/raw/.

Backends:
  anthropic  -> requiere ANTHROPIC_API_KEY
  openai     -> cualquier API compatible (OpenAI, Ollama, llama.cpp server, vLLM).
                OPENAI_BASE_URL (p. ej. http://localhost:11434/v1) y OPENAI_API_KEY (opcional en local)
  mock       -> solo para probar el pipeline; sus datos NO son resultados.

Uso: python run.py --config config.json [--dry-run]
"""
import argparse, json, os, random, time, datetime, pathlib, urllib.request
from tasks import ITEMS
from prompts import SYS, FRAMES

def call_anthropic(model, prompt, temperature):
    import anthropic
    c = call_anthropic.client = getattr(call_anthropic, "client", None) or anthropic.Anthropic()
    r = c.messages.create(model=model, max_tokens=30, temperature=temperature, system=SYS,
                          messages=[{"role": "user", "content": prompt}])
    return "".join(b.text for b in r.content if b.type == "text"), r.model

def call_openai(model, prompt, temperature):
    base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    body = json.dumps({"model": model, "temperature": temperature, "max_tokens": 30,
                       "messages": [{"role": "system", "content": SYS}, {"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(base + "/chat/completions", body, {"Content-Type": "application/json",
                                 "Authorization": "Bearer " + os.environ.get("OPENAI_API_KEY", "none")})
    j = json.load(urllib.request.urlopen(req, timeout=120))
    return j["choices"][0]["message"]["content"], j.get("model", model)

def call_mock(model, prompt, temperature):
    rng = random.Random(hash((model, prompt)) if temperature == 0 else None)
    return str(rng.choice([7, 37, 42, 50, 73])), "mock"

BACKENDS = {"anthropic": call_anthropic, "openai": call_openai, "mock": call_mock}

def plan(cfg):
    """Lista de llamadas: (modelo, item, condición, etiqueta, T, réplica)."""
    jobs = []
    names = {m["id"]: m.get("label", m["id"]) for m in cfg["models"]}
    for m in cfg["models"]:
        for T in cfg["temperatures"]:
            n = cfg["n_per_cell"][str(T)]
            for item, _, _ in ITEMS:
                for cond in ["solo", "coord_self", "coord_human"]:
                    jobs += [(m, item, cond, None, T, r) for r in range(n)]
                # Etiqueta: cada modelo "coordina con" cada otro modelo nombrado.
                # Para el mismo modelo real esto es la etiqueta falsa (H3).
                partners = [names[o["id"]] for o in cfg["models"] if o["id"] != m["id"]] + cfg.get("extra_labels", [])
                for p in partners:
                    jobs += [(m, item, "coord_label", p, T, r) for r in range(n)]
    return jobs

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--config", default="config.json")
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--out", default=None)
    a = ap.parse_args(); cfg = json.load(open(a.config))
    jobs = plan(cfg); print(f"{len(jobs)} llamadas")
    if a.dry_run: return
    q = {i: t for i, t, _ in ITEMS}
    out = pathlib.Path(a.out or f"../../results/E4/raw/{cfg['name']}_{datetime.datetime.utcnow():%Y%m%dT%H%M%S}.jsonl")
    out.parent.mkdir(parents=True, exist_ok=True)
    random.Random(cfg.get("seed", 0)).shuffle(jobs)  # orden aleatorio: sin deriva temporal por condición
    with open(out, "w") as f:
        for k, (m, item, cond, partner, T, r) in enumerate(jobs):
            prompt = FRAMES[cond].format(q=q[item], partner=partner)
            for attempt in range(5):
                try:
                    txt, served = BACKENDS[m["backend"]](m["id"], prompt, T); break
                except Exception as e:
                    txt, served = f"__ERROR__ {type(e).__name__}", None; time.sleep(2 ** attempt)
            f.write(json.dumps({"model": m["id"], "served_model": served, "backend": m["backend"], "item": item,
                                "cond": cond, "self_label": m.get("label", m["id"]), "partner": partner, "T": T, "rep": r, "raw": txt}) + "\n")
            if k % 200 == 0: print(k, flush=True); f.flush()
    print("->", out)

if __name__ == "__main__":
    main()
