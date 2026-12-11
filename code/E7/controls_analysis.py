"""E7 amendment 1: partial RSA (Mantel) + bootstrap over colours + GW with sequential null (Besag-Clifford).

Usage: python controls_analysis.py --out ../../results/E7/enmienda1 [--perm 1000 --h 20 --mantel 10000 --boot 1000] [--skip-gw]
Reads data/humano.npy, data/colores.txt, results/E7/controls/*.npy and Qwen 3B/7B instruct.
"""
import argparse, os, glob, csv, warnings, numpy as np
from scipy.stats import rankdata
from concurrent.futures import ProcessPoolExecutor
from gw_align import gw_align, topk, shuffle_null, rsa
from colorspace import dist_matrix
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, '..', '..', 'results', 'E7')


def tri(D, idx=None):
    D = np.asarray(D)
    if idx is not None:
        D = D[np.ix_(idx, idx)]
        i, j = np.triu_indices(len(idx), 1)
        keep = idx[i] != idx[j]
        return D[i[keep], j[keep]]
    return D[np.triu_indices(len(D), 1)]


def resid(y, Z):
    if Z is None or Z.shape[1] == 0:
        return y - y.mean()
    X = np.column_stack([np.ones(len(y)), Z])
    return y - X @ np.linalg.lstsq(X, y, rcond=None)[0]


def pcor(h, m, Z):
    a, b = resid(h, Z), resid(m, Z)
    return float(a @ b / np.sqrt((a @ a) * (b @ b)))


def partial_rsa(H, M, covs, idx=None):
    r = lambda D: rankdata(tri(D, idx))
    Z = np.column_stack([r(C) for C in covs]) if covs else None
    return pcor(r(H), r(M), Z)


def mantel(H, M, covs, n, rng):
    r = lambda D: rankdata(tri(D))
    Z = np.column_stack([r(C) for C in covs]) if covs else None
    m = r(M)
    obs = pcor(r(H), m, Z)
    cnt = 0
    for _ in range(n):
        p = rng.permutation(len(H))
        cnt += pcor(r(H[np.ix_(p, p)]), m, Z) >= obs
    return obs, (1 + cnt) / (1 + n)


def boot_ci(H, M, covs, n, rng):
    vals = [partial_rsa(H, M, covs, rng.integers(0, len(H), len(H))) for _ in range(n)]
    return np.percentile(vals, [2.5, 97.5])


def _null_one(args):
    import warnings; warnings.filterwarnings('ignore')
    H, D, seed = args
    return topk(gw_align(H, shuffle_null(D, np.random.default_rng(seed)), n_init=2)[0], 1)


def gw_sequential(H, D, t1, nmax, h, seed, workers, ckpt=None):
    """Besag-Clifford: stops on reaching h exceedances; otherwise (1+h)/(1+nmax).
    ckpt: .npy file with the null values already computed (resumable after restarts)."""
    null = list(np.load(ckpt)) if ckpt and os.path.exists(ckpt) else []
    exc, k = sum(x >= t1 for x in null), len(null)
    with ProcessPoolExecutor(workers) as ex:
        while k < nmax and exc < h:
            b = min(workers * 4, nmax - k)
            res = list(ex.map(_null_one, [(H, D, seed * 100000 + k + i) for i in range(b)]))
            for x in res:
                if exc >= h:
                    break
                k += 1; null.append(x); exc += x >= t1
            if ckpt:
                np.save(ckpt, np.array(null))
    p = exc / k if exc >= h else (1 + exc) / (1 + k)
    return p, k, exc, float(np.mean(null))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default=os.path.join(RES, 'enmienda1'))
    ap.add_argument('--perm', type=int, default=1000); ap.add_argument('--h', type=int, default=20)
    ap.add_argument('--mantel', type=int, default=10000); ap.add_argument('--boot', type=int, default=1000)
    ap.add_argument('--skip-gw', action='store_true'); ap.add_argument('--skip-rsa', action='store_true'); ap.add_argument('--only', default='')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    H = np.load(os.path.join(HERE, 'data', 'humano.npy'))
    hexes = [l.strip() for l in open(os.path.join(HERE, 'data', 'colores.txt')) if l.strip()]
    LAB, RGB = dist_matrix(hexes, 'lab'), dist_matrix(hexes, 'rgb')
    M = {'baseline__CIELAB': LAB, 'baseline__RGB': RGB}
    for f in sorted(glob.glob(os.path.join(RES, 'controls', '*.npy'))):
        M[os.path.basename(f)[:-4]] = np.load(f)
    for q in ('qwen2.5__3__instruct', 'qwen2.5__7__instruct'):
        M[q] = np.load(os.path.join(RES, 'matrices', q + '.npy'))
    G, W = M['ling__glove'], M['ling__word2vec']
    rng = np.random.default_rng(7)

    # 1) RSA and partial RSA
    rows = []
    for name, D in ({} if a.skip_rsa else M).items():
        sets = {'': [], '|LAB': [LAB]}
        if name.startswith('qwen') or name.startswith('vis__'):
            sets.update({'|LAB+GloVe': [LAB, G], '|LAB+w2v': [LAB, W]})
        for tag, covs in sets.items():
            if name == 'baseline__CIELAB' and tag:
                continue
            r, p = mantel(H, D, covs, a.mantel, rng)
            lo, hi = boot_ci(H, D, covs, a.boot, rng)
            rows.append(dict(model=name, control=tag or 'ninguno', rsa=round(r, 4), p_mantel=round(p, 5),
                             ci_lo=round(lo, 4), ci_hi=round(hi, 4)))
            print(rows[-1], flush=True)
        rows.append(dict(model=name, control='RSA con CIELAB', rsa=round(rsa(LAB, D), 4), p_mantel='', ci_lo='', ci_hi=''))
    if rows:
        with open(os.path.join(a.out, 'rsa_parcial.csv'), 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)

    # R3: CLIP - DINOv2 in partial RSA | LAB, paired bootstrap
    with open(os.path.join(a.out, 'r3_clip_vs_dino.txt'), 'a' if a.skip_rsa else 'w') as f:
        for d in (() if a.skip_rsa else ('vis__dinov2s', 'vis__dinov2b')):
            diffs = []
            for _ in range(a.boot):
                idx = rng.integers(0, len(H), len(H))
                diffs.append(partial_rsa(H, M['vis__clip'], [LAB], idx) - partial_rsa(H, M[d], [LAB], idx))
            obs = partial_rsa(H, M['vis__clip'], [LAB]) - partial_rsa(H, M[d], [LAB])
            lo, hi = np.percentile(diffs, [2.5, 97.5])
            f.write(f'CLIP - {d}: {obs:.4f} IC95 [{lo:.4f}, {hi:.4f}]\n')

    if a.skip_gw:
        return
    # 2) GW with sequential null
    gw_path = os.path.join(a.out, 'gw_1000.csv')
    gw_rows = list(csv.DictReader(open(gw_path))) if os.path.exists(gw_path) else []
    done = {r['model'] for r in gw_rows}
    workers = int(os.environ.get('E7_WORKERS', os.cpu_count()))
    names = [n for n in (a.only.split(',') if a.only else M) if n not in done]
    for name in names:
        s = list(M).index(name)
        D = M[name]
        T, g, eps = gw_align(H, D)
        t1, t5 = topk(T, 1), topk(T, 5)
        p, k, exc, nm = gw_sequential(H, D, t1, a.perm, a.h, s + 1, workers, os.path.join(a.out, 'null_' + name + '.npy'))
        gw_rows.append(dict(model=name, top1=round(t1, 4), top5=round(t5, 4), gw=float(g), eps=float(eps),
                            n_perm=k, excedencias=exc, null_mean=round(nm, 4), p_perm=round(p, 5)))
        print(gw_rows[-1], flush=True)
        with open(gw_path, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=gw_rows[0].keys()); w.writeheader(); w.writerows(gw_rows)


if __name__ == '__main__':
    main()
