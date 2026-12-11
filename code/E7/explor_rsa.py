"""E7 amendment 1, EXPLORATORY (not preregistered): partial RSA against trivial pixel geometry.
The partial | CIELAB turned out to be not very specific (RGB and random DINOv2 also > 0), so we additionally
control for RGB and random DINOv2. Output: results/E7/enmienda1/rsa_parcial_exploratorio.csv"""
import os, glob, csv, numpy as np
from controls_analysis import mantel, boot_ci, HERE, RES
from colorspace import dist_matrix
H = np.load(os.path.join(HERE, 'data', 'humano.npy'))
hx = [l.strip() for l in open(os.path.join(HERE, 'data', 'colores.txt')) if l.strip()]
LAB, RGB = dist_matrix(hx, 'lab'), dist_matrix(hx, 'rgb')
C = {os.path.basename(f)[:-4]: np.load(f) for f in sorted(glob.glob(os.path.join(RES, 'controls', '*.npy')))}
for q in ('qwen2.5__3__instruct', 'qwen2.5__7__instruct'):
    C[q] = np.load(os.path.join(RES, 'matrices', q + '.npy'))
RND = C['vis__dinov2s_random']
sets = {'|LAB+RGB': [LAB, RGB], '|LAB+RGB+DINOrand': [LAB, RGB, RND],
        '|LAB+RGB+DINOrand+GloVe+w2v': [LAB, RGB, RND, C['ling__glove'], C['ling__word2vec']]}
rng = np.random.default_rng(11); rows = []
for name, D in C.items():
    if name.startswith('ling') or name == 'vis__dinov2s_random': continue
    for tag, cv in sets.items():
        r, p = mantel(H, D, cv, 10000, rng); lo, hi = boot_ci(H, D, cv, 1000, rng)
        rows.append(dict(model=name, control=tag, rsa=round(r, 4), p_mantel=round(p, 5), ci_lo=round(lo, 4), ci_hi=round(hi, 4)))
        print(rows[-1], flush=True)
# Qwen additionally controlled for trained DINOv2 (does it add anything that language-free vision lacks?)
for q in ('qwen2.5__3__instruct', 'qwen2.5__7__instruct'):
    cv = [LAB, RGB, RND, C['vis__dinov2s'], C['vis__dinov2b']]
    r, p = mantel(H, C[q], cv, 10000, rng); lo, hi = boot_ci(H, C[q], cv, 1000, rng)
    rows.append(dict(model=q, control='|LAB+RGB+DINOrand+DINOv2s+DINOv2b', rsa=round(r, 4), p_mantel=round(p, 5), ci_lo=round(lo, 4), ci_hi=round(hi, 4)))
    print(rows[-1], flush=True)
with open(os.path.join(RES, 'enmienda1', 'rsa_parcial_exploratorio.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
