DECISION: READY

**Why:** Every requirement (R1 to R9) has a test that fails without it, or a sound `checks.md` check for R9. The round-1 gate is green. All four reviewers returned PASS, with only two low-value nits, and the findings file records both as `minor`. I found no open Critical or High finding, no disagreement, and no departure from the spec. The change adds no destructive operation, secret or published interface. `notes.md` doesn't exist, so no item is left undone.

**Open items:**
- None. The code reviewer's nit (`cmd_command_run()` nests one level deeper) and the docs reviewer's nit (the README `command-run` paragraph omits the new pipe rules) are both `minor` in `findings.md`.

**Decisions to confirm:**
- D1 is a `finding` line, so it needs no decision. The landing shows it, and a yes records it as seen.

**What the person should see at the landing:**
- SHOWN: D1 — The errexit-before-capture case happens only under bash 3.2 (macOS `/bin/bash`). Other shells record the true exits, and the key-alone path covers `exit` and busy refusals everywhere.
- SHOWN: Reviewers ran only the named tests. The full suite rests on the green gate record, and nobody checked that the new tests fail on the base branch.

**For the person at ship:** Start with `plugins/factory/scripts/evidence.py` (`_expected_run`, `_run_in`, `READING_RE`, `staged_calls`) and then `cmd_command_run()` in `factory.py`. The change touches no published interface.

- IMPACT: patch — The factory's evidence judge gets stricter and more accurate about piped runs and stage exits. Nothing a holder of the previous release must do differently, and no new capability.
