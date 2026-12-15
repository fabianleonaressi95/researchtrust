# Project scope

## Problem

AI-assisted research workflows can produce code, tests, analyses, and scientific claims whose provenance and verification status are difficult to inspect. Tests generated from the same mistaken assumptions as the implementation may provide weak or circular assurance.

## Intended users

Independent researchers and small research groups, scientific-software developers, open-source research communities, and reviewers. These are intended audiences, not a claim of existing adoption.

## Proposed response

Portable evidence records, validation tooling, reproducibility metadata, provenance links, and human-readable audit reports.

## Non-goals

ResearchTrust will not determine scientific truth automatically, replace peer review or expert mathematical review, certify experimental validity from code tests, guarantee AI-generated code is correct or secure, or treat a successful test run as proof of a scientific theorem.

## Initial deliverables

1. Versioned evidence-record schema.
2. Validator and command-line interface.
3. Reproducibility manifest and audit report format.
4. Continuous-integration examples.
5. Documented research case study with explicit limitations.