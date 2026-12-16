# Preregistration E26: replication of the E21 variance-channel test on independent data (H28)

- **Status:** preregistered 2026-12-15 (no data downloaded then). **Run 2026-12-16: null** (p 0.42), see [results/E26](../results/E26/README.md).
- **Line:** A (common field), background-field and identifiability sub-line (issue #70 item 5). Formal basis: `variance_channel` and `e21_*` theorems in `formal/CFC/Basic.lean`.

## 1. Question and hypothesis
E21 found no zero-lag co-modulation of variance across distant GCP 1 eggs (p 0.77; fast shared bias e ≤ 0.029). Rule 12 asks for a second independent null before the line closes.
- **H28:** a shared bias-type background field acting on REG noise leaves a zero-lag co-modulation of variance across distant devices (same as H23, on independent data).
- Prior credence (AI): 0.5-2 % (H23's current value).

## 2. Data (in order of preference; the first available is used)
1. **Independent network (preferred):** per-device raw trial data from GCP 2.0. Checked 2026-12-15: not publicly released (only per-second network coherence; see E18). Not available.
2. **Disjoint GCP 1 days:** 1,000 days drawn with seed 20261215 from all GCP 1 days 1999-2026 **excluding** the 1,000 days used in E21 and the event days of E1, using the E21 download code. This is independent in time, not in network: a null here closes the test for GCP 1 only, not for REG networks in general. Declared now.
3. Any other public multi-device REG/QRNG archive with per-device raw counts at ≤ 1 s resolution and ≥ 20 devices, found before item 2 is downloaded, replaces item 2 (search logged in `results/E26/search.md`).

## 3. Analysis
Frozen E21 pipeline (`code/E21/variance_channel.py`), same statistic (zero-lag minus mean lagged cross-egg covariance of squared standardised deviations), same α = 0.05 one-sided, same two-route check (`check_routes.py`, relative error < 10⁻⁸) before the test step. Same identifiability rule (E21 amendment 1): a pass is a detection, a field reading needs a flat pair profile.

## 4. Decision rules
- **Pass:** p < 0.05 and both routes agree; then the pair-profile regression of E21 amendment 1 decides between field and shared physical modulation.
- **Null:** p ≥ 0.05; report the bound on e with the E21 formula.
- **Closing (rule 12):** E21 null + E26 null on data option 2 closes the variance-channel route **for GCP 1**; with option 1 or 3 it closes it for public REG networks. H23/H28 then fall to ≤ 0.5 %.

## 5. Stopping rule and reopening
- **Reopens:** GCP 2 raw data released, or pre-XOR raw bits from any network become public.

## 6. Cost
CPU, ~1 day (download dominated), same as E21.
