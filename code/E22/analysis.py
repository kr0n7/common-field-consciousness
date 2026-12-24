"""E22 (E7 amendment 3) analysis: RSA / partial RSA, primary contrast, GW alignment.

Reuses the E7 toolkit unchanged (code/E7/gw_align.py, code/E7/controls_analysis.py,
code/E7/colorspace.py; Holm from code/E7/dominios/analyze_dom.py) and the human matrices
and reference matrices already computed for E7. New-model dissimilarities are 1 - cosine
over the item vectors saved by extract_features.py (same cosdist as code/E7/controls.py).

Covariate sets (preregistration): colour -> CIELAB + RGB + vith_random
(for ijepa_g: vitg_random instead); objects -> GloVe + word2vec + vith_random (same swap).
For a random control itself, the covariate set omits the random matrix (a matrix cannot
partial itself out); this reading is declared in results/E22/README.md.

Usage: python analysis.py <repo_dir> <work_dir> <out_dir> [--skip-gw] [--gw-only]
Seeds: numpy default_rng(22) for Mantel / bootstrap (declared in the README; the
preregistration fixes counts, not seeds: Mantel 10,000, bootstrap 1,000).
GW: Besag-Clifford sequential null, h = 20 exceedances, up to 1,000 permutations for
ijepa_h and mae_h, up to 100 for every other model (preregistration).
"""
import argparse, csv, json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def cosdist(X):
    X = np.asarray(X, float)
    X = X / np.linalg.norm(X, axis=1, keepdims=True)
    D = 1 - X @ X.T
    D = (D + D.T) / 2
    np.fill_diagonal(D, 0)
    return np.clip(D, 0, None)


def holm(ps):
    ps = np.asarray(ps, float)
    o = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0.0
    for k, i in enumerate(o):
        run = max(run, (m - k) * ps[i]); adj[i] = min(1.0, run)
    return adj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('repo'); ap.add_argument('work'); ap.add_argument('out')
    ap.add_argument('--skip-gw', action='store_true')
    ap.add_argument('--gw-only', action='store_true')
    ap.add_argument('--mantel', type=int, default=10000)
    ap.add_argument('--boot', type=int, default=1000)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    e7 = os.path.join(a.repo, 'code', 'E7')
    sys.path.insert(0, e7)
    sys.path.insert(0, os.path.join(e7, 'dominios'))
    from controls_analysis import partial_rsa, mantel, boot_ci, gw_sequential
    from gw_align import gw_align, topk
    from colorspace import dist_matrix

    feat = lambda dom, mid: np.load(os.path.join(a.work, 'features', f'{dom}__{mid}.npy'))
    rdms, human, covsets = {}, {}, {}
    # ---- colour (Kawakita et al. 2024, n = 93) ----
    hexes = [l.strip() for l in open(os.path.join(e7, 'data', 'colores.txt')) if l.strip()]
    human['colour'] = np.load(os.path.join(e7, 'data', 'humano.npy'))
    LAB, RGB = dist_matrix(hexes, 'lab'), dist_matrix(hexes, 'rgb')
    # ---- objects (Hebart et al. 2020, n = 48) ----
    dom_data = os.path.join(e7, 'dominios', 'data')
    human['objects'] = np.load(os.path.join(dom_data, 'objetos_humano.npy'))
    GLOVE = np.load(os.path.join(dom_data, 'objetos__ref_glove.npy'))
    W2V = np.load(os.path.join(dom_data, 'objetos__ref_word2vec.npy'))

    models = ['ijepa_h', 'mae_h', 'vith_random', 'ijepa_g', 'vitg_random']
    extra360 = [m for m in ('jepa360_c', 'dinov3_base') if os.path.exists(os.path.join(a.work, 'features', f'colour__{m}.npy'))]
    models += extra360
    for dom in ('colour', 'objects'):
        for mid in models:
            rdms[(dom, mid)] = cosdist(feat(dom, mid))
    base_covs = {'colour': [LAB, RGB], 'objects': [GLOVE, W2V]}
    def covs(dom, mid):
        c = list(base_covs[dom])
        if mid in ('ijepa_h', 'mae_h', 'jepa360_c', 'dinov3_base'):
            c.append(rdms[(dom, 'vith_random')])
        elif mid == 'ijepa_g':
            c.append(rdms[(dom, 'vitg_random')])
        return c

    rng = np.random.default_rng(22)
    summary = {}

    if not a.gw_only:
        # ---- RSA, partial RSA (J3), bootstrap CIs ----
        rows = []
        for dom in ('colour', 'objects'):
            H = human[dom]
            for mid in models:
                D, cv = rdms[(dom, mid)], covs(dom, mid)
                r0, p0 = mantel(H, D, [], a.mantel, rng)
                r, p = mantel(H, D, cv, a.mantel, rng)
                lo, hi = boot_ci(H, D, cv, a.boot, rng)
                rows.append(dict(domain=dom, model=mid, rsa=round(r0, 4), rsa_p_mantel=round(p0, 5),
                                 partial_rsa=round(r, 4), partial_p_mantel=round(p, 5),
                                 partial_ci_lo=round(float(lo), 4), partial_ci_hi=round(float(hi), 4)))
                print(rows[-1], flush=True)
                summary[f'{dom}:{mid}:partial'] = r
        with open(os.path.join(a.out, 'rsa_parcial.csv'), 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)

        # ---- Primary contrast J1: paired bootstrap over items, same resample for both ----
        drows = []
        for dom in ('colour', 'objects'):
            H, cv = human[dom], covs(dom, 'ijepa_h')
            A, B = rdms[(dom, 'ijepa_h')], rdms[(dom, 'mae_h')]
            obs = partial_rsa(H, A, cv) - partial_rsa(H, B, cv)
            diffs = []
            for _ in range(a.boot):
                idx = rng.integers(0, len(H), len(H))
                diffs.append(partial_rsa(H, A, cv, idx) - partial_rsa(H, B, cv, idx))
            lo, hi = np.percentile(diffs, [2.5, 97.5])
            drows.append(dict(domain=dom, delta_partial_rsa=round(float(obs), 4),
                              ci_lo=round(float(lo), 4), ci_hi=round(float(hi), 4), n_boot=a.boot))
            print(drows[-1], flush=True)
            summary[f'{dom}:delta'] = float(obs)
        with open(os.path.join(a.out, 'delta.csv'), 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=drows[0].keys()); w.writeheader(); w.writerows(drows)

        # ---- J4 exploratory: ijepa_g vs ijepa_h, paired bootstrap (each with its own random covariate) ----
        j4 = []
        for dom in ('colour', 'objects'):
            H = human[dom]
            obs = partial_rsa(H, rdms[(dom, 'ijepa_g')], covs(dom, 'ijepa_g')) - partial_rsa(H, rdms[(dom, 'ijepa_h')], covs(dom, 'ijepa_h'))
            diffs = []
            for _ in range(a.boot):
                idx = rng.integers(0, len(H), len(H))
                diffs.append(partial_rsa(H, rdms[(dom, 'ijepa_g')], covs(dom, 'ijepa_g'), idx)
                             - partial_rsa(H, rdms[(dom, 'ijepa_h')], covs(dom, 'ijepa_h'), idx))
            lo, hi = np.percentile(diffs, [2.5, 97.5])
            j4.append(dict(domain=dom, delta_g_minus_h=round(float(obs), 4), ci_lo=round(float(lo), 4), ci_hi=round(float(hi), 4)))
            print(j4[-1], flush=True)
        with open(os.path.join(a.out, 'j4_exploratory.csv'), 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=j4[0].keys()); w.writeheader(); w.writerows(j4)

        # ---- Descriptive: ijepa_h next to stored E7 matrices (colour) and E7 amendment-2 models (objects) ----
        desc = []
        stored_colour = {
            'vis__dinov2s': os.path.join(a.repo, 'results', 'E7', 'controls', 'vis__dinov2s.npy'),
            'vis__dinov2b': os.path.join(a.repo, 'results', 'E7', 'controls', 'vis__dinov2b.npy'),
            'vis__clip': os.path.join(a.repo, 'results', 'E7', 'controls', 'vis__clip.npy'),
            'qwen2.5__7__instruct': os.path.join(a.repo, 'results', 'E7', 'matrices', 'qwen2.5__7__instruct.npy'),
        }
        for name, path in stored_colour.items():
            D = np.load(path)
            desc.append(dict(domain='colour', model=name, partial_rsa=round(partial_rsa(human['colour'], D, covs('colour', 'ijepa_h')), 4),
                             note='stored E7 matrix, E22 covariate set (CIELAB+RGB+vith_random)'))
        mat_dir = os.path.join(a.repo, 'results', 'E7', 'enmienda2', 'matrices')
        for name in ('qwen2.5-7b-instruct', 'qwen2.5-3b-instruct', 'llama-3.2-3b-instruct', 'gemma-3-4b-it'):
            path = os.path.join(mat_dir, f'objetos__{name}.npy')
            if os.path.exists(path):
                D = np.load(path)
                desc.append(dict(domain='objects', model=name, partial_rsa=round(partial_rsa(human['objects'], D, covs('objects', 'ijepa_h')), 4),
                                 note='stored E7 amendment-2 matrix, E22 covariate set (GloVe+word2vec+vith_random)'))
        desc.append(dict(domain='colour', model='ijepa_h', partial_rsa=round(summary['colour:ijepa_h:partial'], 4), note='E22'))
        desc.append(dict(domain='objects', model='ijepa_h', partial_rsa=round(summary['objects:ijepa_h:partial'], 4), note='E22'))
        with open(os.path.join(a.out, 'descriptive.csv'), 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=desc[0].keys()); w.writeheader(); w.writerows(desc)

        # ---- Exploratory: per-layer partial RSA (H models) and MAE CLS readout ----
        lrows = []
        for dom in ('colour', 'objects'):
            H, cv = human[dom], covs(dom, 'ijepa_h')
            for mid in ('ijepa_h', 'mae_h'):
                lp = os.path.join(a.work, 'features', f'{dom}__{mid}_layers.npy')
                if not os.path.exists(lp):
                    continue
                L = np.load(lp)  # (n_layers, n_items, dim); layer 0 = embeddings
                for li in range(L.shape[0]):
                    lrows.append(dict(domain=dom, model=mid, layer=li,
                                      partial_rsa=round(partial_rsa(H, cosdist(L[li]), cv), 4)))
                print(dom, mid, 'layer curve done', L.shape, flush=True)
            cp = os.path.join(a.work, 'features', f'{dom}__mae_h_cls.npy')
            if os.path.exists(cp):
                lrows.append(dict(domain=dom, model='mae_h_cls_readout', layer='final',
                                  partial_rsa=round(partial_rsa(H, cosdist(np.load(cp)), cv), 4)))
        if lrows:
            with open(os.path.join(a.out, 'layer_curve.csv'), 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=lrows[0].keys()); w.writeheader(); w.writerows(lrows)

    if a.skip_gw:
        print('ANALYSIS (no GW) DONE', flush=True)
        return

    # ---- GW with sequential null (J2); Holm over the confirmatory pair per domain ----
    workers = int(os.environ.get('E7_WORKERS', os.cpu_count()))
    gw_path = os.path.join(a.out, 'gw.csv')
    gw_rows = list(csv.DictReader(open(gw_path))) if os.path.exists(gw_path) else []
    done = {(r['domain'], r['model']) for r in gw_rows}
    conf = ['ijepa_h', 'mae_h']
    seed_i = 0
    for dom in ('colour', 'objects'):
        H = human[dom]
        for mid in models:
            seed_i += 1
            if (dom, mid) in done:
                continue
            D = rdms[(dom, mid)]
            T, g, eps = gw_align(H, D)
            t1, t5 = topk(T, 1), topk(T, 5)
            nmax = 1000 if mid in conf else 100
            p, k, exc, nm = gw_sequential(H, D, t1, nmax, 20, 2200 + seed_i, workers,
                                          os.path.join(a.out, f'null_{dom}__{mid}.npy'))
            gw_rows.append(dict(domain=dom, model=mid, top1=round(t1, 4), top5=round(t5, 4), gw=float(g),
                                eps=float(eps), n_perm=k, exceedances=exc, null_mean=round(nm, 4), p_perm=round(p, 5)))
            print(gw_rows[-1], flush=True)
            with open(gw_path, 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=gw_rows[0].keys()); w.writeheader(); w.writerows(gw_rows)
    for dom in ('colour', 'objects'):
        ms = [r for r in gw_rows if r['domain'] == dom and r['model'] in conf]
        if len(ms) == 2:
            for r, q in zip(ms, holm([float(r['p_perm']) for r in ms])):
                r['p_holm_confirmatory'] = round(float(q), 5)
    with open(gw_path, 'w', newline='') as f:
        fields = list(gw_rows[0].keys()) + (['p_holm_confirmatory'] if 'p_holm_confirmatory' not in gw_rows[0] else [])
        w = csv.DictWriter(f, fieldnames=fields, restval=''); w.writeheader(); w.writerows(gw_rows)
    print('ANALYSIS DONE', flush=True)


if __name__ == '__main__':
    main()
