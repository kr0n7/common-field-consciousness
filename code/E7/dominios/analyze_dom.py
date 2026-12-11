"""E7 enmienda 2: análisis por dominio (GW secuencial + RSA + RSA parcial | referencia, Holm por dominio).

Uso: python analyze_dom.py <dir_modelos> --out ../../../results/E7/enmienda2 [--perm 1000 --h 20 --mantel 10000]
Modelos: <dom>__<modelo>.npy. Referencias: data/<dom>__ref_*.npy. Reanudable (gw.csv y null_*.npy).
"""
import argparse, os, sys, glob, csv, warnings, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
from gw_align import gw_align, topk, rsa
from controls_analysis import mantel, gw_sequential
warnings.filterwarnings('ignore')
DOMS = ['consonantes', 'morse', 'olores', 'objetos']


def holm(ps):
    o = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for k, i in enumerate(o):
        run = max(run, (m - k) * ps[i]); adj[i] = min(1, run)
    return adj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('models'); ap.add_argument('--out', required=True)
    ap.add_argument('--perm', type=int, default=1000); ap.add_argument('--h', type=int, default=20)
    ap.add_argument('--mantel', type=int, default=10000); ap.add_argument('--doms', default=','.join(DOMS))
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    workers = int(os.environ.get('E7_WORKERS', os.cpu_count()))
    gw_path, rsa_path = f'{a.out}/gw.csv', f'{a.out}/rsa.csv'
    gw_rows = list(csv.DictReader(open(gw_path))) if os.path.exists(gw_path) else []
    done = {(r['dominio'], r['matriz']) for r in gw_rows}
    rsa_rows = []
    rng = np.random.default_rng(11)
    for dom in a.doms.split(','):
        H = np.load(f'{HERE}/data/{dom}_humano.npy')
        refs = {os.path.basename(f)[:-4].split('__')[1]: np.load(f) for f in sorted(glob.glob(f'{HERE}/data/{dom}__ref_*.npy'))}
        mods = {os.path.basename(f)[:-4].split('__')[1]: np.load(f) for f in sorted(glob.glob(f'{a.models}/{dom}__*.npy'))
                if not f.endswith('_asym.npy')}
        M = dict(refs); M.update(mods)
        hal = sorted(glob.glob(f'{HERE}/data/{dom}_humano_mitad*.npy'))
        if len(hal) == 2:
            H0, H1 = np.load(hal[0]), np.load(hal[1])
            M['techo_mitades'] = None
        for s, (name, D) in enumerate(M.items()):
            if name == 'techo_mitades':
                Href, D = H0, H1
            else:
                Href = H
            # RSA y parciales
            r, p = mantel(Href, D, [], a.mantel, rng)
            rsa_rows.append(dict(dominio=dom, matriz=name, control='ninguno', rsa=round(r, 4), p_mantel=round(p, 5)))
            if not name.startswith('ref_') and name != 'techo_mitades':
                for rn, R in refs.items():
                    r, p = mantel(H, D, [R], a.mantel, rng)
                    rsa_rows.append(dict(dominio=dom, matriz=name, control='|' + rn, rsa=round(r, 4), p_mantel=round(p, 5)))
                    rsa_rows.append(dict(dominio=dom, matriz=name, control='RSA con ' + rn, rsa=round(rsa(R, D), 4), p_mantel=''))
                if len(refs) > 1:
                    r, p = mantel(H, D, list(refs.values()), a.mantel, rng)
                    rsa_rows.append(dict(dominio=dom, matriz=name, control='|todas', rsa=round(r, 4), p_mantel=round(p, 5)))
            print(rsa_rows[-1], flush=True)
            if (dom, name) in done:
                continue
            T, g, eps = gw_align(Href, D)
            t1, t5 = topk(T, 1), topk(T, 5)
            pp, k, exc, nm = gw_sequential(Href, D, t1, a.perm, a.h, 1000 * (DOMS.index(dom) + 1) + s + 1, workers,
                                          f'{a.out}/null_{dom}__{name}.npy')
            gw_rows.append(dict(dominio=dom, matriz=name, n=len(H), top1=round(t1, 4), top5=round(t5, 4), gw=float(g),
                                eps=float(eps), n_perm=k, excedencias=exc, null_mean=round(nm, 4), p_perm=round(pp, 5)))
            print(gw_rows[-1], flush=True)
            with open(gw_path, 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=gw_rows[0].keys()); w.writeheader(); w.writerows(gw_rows)
    # Holm por dominio sobre modelos (no referencias ni techo)
    for dom in {r['dominio'] for r in gw_rows}:
        ms = [r for r in gw_rows if r['dominio'] == dom and not r['matriz'].startswith('ref_') and r['matriz'] != 'techo_mitades']
        if ms:
            for r, q in zip(ms, holm(np.array([float(r['p_perm']) for r in ms]))):
                r['p_holm'] = round(float(q), 5)
    fields = list(gw_rows[0].keys()) + (['p_holm'] if 'p_holm' not in gw_rows[0] else [])
    with open(gw_path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, restval=''); w.writeheader(); w.writerows(gw_rows)
    with open(rsa_path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rsa_rows[0].keys()); w.writeheader(); w.writerows(rsa_rows)


if __name__ == '__main__':
    main()
