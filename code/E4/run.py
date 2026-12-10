"""Ejecuta E4. Escribe una línea JSONL por llamada en results/E4/raw/.

Backends:
  anthropic  -> requiere ANTHROPIC_API_KEY
  openai     -> cualquier API compatible (OpenAI, Ollama, llama.cpp server, vLLM).
                OPENAI_BASE_URL (p. ej. http://localhost:11434/v1) y OPENAI_API_KEY (opcional en local)
  ollama     -> API nativa de Ollama (OLLAMA_HOST); semilla por llamada = reproducible
  mock       -> solo para probar el pipeline; sus datos NO son resultados.

Uso: python run.py --config config.json [--dry-run] [--out f.jsonl]
Con --out existente reanuda: salta las llamadas ya escritas (clave modelo/ítem/cond/compañero/T/réplica).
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

def call_ollama(model, prompt, temperature, seed=None):
    """API nativa de Ollama (OLLAMA_HOST, por defecto http://localhost:11434). Sin historial: cada llamada es independiente."""
    base = os.environ.get("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
    if not base.startswith("http"): base = "http://" + base
    opts = {"temperature": temperature, "num_predict": 16}
    if seed is not None: opts["seed"] = seed
    body = json.dumps({"model": model, "stream": False, "keep_alive": "30m", "options": opts,
                       "messages": [{"role": "system", "content": SYS}, {"role": "user", "content": prompt}]}).encode()
    req = urllib.request.Request(base + "/api/chat", body, {"Content-Type": "application/json"})
    j = json.load(urllib.request.urlopen(req, timeout=300))
    return j["message"]["content"], j.get("model", model)

def call_mock(model, prompt, temperature):
    rng = random.Random(hash((model, prompt)) if temperature == 0 else None)
    return str(rng.choice([7, 37, 42, 50, 73])), "mock"

BACKENDS = {"anthropic": call_anthropic, "openai": call_openai, "ollama": call_ollama, "mock": call_mock}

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
    key = lambda d: (d["model"], d["item"], d["cond"], d["partner"], d["T"], d["rep"])
    done = set()
    if out.exists():
        for line in open(out):
            d = json.loads(line)
            if not d["raw"].startswith("__ERROR__"): done.add(key(d))
    t0 = time.time(); todo = [j for j in jobs if (j[0]["id"], j[1], j[2], j[3], j[4], j[5]) not in done]
    print(f"pendientes {len(todo)} (hechas {len(done)})", flush=True)
    with open(out, "a") as f:
        for k, (m, item, cond, partner, T, r) in enumerate(todo):
            prompt = FRAMES[cond].format(q=q[item], partner=partner)
            # semilla por llamada: réplicas independientes y reproducibles (solo backends que la aceptan)
            seed = random.Random(f"{cfg.get('seed', 0)}|{m['id']}|{item}|{cond}|{partner}|{T}|{r}").randrange(2**31)
            for attempt in range(5):
                try:
                    if m["backend"] == "ollama": txt, served = call_ollama(m["id"], prompt, T, seed)
                    else: txt, served = BACKENDS[m["backend"]](m["id"], prompt, T)
                    break
                except Exception as e:
                    txt, served = f"__ERROR__ {type(e).__name__}", None; time.sleep(2 ** attempt)
            f.write(json.dumps({"model": m["id"], "served_model": served, "backend": m["backend"], "item": item,
                                "cond": cond, "self_label": m.get("label", m["id"]), "partner": partner, "T": T, "rep": r,
                                "seed": seed if m["backend"] == "ollama" else None, "raw": txt}) + "\n")
            if k % 100 == 0:
                el = time.time() - t0; print(f"{k}/{len(todo)} {el/60:.1f} min, ~{el/(k+1)*(len(todo)-k)/60:.0f} min restantes", flush=True); f.flush()
    print("->", out)

if __name__ == "__main__":
    main()
