"""E20: enriched-category (Lawvere metric) axioms and asymmetry in human similarity data.

Preregistration: preregistro/E20-qualia-enriched-category.md
Usage: python e20.py <kawakita participant_matrices dir> <morse2.rda> <Phonemes.rda> <out dir>
"""
import sys, os, glob, json, numpy as np, pandas as pd, rdata

SEED, B = 20261214, 2000
rng = np.random.default_rng(SEED)
kdir, morse_f, phon_f, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
res = {}


def triangle(Dboot, Dobs):
    """Dboot: (B, n, n) bootstrap distances; Dobs: (n, n). Ordered triples of distinct items.
    Returns: n triples, n significant violations (2.5% quantile of v > 0), median v, share v>0 (observed)."""
    n = Dobs.shape[0]; nsig = ntri = 0; vobs_all = []
    for i in range(n):
        for j in range(n):
            if j == i: continue
            ks = np.array([k for k in range(n) if k != i and k != j])
            vobs = Dobs[i, ks] - Dobs[i, j] - Dobs[j, ks]
            vb = Dboot[:, i, ks] - Dboot[:, i, j][:, None] - Dboot[:, j, ks]
            q = np.quantile(vb, 0.025, axis=0)
            nsig += int((q > 0).sum()); ntri += len(ks); vobs_all.append(vobs)
    v = np.concatenate(vobs_all)
    return dict(triples=ntri, sig_violations=nsig, sig_share=nsig / ntri, median_v=float(np.median(v)),
                obs_share_v_pos=float((v > 0).mean()), max_v=float(v.max()))


def sign_bf(npos, n):
    """BF10 for median v < 0 (P(v<0) > 1/2) vs P = 1/2, Jeffreys Beta(1/2,1/2) prior on p truncated to p>1/2.
    Computed on a grid (exploratory)."""
    from scipy.stats import beta, binom
    k = n - npos  # count v < 0
    p = np.linspace(0.5, 1, 20001)[1:-1]
    prior = beta.pdf(p, .5, .5); prior /= np.trapezoid(prior, p)
    ll = binom.logpmf(k, n, p) - binom.logpmf(k, n, 0.5); m = ll.max()
    return float((m + np.log(np.trapezoid(np.exp(ll - m) * prior, p))) / np.log(10))  # log10 BF10

# ---------- D1 colour (Kawakita, OSF 9xwr2) ----------
fs = sorted(glob.glob(kdir + '/*.csv'))
hexes = list(pd.read_csv(fs[0], index_col=0).columns); n = len(hexes)
S = np.zeros((len(fs), n, n)); C = np.zeros((len(fs), n, n)); diag = []
for p, f in enumerate(fs):
    M = pd.read_csv(f, index_col=0).values.astype(float); m = ~np.isnan(M)
    S[p][m] = M[m]; C[p][m] = 1
    d = np.diag(M); diag += list(d[~np.isnan(d)])
# order information: per-participant matrices are symmetric copies?
sym = all(np.array_equal(np.nan_to_num(pd.read_csv(f, index_col=0).values, nan=-1),
                         np.nan_to_num(pd.read_csv(f, index_col=0).values.T, nan=-1)) for f in fs[:50])
P = len(fs)
def group(w):
    s = np.tensordot(w, S, 1); c = np.tensordot(w, C, 1)
    G = np.where(c > 0, s / np.maximum(c, 1e-12), np.nan); np.fill_diagonal(G, 0); return G
Gobs = group(np.ones(P))
miss = int(np.isnan(Gobs).sum())
W = rng.multinomial(P, np.ones(P) / P, size=B).astype(float)
Gb = np.stack([group(w) for w in W])
# pairs missing in a resample: fill with observed mean (declared in README)
Gb = np.where(np.isnan(Gb), Gobs[None], Gb)
res['D1_colour'] = dict(participants=P, items=n, missing_pairs_obs=miss, ordered_info=not sym,
                        identity_ratings=len(diag), identity_mean=float(np.mean(diag)),
                        identity_share_nonzero=float(np.mean(np.array(diag) > 0)),
                        **triangle(Gb, Gobs))

# ---------- D2 Morse (Rothkopf 1957, smacof::morse2, asymmetric) ----------
Mo = np.asarray(rdata.read_rda(morse_f)['morse2'], float)   # 1 - P(same)
N2 = 598
def morse_d(c):
    c = np.where(c <= 0, 0.5 / N2, c)
    D = -np.log(c / np.diag(c)[:, None]); idv = int((D < 0).sum() - 0)
    np.fill_diagonal(D, 0); idv = int((D < 0).sum()); D = np.maximum(D, 0); return D, idv
cobs = 1 - Mo
Dm, idv = morse_d(cobs)
Db = np.stack([morse_d(rng.binomial(N2, np.clip(cobs, 0, 1)) / N2)[0] for _ in range(B)])
def R(D):
    off = ~np.eye(len(D), dtype=bool); A = (D - D.T) / 2; Sy = (D + D.T) / 2
    return float((A[off] ** 2).sum() / (Sy[off] ** 2).sum())
csym = (cobs + cobs.T) / 2; csym[np.diag_indices(36)] = np.diag(cobs)
Rnull = np.array([R(morse_d(rng.binomial(N2, np.clip(csym, 0, 1)) / N2)[0]) for _ in range(B)])
Robs = R(Dm)
res['D2_morse'] = dict(items=36, n_assumed=N2, identity_violations=idv, **triangle(Db, Dm),
                       R_obs=Robs, R_null_mean=float(Rnull.mean()), R_null_q95=float(np.quantile(Rnull, .95)),
                       p_asym=float((1 + (Rnull >= Robs).sum()) / (B + 1)))

# ---------- D3 consonants (clue::Phonemes) ----------
Ph = rdata.read_rda(phon_f)['Phonemes']; Sp = np.asarray(Ph.values, float)
res['D3_consonants'] = dict(symmetric=bool(np.allclose(Sp, Sp.T)), diag=float(np.abs(np.diag(Sp)).max()))
# exploratory descriptive triangle check on E7's transform (no noise model available)
off = Sp[~np.eye(len(Sp), dtype=bool)]; Dp = 1 - Sp / off.max(); np.fill_diagonal(Dp, 0)
res['D3_consonants']['exploratory'] = triangle(Dp[None], Dp)

# ---------- verdicts ----------
for k in ['D1_colour', 'D2_morse']:
    r = res[k]; r['H22a_pass'] = bool(r['sig_share'] <= 0.05 and r['median_v'] < 0)
    npos = int(round(r['obs_share_v_pos'] * r['triples']))
    r['log10_BF10_median_neg'] = sign_bf(npos, r['triples'])
res['H22a'] = all(res[k]['H22a_pass'] for k in ['D1_colour', 'D2_morse'])
res['H22b'] = res['D2_morse']['p_asym'] < 0.05
res['H22b_evaluable'] = ['D2_morse']
json.dump(res, open(f'{out}/e20_results.json', 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
