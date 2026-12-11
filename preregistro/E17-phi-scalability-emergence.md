# Preregistration: E17 Do integration (Φ) and emergence measures single out brain-like systems, or do trivially simple large systems score as high? (H19)

- **Line:** A (common field, theoretical level): whether integration or emergence criteria could license the inference "a large system (ecosystem, galactic network, collective) is a unified mind". It also bears on line B (scoring artificial systems), but no line-B data are used.
- **Status:** fixed before any simulation was run (2026-12-11). Registered by pull request before the analysis code is run.
- **Type:** confirmatory simulation study. No external data.

## Why this test
Proposals to compute Φ for brains, ecosystems or the cosmic web face two problems: (1) exact Φ (IIT 3.0/4.0) is intractable beyond about a dozen binary units, so large-scale claims rely on proxies; (2) Aaronson (2014) showed that simple, regular structures (e.g. expander-graph XOR networks) can have unbounded Φ, so a high value may say nothing about mind. Emergence measures (Rosas et al. 2020, Ψ) are offered as an alternative for "a whole that acts as one". This study asks, with fixed systems and measures, whether these quantities rank brain-like networks above trivial ones of the same size, and whether the cheap proxies track exact Φ where exact Φ can be computed.

## Part A: exact IIT 4.0 Φ on small networks
- Software: PyPhi, IIT 4.0 branch (`wmayner/pyphi@b78d0e342`), `new_big_phi.sia` (system integrated information φ_s).
- Networks: binary, n ∈ {3, 4, 5, 6}. For each n, 40 random networks (seed 17): each unit gets 2 inputs chosen at random (self-loops allowed) and a gate drawn from {AND, OR, XOR, COPY, MAJORITY of inputs+self}; each output is flipped with probability 0.05 (noisy TPM, so the system is not fully deterministic).
- φ_s is computed in up to 8 states per network (all states for n ≤ 3; otherwise 8 states drawn with seed 17); the network value is the mean over states.
- Proxies on the same TPM (exact, discrete, under the uniform and the stationary state distribution): Φ_WMS (whole-minus-sum, atomic partition), Φ_R (Φ_WMS plus minimum-mutual-information redundancy, minimum over bipartitions; Mediano et al. 2019), and time-delayed mutual information I(X_t; X_{t+1}).
- Budget: 10 minutes of CPU per network-state; a timeout counts as "intractable at budget".

**A1 (scalability):** wall time per φ_s evaluation versus n; fit log(time) on n and on n²; extrapolate to n = 20 and n = 100 with the better fit (by R²). Reported as a fact about the algorithm, not a test.
**A2 (proxy validity, primary for Part A):** Spearman ρ between network-mean φ_s and each proxy, per n and pooled. A proxy is called **adequate** if pooled ρ ≥ 0.7 and the 95 % bootstrap CI excludes 0.5.

## Part B: integration proxies on large linear networks
- Dynamics: X_{t+1} = A X_t + ε, ε ~ N(0, I); A = 0.9 · W / ρ(W), W the symmetric 0/1 adjacency without self-loops; stationary covariance from the discrete Lyapunov equation. All quantities are Gaussian closed forms.
- Sizes N ∈ {16, 32, 64, 128, 256, 512}; 10 instances per topology and size (seed 17); mean degree ≈ 6.
- Topologies: **ring lattice** (k = 6; trivially regular), **random 6-regular graph** (expander), **Erdős-Rényi** (mean degree 6), **modular small-world** ("brain-like": modules of 16 nodes, each a Watts-Strogatz ring k = 4, p = 0.1, plus random inter-module edges for a total mean degree 6), **3D random geometric graph** (radius set for mean degree 6; a spatially embedded sparse stand-in for cosmic-web-type networks, not real cosmological data), **disconnected control** (W = 0: A = 0, so all measures must be ≈ 0).
- Measures: **Φ_WMS-atomic**; **Φ_R at the minimum-information balanced bipartition** (exhaustive over balanced bipartitions for N = 16; for N > 16, the minimum over the Fiedler bipartition, the module-aligned bipartition where it exists, and 500 random balanced bipartitions; an upper bound on the true minimum); **integration** (total correlation of the stationary distribution, Tononi-Sporns-Edelman). Each also per node.

**B1 (primary for Part B):** at N = 64, 128, 256 and 512, is Φ_R(MIB) of the modular network greater than both the ring lattice and the random regular graph? (Mann-Whitney over the 10 instances, one-sided, Holm over the 4 sizes × 2 comparisons.)
**B2:** growth with N: slope of log Φ on log N per topology (OLS over instance means). "Grows with size alone" = slope ≥ 0.5 with 95 % CI above 0 for ring lattice or random regular.

## Part C: emergence (Ψ) in simple local-rule systems
- Criterion: Ψ = I(V_t; V_{t+τ}) − Σ_j I(X^j_t; V_{t+τ}) > 0 is sufficient for causal emergence of the macro variable V (Rosas et al. 2020), τ = 1 update sweep. Plug-in estimates on binary variables, bias-corrected by subtracting the mean of 100 time-shuffled surrogates; 95 % CI from 20 independent runs.
- Systems (N = 64 binary units, 20 runs × 10⁵ steps after 10⁴ burn-in, seed 17):
  1. **Independent noise** (each unit flips with p = 0.5): negative control, Ψ ≤ 0.
  2. **Parity-preserving system** (Rosas et al. 2020 example: units random but the global parity is copied with probability 0.9): positive control, V = parity, Ψ > 0.
  3. **2D Ising, Glauber dynamics, 8 × 8 torus** at T = 1.5, T_c (2.269) and 3.5; V = sign of magnetisation.
  4. **Majority-vote threshold model** on a modular network (as in Part B, N = 64), noise 0.1; V = sign of the mean state (a minimal "collective decision / ignition" system, the non-LLM analogue of E10).
  5. **Majority-vote on a random 6-regular graph**, same noise.

**C1 (primary for Part C):** does the criterion separate systems? Specifically: Ψ > 0 (CI above 0) for the positive control and ≤ 0 for the negative control (validation; if either fails, Part C is reported as not valid); then is Ψ > 0 for the Ising model below/at T_c (a system with no computation beyond alignment)?

## Hypothesis and decision rules
**H19 (integration and emergence criteria are discriminating):** the measures single out brain-like or collective-computing systems over trivially simple ones of the same size, so that a high value in a very large system would be informative.

| Result | Reading |
|---|---|
| A2: no proxy adequate | Large-scale Φ claims rest on proxies that do not track Φ; against H19. |
| B1 fails (lattice or random regular ≥ modular) or B2 shows growth with size alone | Integration scores reward size/regularity, not brain-like organisation; against H19. |
| C1: Ψ > 0 for the Ising model | Emergence criterion is met by trivial alignment; against H19 for Ψ. |
| A2 adequate, B1 met at all sizes, no size-only growth, Ising Ψ ≤ 0 | For H19. |
| Mixed | Reported per measure; H19 is held per measure, not as a whole. |

## What would change credences
- H19 (new, prior 10-20 %): up only with the "for" row; down with any "against" row.
- No change to H1/H3: a measure that fails to discriminate removes one argument for a cosmic mind; it does not test the existence of one.

## Software
Python 3.11 (PyPhi needs < 3.12 here), NumPy, SciPy, NetworkX; code in `code/E17/`; seed 17.
