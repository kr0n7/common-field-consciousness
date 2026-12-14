# Preregistration E20: do human qualia similarity data form an enriched category? (H22)

Line A, mathematical-foundations sub-line. Rationale: [docs/12-mathematical-foundations.md](../docs/12-mathematical-foundations.md). Fixed in full on 2026-12-14, **before** any of the statistics below are computed. Not yet run: execution waits for the go-ahead.

- **Status:** fixed 2026-12-14. SHA-256 of this file will be published with the results.
- **Data already seen:** all three datasets were used in E7 (colour) and E7 amendment 2 (Morse, consonants), but only as **symmetrised group averages** for RSA and Gromov-Wasserstein alignment. No ordered-pair (asymmetry) statistic and no triangle-inequality statistic has been computed on any of them. Declared.

## 1. Question and hypotheses
The categorical approach to qualia (Tsuchiya & Saigo 2021; Tsuchiya, Phillips & Saigo 2022) models a qualia space as a category enriched over [0,∞] (a Lawvere metric space): d(x,x) = 0 and d(x,z) ≤ d(x,y) + d(y,z), with **no** symmetry required. Whether real similarity data satisfy these axioms is an open empirical question, and it decides which formal language the background-field model (task F1) can use.

- **H22a (triangle, primary):** within measurement noise, dissimilarities satisfy the triangle inequality (Lawvere axiom).
- **H22b (asymmetry, secondary):** in at least one dataset, d(x,y) ≠ d(y,x) beyond noise (so a symmetric metric is the wrong model and the enriched, non-symmetric one is needed).
- H22 = H22a and H22b.

## 2. Data (public, no new collection)
- **D1 colour:** Kawakita et al. colour similarity, OSF project 9xwr2 (zip `files.osf.io/v1/resources/9xwr2/providers/osfstorage/?zip=`), 93 colours, one CSV matrix per participant with ordered presentation. If the per-participant matrices turn out to store only one order per pair (no ordered information), H22b is declared **not evaluable on D1** and only H22a is run on D1.
- **D2 Morse:** Rothkopf (1957) 36 × 36 same/different confusion matrix (as distributed in the R package `smacof`, raw GitHub `cran/smacof`).
- **D3 consonants:** Miller & Nicely (1955) consonant confusion matrices (R package `clue` / `smacof`, raw GitHub). Use the pooled matrix if several noise conditions are present; per-condition analysis is exploratory.

## 3. From data to dissimilarities (fixed rules)
- **D1:** per participant, rating r on the scale documented in the dataset. If the scale is similarity, d = r_max − r; if dissimilarity, d = r − r_min. Group matrix = mean over participants who rated that ordered pair.
- **D2, D3 (confusions):** with c_ij = proportion of "same"/confusion responses to stimulus i followed (or answered) by j, d(i,j) = −ln(c_ij / c_ii) (Shepard-type, gives d(i,i) = 0 and preserves order). c_ij = 0 is replaced by 0.5/n (n = responses per row; if n is not given, n = 100 for D3 and 598 for D2 as in the original reports). Pairs with d < 0 (c_ij > c_ii) are counted and reported as **identity-axiom violations**, set to 0 for the triangle test.

## 4. Statistics
- **Noise model:** D1, bootstrap over participants (2,000 resamples). D2/D3, parametric bootstrap from multinomial rows with the n above (2,000 resamples). Seed 20261214.
- **H22a:** for every ordered triple (i,j,k) of distinct items, v = d(i,k) − d(i,j) − d(j,k). A triple is a significant violation if the bootstrap 2.5 % quantile of v is > 0. Pass per dataset = significant violations ≤ 5 % of triples **and** median v < 0. H22a passes if it passes in all evaluable datasets.
- **H22b:** antisymmetric part A = (D − Dᵀ)/2, symmetric part S = (D + Dᵀ)/2; statistic R = ‖A‖² / ‖S‖² (off-diagonal). Null: D1, random swap of presentation order per participant and pair (2,000 permutations); D2/D3, multinomial resampling of a symmetrised matrix (2,000). One-sided p; Holm over the evaluable datasets. H22b passes if at least one dataset has Holm p < 0.05.
- Bayes factor (exploratory): BF10 for median v < 0 per dataset via a sign test on triples with Jeffreys prior.

## 5. Decision
- H22 passes → Lawvere-enriched (non-symmetric) categories are an adequate language for qualia spaces; task F1 uses Lawvere-enriched presheaves/sheaves.
- H22a fails (systematic triangle violations) → [0,∞] with + is the wrong enrichment; record which triples violate and test the alternative quantale ([0,1] with max, ultrametric) as exploratory. The categorical qualia literature's core assumption is then empirically wrong for that domain.
- H22b fails everywhere → a symmetric metric suffices; the enriched formalism is allowed but not required.
- Not a test of any common field. Its role is to fix the formal language before F1.

## 6. Credence before the test
H22a 60-75 %, H22b 75-85 %, H22 50-65 %.

## 7. Deviations
Any deviation will be logged in results/E20/README.md with reason and date before results are reported.
