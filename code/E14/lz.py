"""Lempel-Ziv 1976 complexity (Kaspar & Schuster 1987 algorithm), numba-accelerated."""
import numpy as np
from numba import njit


@njit(cache=True)
def lz76(s):
    """Number of distinct words in the LZ76 parsing of a binary sequence s (uint8 array)."""
    n = s.shape[0]
    if n < 2:
        return n
    c = 1
    l = 1
    i = 0
    k = 1
    k_max = 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n:
                c += 1
                break
        else:
            if k > k_max:
                k_max = k
            i += 1
            if i == l:
                c += 1
                l += k_max
                if l + 1 > n:
                    break
                i = 0
                k = 1
                k_max = 1
            else:
                k = 1
    return c


def binarise(x):
    return (x > np.median(x)).astype(np.uint8)


def lz_norm(x, rng):
    """LZ76 of the median-binarised signal divided by LZ76 of a random shuffle of the same bits."""
    b = binarise(x)
    sh = b.copy()
    rng.shuffle(sh)
    return lz76(b) / lz76(sh)


def phase_randomise(x, rng):
    f = np.fft.rfft(x)
    ph = rng.uniform(0, 2 * np.pi, f.shape[0])
    ph[0] = 0.0
    if x.shape[0] % 2 == 0:
        ph[-1] = 0.0
    return np.fft.irfft(np.abs(f) * np.exp(1j * ph), n=x.shape[0])
