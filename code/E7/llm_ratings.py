"""Disimilitudes de color por pares desde un LLM de texto (pesos abiertos, CPU o GPU).

Prompt adaptado de Kawakita et al. 2024 (escala 0-7, códigos hex). En vez de muestrear,
se lee la distribución del siguiente token sobre los dígitos 0-7 y se toma el valor
esperado: determinista (equivale a T=0 con resolución continua). Se promedian los dos
órdenes (a,b) y (b,a).
Uso: python llm_ratings.py MODELO colores.txt salida.npy [--chat]
"""
import sys, itertools, numpy as np, torch
from transformers import AutoTokenizer, AutoModelForCausalLM

PROMPT = ("People described pairs of colors using their hex codes. "
          "Rate how different the two colors look to a typical human observer on a scale from 0 to 7, "
          "where 0-1 means very similar, 2-3 similar, 4-5 different and 6-7 very different. "
          "Answer with a single digit.\nColor 1: {a}\nColor 2: {b}\nRating:")


def main(model_id, colors_path, out, chat=False, bs=16):
    hexes = [l.strip() for l in open(colors_path) if l.strip()]
    tok = AutoTokenizer.from_pretrained(model_id)
    tok.padding_side = 'left'
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(model_id, torch_dtype=torch.bfloat16)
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
    R = np.zeros((n, n))
    for s in range(0, len(pairs), bs):
        chunk = pairs[s:s + bs]
        enc = tok([fmt(hexes[i], hexes[j]) for i, j in chunk], return_tensors='pt', padding=True)
        with torch.no_grad():
            logits = model(**enc).logits[:, -1].float()
        lp = torch.log_softmax(logits, -1)
        # suma de probabilidad de "d" y " d" por dígito, renormalizada sobre 0-7
        pr = torch.stack([lp[:, a].exp() + (lp[:, b].exp() if b != a else 0) for a, b in digit_ids], -1)
        pr = pr / pr.sum(-1, keepdim=True)
        ev = (pr * torch.arange(8.)).sum(-1).numpy()
        for (i, j), v in zip(chunk, ev):
            R[i, j] = v
        if s % (bs * 50) == 0:
            print(f'{s}/{len(pairs)}', flush=True)
    D = (R + R.T) / 2
    np.save(out, D)
    np.save(out.replace('.npy', '_asym.npy'), R)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], chat='--chat' in sys.argv)
