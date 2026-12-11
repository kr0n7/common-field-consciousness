# E4 · Human condition (designed, not run)

## Goal
Measure per-pair agreement between humans on the same battery as the models (`tasks.py`), with and without a coordination goal. It is the reference for H2 (identical copies > different models > humans) and the basis for "model → human".

## Design
- Between subjects: each participant is randomly assigned to **solo** (`HUMAN_SOLO`) or **coord** (`HUMAN_COORD`, see `prompts.py`) and answers the 12 items in random order.
- Anonymous form (Google Forms, Tally or similar). No name, email, IP or identifiable demographic data. Only: answer language and age band (18-29, 30-49, 50+), optional.
- Spanish translation of the 12 items, fixed before collecting data; the English version is used with English speakers. They are analysed separately and together.
- Items `nycplace` and `nyctime`: kept for comparability with Schelling (1960) and Mehta, Starmer and Sugden (1994, AER 84:658-673). A local variant is added if the group does not know New York (it does not enter the primary analysis).

## Sample
- N = 120 (60 solo, 60 coord). Simulation (distribution with P_same≈0.23): SE of P_same per item ≈0.034 with n=60 (≈0.041 with n=40); mean of 12 items ≈0.010. Detectable difference between arms ≈0.04 (power 0.8, α=0.05), assuming independent items. Recompute with a pilot of 10.
- Preregistered exclusion: non-normalisable answers in >3 items.

## Data
- CSV in `results/E4/human/` with columns `participante,item,cond,respuesta` (`participante` = sequential number, `cond` ∈ {solo, coord}).
- `analyze.py` reads them automatically and computes: human P_same coord, human P_same solo, and P_cross model(`coord_human`) × human(coord).

## Consent
Short text at the start: anonymous coordination game, open scientific use (CC-BY-4.0), no identifiable data, free to drop out.
