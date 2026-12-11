"""E13 exploratory (not preregistered): H14b after removing day effects shared by all individuals.
The preregistered step-vs-gradual test labelled the agar control as 'step', which shows it picks up
day-level shifts common to every plasmodium. Here each value is centred on the agar mean of its
day and session, then the same test is run. Usage: python explore_shape.py <data_dir> <out_dir>"""
import json, sys
from pathlib import Path
import numpy as np
import analyze as A

data, outd = Path(sys.argv[1]), Path(sys.argv[2])
df = A.read_txt(data / "Habituation.txt")
df["cross"] = A.crossing(df, {})
df = df[df.cross > 0].copy()
df["Y"] = np.log(df.cross)
df["ind"] = df.Session.astype(str) + "_" + df.Condition + "_" + df.Replicat.astype(str)
tr = df[df.Jour.str.startswith("Jour")].copy()
tr["day"] = tr.Jour.str[-1].astype(int)
ref = tr[tr.Condition == "Agar"].groupby(["Session", "day"]).Y.mean().rename("ref")
tr = tr.join(ref, on=["Session", "day"])
tr["Y"] = tr.Y - tr.ref
rng = np.random.default_rng(A.SEED)
out = {c: A.shape_test(tr[tr.Condition == c], rng) for c in ["NaCl", "Agar"]}
json.dump(out, open(outd / "exploratory_shape.json", "w"), indent=1)
print(out)
