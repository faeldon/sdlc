VERDICT: PASS

## Notes
- The round does what D1 decided: a due patch round that touches a sensitive path gets `security` while the run's panel holds it.
  - A round you open, a train round with kept lines, and a train round that only fixes a red gate each get it. The red-gate-only round gets `security` alone and no docs reviewer, and it still gets no reviewer off a sensitive path.
  - On a sensitive path with `security` missing from the panel, a red-only train round has no reviewer. The spec defers to the panel there, and the new test covers the case.
- `patch_review_due()` now takes the `hit` that `sensitive_hit()` already read, so the sensitive paths are read once.
- The landing question's two train clauses (`PATCHED_SAID`, `PATCHED_KEPT_SAID`) and their test pins match the new behaviour.
- The README, `docs/REFERENCE.md`, the patch round's question and preview, and the docstrings say the same thing.
- The builder's report says `spec.md` R5–R7 still state the old rule. No agent edits an approved spec, so I raise no finding. The person can amend R5–R7 so the spec matches D1.
- `reviewed_by()` says "and security on its sensitive path" only when the round has raised roles and `with_security()` changes them. With no raised roles the full panel already includes security, so the wording is right.
- I ran no tests. I relied on `build/patch-1.gate.md` and the builder's evidence record. The builder showed three guard breaks, each turning its test red, and reports a green gate.
- NIT: plugins/factory/scripts/patch_round.py:538: the `_train_verdicts` docstring has "counted" alone on a line after the reflow, which reads oddly {style S low}
