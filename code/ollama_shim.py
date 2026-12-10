"""Servidor mínimo compatible con la API nativa de Ollama (/api/chat, /api/version, /api/tags)
sobre llama-cpp-python, para entornos donde ollama.com no es accesible.

Mismos pesos GGUF y cuantización que la librería de Ollama, bajados de Hugging Face:
  qwen2.5:1.5b -> Qwen/Qwen2.5-1.5B-Instruct-GGUF  qwen2.5-1.5b-instruct-q4_k_m.gguf
  llama3.2:1b  -> bartowski/Llama-3.2-1B-Instruct-GGUF  Llama-3.2-1B-Instruct-Q8_0.gguf
  gemma3:1b    -> ggml-org/gemma-3-1b-it-GGUF  gemma-3-1b-it-Q4_K_M.gguf
Muestreo con los valores por defecto de Ollama (top_k 40, top_p 0.9, repeat_penalty 1.1),
semilla por llamada, sin historial (cada petición es independiente; la caché de prefijo de
llama.cpp no cambia la salida).

Uso: MODELS_DIR=~/models python ollama_shim.py --port 11434
Cada proceso es una instancia independiente (E8 usa dos puertos).
"""
import argparse, json, os, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from llama_cpp import Llama, __version__ as LLAMA_CPP_VERSION

FILES = {"qwen2.5:1.5b": "qwen2.5-1.5b.gguf", "llama3.2:1b": "llama3.2-1b.gguf", "gemma3:1b": "gemma3-1b.gguf"}
DIR = os.path.expanduser(os.environ.get("MODELS_DIR", "~/models"))
_models, _lock = {}, threading.Lock()


def get(name):
    if name not in _models:
        _models[name] = Llama(os.path.join(DIR, FILES[name]), n_ctx=1024, n_threads=int(os.environ.get("N_THREADS", 4)),
                              verbose=False, seed=0)
    return _models[name]


def chat(j):
    o = j.get("options", {})
    T = float(o.get("temperature", 0.8))
    with _lock:  # una petición a la vez por instancia (como OLLAMA_NUM_PARALLEL=1)
        m = get(j["model"])
        m.reset()  # sin estado entre llamadas: misma semilla -> misma salida
        r = m.create_chat_completion(messages=j["messages"], temperature=T, top_k=int(o.get("top_k", 40)),
                                     top_p=float(o.get("top_p", 0.9)), min_p=float(o.get("min_p", 0.0)), repeat_penalty=float(o.get("repeat_penalty", 1.1)),
                                     max_tokens=int(o.get("num_predict", 128)), seed=int(o.get("seed", 0)))
    return {"model": j["model"], "message": {"role": "assistant", "content": r["choices"][0]["message"]["content"] or ""},
            "done": True}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def send(self, obj, code=200):
        b = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        if self.path == "/api/version": self.send({"version": f"shim-llama-cpp-python-{LLAMA_CPP_VERSION}"})
        elif self.path == "/api/tags": self.send({"models": [{"name": k} for k in FILES]})
        else: self.send({"error": "not found"}, 404)

    def do_POST(self):
        j = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        try:
            self.send(chat(j) if self.path == "/api/chat" else {"error": "not found"}, 200 if self.path == "/api/chat" else 404)
        except Exception as e:
            self.send({"error": f"{type(e).__name__}: {e}"}, 500)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--port", type=int, default=11434)
    ThreadingHTTPServer(("127.0.0.1", ap.parse_args().port), H).serve_forever()
