"""Prueba de ingesta.py con ficheros sintéticos (misma cadena de hashes que cliente.html).
Uso: python test_ingesta.py"""
import csv, json, sys, tempfile
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ingesta import genesis, ingest, sha


def write_side(folder, pair, side, settings, resps):
    prev = genesis(pair, side)
    rows = []
    for t, (s, r) in enumerate(zip(settings, resps)):
        ts, rt = f"2027-01-01T10:{t // 60:02d}:{t % 60:02d}.000Z", str(900 + t % 7)
        h = sha("|".join([prev, str(t), str(s), str(r), ts, rt]))
        rows.append([pair, side, t, s, r, ts, rt, h])
        prev = h
    with open(Path(folder) / f"E8B_{pair}_{side}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pair", "side", "t", "setting", "resp", "ts", "rt_ms", "hash"])
        w.writerows(rows)
    return prev


def main():
    rng = np.random.default_rng(1)
    n = 400
    with tempfile.TemporaryDirectory() as d:
        seals = {}
        for k in range(6):
            pair = f"P{k:02d}"
            a, b = rng.integers(0, 2, n), rng.integers(0, 2, n)
            seals[pair] = {"A": write_side(d, pair, "A", a, np.ones(n, int)),   # pacto óptimo: 75 %
                           "B": write_side(d, pair, "B", b, np.ones(n, int))}
        # pareja 5: B edita una respuesta tras enviar el sello
        p = Path(d) / "E8B_P05_B.csv"
        lines = p.read_text().splitlines()
        cells = lines[10].split(",")
        cells[4] = "-1"
        lines[10] = ",".join(cells)
        p.write_text("\n".join(lines) + "\n")
        res = ingest(d, n, seals)
        assert res["parejas"]["P00"]["valida"] and abs(res["parejas"]["P00"]["p_win"] - 0.75) < 0.07
        assert not res["parejas"]["P05"]["valida"] and "hash roto" in res["parejas"]["P05"]["errores"][0]
        assert res["parejas_invalidas"] == 1
        assert res["global"]["game"]["n"] == 6 * n and res["global"]["game"]["p_value"] > 0.05
        print("ok:", res["global"]["verdict"], {k: v["valida"] for k, v in res["parejas"].items()})


if __name__ == "__main__":
    main()
