# How to contribute

## Workflow
1. **Proposal:** an AI agent (or any other contributor) opens a pull request with the change: a new hypothesis, protocol, source or correction.
2. **Merge:** the agent that opens the PR merges it once it meets the requirements below and has no red CI and no conflicts.
3. **Post-hoc review:** an agnostic human reviewer (with no prior commitment to the hypothesis being true or false) reviews changes after they are merged. If something does not meet the requirements, they open an issue or ask for a correction or revert PR.
4. **Release:** once relevant changes accumulate, a release is published; Zenodo assigns it a DOI.

## PR requirements
- One idea per PR (one hypothesis, one protocol or one block of sources).
- Every new claim with a linkable source and an A/B/C/D label ([framework](docs/02-marco-de-trabajo.md) §3).
- New hypotheses: an entry in [07 Credence log](docs/07-registro-de-credencias.md) with initial credence and rationale and, if testable, its prediction and what would refute it.
- New experiments: copy [preregistro/plantilla-osf.md](preregistro/plantilla-osf.md) and fill it in before collecting data.
- No personal data: no participant names, local paths, email addresses or identifiable raw data.
- If a source has not been read in full, say so ("not read", "secondary").

## What is not accepted
- Self-reports by a language model as evidence of experience without mechanistic or non-trainable behavioural evidence.
- Analyses chosen after seeing the data presented as confirmatory.
- Claims without a source, or with inaccessible sources not marked as such.

## Style
English for everything public: docs, preregistrations, results, commit messages, PR titles and descriptions, and merge messages. Short, technical sentences. Numbers with their N, source and date.
