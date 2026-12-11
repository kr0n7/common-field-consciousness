"""E8-B: ingesta de los ficheros de ambos lados, verificación y análisis.

Entrada: carpeta con E8B_<pareja>_A.csv y E8B_<pareja>_B.csv (los genera cliente.html) y
sellos.json = {"<pareja>": {"A": "<sello>", "B": "<sello>"}} con los sellos que cada lado
envió al terminar, antes de ver nada del otro.

Verifica por pareja: cadena de hashes íntegra, sello final = sello enviado, nº de ensayos =
plan, ensayos 0..n-1 sin huecos. Una pareja que falla cualquier punto se marca INVÁLIDA y sus
ensayos cuentan como perdidos (derrota) en el primario, no se quitan (evita postselección).
Luego une todo y corre chsh.analyse (primario: juego CHSH agregado).

Uso: python ingesta.py <carpeta> --n-plan-pareja 400 [--out informe.json]
"""
from __future__ import annotations

import csv
import hashlib
import json
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chsh import SIGN, analyse, binom_sf, chi2_df1_sf  # noqa: E402


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def genesis(pair, side):
    return sha(f"E8B|{pair}|{side}")


def load_side(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def verify_side(rows, pair, side, seal, n_plan):
    errs = []
    prev = genesis(pair, side)
    for i, r in enumerate(rows):
        if int(r["t"]) != i:
            errs.append(f"hueco/orden en t={r['t']}")
            break
        if r["pair"] != pair or r["side"] != side:
            errs.append("pareja/lado no coincide")
            break
        h = sha("|".join([prev, r["t"], r["setting"], r["resp"], r["ts"], r["rt_ms"]]))
        if h != r["hash"]:
            errs.append(f"hash roto en t={i}")
            break
        prev = h
    if seal is None:
        errs.append("sin sello enviado")
    elif prev != seal:
        errs.append("sello final no coincide")
    if len(rows) != n_plan:
        errs.append(f"{len(rows)} ensayos, plan {n_plan}")
    return errs


def ingest(folder, n_plan, seals=None):
    folder = Path(folder)
    seals = seals if seals is not None else json.loads((folder / "sellos.json").read_text())
    pairs = sorted({p.stem.split("_")[1] for p in folder.glob("E8B_*_A.csv")} |
                   {p.stem.split("_")[1] for p in folder.glob("E8B_*_B.csv")} | set(seals))
    A, B, X, Y, PID = [], [], [], [], []
    report = {}
    for k, pair in enumerate(pairs):
        side_rows, errs = {}, []
        for s in "AB":
            p = folder / f"E8B_{pair}_{s}.csv"
            rows = load_side(p) if p.exists() else []
            e = verify_side(rows, pair, s, seals.get(pair, {}).get(s), n_plan)
            errs += [f"{s}: {x}" for x in e]
            side_rows[s] = rows
        valid = not errs
        n = n_plan
        a = np.zeros(n, int)
        b = np.zeros(n, int)
        x = np.zeros(n, int)
        y = np.zeros(n, int)
        if valid:
            a = np.array([int(r["setting"]) for r in side_rows["A"]])
            b = np.array([int(r["setting"]) for r in side_rows["B"]])
            x = np.array([int(r["resp"]) for r in side_rows["A"]])
            y = np.array([int(r["resp"]) for r in side_rows["B"]])
        else:
            # Pareja inválida: ajustes de relleno equilibrados y respuestas perdidas (derrota).
            a = np.arange(n) % 2
            b = (np.arange(n) // 2) % 2
        win = int(((x * y == SIGN[a, b]) & (x != 0) & (y != 0)).sum())
        report[pair] = {"valida": valid, "errores": errs, "victorias": win, "n": n,
                        "p_win": win / n}
        for L, v in zip((A, B, X, Y, PID), (a, b, x, y, np.full(n, k))):
            L.append(v)
    a, b, x, y, pid = (np.concatenate(v) for v in (A, B, X, Y, PID))
    rep = analyse(a, b, x, y, n_plan=n_plan * len(pairs))
    # Exploratorio: heterogeneidad entre parejas válidas (chi² de victorias, aprox.).
    ok = [v for v in report.values() if v["valida"]]
    het = None
    if len(ok) > 1:
        w = np.array([v["victorias"] for v in ok], float)
        nn = np.array([v["n"] for v in ok], float)
        p = w.sum() / nn.sum()
        chi = float((((w - nn * p) ** 2) / (nn * p * (1 - p))).sum())
        df = len(ok) - 1
        z = ((chi / df) ** (1 / 3) - (1 - 2 / (9 * df))) / (2 / (9 * df)) ** 0.5
        het = {"chi2": chi, "df": df, "p_aprox": float(0.5 * __import__("math").erfc(z / 2 ** 0.5))}
    # Exploratorio por pareja: p binomial unilateral contra 3/4 (sin corregir; no es primario).
    for v in report.values():
        v["p_pareja"] = binom_sf(v["victorias"], v["n"], 0.75) if v["valida"] else None
    return {"parejas": report, "heterogeneidad": het, "global": asdict(rep),
            "parejas_invalidas": sum(not v["valida"] for v in report.values())}


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    n_plan = int(args[args.index("--n-plan-pareja") + 1])
    res = ingest(args[0], n_plan)
    txt = json.dumps(res, indent=1, ensure_ascii=False, default=float)
    if "--out" in args:
        Path(args[args.index("--out") + 1]).write_text(txt)
    print(json.dumps({"veredicto": res["global"]["verdict"], "juego": res["global"]["game"],
                      "S": res["global"]["S"], "parejas_invalidas": res["parejas_invalidas"]},
                     indent=1, ensure_ascii=False))
