"""Prueba del pipeline con datos sintéticos de verdad conocida (no son resultados).

Crea un EEG.mat con la estructura descrita en el artículo (1x2, Dyad, Task, P01/P02)
y acoplamiento de envolvente alfa solo en las díadas reales de tareas de interacción.
Comprueba: lector, alineación UNIX, criterio C = CUMPLE con acoplamiento y
NO CUMPLE sin él; y selección de subconjuntos del criterio B.
Uso: python3 code/E3.0/test_sintetico.py
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from scipy.io import savemat
from scipy.signal import butter, filtfilt

HERE = Path(__file__).resolve().parent
SR = 250


def alpha_carrier(n, rng):
    b, a = butter(4, [8, 12], btype="band", fs=SR)
    return filtfilt(b, a, rng.standard_normal(n))


def slow_env(n, rng):
    b, a = butter(2, 0.5, fs=SR)
    e = filtfilt(b, a, rng.standard_normal(n))
    return 1 + 0.8 * e / e.std()


def make(path, couple, seed=0):
    rng = np.random.default_rng(seed)
    recs = []
    for r in range(2):
        rec = {}
        for d in range(1, 9):
            dy = {}
            t_start = 1.7e9 + (d * 3 + r) * 3600
            for t in range(1, 5):
                n = SR * (60 if t <= 2 else 120)
                shared = slow_env(n, rng)
                task = {}
                lag = 0.37 if r == 0 else 1.2  # desfase de inicio entre miembros
                for s, sub in enumerate(["P01", "P02"]):
                    own = slow_env(n, rng)
                    env = (0.6 * shared + 0.4 * own) if (couple and t >= 3) else own
                    data = np.vstack([5 * rng.standard_normal(n) for _ in range(2)] +
                                     [10 * env * alpha_carrier(n, rng) + 3 * rng.standard_normal(n) for _ in range(2)])
                    t0 = t_start + t * 600 + (lag if s else 0)
                    task[sub] = {"data": data, "srate": SR, "times": t0 + np.arange(n) / SR,
                                 "subject": sub, "group": f"Dyad0{d}", "session": f"Task0{t}",
                                 "condition": f"Recording0{r + 1}",
                                 "chanlocs": [{"labels": c} for c in ["A2", "A1", "C4", "C3"]]}
                dy[f"Task0{t}"] = task
            rec[f"Dyad0{d}"] = dy
        recs.append(rec)
    savemat(path, {"EEG": np.array(recs, dtype=object)})


def run(mat, out):
    subprocess.run([sys.executable, str(HERE / "aec.py"), str(mat), "--out", str(out), "--nperm", "2000"],
                   check=True, capture_output=True, cwd=HERE)
    return json.loads((out / "aec_resumen.json").read_text())


def main():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        make(td / "c.mat", True)
        make(td / "n.mat", False, seed=1)
        rc, rn = run(td / "c.mat", td / "oc"), run(td / "n.mat", td / "on")
        inv = (td / "oc" / "inventario_enophones.txt").read_text().splitlines()[0]
        print("inventario:", inv)
        print("acoplado:", rc["criterio_C"], rc["primario_interaccion_alpha"], rc["alineacion_real"])
        print("nulo:", rn["criterio_C"], rn["primario_interaccion_alpha"])
        assert inv.startswith("128 registros")
        assert rc["criterio_C"] == "CUMPLE" and rn["criterio_C"] == "NO CUMPLE"
        assert rc["alineacion_real"] == ["unix"]

    import mne
    sys.path.insert(0, str(HERE))
    from criterio_b import nearest_subsets
    mont = mne.channels.make_standard_montage("biosemi64")
    info = mne.create_info(mont.ch_names, 200.0, "eeg")
    info.set_montage(mont)
    raw = mne.io.RawArray(np.zeros((64, 10)), info, verbose=False)
    s = nearest_subsets(raw)
    print("muse4 ->", s["muse4"]["channels"], "openbci8 ->", s["openbci8"]["channels"])
    # biosemi64 tiene geometría propia (su O1 queda más bajo): solo se exigen los inequívocos
    assert s["openbci8"]["channels"][:6] == ["Fp1", "Fp2", "C3", "C4", "P7", "P8"]
    assert s["muse4"]["channels"][:2] == ["AF7", "AF8"]
    print("OK")


if __name__ == "__main__":
    main()
