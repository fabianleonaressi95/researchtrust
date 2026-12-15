# Architecture (initial proposal)

## Components

1. **Evidence Registry** — structured records connecting claims to sources, artifacts, tests, and status.
2. **Reproducibility Runner** — records commands, environment metadata, exit codes, and output digests. Execution of untrusted code requires a separate sandboxing design and is out of scope for the first prototype.
3. **Provenance Tracker** — records repository revisions and declared AI/human contributions when supplied; it must not infer missing provenance.
4. **Audit Engine** — validates record structure, checks referenced artifacts and declared test outcomes, and reports inconsistencies.
5. **Report Generator** — produces machine-readable and human-readable summaries, including limitations and failed checks.

## Trust boundaries

- A record is a claim by its submitter until independently reviewed.
- A digest establishes byte identity, not scientific correctness.
- A test pass establishes only that the recorded test passed in the recorded environment.
- AI provenance is incomplete unless the workflow captures it reliably.
- Human review and domain expertise remain necessary for semantic judgments.