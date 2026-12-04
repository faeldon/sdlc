- KEPT: security: C1: plugins/factory/scripts/factory.py:1931: `write_evidence_record()` writes every Bash call and its output tail into a tracked `build/*.evidence.md`, and nothing redacts credentials before it commits

## Notes
- I read `evidence_run_text()`, `write_evidence_record()` and `_placeholders()`.
- I found no redaction code. A grep for "redact" in `factory.py` found nothing, and `_placeholders()` and `_defused()` have no token, secret or key handling.
- `git check-ignore` reported nothing for the evidence file, so it is not ignored and will be committed.
- I ran no tests.
- The change text was cut off after "It should cover:". I kept it for the defect it names, not for the list of patterns, which I could not see.
