"""E26: replication of the E21 variance-channel test on disjoint GCP 1 days (preregistro/E26-variance-channel-replication.md).

Data option 2 of the preregistration: 1,000 GCP 1 days drawn with seed 20261215, excluding the days used in E21
and the event days of E1. The E21 pipeline is reused unchanged (code/E21/variance_channel.py); only the day
sampler and the seed are replaced.
  python replicate.py gcp1 --data DIR --out OUT
  python ../E21/check_routes.py --data DIR --out OUT      (two-route check, before the test step)
  python replicate.py test --out OUT
"""
import argparse, datetime as dt, gzip, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "E21"))
import variance_channel as vc  # noqa: E402
gcp_e1 = vc.bg.gcp_e1

SEED = 20261215
E21_DAYS = os.path.join(HERE, "..", "..", "results", "E21", "gcp1_u_day_hour_summary.csv.gz")


def excluded():
    with gzip.open(E21_DAYS, "rt") as f:
        next(f)
        e21 = {line.split(",")[0] for line in f}
    ev = {d.isoformat() for d in gcp_e1.event_days(gcp_e1.events())}
    return e21, ev


def sample_days(_ignored=None):
    """Seeded permutation of the eligible pool; the first 1,000 usable days are taken (as in E21)."""
    e21, ev = excluded()
    rng = np.random.default_rng(SEED)
    span = (vc.bg.END - vc.bg.START).days + 1
    pool = [vc.bg.START + dt.timedelta(days=i) for i in range(span)]
    pool = [d for d in pool if d.isoformat() not in e21 and d.isoformat() not in ev]
    idx = rng.permutation(len(pool))
    return [pool[int(i)] for i in idx]


if __name__ == "__main__":
    vc.SEED = SEED
    vc.sample_days = sample_days
    vc.e18_days = lambda _p: set()  # E21 excluded E18 days; E26 uses its own exclusion list
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["gcp1", "test", "pool"])
    ap.add_argument("--data", default="data")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    a.e18 = None
    os.makedirs(a.data, exist_ok=True); os.makedirs(a.out, exist_ok=True)
    if a.step == "pool":
        e21, ev = excluded()
        print("E21 days", len(e21), "E1 event days", len(ev), "eligible", len(sample_days()))
    else:
        {"gcp1": vc.gcp1, "test": vc.test}[a.step](a)
