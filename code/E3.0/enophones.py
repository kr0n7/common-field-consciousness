"""Reader for the Enophones dataset (Hernández-Mustieles et al., Data 2024, 9(4):47; CC0).

EEG.mat: 1x2 structure (Recording01 = in person, Recording02 = online), containing
Dyad01-08 and Task01-04, each leaf with EEGLAB fields (data 4xN in µV, srate 250,
times UNIX in s, subject P01/P02). The exact nesting is not documented, so
the reader walks the tree and takes as a recording any node with `data` and `srate`,
recovering recording/dyad/task/subject from its fields or from the path.

Channel order in the original CSVs: A2, A1, C4, C3. If the .mat includes chanlocs their
labels are used; otherwise that order is used (warned in the log).

Usage: python3 -I enophones.py PATH/EEG.mat   (prints inventory)
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field

import numpy as np

CSV_ORDER = ["A2", "A1", "C4", "C3"]
TASKS = {"Task01": "rest_eo", "Task02": "rest_ec", "Task03": "puzzle", "Task04": "domino"}
MODALITY = {"Recording01": "presencial", "Recording02": "online"}


@dataclass
class Rec:
    recording: str
    dyad: str
    task: str
    subject: str
    data: np.ndarray  # (channels, samples) µV
    srate: float
    times: np.ndarray | None
    ch_names: list[str]
    path: str = ""
    notes: list[str] = field(default_factory=list)

    @property
    def key(self):
        return (self.recording, self.dyad, self.task, self.subject)

    @property
    def t0(self) -> float | None:
        return float(self.times[0]) if self.times is not None and len(self.times) else None


def _load_mat(path):
    try:
        from scipy.io import loadmat

        return loadmat(path, simplify_cells=True)
    except NotImplementedError:  # v7.3 (HDF5)
        import h5py

        def conv(obj, f):
            if isinstance(obj, h5py.Dataset):
                arr = obj[()]
                if arr.dtype == object:
                    return [conv(f[r], f) for r in arr.ravel()]
                if obj.attrs.get("MATLAB_class", b"") == b"char":
                    return "".join(chr(c) for c in arr.ravel())
                return np.squeeze(arr.T)
            return {k: conv(obj[k], f) for k in obj.keys() if not k.startswith("#")}

        with h5py.File(path, "r") as f:
            return {k: conv(f[k], f) for k in f.keys() if not k.startswith("#")}


def _s(x):
    if isinstance(x, str):
        return x
    if isinstance(x, np.ndarray) and x.dtype.kind in "US":
        return "".join(map(str, x.ravel()))
    return None


def _find(path_tokens, pat):
    for t in path_tokens:
        m = re.search(pat, t)
        if m:
            return m.group(0)
    return None


def _chan_names(node, nch, notes):
    locs = node.get("chanlocs") if isinstance(node, dict) else None
    labels = []
    if isinstance(locs, dict):
        locs = [locs]
    if isinstance(locs, (list, np.ndarray)):
        for c in locs:
            if isinstance(c, dict) and _s(c.get("labels")):
                labels.append(_s(c["labels"]).strip())
    if len(labels) == nch:
        return labels
    notes.append("chanlocs ausente: orden de CSV A2,A1,C4,C3")
    return CSV_ORDER[:nch]


def _walk(obj, tokens, out, srcpath):
    if isinstance(obj, dict):
        if "data" in obj and "srate" in obj:
            data = np.asarray(obj["data"], dtype=float)
            if data.ndim == 2 and data.shape[0] > data.shape[1]:
                data = data.T
            notes = []
            rec = _s(obj.get("condition")) or _find(tokens, r"Recording0\d")
            dy = _s(obj.get("group")) or _find(tokens, r"Dyad0?\d+")
            tk = _s(obj.get("session")) or _find(tokens, r"Task0\d")
            sb = _s(obj.get("subject")) or _find(tokens, r"P0[12]")
            times = obj.get("times")
            times = np.asarray(times, dtype=float).ravel() if times is not None else None
            out.append(
                Rec(
                    recording=rec or "?",
                    dyad=dy or "?",
                    task=tk or "?",
                    subject=sb or "?",
                    data=data,
                    srate=float(np.asarray(obj["srate"]).ravel()[0]),
                    times=times,
                    ch_names=_chan_names(obj, data.shape[0], notes),
                    path="/".join(tokens),
                    notes=notes,
                )
            )
            return
        for k, v in obj.items():
            if k.startswith("__"):
                continue
            _walk(v, tokens + [str(k)], out, srcpath)
    elif isinstance(obj, (list, tuple)) or (isinstance(obj, np.ndarray) and obj.dtype == object):
        seq = list(obj.ravel()) if isinstance(obj, np.ndarray) else list(obj)
        for i, v in enumerate(seq):
            # element i of the 1x2 structure = Recording0(i+1)
            top = len(seq) == 2 and not any(t.startswith("Recording") for t in tokens)
            extra = [f"Recording0{i + 1}"] if top else [f"[{i}]"]
            _walk(v, tokens + extra, out, srcpath)


def load(path) -> list[Rec]:
    mat = _load_mat(path)
    out: list[Rec] = []
    _walk(mat, [], out, path)
    for r in out:
        r.dyad = re.sub(r"Dyad(\d)$", r"Dyad0\1", r.dyad)
    return out


def inventory(recs):
    lines = [f"{len(recs)} registros"]
    for r in recs:
        dur = r.data.shape[1] / r.srate
        lines.append(
            f"{r.recording} {r.dyad} {r.task} {r.subject} ch={','.join(r.ch_names)} "
            f"sr={r.srate:g} dur={dur:.1f}s t0={r.t0} ruta={r.path} {';'.join(r.notes)}"
        )
    return "\n".join(lines)


if __name__ == "__main__":
    print(inventory(load(sys.argv[1])))
