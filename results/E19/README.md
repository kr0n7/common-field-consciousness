# E19 results: phenomenology across drug mechanisms (H21)

Preregistration: [preregistro/E19-erowid-phenomenology-mechanism.md](../../preregistro/E19-erowid-phenomenology-mechanism.md) (PR #50, merged before coding). Code: [code/E19/](../../code/E19/). Data: Hugging Face `LeData/erowid-experiences` (hash in `data_sha256.txt`). The coded values are in `codes_primary.jsonl` (Qwen2.5-3B, 628 reports) and `codes_second.jsonl` (Llama-3.2-3B, 150); no report text is redistributed.

## Instrument validity
- 628/628 reports coded, no parse failures.
- Second-coder agreement (κ, n = 150): ego dissolution 0.70, terror 0.63, out-of-body 0.59, tunnel 0.43, noetic 0.41, dying 0.41 → **valid**. Ineffable 0.38, light 0.34, entities 0.22, deceased 0.00, unity undefined (the primary coder almost never marks unity) → **excluded** from T1.
- The 3B coder is conservative: base rates are low (ego dissolution 19 % in hallucinogen reports), so absolute rates are lower bounds.
- **T0 (positive control): passes.** Mystical-core composite (valid items: ego dissolution, noetic) 14.4 % in hallucinogens vs 0.3 % in controls, permutation p < 0.001.

## Primary result (T1): mechanism-specific
Rates by class (valid features):

| Feature | serotonergic (150) | dissociative (148) | κ-opioid / salvia (87) | deliriant (93) | control (150) |
|---|---|---|---|---|---|
| ego dissolution | 18.0 % | 20.9 % | **32.2 %** | 5.4 % | 0.7 % |
| noetic | 12.0 % | 10.1 % | 13.8 % | 2.2 % | 0 % |
| terror | 6.0 % | 8.8 % | 14.9 % | 12.9 % | 5.3 % |
| out-of-body | 0.7 % | 4.1 % | 2.3 % | 1.1 % | 0.7 % |
| tunnel | 1.3 % | 4.7 % | 4.6 % | 0 % | 0.7 % |
| feeling of dying | 2.0 % | 4.7 % | 2.3 % | 2.2 % | 1.3 % |

Omnibus across the four hallucinogen classes p = 0.0005. Ego dissolution differs by 27 points (salvia 32 % vs deliriants 5 %; 90 % CI 18-36; Holm p 0.0005), which meets the preregistered "mechanism-specific" rule. Out-of-body, tunnel and dying are equivalent within ±15 points (all rare); noetic and terror are not resolved.

Exploratory: without the deliriant class, the omnibus is borderline (p = 0.053) and ego dissolution still differs (salvia 32 % vs serotonergic 18 %, p = 0.036). Most of the specificity comes from deliriants, which give delirium (confusion, terror) with little ego dissolution or noetic content. NDE-like composite highest with dissociatives (4.9 %, vs serotonergic 2.5 %, salvia 2.8 %, deliriant 1.1 %, control 0.7 %), in line with the ketamine-NDE literature. Entities are most frequent with salvia (11.5 %), but that feature failed the κ gate.

## Reading
**Mechanism-specific** by the preregistered rule: the core profile depends on the route. This counts against the strong background-field reading (content fixed by a single field, route only gating access). It does not rule out a weaker form in which only serotonergic, dissociative and κ-opioid routes "open" the same thing; that variant is borderline here and is not preregistered.

## Credences
H21 (new): prior 10-25 % → **5-15 %**. H20 and H17 unchanged.

## Files
`sample.csv` (ids, substance, class), `codes_primary.jsonl`, `codes_second.jsonl`, `rates_by_class.csv`, `T1_per_feature.csv`, `results.json`.
