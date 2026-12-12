# E17 code

- `part_a.py` (Python 3.11 + PyPhi `wmayner/pyphi@b78d0e342`, IIT 4.0): exact system φ_s on 40 random noisy networks per n = 3-6 and discrete proxies (`nets.py`). `summarize_a.py`: A1 timing fit, A2 proxy validity. `part_a_xor_timing.py`: exploratory timing on irreducible XOR rings.
- `part_b.py`: Gaussian VAR(1) Φ_WMS, Φ_R at the minimum-information balanced bipartition and total correlation on six topologies, N = 16-512. Resumable per (N, topology) cell. Run with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1` (about 4× faster on 4 CPUs).
- `part_c.py`: Rosas et al. (2020) Ψ on noise, parity, 2D Ising and majority-vote systems.

```
pip install "git+https://github.com/wmayner/pyphi@b78d0e342d37175cbd55cf35a6d52ae035b4c50f"   # in a Python 3.11 venv
python part_a.py ../../results/E17 && python summarize_a.py ../../results/E17
OMP_NUM_THREADS=1 python part_b.py ../../results/E17
python part_c.py ../../results/E17
```
