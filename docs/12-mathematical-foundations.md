---
type: research line
project: Consciousness - Common field
line: A (frontier, formal)
created: 2026-12-14
status: first block run 2026-12-14 (E20, F1, F3, N1 in Lean); rest planned
---
# Mathematical foundations: what would a background field have to be, formally?

Opened 2026-12-14. Go-ahead given the same day for the first block (E20, F1, F3, sub-line N with Lean). Results in section 7; everything else is still a plan.

## 1. Why this line
Line A has tested the common field empirically (E1, E3-P, E8, E14, E18, E19) and the results are nulls or mechanism-specific. Two readings remain: there is no field, or the hypotheses were stated in a mathematical language that cannot express where a background field would show up. Physics treats the physical as causally closed; if that closure is the hidden assumption, no detector test can ever pass. This line makes the field hypothesis **formally precise** before more data are spent on it, so that each surviving version comes with the exact assumption it violates and the experiment that can see it.

Criterion kept from [11 Background field](11-background-field.md): the field is **background**, not local; 1 mind = 10 minds. A formalism that makes the effect grow with the number of minds is out of scope for this line.

## 2. Literature and repositories (map, 2026-12-14)
Labels as in [02 Framework](02-marco-de-trabajo.md): A consensus, B serious minority, C speculative, D failed.

| Strand | Key work | What it gives this line | Label |
|---|---|---|---|
| Axiomatic/categorical IIT | Kleiner & Tull 2021, *The mathematical structure of IIT* ([arXiv 2002.07655](https://arxiv.org/abs/2002.07655)); Tull & Kleiner, IIT in process theories ([arXiv 2002.07654](https://arxiv.org/abs/2002.07654)) | A generalised IIT defined on any physical theory (classical, quantum) via symmetric monoidal categories: lets us ask which "theories of consciousness" admit a substrate-free, global component | B |
| IIT limits | Infinite family of substrates satisfying all IIT postulates with arbitrarily large Φ ([arXiv 2610.02219](https://arxiv.org/abs/2610.02219), not read in full) | Matches E17 (expander > brain-like): Φ is not bounded by brain-likeness | C (preprint) |
| Falsifiability constraints | Doerig et al. 2019 unfolding argument; Kleiner & Hoel 2021 substitution dilemma; Kleiner 2024 "structural turn" (*Conscious. Cogn.* 119:103653) | Formal test any field theory must pass: not falsified a priori by substitution, not trivial | B |
| Closure of the physical | Kleiner & Hartmann, *The closure of the physical is unscientific* ([arXiv 2110.03518](https://arxiv.org/abs/2110.03518)); Kleiner & Ludwig 2023, *If consciousness is dynamically relevant, AI isn't conscious* ([arXiv 2304.05077](https://arxiv.org/abs/2304.05077)) | The central formal fork: a field with effects must break physical closure somewhere ("dynamical relevance"); otherwise it is invisible by construction | B |
| Consciousness and collapse | Chalmers & McQueen 2021 ([arXiv 2105.02314](https://arxiv.org/abs/2105.02314)), IIT + CSL; Kent's critique | The only worked model where a consciousness quantity changes physical dynamics; simple versions refuted by the quantum Zeno effect; bounded by collapse experiments (Gran Sasso, see H15) | C |
| Structural / qualia spaces | Tsuchiya & Saigo 2021 (Yoneda), Tsuchiya, Phillips & Saigo 2022 (enriched categories, *Conscious. Cogn.* 101:103319); Lee-Youngzie, Tsuchiya, Robinson, Dietz & Monti 2026, sheaf model of global phenomenal consciousness (*Entropy* 28:615); Dietz & Robinson, statistical sheaf methods ([arXiv 2611.00361](https://arxiv.org/abs/2611.00361), not read in full) | A language where "one field, many filters" is a sheaf with restriction maps; and an open empirical question (do qualia similarity data satisfy enriched-category axioms?) that public data can answer | B (2022), C (2026 sheaf) |
| Observer-first physics | Müller, *Law without law* (Quantum 2020) and *Algorithmic idealism* ([arXiv 2412.02826](https://arxiv.org/abs/2412.02826)); Wiseman, Cavalcanti & Rieffel 2023, thoughtful Local Friendliness no-go (Quantum 7:1112) | Rigorous frameworks where the observer is primitive and physics is derived; LF gives an in-principle experiment where "observer" status matters | B (math), C (as consciousness theory) |
| Quantum free energy principle | Fields, Friston, Glazebrook & Levin, generic quantum FEP ([arXiv 2112.15242](https://arxiv.org/abs/2112.15242)); Fields et al. 2025, inner screens (*Neurosci. Conscious.* niaf009) | Boundaries (Markov blankets / holographic screens) as the formal object of a "filter" | C |
| Conscious agents | Hoffman, Prakash & Prentner 2023, *Fusions of consciousness* (*Entropy* 25:129): Markov kernels → decorated permutations → scattering | Claims spacetime as a projection of agent dynamics; no distinct prediction published; mapping auditable | C |
| Formalised analytic idealism | "Conscious Agents and Markov Blankets: Formal Tools for Structural Idealism" ([PhilArchive AUSCAA-4](https://philarchive.org/rec/AUSCAA-4); proofs unverified) | Claims dissociation = Markov-blanket boundary, fusion condition (BMIC) | C/unverified |
| Information decomposition / emergence | Mediano, Rosas et al. ΦID; Hoel 2025, causal emergence 2.0 ([arXiv 2503.13395](https://arxiv.org/abs/2503.13395)) | Measures for "something at the whole that is not in the parts" (already used in E17) | B |
| Contextuality | Dzhafarov & Kujala, contextuality-by-default; Leggett-Garg tests in perception (Zhan, Khrennikov & Zhu 2024, *Entropy* 26:950) | Whether report statistics need a non-classical probability space; most behavioural systems show none | B |
| Computational observers | Wolfram observer theory/ruliad (book 2026, announced) | No formal prediction yet | C |

Repositories: [wmayner/pyphi](https://github.com/wmayner/pyphi) (IIT 4.0; working commit fixed in E17), [Imperial-MIND-lab/integrated-info-decomp](https://github.com/Imperial-MIND-lab/integrated-info-decomp) (ΦID, `phyid`), [oizumi-lab GWTune](https://oizumi-lab.github.io/GWTune) and [PythonOT/POT](https://github.com/PythonOT/POT) (Gromov-Wasserstein, used in E7), CbD tools (Dzhafarov group, R/Mathematica; to be checked), giotto-tda / ripser (persistent homology). Venue to watch: Models of Consciousness (AMCS), MoC7 Copenhagen, 12-16 Oct 2026.

## 3. Formal programme (the problem to solve)
**F1. Undetectability lemma (proof task).** State the background-field model as: a global section *s* of a sheaf over the space of receivers (minds, detectors); each receiver sees only its restriction ρ_U(s) passed through a filter f_U that depends on that receiver's physical state. Assumptions: (A1) physical closure, (A2) the filter is a function of the receiver's physical state only, (A3) *s* is constant in time, (A4) *s* has no spatial or orientation structure. Claim to prove: under A1-A4 every observable joint distribution of receivers factorises into what physics alone predicts, so no experiment can detect *s*. Deliverable: written proof, plus a numerical sanity check on toy models. This turns note 11's "honest limit" into a theorem and makes the escape routes exhaustive.

**F2. Escape-route table.** Each assumption dropped gives one detectable class: ¬A3 time variation (tested: BG1 null, E18); ¬A4 cosmic structure (tested: BG2 null, E18); ¬A2 filter carries information beyond physical state (tested in part: E14, E19); ¬A1 dynamical relevance (not tested: F4). The table states which existing result bounds which route, and whether any route remains open for public data.

**F3. Additivity check (1 = 10).** Show formally that a sheaf/global-section model gives N-independence, whereas a cosheaf (sum over receivers) gives the local, additive model. This fixes the criterion in mathematics and separates E3/E9/E10 (cosheaf) from E18 (sheaf).

**F4. Dynamical-relevance bound (calculation task).** Take the Chalmers-McQueen / Kleiner type of model (collapse rate as a function of an integrated-information quantity). Using published CSL/Diósi-Penrose bounds and the E17 Φ values, compute which coupling constants are still allowed for brains versus lab systems. Same spirit as H11 (order-of-magnitude calculation, no new data). Output: allowed region or exclusion.

**F5. Substitution audit.** Apply the Kleiner-Hoel dilemma to the background-field model: if receivers with identical input/output have different filters, is the model falsified a priori or trivial? Written argument only.

**F6. Hoffman/structural-idealism audit.** Re-implement the Markov-chain → decorated-permutation map from Hoffman et al. 2023 on small chains and check whether it yields any quantity that is not a relabelling (a prediction). Check the stated proof of "P·D·A ⇒ Markov blanket" in the structural-idealism paper.

**E20 (empirical, preregistered).** Do human qualia similarity data satisfy the axioms of a [0,∞]-enriched category (Lawvere metric: triangle inequality, zero self-distance) and are they symmetric? This is the open empirical question behind the categorical approach (Tsuchiya, Phillips & Saigo) and the precondition for using that language in F1. Public data only. See [preregistro/E20-qualia-enriched-category.md](../preregistro/E20-qualia-enriched-category.md); hypothesis H22 in [07 Credence log](07-registro-de-credencias.md).

## 4. Cross-links (explicit, as required)
- **Line A:** F2 is built on E14, E18, E19 and note 11; F4 extends H15 (collapse bounds) and E17 (Φ). F3 re-reads E3/E9/E10 as tests of the additive model.
- **Line B (justified link):** E20 reuses the colour similarity data of E7, but tests the human data only (axioms of the structure), not human-model alignment. If E20 passes, E7's geometry can be stated as an enriched-category comparison; that is a methodological link, not evidence for Line A. Kleiner & Ludwig's dynamical-relevance argument bears on AI consciousness (H4) only through F4; any such use will be flagged.

## 5. Task plan and gates
| # | Task | Kind | Needs | Gate before running |
|---|---|---|---|---|
| T1 | F1 proof + toy-model check | Formal | Python, CPU | Go-ahead |
| T2 | F2 escape-route table | Formal + existing results | none | after T1 |
| T3 | F3 sheaf vs cosheaf | Formal | none | with T1 |
| T4 | E20 Lawvere/symmetry test | Empirical (public) | OSF zip of E7 data (files.osf.io, allowed); Morse (raw GitHub) | Go-ahead; preregistration already fixed |
| T5 | F4 collapse bound | Calculation | published bounds; E17 Φ values | Go-ahead |
| T6 | F5 substitution audit | Formal | none | after T1 |
| T7 | F6 Hoffman / structural-idealism audit | Formal + code | paper PDFs (MDPI/PhilArchive may need the desktop browser) | Go-ahead |
| T8 | Literature watch for this line | Sweep | daily/weekly sweeps | Ongoing |

Suggested order: T4 (cheap, data ready) and T1+T3 in parallel, then T2, T5, T6, T7.
Access note: arxiv.org and mdpi.com are not reachable from the cloud container; full texts are read through the desktop browser or search summaries ("not read in full" marked above).

## 5b. Parallel sub-line N: new mathematics (opened 2026-12-14, plan only)
F1-F6 work inside existing formalisms. If none of them can express a background field that is both real and detectable, the formalism itself is the gap. Sub-line N builds the missing structure, under the same rules (preregistered predictions, explicit kill criteria). It is judged by consistency and by new predictions, not by elegance.

**N0. Gap audit (what the reviewed formalisms lack).**
- g1: every framework (IIT, sheaf qualia, FEP, conscious agents) indexes the field by physical subsystems; none has a global object that is neither a physical hidden variable nor a sum over receivers.
- g2: no formal notion of a *filter* as a lossy map with its own information budget that depends jointly on the receiver and the field.
- g3: N-invariance (1 = 10) is never an axiom; it has to be imposed by hand.
- g4: all assume classical or quantum probability; a background field might live in a wider generalized probabilistic theory (GPT; Barrett 2007).
- g5: the first-person/third-person link is a correspondence, never a map with a computable kernel (what is lost).

**N1. Minimal axioms for a non-local background field (candidate set, to be tested for consistency).**
- Ax1 Globality: one object Ω, not indexed by space-time position.
- Ax2 N-invariance: the field's contribution to any receiver is unchanged when disjoint receivers are added or removed (a functor on the receiver category invariant under disjoint union).
- Ax3 Filtering: each receiver R receives f_R: Ω → E_R, a lossy morphism fixed jointly by R's physical state and Ω.
- Ax4 No-signalling: receivers cannot signal through Ω (otherwise bounded by E8/H8).
- Ax5 Non-triviality: at least one observable statistic is not computable from physics alone.
- Ax6 Empirical bounds: compatible with the nulls of E1, E3-P, E8, E18 (as numerical constraints).

Central question: are Ax1-Ax6 jointly consistent with physical closure? Either outcome is a result. A no-go theorem (Ax2 + Ax4 + Ax5 + closure are inconsistent) tells us exactly which axiom a real field must drop. A model (construction) gives a concrete, new prediction.

**N2. Structures to build or adapt.**
- Sheaf obstruction as signature: in Abramsky & Brandenburger (2011, *New J. Phys.* 13:113036) contextuality *is* the failure of a global section. A background field modelled as a global section therefore predicts **non-contextual** report statistics across receivers; a contextual signature would argue against this model. Link to the contextuality strand and to E8.
- Filter category: receivers as objects, filters as morphisms; information loss measured by the functorial characterization of entropy (Baez, Fritz & Leinster 2011, *Entropy* 13:1945), which makes "how much the filter removes" unique up to a constant.
- Enrichment base chosen by data: Lawvere [0,∞] or another quantale, depending on E20.
- GPT extension: a state space wider than quantum with a shared, N-invariant component; check whether it violates known bounds (Tsirelson, information causality).

**N3. Validation and falsification.**
- v1 Formal consistency: axioms and the key lemma (F1 or a no-go) checked in a proof assistant (Lean 4 + Mathlib, which has categories and sheaves). Dependency to check: Mathlib's build cache host must be reachable from the environment.
- v2 Toy models: numerical simulation of receivers and filters; the theorem must match the simulation.
- v3 New prediction: any construction must give at least one prediction that differs from both physics and the local/additive model, with sign and rough magnitude, preregistered before data.
- v4 Must pass the substitution dilemma (F5).
- Kill criteria: no consistent model after N1-N2 → record the no-go as the result and reframe Line A around the dropped axiom; a model whose only predictions are already excluded by E1/E3-P/E8/E18 → discarded.

| # | Task | Kind | Gate |
|---|---|---|---|
| N-T1 | N0 gap audit, written | Formal | Go-ahead |
| N-T2 | N1 axioms: consistency or no-go (paper proof) | Formal | after N-T1 |
| N-T3 | N2 sheaf/contextuality and filter-category constructions | Formal + toy code | after N-T2 |
| N-T4 | Lean formalisation of the core lemma | Proof assistant | after N-T2; check Mathlib cache access |
| N-T5 | Derive and preregister any new prediction (new E/H number) | Preregistration | only if N-T2/N-T3 give one |

## 7. Results (first block, 2026-12-14)
**E20 (H22 met).** Human dissimilarities satisfy the Lawvere-metric triangle inequality within noise (colour: 34 significant violations in 778,596 triples; Morse: 3.0 %) and Morse is asymmetric (R 0.019 vs null 0.0022, p < 0.0005; optimistic, see deviations). Enriched, non-symmetric categories are an adequate language; self-distances carry a noise floor (colour identity ratings mean 0.6/7). [results/E20](../results/E20/README.md).

**Lean (machine-checked, [formal/](../formal/README.md); see its "Scope and limits": most statements are short algebraic or definitional facts that fix the model, not deep results).**
- F1: under closure (filter depends only on physical state) the output law is independent of the field law; a constant field is observationally a re-parameterised physics. This states note 11's "honest limit" formally (it follows directly from the definition of A2).
- Masking: a field added to uniform noise is invisible in outputs, for one receiver and jointly for two. Output-only tests are blind to it by construction.
- GCP mechanics: the XOR mask cancels a raw-bit bias exactly in the mean; it survives only in the variance (1/4 − e² per bit). Hence, for exactly alternating masks (PEAR/Orion) and independent bits, E18's BG1 statistic has zero expectation for a shared bias field (`bg1_blind` with the mask identities), and the remaining channel is the cross-egg covariance of squared deviations, (2m)²·Var(e²) (`variance_channel`). Mindsong's 560-bit mask is not balanced within a trial, so this does not hold for those eggs.
- F3: N-invariance (background) and additivity (local) are incompatible except with zero coupling (`F3_nogo`): the criterion 1 = 10 is now a formal dividing line between E18-type and E3/E9/E10-type tests.
- N1: an explicit model has zero mean-channel covariance (compatible with E18) and a strictly positive variance channel; Ax2/Ax4/Ax6 hold in it by construction but are not stated in Lean. It yields a **new, preregistered prediction: E21**, without a fixed scale (E21 can bound it, not refute it) ([preregistro/E21-variance-channel-gcp.md](../preregistro/E21-variance-channel-gcp.md), not run).
- Rough sensitivity (exploratory, from E18's CI): the mean channel of an unmasked REG would detect a shared bias near e ≈ 10⁻⁴; through the XOR mask, the variance channel only reaches e ≈ 0.04. E1/E18 were roughly 400× less sensitive to a bias-type field than a naive reading suggests.

**Second block (2026-12-14): F4, F5, F6, E21 identifiability.**
- **F4 (Lean `F4_consistent_iff`, `F4_monotone_nogo`).** For collapse at rate λ·Φ, dynamical relevance in a brain (λΦ_b ≥ Γ ≈ 10 s⁻¹) is compatible with a tested system's bound B iff Γ·Φ_s ≤ B·Φ_b (exact). With any monotone rate, one system with Φ_s ≥ Φ_b kept in superposition with B < Γ refutes the model. E17 and arXiv 2610.02219 show Φ_s ≥ Φ_b is easy to reach in simple lattices/expanders, so the decisive experiment is a high-Φ substrate (grid-like quantum processor) holding a superposition for > 100 ms. Today's coherence times (≲ 1 ms) give decoherence rates of 10³-10⁴ s⁻¹, so a 10 s⁻¹ consciousness-collapse is invisible: **not excluded, not testable with current hardware** (margin ≈ 10²-10³). Published CSL bounds (λ ≲ 10⁻⁸ s⁻¹ at r_C = 10⁻⁷ m, LISA Pathfinder; stronger from X-ray and cantilevers) constrain mass-density collapse, not Φ-indexed collapse.
- **F5 (substitution, written argument).** In this model the prediction depends on the receiver's physical state through the filter, not on its input/output. Under the Kleiner-Hoel dilemma that makes report-based tests (E14, E19) a priori unable to decide: two receivers with identical reports can differ in filter state. Detector-based tests (E18, E21) escape the dilemma because their observable is physical, not an inferred experience. Consequence for planning: field tests should be detector-based; report-based tests only bound the filter auxiliary.
- **E21 (null).** 1,000 fresh GCP 1 days, p 0.77; fast (< 300 s) shared raw-bit bias bounded at e ≤ 0.029 assuming CV(e²) = 1. Not covered: slow variance modulation; Mindsong eggs' mean channel (not blind). [results/E21](../results/E21/README.md)
- **F6 (Lean `F6_support_invariance`, `F6_example`; paper read in full).** Our reconstruction of the map from Markov chains to decorated permutations in Hoffman, Prakash & Prentner 2023 (Def. 2-3, read in full) depends only on which transitions are possible, as the definition in the text does (communicating classes, recurrence). Kernels with the same support but different stationary laws get the same permutation. All quantitative dynamics is discarded; masses, rates and amplitudes cannot come from it (the paper adds helicities/masses as external data). It is a combinatorial invariant of a directed graph, not a derivation of physics: no prediction. The structural-idealism proof (P·D·A ⇒ Markov blanket) is still unchecked (PhilArchive text not yet read).

**N0 gap audit (done).** g1-g5 confirmed against the formal core: the Lean model needed exactly the objects that no reviewed framework provides (a global field state, filters as maps from (physical state, field) to output, N-invariance as an axiom, receivers' access to their own physical state). g4 (non-classical probability) not needed for the first result.

**F2 escape-route table (updated).**
| Dropped assumption | Detectable class | Status |
|---|---|---|
| A3 constant | time-varying field, mean channel | E18 BG1 null, but blind to bias fields behind XOR (proved) |
| A3 constant, bias type | time-varying field, variance channel | E21 null for fast (< 300 s) variation: e ≤ 0.029 (CV 1); slow variation open |
| A4 unstructured | sidereal/cosmic structure | E18 BG2 null (mean channel only) |
| A2 filter = physics | filter carries field information | E14, E19 (partial; mechanism-specific) |
| A1 closure | dynamical relevance | F4 (calculation, pending) |
| Noise not uniform / access to physical state | masking broken | requires raw-bit or device-state data (not public for GCP) |

## 8. Tasks opened 2026-12-15 (issues #70, #74)
This document is now the formal core of the lead programme "geometry of experience" ([01](01-plan-de-accion.md#active-lines-2026-12-15)). New tasks, each with a kill criterion:

**F7. Identifiability map for background-field models (issue #70 item 1).** For each model class in [11](11-background-field.md) and F2 (constant, time-varying mean, bias type behind a mask, structured, filter-only), state which observables identify it: mean, variance, higher moments, cross-detector covariance, pair profile. Prove in Lean, extending `e21_degenerate`/`e21_identified`, which classes are structurally unidentifiable from each observable family. Purpose: say in advance what no RNG-network experiment can decide, so that channel-by-channel nulls are not over-read. Kill criterion: a complete classification for the model classes in docs/11 (done or shown impossible).

**F8. No-signalling bound with fixed marginals (issue #70 item 4).** For any classical common-cause model with binary outcomes, derive the maximum of each correlator and of CHSH compatible with the observed marginals (local polytope intersected with the marginal constraints; linear programme, plus the Fréchet-Hoeffding bounds for single correlators as the analytic route). Prove the analytic part in Lean; publish the bound as a reusable result. Kill criterion: bound derived and checked against E8-A data (S = −0.38 must lie inside it; any point outside would be an error in data or in the bound).

**F9 (formal part of E23).** Lean: ℓ¹ and ℓ^∞ products, and Minkowski combinations (1 ≤ r ≤ ∞), of Lawvere metrics are Lawvere metrics; decomposable and combinable dissimilarities restrict to their components. Fixes what [E23](../preregistro/E23-qualia-geometry-composition.md) may conclude.

Empirical companions: E23/H25 (composition), E26/H28 (variance-channel replication). Introspection channel (E29/H31) is Line B and is formalised in its own preregistration.

## 9. Results of the background-field line (2026-12-16): F7, F8, E26
**F7 (done; Lean `F7_*`, 26 theorems audited).** Identifiability map. Columns are observable families of an RNG network; "—" = structurally unidentifiable (no experiment on that family can decide, whatever the sample size).

| Model class (docs/11, F2) | Mean | Variance | Higher moments | Cross-detector covariance of means (E18 BG1) | Cross-detector covariance of variances (E21/E26) | Pair profile (field vs shared physics) |
|---|---|---|---|---|---|---|
| Constant field (A3+A4) | — | — | — | — | — | — (`F1_constant_field_is_physics`: a re-parameterised physics) |
| Filter-only under closure (A2) | — | — | — | — | — | — (`F1_closure_invisible`) |
| Field added to uniform noise (one-time pad) | — | — | — | — | — | — (`F7_masked_unidentifiable`, all families) |
| Bias field behind exact alternating XOR (PEAR, Orion) | — (`trial_mean`) | only e², not its sign | only e² (`F7_pair_law`, `F7_sign_blind`) | — (`bg1_blind`) | detects Var(e²) varying faster than the lag window; slow part — (`F7_slow_blind`) | needed for a field reading (`e21_identified`) |
| Time-varying mean, unmasked (or Mindsong) | detects | — | — | detects | — | needed (`e21_identified`) |
| Structured (sidereal/cosmic) | as the channel it acts through, plus harmonics | | | E18 BG2 | | needed |

Consequences: (1) E1/E18/E21/E26 nulls never touch the first three rows; no RNG-network experiment can. (2) For bias fields behind XOR only Var(e²) on fast time scales is reachable; a slow or constant e² is undecidable from GCP outputs. (3) Any detection, in any class, is a field only with a flat pair profile and a non-flat physical alternative excluded. Kill criterion met (complete for the docs/11 classes).

**F8 (done).** Any common-cause model with ±1 outcomes obeys −1 + |α+β| ≤ E_ab ≤ 1 − |α−β| (Lean, attained) and S ∈ [−2, 2] ∩ (sum of the four bounds) (Lean); the exact LP bound equals the capped sum (numerical, 3,000 random marginal sets). E8-A: local bound with its marginals S ∈ [−2.00, 1.46]; observed S = −0.38 inside. [results/F8](../results/F8/README.md).

## 6. Status log
- 2026-12-16: background-field line run: F7 classification (Lean), F8 bound (Lean + LP; E8-A inside), E26 (see §9).
- 2026-12-15: lead programme (issue #74); F7, F8, F9 opened with E23 and E26 preregistered (not run).
- 2026-12-14: line opened; literature map, formal programme and E20 preregistration fixed. Nothing executed.
- 2026-12-14: adversarial review (second model) applied: wording of Lean claims downgraded to their exact scope, E21 scope (fast variation, PEAR/Orion), E20 deviations declared, H22 → 60-70 %.
- 2026-12-14: second block: E21 null (e ≤ 0.029), F4 exact criterion and monotone no-go (Lean), F5 written, F6 Hoffman map audited (Lean), H22 revised to 70-80 % after issue #65.
- 2026-12-14: go-ahead; E20 run (H22 met), F1/F3/N1 proved in Lean 4 + Mathlib (formal/), N0 audit and F2 table done, E21/H23 preregistered (not run).
- 2026-12-14: parallel sub-line N (new mathematics) added: gap audit, minimal axioms Ax1-Ax6, structures, validation and kill criteria, tasks N-T1…N-T5. Nothing executed.
