# E8 results

- [validacion.md](validacion.md): simulated E8-A (2026-12-10). Table per model and power. Full data in `validacion.json`.
- [resultado_llm.md](resultado_llm.md): real LLM run (`ensayos_llm.csv`, `chsh_llm.json`, `piloto.json`, `preguntas_fijadas.json`).
- `prueba_seca_stub.*`: dry run of `llm_trials.py` with a deterministic responder (S ≈ 0, compatible with a local model).

## Conclusions

> Interpretation: AI draft, not signed ([Framework](../../docs/02-marco-de-trabajo.md) rule 13). Applies to this README and its amendments until a human sign-off (name or handle, date) is added here.
1. Local models (common origin, noise, memory, shared output) give S ≤ 2; rate of S > 2 at the exact boundary ≈ 5 % (nominal).
2. Positive control: S = 2√2 detected 100 %; S = 2.1 with power 0.90 at 2,500 trials/combination (0.8 with ~2,000).
3. Leaks with signalling, biased RNG and postselection (flagged or silent) are flagged as INVALID in ≥ 98 % of replicates; false invalidations ≈ 2-4 %.
4. A leak that does not alter marginals (PR-box type) or a source that knows the settings is only detected if S > 2√2. With S ≤ 2√2 they look like a clean result: the validity of E8-B depends on isolation by design, not on the analysis.
5. Real run with two instances of qwen2.5:1.5b (10,000 trials, 2026-12-10): S = −0.38, game 45 % (local bound 75 %), clean audit. See [resultado_llm.md](resultado_llm.md).
- [resultado_faseB.md](resultado_faseB.md): E8-B without participants (2026-12-11): human simulation and power ([faseB/](faseB/)), pipeline for people (`code/E8/humanos/`) and a variant with LLM agents that know the game ([agentes/](agentes/)).

6. E8-B: with S = 2.1, any lapse rate ≥ 1 % counted as losses leaves power at 0; amendment: untimed trials. LLM agents with the rules and with a pact: 0/20 exceed 75 %; 17/20 play the worst strategy (25 %).
