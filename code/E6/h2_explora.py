"""E6 · H2 exploratory (post hoc, not preregistered): does the inflection t* precede the first
scored sleep or only the 5-min run that defines SO?
Usage: python h2_explora.py DIR_SC SC-subjects.xls results/E6"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

import mne
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import h2_sleepedf as h  # noqa: E402

sc, xls, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
df = pd.read_csv(out / "h2_noches.csv")
first = df.sort_values("night").groupby("subject").head(1)
subj = pd.read_excel(xls).set_index(["subject", "night"])
rows = []
for _, r in first.iterrows():
    sid, nn = int(r.subject), int(r.night)
    psg = sorted(sc.glob(f"SC4{sid:02d}{nn}*-PSG.edf"))[0]
    hyp = sorted(sc.glob(f"SC4{sid:02d}{nn}*-Hypnogram.edf"))[0]
    raw = mne.io.read_raw_edf(psg, include=["EEG Fpz-Cz"], verbose=False)
    start = raw.info["meas_date"].replace(tzinfo=None)
    lights = subj.loc[(sid, nn), "LightsOff"]
    if isinstance(lights, str):
        lights = dt.time(*map(int, re.findall(r"\d+", lights)[:3]))
    lo = dt.datetime.combine(start.date(), lights)
    if lo < start:
        lo += dt.timedelta(days=1)
    t_l = (lo - start).total_seconds()
    lab = h.stages(hyp, int(raw.times[-1] // 30))
    so = h.sleep_onset(lab, t_l)
    i0 = int(np.ceil(t_l / 30))
    first_s = next(i for i in range(i0, len(lab)) if lab[i] in h.SLEEP)
    first_n2 = next(i for i in range(i0, len(lab)) if lab[i] == "Sleep stage 2")
    rows.append({"subject": sid, "t_star": r["Fpz-Cz_t_star_min"],
                 "primer_sueno": (first_s - so) * 0.5, "primer_N2": (first_n2 - so) * 0.5})
e = pd.DataFrame(rows)
res = {
    "n": len(e),
    "primer_sueno_mediana_min": float(e.primer_sueno.median()),
    "primer_N2_mediana_min": float(e.primer_N2.median()),
    "t_star_menos_primer_sueno_mediana_min": float((e.t_star - e.primer_sueno).median()),
    "frac_t_star_antes_de_primer_sueno": float(np.mean(e.t_star < e.primer_sueno)),
    "spearman_t_star_primer_sueno": float(e[["t_star", "primer_sueno"]].corr("spearman").iloc[0, 1]),
}
e.to_csv(out / "h2_explora.csv", index=False)
(out / "h2_explora.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
print(json.dumps(res, indent=2))
