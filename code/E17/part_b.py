"""E17 Part B: Gaussian VAR(1) integration proxies on large networks. Usage: python part_b.py outdir"""
import os, sys, json, itertools
import numpy as np, networkx as nx, pandas as pd
from scipy.linalg import solve_discrete_lyapunov
from scipy import stats
SEED, NINST, RAND_BIP = 17, 10, 500
SIZES = [16, 32, 64, 128, 256, 512]
TOPOS = ["ring_lattice", "random_regular", "erdos_renyi", "modular", "rgg3d", "disconnected"]


def graph(topo, N, rng):
    s = int(rng.integers(2 ** 31))
    if topo == "ring_lattice":
        G = nx.watts_strogatz_graph(N, 6, 0.0, seed=s)
    elif topo == "random_regular":
        G = nx.random_regular_graph(6, N, seed=s)
    elif topo == "erdos_renyi":
        G = nx.gnp_random_graph(N, 6 / (N - 1), seed=s)
    elif topo == "modular":
        G = nx.Graph(); G.add_nodes_from(range(N)); m = N // 16
        for b in range(m):
            H = nx.watts_strogatz_graph(16, 4, 0.1, seed=s + b)
            G.add_edges_from((u + 16 * b, v + 16 * b) for u, v in H.edges())
        added = 0
        while added < N:  # N extra edges -> mean degree 6
            u, v = rng.integers(N, size=2)
            if u == v or G.has_edge(u, v) or (m > 1 and u // 16 == v // 16):
                continue
            G.add_edge(u, v); added += 1
    elif topo == "rgg3d":
        X = rng.random((N, 3)); D = np.linalg.norm(X[:, None] - X[None], axis=2)
        iu = np.triu_indices(N, 1); order = np.argsort(D[iu])[:3 * N]
        G = nx.Graph(); G.add_nodes_from(range(N)); G.add_edges_from(zip(iu[0][order], iu[1][order]))
    elif topo == "disconnected":
        G = nx.empty_graph(N)
    return G


def system(G):
    W = nx.to_numpy_array(G, nodelist=range(G.number_of_nodes()))
    r = np.max(np.abs(np.linalg.eigvalsh(W))) if W.any() else 0
    A = 0.9 * W / r if r > 0 else W
    Sig = solve_discrete_lyapunov(A, np.eye(len(A)))
    return A, Sig, A @ Sig  # Cov(X_{t+1}, X_t) = A Sigma


def ld(M):
    return np.linalg.slogdet(M)[1]


def mi(Sig, C, src, dst):
    """I(X_t[src]; X_{t+1}[dst]) in nats; C = Cov(X_{t+1}, X_t)."""
    a, b = Sig[np.ix_(src, src)], Sig[np.ix_(dst, dst)]
    c = C[np.ix_(dst, src)]
    J = np.block([[a, c.T], [c, b]])
    return 0.5 * (ld(a) + ld(b) - ld(J))


def phi_r_bip(Sig, C, I_whole, P, Q):
    ipp, iqq, ipq, iqp = mi(Sig, C, P, P), mi(Sig, C, Q, Q), mi(Sig, C, P, Q), mi(Sig, C, Q, P)
    return I_whole - ipp - iqq + min(ipp, iqq, ipq, iqp)


def candidate_bips(G, N, rng, topo):
    nodes = np.arange(N)
    if N <= 16:
        for P in itertools.combinations(range(1, N), N // 2 - 1):
            P = [0] + list(P); yield P, [u for u in nodes if u not in P]
        return
    if G.number_of_edges():
        L = nx.laplacian_matrix(G, nodelist=range(N)).toarray().astype(float)
        f = np.linalg.eigh(L)[1][:, 1]; o = np.argsort(f)
        yield list(o[: N // 2]), list(o[N // 2:])
    if topo == "modular":
        yield list(range(N // 2)), list(range(N // 2, N))  # whole modules (16 divides N/2)
    for _ in range(RAND_BIP):
        p = rng.permutation(N); yield list(p[: N // 2]), list(p[N // 2:])


def measures(G, topo, rng):
    N = G.number_of_nodes()
    A, Sig, C = system(G)
    I_whole = 0.5 * ld(Sig)  # noise covariance = I
    wms = I_whole - sum(mi(Sig, C, [i], [i]) for i in range(N))
    tc = 0.5 * (np.sum(np.log(np.diag(Sig))) - ld(Sig))
    phir = min(phi_r_bip(Sig, C, I_whole, P, Q) for P, Q in candidate_bips(G, N, rng, topo))
    return dict(I_whole=I_whole, phi_wms=wms, phi_r_mib=phir, integration_tc=tc, mean_degree=2 * G.number_of_edges() / N)


def main(out):
    os.makedirs(out, exist_ok=True)
    raw = f"{out}/part_b_raw.csv"
    rows = pd.read_csv(raw).to_dict("records") if os.path.exists(raw) else []
    done = {(r["N"], r["topo"]) for r in rows}
    for N in SIZES:
        for ti, topo in enumerate(TOPOS):
            if (N, topo) in done:
                continue
            rng = np.random.default_rng([SEED, N, ti])  # per-cell stream: resumable and reproducible
            for k in range(NINST):
                G = graph(topo, N, rng)
                r = dict(N=N, topo=topo, inst=k) | measures(G, topo, rng)
                rows.append(r)
            print(N, topo, pd.DataFrame(rows).query("N==@N and topo==@topo")[["phi_wms", "phi_r_mib", "integration_tc"]].mean().round(3).to_dict(), flush=True)
            pd.DataFrame(rows).to_csv(raw, index=False)
    df = pd.DataFrame(rows)
    # B1
    b1 = []
    for N in [64, 128, 256, 512]:
        mod = df.query("N==@N and topo=='modular'").phi_r_mib
        for other in ["ring_lattice", "random_regular"]:
            o = df.query("N==@N and topo==@other").phi_r_mib
            p = stats.mannwhitneyu(mod, o, alternative="greater").pvalue
            b1.append(dict(N=N, vs=other, modular_mean=mod.mean(), other_mean=o.mean(), p=p))
    b1 = pd.DataFrame(b1)
    pa = b1.p.values; order = np.argsort(pa); adj = np.empty(len(pa)); run = 0
    for r_, i in enumerate(order):
        run = max(run, (len(pa) - r_) * pa[i]); adj[i] = min(1, run)
    b1["p_holm"] = adj
    b1.to_csv(f"{out}/part_b_B1.csv", index=False)
    # B2 slopes
    b2 = []
    for topo in TOPOS[:-1]:
        for m in ["phi_wms", "phi_r_mib", "integration_tc"]:
            g = df[df.topo == topo].groupby("N")[m].mean()
            g = g[g > 0]
            if len(g) < 3:
                b2.append(dict(topo=topo, measure=m, slope=np.nan)); continue
            x, y = np.log(g.index.values), np.log(g.values)
            res = stats.linregress(x, y)
            ci = res.slope + np.array([-1, 1]) * stats.t.ppf(0.975, len(x) - 2) * res.stderr
            b2.append(dict(topo=topo, measure=m, slope=res.slope, ci_lo=ci[0], ci_hi=ci[1]))
    b2 = pd.DataFrame(b2); b2.to_csv(f"{out}/part_b_B2.csv", index=False)
    summ = df.groupby(["N", "topo"])[["phi_wms", "phi_r_mib", "integration_tc", "mean_degree"]].mean().reset_index()
    summ.to_csv(f"{out}/part_b_means.csv", index=False)
    b1_met = bool((b1.p_holm < 0.05).all())
    size_only = bool(((b2.topo.isin(["ring_lattice", "random_regular"])) & (b2.measure == "phi_r_mib") & (b2.slope >= 0.5) & (b2.ci_lo > 0)).any())
    json.dump(dict(B1_met=b1_met, size_only_growth_phi_r=size_only), open(f"{out}/part_b_summary.json", "w"), indent=1)
    print(b1.round(4).to_string()); print(b2.round(3).to_string()); print("B1 met:", b1_met, "size-only growth:", size_only)


if __name__ == "__main__":
    main(sys.argv[1])
