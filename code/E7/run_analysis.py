"""Análisis E7: humanos vs cada modelo (y modelo vs modelo).

Uso: python run_analysis.py humano.npy colores.txt modelos/*.npy --perm 100 --out ../../results/E7
Cada .npy de modelo se llama <familia>__<tamaño_en_B>__<base|instruct>.npy
Salida: results.csv (top-1, top-5, RSA, p por permutación) y scaling.txt (pendiente vs log10 parámetros).
"""
import argparse, os, csv, warnings, numpy as np
from gw_align import gw_align, topk, shuffle_null, rsa
from colorspace import dist_matrix
warnings.filterwarnings('ignore')
from concurrent.futures import ProcessPoolExecutor


def _null_one(args):
    import warnings; warnings.filterwarnings('ignore')
    return topk(gw_align(*args, n_init=2)[0], 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('human'); ap.add_argument('colors'); ap.add_argument('models', nargs='*')
    ap.add_argument('--perm', type=int, default=100); ap.add_argument('--out', default='.')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    H = np.load(a.human)
    hexes = [l.strip() for l in open(a.colors) if l.strip()]
    targets = {'baseline__RGB': dist_matrix(hexes, 'rgb'), 'baseline__CIELAB': dist_matrix(hexes, 'lab')}
    targets.update({os.path.basename(m)[:-4]: np.load(m) for m in a.models})
    rng = np.random.default_rng(42)
    rows = []
    for name, D in targets.items():
        T, g, eps = gw_align(H, D)
        t1, t5 = topk(T, 1), topk(T, 5)
        with ProcessPoolExecutor(int(os.environ.get("E7_WORKERS", os.cpu_count()))) as ex:
            null = list(ex.map(_null_one, [(H, shuffle_null(D, rng)) for _ in range(a.perm)]))
        p = (1 + sum(x >= t1 for x in null)) / (1 + a.perm)
        rows.append(dict(model=name, top1=t1, top5=t5, rsa=round(rsa(H, D), 4), gw=float(g), eps=float(eps), null_mean=float(np.mean(null)), p_perm=p))
        print(rows[-1], flush=True)
    with open(os.path.join(a.out, 'results.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
    # escala
    sc = [(float(r['model'].split('__')[1]), r['top1'], r['rsa'], r['model'].split('__')[2]) for r in rows
          if not r['model'].startswith('baseline') and r['model'].count('__') == 2]
    with open(os.path.join(a.out, 'scaling.txt'), 'w') as f:
        for kind in sorted({s[3] for s in sc}):
            x = np.log10([s[0] for s in sc if s[3] == kind]); 
            if len(x) < 3: continue
            for k, i in (('top1', 1), ('rsa', 2)):
                y = [s[i] for s in sc if s[3] == kind]
                b = np.polyfit(x, y, 1)[0]
                from scipy.stats import spearmanr
                f.write(f'{kind} {k}: pendiente {b:.3f} por década, rho escala {spearmanr(x, y)[0]:.2f}\n')


if __name__ == '__main__':
    main()
