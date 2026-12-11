import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lz import lz76, lz_norm, phase_randomise

def t():
    # Kaspar & Schuster 1987 worked example: 0001101001000101 -> 6 words (0.001.10.100.1000.101)
    assert lz76(np.array([int(c) for c in "0001101001000101"], dtype=np.uint8)) == 6
    assert lz76(np.zeros(1000, np.uint8)) == 2
    assert lz76(np.array([0, 1] * 500, np.uint8)) == 3
    rng = np.random.default_rng(0)
    r = lz_norm(rng.standard_normal(1000), rng)
    assert 0.9 < r < 1.1, r
    s = np.sin(np.linspace(0, 40 * np.pi, 1000))
    assert lz_norm(s, rng) < 0.3
    x = rng.standard_normal(1000)
    y = phase_randomise(x, rng)
    assert np.allclose(np.abs(np.fft.rfft(x)), np.abs(np.fft.rfft(y)), rtol=1e-6, atol=1e-8)
    print("lz tests ok")

t()
