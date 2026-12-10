"""Disimilitudes de color por pares desde un LLM de texto (pesos abiertos, CPU o GPU).

Prompt adaptado de Kawakita et al. 2024 (escala 0-7, códigos hex). En vez de muestrear,
se lee la distribución del siguiente token sobre los dígitos 0-7 y se toma el valor
esperado: determinista (equivale a T=0 con resolución continua). Se promedian los dos
órdenes (a,b) y (b,a).
Uso: python llm_ratings.py MODELO colores.txt salida.npy [--chat] [--one-order]
Variables: E7_THREADS (4), E7_DTYPE (bfloat16). El prefijo común del prompt se
calcula una vez y su caché KV se reutiliza (3-4x más rápido en CPU).
"""
import os, sys, itertools, numpy as np, torch
torch.set_num_threads(int(os.environ.get('E7_THREADS', '4')))
from transformers import AutoTokenizer, AutoModelForCausalLM

PROMPT = ("People described pairs of colors using their hex codes. "
          "Rate how different the two colors look to a typical human observer on a scale from 0 to 7, "
          "where 0-1 means very similar, 2-3 similar, 4-5 different and 6-7 very different. "
          "Answer with a single digit.\nColor 1: {a}\nColor 2: {b}\nRating:")


def main(model_id, colors_path, out, chat=False, bs=16, one_order=False):
    hexes = [l.strip() for l in open(colors_path) if l.strip()]
    tok = AutoTokenizer.from_pretrained(model_id)
    tok.padding_side = 'left'
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(model_id, dtype=getattr(torch, os.environ.get('E7_DTYPE', 'bfloat16')))
    model.eval()
    digit_ids = []
    for d in '01234567':
        ids = tok.encode(d, add_special_tokens=False)
        ids2 = tok.encode(' ' + d, add_special_tokens=False)
        digit_ids.append((ids[-1], ids2[-1]))

    def fmt(a, b):
        p = PROMPT.format(a=a, b=b)
        if chat:
            p = tok.apply_chat_template([{"role": "user", "content": p}], tokenize=False,
                                        add_generation_prompt=True)
        return p

    n = len(hexes)
    pairs = [(i, j) for i, j in itertools.permutations(range(n), 2)]
    if one_order:  # solo (a,b) con a<b: mitad de coste, para modelos grandes en CPU
        pairs = [(i, j) for i, j in pairs if i < j]
    toks = [tok(fmt(hexes[i], hexes[j]), add_special_tokens=False)['input_ids'] for i, j in pairs]
    if not chat and tok.bos_token_id is not None and tok('a')['input_ids'][0] == tok.bos_token_id:
        toks = [[tok.bos_token_id] + t for t in toks]
    # prefijo de tokens común a todos los prompts: se calcula una vez y se reutiliza su caché KV
    L = min(len(t) for t in toks) - 1
    for t in toks:
        while L > 0 and t[:L] != toks[0][:L]:
            L -= 1
    pre = torch.tensor([toks[0][:L]])
    with torch.no_grad():
        pkv = model(input_ids=pre, use_cache=True).past_key_values
    kv = [(lay.keys, lay.values) for lay in pkv.layers] if hasattr(pkv, 'layers') else [tuple(x) for x in pkv]
    print(f'prefijo común {L} tokens; sufijo medio {np.mean([len(t) for t in toks]) - L:.1f}', flush=True)
    R = np.zeros((n, n))
    from transformers import DynamicCache
    for s in range(0, len(pairs), bs):
        chunk = pairs[s:s + bs]
        suf = [t[L:] for t in toks[s:s + bs]]
        m = max(len(x) for x in suf)
        ids = torch.full((len(suf), m), tok.pad_token_id)
        att = torch.zeros((len(suf), L + m), dtype=torch.long)
        att[:, :L] = 1
        for r, x in enumerate(suf):
            ids[r, :len(x)] = torch.tensor(x)
            att[r, L:L + len(x)] = 1
        cache = DynamicCache()
        for li, (k, v) in enumerate(kv):
            cache.update(k.expand(len(suf), -1, -1, -1).contiguous(), v.expand(len(suf), -1, -1, -1).contiguous(), li)
        pos = torch.arange(L, L + m).unsqueeze(0).expand(len(suf), -1)
        with torch.no_grad():
            lo = model(input_ids=ids, attention_mask=att, past_key_values=cache, position_ids=pos).logits
        last = torch.tensor([len(x) - 1 for x in suf])
        logits = lo[torch.arange(len(suf)), last].float()
        lp = torch.log_softmax(logits, -1)
        # suma de probabilidad de "d" y " d" por dígito, renormalizada sobre 0-7
        pr = torch.stack([lp[:, a].exp() + (lp[:, b].exp() if b != a else 0) for a, b in digit_ids], -1)
        pr = pr / pr.sum(-1, keepdim=True)
        ev = (pr * torch.arange(8.)).sum(-1).numpy()
        for (i, j), v in zip(chunk, ev):
            R[i, j] = v
        if s % (bs * 50) == 0:
            print(f'{s}/{len(pairs)}', flush=True)
    D = R + R.T if one_order else (R + R.T) / 2
    np.save(out, D)
    np.save(out.replace('.npy', '_asym.npy'), R)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], chat='--chat' in sys.argv, one_order='--one-order' in sys.argv)
