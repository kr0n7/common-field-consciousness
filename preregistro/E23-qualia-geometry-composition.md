# Preregistration E23: do qualia geometries compose across domains? (H25)

- **Status:** preregistered 2026-12-15, **not run**. No compound-stimulus dataset has been downloaded or analysed.
- **Line:** lead programme "geometry of experience" ([01 Action plan](../docs/01-plan-de-accion.md#active-lines-2026-12-15), issue #74; issue #70 item 2). Formal home: [12 Mathematical foundations](../docs/12-mathematical-foundations.md). Not a test of any common field.
- **Builds on:** E20 (H22: colour and Morse similarity data satisfy the Lawvere triangle inequality within noise; Morse asymmetric).

## 1. Question
E20 found Lawvere-metric adequacy domain by domain. If qualia spaces are objects of one enriched category, the geometry of a compound experience (a coloured odour, a sound with a touch) should be obtainable from the component geometries by a fixed composition: the Lawvere tensor (sum of distances, Minkowski r = 1), the categorical product (max, r = ∞), or a Minkowski r in between. If compounds cannot be predicted from their parts, each domain is an island and "a shared geometry of experience" has no compositional content.

## 2. Hypothesis
- **H25:** in compound stimuli built from two components (A × B), dissimilarity is (a) **decomposable**: the distance between items that differ only in A does not depend on the shared value of B, and vice versa; and (b) **combinable**: for items differing in both, d((a,b),(a',b')) = (d_A^r + d_B^r)^(1/r) with one r ∈ [1, ∞] per domain pair, within noise.
- Prior credence (AI): 35-50 %. Reason: classic work on separable dimensions (city-block, r ≈ 1) supports it within modalities; cross-modal correspondences (e.g. pitch-brightness) predict interaction terms that violate (a).

## 3. Data (gate, fixed before search)
A dataset qualifies if it is public, has a full factorial A × B design with ≥ 3 levels per component, and gives pairwise dissimilarity (ratings, triplets or confusions) for compound items, with trial- or participant-level data for a noise model. Search order, logged in `results/E23/search.md` before any download: (1) OSF and figshare searches "similarity ratings" × ("crossmodal" | "audiovisual" | "visuo-tactile" | "integral separable" | "factorial"); (2) the Confidence Database is **not** eligible (no similarity); (3) R packages on CRAN mirrors (`smacof`, `psych`) for classic factorial confusion matrices.
- **Required:** two domain pairs, at least one cross-modal. Within-modality pairs (e.g. colour × shape) count only as the second pair.
- **If fewer than two qualifying pairs exist:** the empirical test runs on the human compound data of E24 phase B (Section 8 of [E24](E24-novel-artificial-stimuli.md)) when collected, and E23 waits. This is declared now; it does not change the analysis.

## 4. Analysis
1. Dissimilarity per pair as in E20 Section 3 (ratings: d = r_max − r; confusions: Shepard −ln transform). Noise model: bootstrap over participants (ratings) or multinomial rows (confusions), 2,000 resamples, seed 20261215.
2. **Decomposability (H25a):** for every pair of A-levels (a, a') and every pair of B-levels (b, b'), δ = d((a,b),(a',b)) − d((a,b'),(a',b')). Test: share of δ whose bootstrap 95 % CI excludes 0. Passes if ≤ 10 % of contrasts per component **and** the max-statistic permutation test (2,000 permutations of B labels within A-pairs) gives p ≥ 0.05.
3. **Combination (H25b):** d_A, d_B estimated from single-component pairs averaged over the shared level. Fit r on a log grid in [1, 64] (64 stands for ∞) by least squares on double-difference pairs; 5-fold cross-validation over item pairs. Passes if cross-validated R² ≥ 0.6 **and** R² of the best r is not exceeded by more than 0.1 by a free interaction model (d_A + d_B + γ·d_A·d_B).
4. Report r with a bootstrap CI: r ≈ 1 means the Lawvere tensor, r ≥ 16 the categorical product.

## 5. Decision rules (α = 0.05)
- **H25 supported:** (a) and (b) pass in both domain pairs.
- **H25 refuted:** (a) or (b) fails in both pairs (this is issue #74's failure criterion: then the description is revised down in the open and H22's scope is restated domain by domain).
- Mixed: reported per pair; no change to H22.
- Symmetric reach (rule 8): success shows compositional structure for these pairs and this composition family; failure cuts only the claim that one enriched category with a fixed tensor covers both domains.

## 6. Formal part (Lean, rule 10)
Before data: prove in `formal/CFC/` that (i) the ℓ¹ and ℓ^∞ products of two Lawvere metrics are Lawvere metrics; (ii) for 1 ≤ r ≤ ∞ the Minkowski combination of Lawvere metrics satisfies the triangle inequality; (iii) a decomposable and combinable dissimilarity on A × B restricts to the component metrics. These fix what H25b may and may not conclude.

## 7. Identifiability (rule 9)
A pass of (b) with r fitted cannot tell "experience composes" from "the rating strategy is a weighted sum". The cross-modal pair is chosen because rating strategies have no shared physical scale there; the within-modality pair is a control. A result driven by one participant subgroup is checked by leave-one-group-out.

## 8. Stopping rule (rule 12)
- **Closes:** H25 refuted.
- **Reopens (if parked for lack of data):** a public factorial cross-modal similarity dataset, or E24 phase B data.

## 9. Credence and cost
H25 35-50 %. CPU minutes. Deviations logged in `results/E23/README.md` before results.
