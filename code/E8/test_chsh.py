"""Pruebas rápidas: python test_chsh.py (o pytest)."""
import numpy as np

from chsh import TSIRELSON, analyse
import simulate as sim


def _r(model, n=10000, seed=1):
    return analyse(*model(n, np.random.default_rng(seed)), n_plan=n, boot=False)


def test_local_bound():
    r = _r(sim.m_lhv)
    assert abs(r.S - 2) < 0.15 and r.verdict.startswith("compatible")


def test_quantum_detected():
    r = _r(sim.m_quantum)
    assert abs(r.S - TSIRELSON) < 0.15 and r.verdict.startswith("S>2")


def test_signaling_flag():
    assert "SEÑALIZACIÓN" in _r(sim.m_leak_signaling).verdict


def test_prbox_flag():
    assert "SUPRACUÁNTICO" in _r(sim.m_leak_prbox).verdict


def test_silent_postselection_flag():
    assert "PÉRDIDAS" in _r(sim.m_postselection_silent).verdict


def test_rng_flag():
    assert "AJUSTES_NO_ALEATORIOS" in _r(sim.m_rng_biased).verdict


def test_llm_stub_local(tmp_path=None):
    import llm_trials, chsh, tempfile, os
    p = os.path.join(tempfile.mkdtemp(), "e.csv")
    llm_trials.run(2000, out=p)
    r = chsh.analyse(*chsh.load_csv(p), boot=False)
    assert abs(r.S) <= 2 + 3 * r.se


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f()
            print("ok", k)
