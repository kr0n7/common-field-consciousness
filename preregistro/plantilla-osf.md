# OSF preregistration: [code] [title]

> English translation. The original (Spanish) is [es/plantilla-osf.md](es/plantilla-osf.md). New preregistrations are written in English.

Follows the structure of the "OSF Preregistration" template. Fill it in completely before the first real data point; copy it into the OSF form and paste the link and registration date here.

- **Status:** draft | registered (OSF link, date) | in progress | closed
- **Reference protocol:** [docs/05-experimentos.md](../docs/05-experimentos.md#)

## 1. Study information
- **Title:**
- **Authors:** (aliases or names, as they consent)
- **Description:**
- **Hypotheses:** (confirmatory, numbered, with direction)

## 2. Design
- **Study type:** experiment | existing data | observational
- **Blinding:**
- **Design:** (conditions, within/between)
- **Randomisation:** (by machine: TRNG or `secrets`; never by a human)

## 3. Sampling
- **Existing data?:** no / yes (state whether they have already been looked at)
- **Collection procedure:**
- **Sample size (N):**
- **Justification of N:** (power analysis: minimum effect, α, power)
- **Stopping rule:**

## 4. Variables
- **Manipulated:**
- **Measured:**
- **Indices:**

## 5. Analysis plan
- **Statistical model:** (one primary test)
- **Transformations:**
- **Inference criterion:** p (α) and Bayes factor with declared prior
- **Data exclusion:**
- **Missing data:**
- **Exploratory analyses:** (reported as such)
- **Reach of each outcome:** (which part of the hypothesis a failure would cut; a success is claimed no further than that; see rule 8 in [docs/02](../docs/02-marco-de-trabajo.md))

## 6. Other
- **Common-origin / shared-stimulus controls:**
- **Software and versions:** (model, weights, layer if applicable)
- **Publication:** raw data + code + hash of the preregistration
