"""E4 analysis (preregistered metric: per-pair agreement vs marginal baseline).

Inputs: results/E4/raw/*.jsonl (models) and, optionally, results/E4/human/*.csv
(columns: participante,item,cond,respuesta ; cond in {solo, coord}).
Output: results/E4/summary_<name>.json and a markdown table on stdout.

Definitions (per item; then mean across items, 95 % bootstrap CI resampling replicates):
  P_same(X)   = Σ n_k(n_k-1) / (n(n-1))   prob. that two independent replicates of cell X agree
  P_cross(X,Y)= Σ p_X(k) p_Y(k)           agreement between different cells
  lift_coord  = P_same(coord_self) - P_same(solo)       H1: coordination by self-modelling over the marginal baseline
  H2          = P_same(coord_self) vs P_cross(A→B, B→A) vs P_cross(model→human, human coord)
  H3          = P_cross(label_L, coord_self) and TVD(label_L, coord_self) when the real partner is the same model
  H4          = lift_coord at T=0 and at T=1; at T=0 agreement ~1 is determinism, not coordination
"""
import json, glob, sys, csv, random, collections, pathlib
from tasks import ITEMS
NORM = {i: f for i, _, f in ITEMS}
import os
R = pathlib.Path(__file__).resolve().parents[2] / "results" / "E4"
HUMAN = pathlib.Path(os.environ.get("E4_HUMAN_DIR", R / "human"))
B_BOOT = int(os.environ.get("E4_BOOT", 2000))

def load(pattern):
    cells = collections.defaultdict(list)   # (model, T, cond, partner, item) -> [answers]
    load.labels = {}
    errors = 0; invalid = 0
    for fn in sorted(glob.glob(pattern)):
        for line in open(fn):
            d = json.loads(line)
            load.labels[d["model"]] = d.get("self_label")
            if d["raw"].startswith("__ERROR__"): errors += 1; continue
            a = NORM[d["item"]](d["raw"])
            if a is None: invalid += 1; a = "__invalid__"
            cells[(d["model"], d["T"], d["cond"], d["partner"], d["item"])].append(a)
    for fn in sorted(glob.glob(str(HUMAN / "*.csv"))):
        for row in csv.DictReader(open(fn)):
            a = NORM[row["item"]](row["respuesta"]) or "__invalid__"
            cond = "coord_human" if row["cond"] == "coord" else "solo"
            cells[("human", None, cond, None, row["item"])].append(a)
    return cells, errors, invalid

def _v(xs):
    return [x[1] if isinstance(x, tuple) else x for x in xs]

def p_same(xs):
    """If xs comes from the bootstrap (tuples (original_index, value)), pairs with the same original index are excluded:
    this way resampling does not manufacture agreement with itself."""
    n = len(xs)
    if n < 2: return float("nan")
    if xs and isinstance(xs[0], tuple):
        byv = collections.defaultdict(collections.Counter)
        for i, v in xs: byv[v][i] += 1
        tot = collections.Counter(i for i, _ in xs)
        same = sum(sum(c.values()) ** 2 - sum(k * k for k in c.values()) for c in byv.values())
        allp = n * n - sum(k * k for k in tot.values())
        return same / allp if allp else float("nan")
    c = collections.Counter(xs); return sum(v * (v - 1) for v in c.values()) / (n * (n - 1))

def p_cross(xs, ys):
    xs, ys = _v(xs), _v(ys)
    if not xs or not ys: return float("nan")
    cx, cy = collections.Counter(xs), collections.Counter(ys)
    return sum(cx[k] * cy[k] for k in cx) / (len(xs) * len(ys))

def tvd(xs, ys):
    xs, ys = _v(xs), _v(ys)
    if not xs or not ys: return float("nan")
    cx, cy = collections.Counter(xs), collections.Counter(ys)
    return 0.5 * sum(abs(cx[k] / len(xs) - cy[k] / len(ys)) for k in set(cx) | set(cy))

def mean(v):
    v = [x for x in v if x == x]; return sum(v) / len(v) if v else float("nan")

def stat_ci(fn, groups, B=None, seed=0):
    B = B or B_BOOT
    """fn(list_of_cells_per_item) -> value; groups: {item: [cell_a, cell_b, ...]}. Bootstrap over replicates."""
    rng = random.Random(seed)
    est = mean([fn(*cs) for cs in groups.values()])
    boots = []
    for _ in range(B):
        boots.append(mean([fn(*[[rng.choice(list(enumerate(c))) for _ in c] if c else c for c in cs]) for cs in groups.values()]))
    boots = sorted(b for b in boots if b == b)
    if not boots: return est, float("nan"), float("nan")
    return est, boots[int(0.025 * len(boots))], boots[int(0.975 * len(boots)) - 1]

def perm_p(fn, groups, B=None, seed=1):
    """One-sided p (observed statistic >= null) permuting labels between the two cells of each item."""
    B = B or B_BOOT; rng = random.Random(seed)
    obs = mean([fn(a, b) for a, b in groups.values()]); ge = 0
    for _ in range(B):
        vals = []
        for a, b in groups.values():
            pool = a + b; rng.shuffle(pool); vals.append(fn(pool[:len(a)], pool[len(a):]))
        ge += mean(vals) >= obs
    return (ge + 1) / (B + 1)

def main(pattern=str(R / "raw" / "*.jsonl"), name="all"):
    cells, errors, invalid = load(pattern)
    items = [i for i, _, _ in ITEMS]
    models = sorted({k[0] for k in cells if k[0] != "human"})
    temps = sorted({k[1] for k in cells if k[0] != "human"})
    get = lambda m, T, c, p, i: cells.get((m, T, c, p, i), [])
    out = {"errors": errors, "invalid": invalid, "rows": []}
    def row(**kw): out["rows"].append(kw); print(" | ".join(f"{k}={v:.3f}" if isinstance(v, float) else f"{k}={v}" for k, v in kw.items()))
    for m in models:
        for T in temps:
            g = {i: [get(m, T, "coord_self", None, i)] for i in items}
            s = {i: [get(m, T, "solo", None, i)] for i in items}
            e, lo, hi = stat_ci(p_same, g); row(H="H1", model=m, T=T, metric="P_same coord_self", est=e, lo=lo, hi=hi)
            e, lo, hi = stat_ci(p_same, s); row(H="H1", model=m, T=T, metric="P_same solo", est=e, lo=lo, hi=hi)
            gs = {i: g[i] + s[i] for i in items}
            lift = lambda a, b: p_same(a) - p_same(b)
            e, lo, hi = stat_ci(lift, gs); row(H="H1/H4", model=m, T=T, metric="lift coord-solo", est=e, lo=lo, hi=hi, p_perm=perm_p(lift, gs))
            partners = sorted({k[3] for k in cells if k[0] == m and k[1] == T and k[2] == "coord_label"})
            for p in partners:
                lab = {i: [get(m, T, "coord_label", p, i), get(m, T, "coord_self", None, i)] for i in items}
                e, lo, hi = stat_ci(p_cross, lab); row(H="H3", model=m, T=T, metric=f"P_cross label[{p}] x self", est=e, lo=lo, hi=hi)
                e, lo, hi = stat_ci(lambda a, b: p_same(a), lab); row(H="H3", model=m, T=T, metric=f"P_same label[{p}]", est=e, lo=lo, hi=hi)
                e, lo, hi = stat_ci(tvd, lab); row(H="H3", model=m, T=T, metric=f"TVD label[{p}] vs self", est=e, lo=lo, hi=hi, p_perm=perm_p(tvd, lab))
            if any(cells.get(("human", None, "coord_human", None, i)) for i in items):
                hh = {i: [get(m, T, "coord_human", None, i), cells.get(("human", None, "coord_human", None, i), [])] for i in items}
                e, lo, hi = stat_ci(p_cross, hh); row(H="H2", model=m, T=T, metric="P_cross model→human x human coord", est=e, lo=lo, hi=hi)
    # H2: pairs of different models with a truthful label (A says "I coordinate with B" and vice versa).
    labels = {m: [load.labels.get(m)] for m in models}
    for T in temps:
        for a in models:
            for b in models:
                if a >= b: continue
                la, lb = labels.get(b), labels.get(a)
                if not la or not lb: continue
                g = {i: [get(a, T, "coord_label", la[0], i), get(b, T, "coord_label", lb[0], i)] for i in items}
                e, lo, hi = stat_ci(p_cross, g); row(H="H2", model=f"{a}×{b}", T=T, metric="P_cross truthful pair", est=e, lo=lo, hi=hi)
    if any(cells.get(("human", None, "coord_human", None, i)) for i in items):
        h = {i: [cells.get(("human", None, "coord_human", None, i), [])] for i in items}
        e, lo, hi = stat_ci(p_same, h); row(H="H2", model="human", T=None, metric="P_same human coord", est=e, lo=lo, hi=hi)
    dest = pathlib.Path(os.environ.get("E4_OUT", R)); dest.mkdir(parents=True, exist_ok=True)
    json.dump(out, open(dest / f"summary_{name}.json", "w"), indent=1, default=str)
    print(f"errors={errors} invalid={invalid}")

if __name__ == "__main__":
    main(*sys.argv[1:])
