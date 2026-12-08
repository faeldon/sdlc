# 323-checks-rerun-docs — entries

Retire 2026-12-08-16: taken in by 323-checks-rerun-docs

## [2026-12-08-37] [bug] The checks.md note doesn't say when a factory landing reruns the checks

Found by the review of 323-checks-rerun-docs.
pre-existing: [correctness] templates/checks.md:4: "The landing reruns every one from the checkout root before it commits (… `factory.py accept` for a factory change)" also leaves out that a factory landing skips the pre-commit run for checks `precheck` already passed, and that it runs them again as stacked.

Severity: low
Paths: templates/checks.md
