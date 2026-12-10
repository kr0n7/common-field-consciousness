import sys, glob, numpy as np, pandas as pd
d = sys.argv[1]; out = sys.argv[2]
fs = sorted(glob.glob(d + '/*.csv'))
hexes = None; S = None; C = None; halves = [None, None, None, None]
for i, f in enumerate(fs):
    df = pd.read_csv(f, index_col=0)
    if hexes is None:
        hexes = list(df.columns); n = len(hexes)
        S = np.zeros((n, n)); C = np.zeros((n, n)); halves = [np.zeros((n, n)) for _ in range(4)]
    assert list(df.columns) == hexes and list(df.index) == hexes
    M = df.values.astype(float); m = ~np.isnan(M)
    S[m] += M[m]; C[m] += 1
    halves[2*(i % 2)][m] += M[m]; halves[2*(i % 2)+1][m] += 1
def fin(S, C):
    St, Ct = S + S.T, C + C.T
    H = np.where(Ct > 0, St / np.maximum(Ct, 1), np.nan); np.fill_diagonal(H, 0); return H, Ct
H, Ct = fin(S, C)
print('participantes', len(fs), 'n', len(hexes), 'rango', np.nanmin(H), np.nanmax(H),
      'NaN', int(np.isnan(H).sum()), 'min n/par', int(Ct[np.triu_indices(len(hexes),1)].min()))
np.save(out + '/humano.npy', H)
for k in range(2):
    h, _ = fin(halves[2*k], halves[2*k+1]); print('mitad', k, 'pares vacíos rellenados con media global', int(np.isnan(h).sum()) // 2); h = np.where(np.isnan(h), H, h); np.save(out + f'/humano_mitad{k}.npy', h)
open(out + '/colores.txt', 'w').write('\n'.join(hexes) + '\n')
