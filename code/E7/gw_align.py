"""Alineación no supervisada (Gromov-Wasserstein entrópico) entre dos matrices de disimilitud.

Sigue el procedimiento de Kawakita et al. 2024 (Sci Rep 14:15917): barrido de epsilon,
se elige el plan con menor distancia GW, y se mide el acierto top-k contra la identidad
(las etiquetas solo se usan para evaluar, nunca para alinear).
"""
import numpy as np
import ot


def _norm(D):
    D = np.asarray(D, float)
    D = (D + D.T) / 2
    np.fill_diagonal(D, 0)
    return D / D.max()


def gw_align(D1, D2, eps_grid=None, n_init=10, seed=0):
    """Devuelve (plan óptimo, distancia GW, eps elegido)."""
    D1, D2 = _norm(D1), _norm(D2)
    n = len(D1)
    p = q = np.ones(n) / n
    eps_grid = eps_grid if eps_grid is not None else np.logspace(-4, -2, 8)
    rng = np.random.default_rng(seed)
    best = (None, np.inf, None)
    for eps in eps_grid:
        inits = [np.outer(p, q)] + [_rand_plan(n, rng) for _ in range(n_init - 1)]
        for T0 in inits:
            try:
                T = ot.gromov.entropic_gromov_wasserstein(
                    D1, D2, p, q, "square_loss", epsilon=eps, G0=T0, max_iter=500, tol=1e-9)
            except Exception:
                continue
            if not np.all(np.isfinite(T)) or T.sum() < 0.5:
                continue
            gwd = ot.gromov.gwloss(*ot.gromov.init_matrix(D1, D2, p, q, "square_loss"), T)
            if gwd < best[1]:
                best = (T, gwd, eps)
    return best


def _rand_plan(n, rng):
    """Plan inicial aleatorio con marginales uniformes (Sinkhorn sobre coste aleatorio)."""
    M = rng.random((n, n))
    return ot.sinkhorn(np.ones(n) / n, np.ones(n) / n, M, 0.1)


def topk(T, k=1):
    n = len(T)
    order = np.argsort(-T, axis=1)[:, :k]
    return float(np.mean([i in order[i] for i in range(n)]))


def shuffle_null(D2, rng):
    """Nulo: permuta los valores del triángulo superior (destruye la estructura, conserva la distribución)."""
    n = len(D2)
    iu = np.triu_indices(n, 1)
    v = np.asarray(D2)[iu].copy()
    rng.shuffle(v)
    S = np.zeros((n, n))
    S[iu] = v
    return S + S.T


def rsa(D1, D2):
    from scipy.stats import spearmanr
    iu = np.triu_indices(len(D1), 1)
    return float(spearmanr(np.asarray(D1)[iu], np.asarray(D2)[iu])[0])
