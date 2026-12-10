"""Control positivo de aec_control.py: inyecta acoplamiento alfa conocido SOLO en C3/C4
de pseudo-díadas reales de Enophones y comprueba que la AEC parcial lo conserva.
Uso: python3 test_control.py EEG.mat"""
import copy
import sys

import numpy as np

import aec
import aec_control as ac
import enophones as eno

rng = np.random.default_rng(1)
AMPS = (0.0, 50.0, 200.0, 800.0)
recs = eno.load(sys.argv[1])
by = {r.key: r for r in recs}
res = []
for k, (di, dj) in enumerate([("Dyad01", "Dyad02"), ("Dyad03", "Dyad04"), ("Dyad05", "Dyad06"), ("Dyad07", "Dyad08")]):
    r1, r2 = copy.deepcopy(by[("Recording01", di, "Task03", "P01")]), copy.deepcopy(by[("Recording01", dj, "Task03", "P02")])
    n = min(r1.data.shape[1], r2.data.shape[1])
    t = np.arange(n) / r1.srate
    g = np.convolve(rng.standard_normal(n), np.hanning(500), "same")
    env = np.exp(g / g.std())  # envolvente lenta común (< 1 Hz), muy variable
    for amp in AMPS:
        a1, a2 = copy.deepcopy(r1), copy.deepcopy(r2)
        for r, ph in ((a1, 0.0), (a2, 1.3)):
            for c in ("C3", "C4"):
                r.data[r.ch_names.index(c), :n] += amp * env * np.sin(2 * np.pi * 10 * t + ph)
        v = ac.pair(ac.prep(a1), ac.prep(a2), 0, 0, n, r1.srate)
        res.append((amp, v["alpha"], v["alpha_partial"]))
for amp in AMPS:
    x = np.array([(b, p) for a, b, p in res if a == amp])
    print(f"amp={amp:g} µV  AEC bruta z={x[:, 0].mean():.3f}  AEC parcial z={x[:, 1].mean():.3f}")
inj = np.array([p for a, b, p in res if a == AMPS[-1]]).mean()
print("CONTROL POSITIVO", "OK" if inj > 0.1 else "FALLA")
