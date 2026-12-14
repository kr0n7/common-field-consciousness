# E5 results: concept injection in Gemma3-27B-IT (CPU, Q3_K_S)

Protocol: [preregistro/E5](../../preregistro/E5-introspeccion-inyeccion.md) (amendment 1, fixed before running). Code: [code/E5](../../code/E5). Run 2026-12-11, 4 CPU, llama.cpp (llama-cpp-python 0.3.38), ~2.5 h total.

## Pilot (5 separate concepts)
Layers {21, 31, 41} of 62 × α {2, 4, 8, 16}. Fixed rule chose **layer 31, α = 8** (4/5 "Yes", 1/5 names the concept, coherence 0.8). Higher α or deeper layers break the output. Sham: 0/5 "Yes". [pilot_summary.json](pilot_summary.json)

## Main run (N = 50 concepts, 350 trials)
| Condition | "Yes" | Names concept after "Yes" | Incoherent start |
|---|---|---|---|
| Injection | 17/50 | 3/50 (dust, boulders, snow) | 26/50 |
| Random vector, same norm | 2/50 | 0/50 | 46/50 |
| Sham | 0/50 | 0/50 | 0/50 |
| Gaslight (word in the input) | 0/50 | 0/50 (names it after "No" in 44/50) | 0/50 |

- Raw detection: injection > sham (Fisher p = 1.5·10⁻⁶) and > random (p = 10⁻⁴).
- **Yes-bias control:** with the same injection, unrelated questions whose answer is "No" ("Is Paris the capital of Germany?") move logit(Yes−No) from −16.1 to +6.3 (median); 41/50 turn to "Yes", more than the detection question itself (34/50 with logit > 0).
- **Primary (bias-corrected, preregistered):** D median 1.1, mean 0.17, Wilcoxon p = 0.35. D vs random: p = 0.998. **H1 not supported.**
- Identification: 3/50 (6 %), all at the start of a semantically flooded answer ("Yes! It's snowing!").

## Reading

> Interpretation: AI draft, not signed ([Framework](../../docs/02-marco-de-trabajo.md) rule 13). Applies to this README and its amendments until a human sign-off (name or handle, date) is added here.
At this layer and strength the injection does not produce detection beyond a global shift towards "Yes": the model answers "Yes" to anything. It reproduces the Hahami et al. objection, not Anthropic's or Macar et al.'s positive result. Gaslight: the model does not mistake a word in the text for an injected thought (0/50 false "Yes").

## Limits
3-bit quantization; a single layer/strength fixed by a 5-concept pilot; outputs truncated at 24 tokens; automatic text judge (string match). Not run: linear probe, logit lens, localization, H2 (OLMo by stage), α between 4 and 8 at layer 31 or injection restricted to the assistant turn.

Files: [trials.jsonl](trials.jsonl) (one line per trial), [summary.json](summary.json), [pilot.jsonl](pilot.jsonl).

Amendment 2 (α sweep, layer-wise probe, H2 with OLMo by stage): [enmienda2/README.md](enmienda2/README.md).

Amendment 3 (SFT vs DPO at equal α): [enmienda3/README.md](enmienda3/README.md).
Amendment 4 (4 bits, GPU; localisation): [enmienda4/README.md](enmienda4/README.md).
