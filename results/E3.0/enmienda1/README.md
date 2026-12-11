# E3.0 · Amended criterion C (amendment 1): control of the shared artifact

Amendment: [preregistration, amendment 1](../../../preregistro/E3.0-validacion-ubm.md) (post hoc, fixed before running the controls). Code: `code/E3.0/aec_control.py`, positive control `code/E3.0/test_control.py`.

## Result: amended criterion C **NOT MET**

| Interaction, alpha | real z | pseudo z | p pseudo | p shift |
|---|---|---|---|---|
| Raw AEC (no control) | 0.479 | 0.000 | <0.001 | <0.001 |
| (a) Partial AEC (without ears of both) | -0.003 | 0.001 | 0.92 | 0.58 |
| (b) partial, 14 of 32 excluded with \|r ears\| > 0.3 | -0.005 | 0.001 | 0.93 | 0.81 |
| (c) partial + 50 Hz covariate | -0.003 | 0.000 | 0.88 | 0.58 |

- The broadband correlation between the ears of the two members is high in real dyads (median \|r\| 0.39) and null in pseudo dyads (0.04). It is a common acquisition source, synchronised by the timestamp.
- Removing it makes the whole effect in interaction disappear, both in person and online.
- At rest a small difference remains (z 0.035, p_pseudo < 0.001, p_shift 0.010).
- Specificity: interaction − rest = -0.039 (p 0.99). What remains is not social.
- **Positive control** (`control_positivo.txt`): with known alpha coupling injected only into C3/C4 of pseudo-dyads, partial AEC preserves it (800 µV: raw 0.85, partial 0.95; 200 µV: 0.18 and 0.29). The control does not erase a real coupling limited to C3/C4.
- Limit: if real brain activity also reached the ears, the control would remove it together with the artifact. With 4 channels this cannot be separated.

## Consequence for E3
- In the Enophones data there is no detectable alpha synchrony between brains beyond the common artifact.
- Requirements for E3:
  - Record with one reference channel per person and use partial AEC as the primary analysis.
  - Use independent devices, with no shared receiver, host or power supply.
  - Run a test session with a dummy head or saline solution to measure the artifact floor.
- The pipeline is technically ready (control validated with known ground truth). Criterion C is not met with these data.
