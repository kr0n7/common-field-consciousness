# E20 results: qualia similarity data as an enriched category (H22)

Preregistration: [preregistro/E20-qualia-enriched-category.md](../../preregistro/E20-qualia-enriched-category.md), fixed 2026-12-14 before any statistic was computed (merged in PR #61; SHA-256 of the file `a806401846fe11a8bd65698ae9bf7f4ca0c8f9ca5ce72a3c905bc1a5798bccca`). Code: [code/E20/e20.py](../../code/E20/e20.py). Raw output: [e20_results.json](e20_results.json). Seed 20261214, 2,000 resamples.

## Verdict
**H22 met.** Human dissimilarities behave as a Lawvere metric (triangle inequality within noise) in colour and Morse, and the Morse data are clearly asymmetric. The enriched, non-symmetric category language is adequate for these qualia spaces; F1 can be stated in Lawvere-enriched terms.

| Dataset | Triples | Significant triangle violations | Median v | H22a | Asymmetry R (null mean) | p |
|---|---|---|---|---|---|---|
| D1 colour (426 participants, 93 colours) | 778,596 | 34 (0.004 %) | −4.60 (scale 0-7) | pass | not evaluable | — |
| D2 Morse (Rothkopf, 36 signals, asymmetric original) | 42,840 | 1,289 (3.0 %) | −1.80 | pass | 0.0189 (0.0022) | < 0.0005 (permutation floor) |
| D3 consonants | — | not evaluable as preregistered | | | | |

log10 BF10 for median v < 0 (exploratory sign test): 229,578 (D1) and 8,289 (D2): overwhelming, as expected from the triple counts.

## Deviations (declared)
1. **D1 has no order information.** Each participant's matrix stores one rating per pair, copied to both cells (checked: 66,712 of 66,712 pairs identical). As preregistered, H22b is not evaluable on D1 and only H22a was run there.
2. **D2 source.** The preregistration named `smacof::morse`; that object is the symmetrised version. The asymmetric original is `smacof::morse2` (same package, documented as Rothkopf's original), stored as 1 − P("same"). c = 1 − value; the preregistered transform d = −ln(c_ij / c_ii) was applied unchanged. No identity violations (no c_ij > c_ii).
3. **D3 not evaluable.** `clue::Phonemes` is a symmetric similarity with zero diagonal, not the raw Miller-Nicely confusion counts, so the preregistered transform cannot be applied and no noise model exists. A descriptive triangle check on E7's transform (1 − s / max) is reported in the JSON as exploratory only (1.2 % of triples with v > 0).
4. **Noise model for D2.** The preregistration says multinomial rows; the code draws independent binomials per cell with n = 598 as prescribed. Each Morse pair was in fact judged by far fewer subjects (~150), so the bootstrap is too narrow: conservative for the triangle test (fewer flagged violations would survive a wider noise model), anti-conservative for the asymmetry null. The asymmetry p is therefore optimistic.
5. **Transform and asymmetry.** d = −ln(c_ij / c_ii) adds (ln c_jj − ln c_ii)/2 to the antisymmetric part even for symmetric confusions. The null keeps the observed diagonal, which absorbs part of this, but not all of R is stimulus-order asymmetry.
6. **Order check.** The published code now checks all 426 colour files (initially the first 50); same result: no order information.
7. In D1 bootstrap resamples, pairs left without ratings are filled with the observed group mean (affects few cells; no pair is missing in the observed matrix).

## Additional observation (exploratory)
- Colour self-comparisons are not at zero: 1,448 identity trials, mean 0.60 on the 0-7 scale, 40 % non-zero (40 ratings of 7, likely lapses). The identity axiom d(x,x) = 0 holds only after treating self-ratings as noise; any formal model should carry a noise floor rather than exact zero self-distance.
- In Morse, P("same") for identical signals is below 1 (0.84-0.92), which the normalised transform absorbs.

## Credence
H22: 50-65 % → 85-90 % → 70-80 % → **60-70 %** (revised after external review, issue #65). Reasons: (1) on a bounded 0-7 scale the triangle inequality is hard to violate (median slack −4.6), so the colour test has low severity; the informative test is Morse, with the unbounded −ln transform, which passes at 3.0 % significant violations against a 5 % cutoff; (2) one dataset per domain; (3) the D2 noise model is too narrow and the transform leaks diagonal differences into the asymmetry statistic (adversarial review); (4) the result supports the adequacy of the enriched-category language for these data, not a claim about what qualia are.
