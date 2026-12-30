VERDICT: PASS

Every requirement R1–R20 has a test or check that fails without it. The builder's report names a deliberate break of each. I read the new tests and ran `tests/test_base_pull.py` by name. R9's timeout test isn't marked `portable`, as the spec says.

## Notes

- **R1–R2, R6–R8, R10, R13–R14:** `tests/test_base_pull.py` covers each by the test name the spec gives.
- **R3, R11, R15–R17:** these sit in `test_resolve.py`, `test_modules.py`, `test_factory_gate.py`, `test_factory_seed.py` and `test_train.py`.
- **R4:** `test_base_reports_the_pull` checks the key set for all four states.
- **R5:** all six cases are parametrized. Each asserts that the local base's sha and the main checkout's HEAD don't change, that the exit code is 0, and that `why` isn't empty.
- **R9:** the test patches the constant small and gives the remote a slow `uploadpack`.
- **R12:** `test_the_own_repo_leaves_new_code_for_the_person` and `test_the_own_repo_pulls_what_runs_nothing` cover the guard. `test_running_code_covers_what_autopilot_watches` in `tests/test_autopilot.py` covers its coverage of autopilot's watched paths.
- **R15:** `test_the_pull_line_is_read_as_new_writes_it` pins the factory's regex copy.
- **R18:** `test_a_github_remote_in_a_test_is_refused_at_once` is in `test_base_pull.py`.
- **R20:** the `checks.md` section `## The docs say the base is pulled` has one `sh` block of `grep` lines. I didn't run it.
  - It leaves the tree unchanged, and it fails only if someone edits the prose.
  - The multi-word phrases are matched with `grep -qz` and `[[:space:]]+` across line breaks, so a rewrap doesn't break it.
  - I expect it to exit 0, as the builder reports.
- **Gate:** `build/round-1.gate.md` records `Verdict: PASS`, `Exit: 0`, from `./check.sh --round --remote`. I didn't rerun it.
- **My run:** `pytest tests/test_base_pull.py -n 2` gave 26 passed.
- **Reader of agent-written text:** the pull line is read by the factory with `PULL_LINE_RE`. It is pinned against the line `new` actually writes, not against an invented reply.
- **Decision in the builder's report:** it asks to raise two skill budgets (ship's `SKILL.md` and build's). It is marked `[default: policy]` and is not mine to rule on.
- **Test commands run:** the single `pytest` run above.

- NIT: tests/test_base_pull.py:193: the `LEFT` cases each assert only that `why` is non-empty, not what it says, so a wrong reason would still pass {tests S low}
