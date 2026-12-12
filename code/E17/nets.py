"""E17 Part A: random small binary networks (TPM) and exact discrete integration proxies."""
import itertools
import numpy as np

GATES = ["AND", "OR", "XOR", "COPY", "MAJ"]
NOISE = 0.05


def random_network(n, rng):
    inputs, gates = [], []
    for i in range(n):
        inputs.append(tuple(rng.choice(n, 2, replace=False)))
        gates.append(GATES[rng.integers(len(GATES))])
    return inputs, gates


def states(n):  # little-endian (pyphi convention): unit 0 varies fastest
    return np.array([[(s >> i) & 1 for i in range(n)] for s in range(2 ** n)])


def tpm_and_cm(n, inputs, gates):
    S = states(n)
    tpm = np.zeros((2 ** n, n))
    cm = np.zeros((n, n), int)
    for i, ((a, b), g) in enumerate(zip(inputs, gates)):
        x, y, z = S[:, a], S[:, b], S[:, i]
        out = {"AND": x & y, "OR": x | y, "XOR": x ^ y, "COPY": x, "MAJ": ((x + y + z) >= 2).astype(int)}[g]
        tpm[:, i] = np.where(out == 1, 1 - NOISE, NOISE)
        cm[a, i] = 1
        if g != "COPY":
            cm[b, i] = 1
        if g == "MAJ":
            cm[i, i] = 1
    return tpm, cm


def full_transition(tpm):
    n = tpm.shape[1]; S = states(n)
    P = np.ones((2 ** n, 2 ** n))
    for i in range(n):
        p_on = tpm[:, i][:, None]
        P *= np.where(S[:, i][None, :] == 1, p_on, 1 - p_on)
    return P


def stationary(P):
    w, v = np.linalg.eig(P.T)
    pi = np.real(v[:, np.argmin(np.abs(w - 1))]); pi = np.abs(pi)
    return pi / pi.sum()


def _mi(J):
    J = J / J.sum(); a = J.sum(1, keepdims=True); b = J.sum(0, keepdims=True)
    m = J > 0
    return float((J[m] * np.log2(J[m] / (a @ b)[m])).sum())


def _marg(joint, n, src, dst):
    """joint over (x_t, x_{t+1}) as 2^n x 2^n; marginal over (x_t[src], x_{t+1}[dst])."""
    S = states(n)
    ks = (S[:, src] * (2 ** np.arange(len(src)))).sum(1)
    kd = (S[:, dst] * (2 ** np.arange(len(dst)))).sum(1)
    M = np.zeros((2 ** len(src), 2 ** len(dst)))
    np.add.at(M, (ks[:, None].repeat(2 ** n, 1), kd[None, :].repeat(2 ** n, 0)), joint)
    return M


def proxies(tpm, dist="uniform"):
    n = tpm.shape[1]; P = full_transition(tpm)
    pi = np.full(2 ** n, 2.0 ** -n) if dist == "uniform" else stationary(P)
    J = pi[:, None] * P
    allu = list(range(n))
    I_whole = _mi(J)
    wms = I_whole - sum(_mi(_marg(J, n, [i], [i])) for i in range(n))
    phir = np.inf
    for k in range(1, n // 2 + 1):
        for Pp in itertools.combinations(allu, k):
            Pp = list(Pp); Q = [u for u in allu if u not in Pp]
            if k == n - k and 0 not in Pp:
                continue
            ipp, iqq = _mi(_marg(J, n, Pp, Pp)), _mi(_marg(J, n, Q, Q))
            ipq, iqp = _mi(_marg(J, n, Pp, Q)), _mi(_marg(J, n, Q, Pp))
            phir = min(phir, I_whole - ipp - iqq + min(ipp, iqq, ipq, iqp))
    return {"tdmi": I_whole, "phi_wms": wms, "phi_r": phir}
