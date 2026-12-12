# E17 results: do Φ and emergence measures single out brain-like systems? (H19)

Preregistration: [preregistro/E17-phi-scalability-emergence.md](../../preregistro/E17-phi-scalability-emergence.md) (PR #46, merged before any simulation). Code: [code/E17/](../../code/E17/). PyPhi IIT 4.0 branch `wmayner/pyphi@b78d0e342`, Python 3.11; the rest Python 3.13, NumPy/SciPy/NetworkX; seed 17.

## Part A: exact IIT 4.0 Φ vs proxies (160 random networks, n = 3-6)
- Most random networks are reducible: φ_s > 0 in 8, 5, 2 and 1 of 40 networks for n = 3, 4, 5, 6 (strongly connected: 20, 19, 10, 7). No evaluation hit the 10-minute budget.
- **A2 (primary): no proxy is adequate** (needed pooled ρ ≥ 0.7 with CI above 0.5). Best: Φ_R under the uniform distribution, ρ = 0.47 (95 % CI 0.35-0.56); Φ_R stationary 0.38; Φ_WMS 0.16-0.21; time-delayed mutual information −0.13 to −0.10. Exploratory, strongly connected networks only: Φ_R 0.45-0.58, still below 0.7.
- **A1 (timing):** on the preregistered random networks the fit is uninformative (R² 0.01), because reducible networks return φ_s = 0 almost at once. Exploratory timing on irreducible noisy-XOR rings: 0.08 s (n = 3), 4.3 s (n = 5), 174 s (n = 7) for states with φ_s > 0, roughly ×6 per added unit; extrapolated, n = 20 would take ~5 × 10¹² s. Exact Φ for anything brain-sized or larger is not computable; large-scale claims rest on proxies, and the proxies do not track Φ even where both can be computed.
- Handling note: this PyPhi branch returns negative φ_s in some states; IIT 4.0 treats φ_s ≤ 0 as reducible, so state values were clipped at 0 before averaging over states (`summarize_a.py`). Raw values are kept in `part_a_raw.json`.

## Part B: integration proxies on networks of 16-512 nodes (mean degree 6, spectral radius 0.9)
Mean Φ_R at the minimum-information balanced bipartition (nats; 10 instances per cell):

| N | ring lattice | random 6-regular (expander) | Erdős-Rényi | modular "brain-like" | 3D spatial | disconnected |
|---|---|---|---|---|---|---|
| 64 | 0.51 | 1.92 | 1.81 | 1.38 | 0.85 | 0 |
| 128 | 0.51 | 3.67 | 3.37 | 2.38 | 1.39 | 0 |
| 256 | 0.51 | 7.03 | 7.97 | 4.39 | 3.29 | 0 |
| 512 | 0.51 | 13.68 | 16.65 | 8.31 | 5.24 | 0 |

- **B1 (primary): not met.** Modular > ring lattice at every size (Holm p 0.0003), but modular < random regular at every size (Holm p = 1): the expander, a structureless graph, scores higher than the brain-like network.
- **B2: growth with size alone, yes.** Φ_R grows almost linearly with N for the random regular graph (log-log slope 0.91, CI 0.86-0.96) and for Erdős-Rényi (0.99); Φ_WMS grows linearly for every connected topology, including the ring lattice (slope 1.00). Integration (total correlation) is highest in the ring lattice (25.7 at N = 512 vs 4.0 modular).
- Each measure ranks the topologies differently (Φ_R: random > modular > spatial > lattice; total correlation: lattice ≫ the rest). Φ_R for N > 16 is the minimum over a candidate set (Fiedler, module-aligned, 500 random balanced bipartitions), an upper bound on the true minimum.

## Part C: Rosas' Ψ emergence criterion (N = 64 binary units, 20 runs × 10⁵ steps)
| System | Ψ (bits, bias-corrected) | 95 % CI |
|---|---|---|
| independent noise (negative control) | 0.000 | −0.0001 to 0.0000 |
| parity-preserving (positive control) | **0.531** | 0.529 to 0.532 |
| Ising T = 1.5 (ordered) | 0 | magnetisation frozen in every run (V constant) |
| Ising T_c = 2.269 | −30.6 | −30.7 to −30.4 |
| Ising T = 3.5 | −1.74 | −1.76 to −1.73 |
| majority vote, modular | 0 | consensus frozen (V constant) |
| majority vote, random regular | 0 | consensus frozen |

- Validation passes (positive control > 0, negative control not). **C1: Ψ is not positive for the Ising model** below or at T_c, so the criterion is not met by trivial alignment.
- It is not met by the minimal collective-decision systems either: at noise 0.1 they lock into a consensus, so the macro variable carries no information. With many redundant micro predictors (Ising at T_c), Ψ is strongly negative; it is a sufficient, conservative criterion, so a negative value does not rule out emergence.

## Reading (per measure, as preregistered)
- **Φ and its proxies: against H19.** No proxy tracks exact Φ (A2), and the proxies reward size and randomness rather than brain-like organisation (B1 fails, B2 size-only growth). A large network, galactic or ecological, would score high on these measures for its size and connectivity alone, so a high value there is not informative about a unified mind.
- **Ψ: no false positive for trivial alignment**, but no positive for the minimal collective systems either; here it separates only the engineered positive control.

## Credences
H19 (new): prior 10-20 % → **5-10 %** (driven by the Φ part; Ψ inconclusive for collective systems). H3 and H1 unchanged: a measure that fails to discriminate removes one argument for a cosmic mind; it does not test the existence of one.

## Files
`part_a_raw.json`, `part_a_summary.json`, `part_a_xor_timing.json` (exploratory), `part_b_raw.csv`, `part_b_means.csv`, `part_b_B1.csv`, `part_b_B2.csv`, `part_b_summary.json`, `part_c_results.json`, run logs.
