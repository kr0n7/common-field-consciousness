---
type: framework
project: Consciousness - Common field
created: 2026-12-08
---
# Framework

## 1. Separate questions (do not mix levels)
| Level | Question | Type | Decidable today? |
|---|---|---|---|
| Q1 | Which processes correlate with experience in known systems? | Empirical | Yes, partially |
| Q2 | What structure must a system have to be conscious? (substrate-neutral) | Theoretical + empirical | Partially |
| Q3 | Is there a shared/non-local component between minds? | Empirical (strong version) | Yes, testable in principle |
| Q4 | Is consciousness fundamental (panpsychism, idealism)? | Metaphysical | Not with current methods |

Typical error to avoid: using Q1 data to "prove" Q4, or treating Q4 as if it were Q3.

## 2. Three versions of "common field"
- **Weak (physical):** minds coupled through known channels (brain synchrony during interaction, collective intelligence, culture). Solid evidence, nothing mysterious.
- **Strong (non-local):** correlation between minds with no known channel. Testable. Current evidence: insufficient or negative (see [04 Theory map](04-mapa-de-teorias.md)).
- **Metaphysical:** a single background consciousness (analytic idealism, cosmopsychism). Coherent, not testable today; assessed by parsimony and explanatory power.

## 3. Evidence levels (mandatory label on every claim)
- **A Consensus**: replicated, several methodologies, accepted by most of the field.
- **B Serious minority view**: published in reference journals, with testable predictions, without consensus.
- **C Speculative**: coherent, few or no tested predictions.
- **D Failed/discredited**: refuted predictions, demonstrated artifacts, or not replicated in large preregistered studies.

## 4. Anti-anthropocentrism with control
- Use **functional and substrate-neutral** criteria (Butlin et al.-style indicators) instead of "it resembles a human".
- But: an LLM's verbal report is not evidence on its own (it is trained on human texts about consciousness). Mechanistic (interpretability) or non-trainable behavioural evidence is required.
- Consider non-human forms: discrete/episodic consciousness, multi-instance, without memory. The question is not "is it like us?" but "which indicators does it have and which are missing?".

## 5. Method rules (non-negotiable)
1. OSF preregistration before collecting data: hypotheses, N, analysis, stopping criterion.
2. Randomisation by machine (TRNG or Python's `secrets`), never by a human.
3. Blinding: whoever judges does not know the target; whoever prepares does not interact with whoever judges.
4. Power analysis before starting. If N is not reached, the result is declared inconclusive.
5. Report everything, including nulls. Bayes factor in addition to p.
6. "Common origin" and "shared stimulus" controls whenever correlation between minds is sought.
7. With foundation models (e.g. UBM): fix in the preregistration the model, weight version, layer and primary metric. Validate first on public data. Embeddings inherit artifacts: control for movement and speech.
8. Symmetric reach (2026-12-13): before data, the preregistration states which part of the hypothesis a failure would cut; a success counts no further than that same reach (Chis-Ciure's Reach Principle, 2026, arXiv 2611.06925, preprint).
9. Identifiability before measuring (2026-12-14): check whether the planned observables can tell the hypotheses apart. If two models (e.g. with and without a field) give exactly the same observables, that experiment decides nothing: find the different measurement that breaks the degeneracy and preregister that one.
10. Two independent routes (2026-12-14): every key number or claim is obtained by two independent routes (different code, a different model or an analytic calculation). Mathematical statements are proved in Lean; a numerical value that crosses a threshold is certified with an interval argument (continuity or interval arithmetic), not by rounding.
11. Reanalysing published work (2026-12-14): first reproduce with the authors' own code and data; check the parameters stated in the paper against those the code actually varies; look for gaps in the space of published results and decide whether they are forbidden by the model or simply unexplored before interpreting them.
12. Stopping rule (2026-12-14): every line states, besides what would support it, which result would close it (kill criterion) and which external result would reopen it once parked. The active-line table in [01 Action plan](01-plan-de-accion.md#active-lines-cap-2026-12-14) carries both for each line.
13. Signed interpretation (2026-12-14): where AIs design, run and interpret work on AI minds (E5, E8, E10 and successors), the interpretation section of each results README carries a human sign-off (name or handle and date), separate from the automated draft. Until signed it is marked "Interpretation: AI draft, not signed". The sign-off does not change data; it states who answers for the conclusion.

## 6. Explicit credences
Each hypothesis carries a subjective probability and is updated with a dated log in [07 Credence log](07-registro-de-credencias.md). This keeps "open-mindedness" measurable and stops it turning into belief.
