"""E17 Part A: exact IIT 4.0 system phi (PyPhi iit-4.0 @b78d0e342) vs proxies on small random binary networks.
Run with Python 3.11 + PyPhi. Usage: python part_a.py outdir"""
import os, sys, json, time, multiprocessing as mp
os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
import numpy as np, warnings
warnings.filterwarnings("ignore")
import pyphi, nets
pyphi.config.PROGRESS_BARS = False
SEED, NNET, NSTATE, BUDGET = 17, 40, 8, 600


def phi_eval(args):
    tpm, cm, st = args
    net = pyphi.Network(tpm, cm=cm)
    t = time.time()
    r = pyphi.new_big_phi.sia(pyphi.Subsystem(net, st))
    return float(r.phi), time.time() - t


def strongly_connected(cm):
    n = len(cm); R = (np.array(cm) > 0).astype(int) | np.eye(n, dtype=int)
    for _ in range(n):
        R = ((R @ R) > 0).astype(int)
    return bool(R.all())


def main(out):
    os.makedirs(out, exist_ok=True)
    rng = np.random.default_rng(SEED)
    rows = []
    ctx = mp.get_context("fork")
    for n in [3, 4, 5, 6]:
        for k in range(NNET):
            inp, g = nets.random_network(n, rng)
            tpm, cm = nets.tpm_and_cm(n, inp, g)
            allst = [tuple(int(b) for b in s) for s in nets.states(n)]
            sts = allst if n <= 3 else [allst[i] for i in rng.choice(len(allst), NSTATE, replace=False)]
            phis, times, timeouts = [], [], 0
            for st in sts:
                with ctx.Pool(1) as pool:
                    res = pool.apply_async(phi_eval, ((tpm, cm, st),))
                    try:
                        p, t = res.get(timeout=BUDGET); phis.append(p); times.append(t)
                    except mp.TimeoutError:
                        timeouts += 1; times.append(np.nan)
                        pool.terminate()
            row = dict(n=n, net=k, gates=",".join(g), strongly_connected=strongly_connected(cm),
                       phi_s=float(np.mean(phis)) if phis else np.nan, n_states=len(sts), timeouts=timeouts,
                       time_mean=float(np.nanmean(times)), time_max=float(np.nanmax(times)),
                       times=[float(x) for x in times], phis=phis)
            for dist in ["uniform", "stationary"]:
                for kk, v in nets.proxies(tpm, dist).items():
                    row[f"{kk}_{dist}"] = v
            rows.append(row)
            print(n, k, row["phi_s"], round(row["time_mean"], 3), row["strongly_connected"], flush=True)
        json.dump(rows, open(f"{out}/part_a_raw.json", "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
