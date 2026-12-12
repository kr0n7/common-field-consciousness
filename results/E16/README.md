# E16 results: dreams before unforeseen global events (H18)

Preregistration: [preregistro/E16-dreams-before-unforeseen-events.md](../../preregistro/E16-dreams-before-unforeseen-events.md) (PR #46, merged before download). Code: [code/E16/](../../code/E16/). Data: Sleep and Dream Database, Zenodo 18076716 (hash in `data_sha256.txt`). Embeddings: all-MiniLM-L6-v2, revision `1110a243`, ONNX export from the same repository (no torch available here).

## Result: not evaluable as preregistered
44,556 reports; 30,837 kept (dated, ≥ 20 words, duplicates removed). Only **1 of 23 events** (Turkey-Syria earthquake 2023) meets the preregistered eligibility rule (≥ 10 dated reports in the 7 days before, ≥ 10 in the 14 days after, ≥ 200 in the baseline). The rule needs ≥ 5 eligible events, so T0 (post-event positive control), T1 (precognition) and T2 (specificity) are **not evaluable**, and the windows were not widened, as fixed in advance. No similarity value was inspected. Per-event counts: [`window_counts.csv`](window_counts.csv); every robustness variant (S1-S4) is also not evaluable (`run_summary.log`).

Why: SDDb dates cluster on survey days (median 1 report per active day over 3,272 days); most collections are one-off surveys, not daily journals, so the days just before and after a given event are almost always empty.

## What a usable source needs
Dense, daily, independently time-stamped dream records covering the event dates (e.g. timestamped online dream forums or long dream-journal apps). None is reachable from this environment. Until then H18 stays at its prior.

## Credences
H18 (new): prior 1-3 % → **1-3 %, unchanged** (not evaluable).
