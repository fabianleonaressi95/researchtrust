# ResearchTrust

**An open verification toolkit for reproducible and auditable AI-assisted research software.**

ResearchTrust helps research teams record evidence, reproduce computational results, and inspect the provenance and limits of AI-assisted scientific work.

It is an **auditability toolkit**, not an automated judge of scientific truth. A passing software check does not prove a theorem, validate a scientific interpretation, or establish experimental truth.

## Goals

- Link scientific claims to sources, code, tests, and versioned evidence.
- Distinguish exact proofs and certificates from numerical checks, conditional results, and open claims.
- Record computational environments and reproducibility outcomes.
- Preserve provenance for AI-assisted and human-authored changes when that information is available.
- Produce reviewable audit reports with explicit limitations.

## Initial scope

The first milestone is a small, inspectable evidence-record format and command-line validation workflow. A Q6 research repository may serve as an initial case study, but ResearchTrust is designed to be repository-agnostic.

## Evidence status vocabulary

- `PROVED`: a proof has been supplied and reviewed under the project's stated criteria.
- `EXACT_CERTIFICATE`: an exact, machine-checkable certificate is supplied.
- `NUMERICALLY_VERIFIED`: a numerical computation or test was reproduced; this is not an exact proof.
- `CONDITIONAL`: the claim depends on explicit assumptions or hypotheses.
- `OPEN`: unresolved, conjectural, or not yet verified.

Status labels describe the evidence recorded; they do not independently certify its validity.

## Development status

Early design stage. The schema and CLI are not yet released. No external deployments, independent validations, or user adoption are claimed.

## Project principles

1. Reproducibility over unsupported assurance.
2. Explicit provenance and versioning.
3. Human review for mathematical and scientific interpretation.
4. Open formats and portable tooling.
5. Honest reporting of uncertainty, missing evidence, and failed checks.

## License

Code: Apache-2.0. Documentation and project text: CC BY 4.0 unless otherwise stated. See [LICENSE](LICENSE).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).