"""E17 Part A, exploratory (not preregistered): PyPhi IIT 4.0 wall time on irreducible networks
(ring of noisy XOR gates, each unit = XOR of its two neighbours), n = 3..8, 3 states each, 10 min budget."""
import os, sys, json, time, multiprocessing as mp
os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")
import numpy as np, warnings
warnings.filterwarnings("ignore")
import pyphi, nets
from part_a import phi_eval
pyphi.config.PROGRESS_BARS = False

def main(out):
    rng = np.random.default_rng(17); rows = []
    for n in range(3, 9):
        inputs = [((i - 1) % n, (i + 1) % n) for i in range(n)]
        tpm, cm = nets.tpm_and_cm(n, inputs, ["XOR"] * n)
        for _ in range(3):
            st = tuple(int(b) for b in rng.integers(0, 2, n))
            with mp.get_context("fork").Pool(1) as pool:
                res = pool.apply_async(phi_eval, ((tpm, cm, st),))
                try:
                    p, t = res.get(timeout=600)
                except mp.TimeoutError:
                    p, t = None, None; pool.terminate()
            rows.append(dict(n=n, state=st, phi_s=p, seconds=t)); print(rows[-1], flush=True)
            json.dump(rows, open(f"{out}/part_a_xor_timing.json", "w"), indent=1)
            if t is None:
                return

if __name__ == "__main__":
    main(sys.argv[1])
