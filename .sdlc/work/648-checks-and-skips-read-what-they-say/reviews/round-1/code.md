VERDICT: PASS

## Notes

- Correctness: I checked each requirement in `intent.md`.
  - Errexit: `cmd_accept()` now runs `_sh(ERREXIT + command)`, with `ERREXIT = "set -e; "`. The prefix sits on the check's first line, so error line numbers stay the check's own. `_sh()` is untouched, so `trackers/command.py`'s pinned copy and a host's other commands are unchanged. The precheck, landing and train all go through `accept`, so they get errexit too. The reported `command` is still the check's text.
  - `none` reasons: `skipped_reviews()` now reads a body, or a reason after the reviewer, that starts with `none`, `n/a` or `na` as no skip. 627's exact line is covered, and a real `ux` skip beside it still reads.
  - Docs: `templates/checks.md`, the identical copy in `builder.md`, `docs/REFERENCE.md` and the factory README all say the new rule.
- Tests: each fix has a test that fails without it, and the builder showed this by removing each fix. The suite checks that errexit leaves alone an `if` test, `||`, `!`, an early pipeline stage and a multi-line `for`. The `skipped_reviews` tests use 627's real builder line.
- Gate: `build/round-1.gate.md` is PASS. I did not run the gate or any test.
- D1 (impact `patch`): the builder's default is reasonable. The change makes a hollow check fail where it should already have failed, and no open change has a `checks.md`.
- NIT: `templates/checks.md:7`, and its copy in `plugins/factory/agents/builder.md`: the edited lines run past the 100-column wrap used in the rest of the paragraph. Re-wrapping them would match. {style S low}
- NIT: `plugins/factory/agents/builder.md:340`: the added clause leaves a very long line that was previously wrapped. {style S low}
- Done well: the `ERREXIT` prefix keeps `_sh()` and its pinned copy as they were, and it keeps the shell's error line numbers. The `none` fix applies to both the whole body and the reason after the reviewer.
