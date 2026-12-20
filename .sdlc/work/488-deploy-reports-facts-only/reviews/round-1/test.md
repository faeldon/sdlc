VERDICT: PASS

Every requirement has a named test or a `checks.md` section, and the round gate is green. I didn't run any check or test myself.

- R1–R6 and R11–R12: `tests/test_deploy.py` has a test for each, under the names the spec gives. The record, marker, tail, hung-deploy, group, refused-push, cannot-start, lock, rerun and refusal cases all have one.
- R2: the marker test is parametrized over real shapes. These include an `SDLC-OWED:` line and a JSON line with exit 77. It asserts `steps` is absent, and the tail-bound test is kept.
- R3: the hung-deploy test is skipped when `os.killpg` is missing, as the spec says. The group-start test is marked `portable`.
- R7–R8, R15: `test_deploys_of_tries_the_lock_and_never_makes_one`, `test_each_deploy_line_says_only_what_happened` and `test_a_deploy_record_from_before_reads_as_deploying_or_stopped` are in `tests/test_deploy.py`.
- R9: `tests/test_status.py` has `test_a_running_deploy_is_landing_not_needs_you` and `test_a_stopped_deploy_shows_its_last_lines`.
- R10: `tests/test_board.py` has the three board tests.
- R13: `tests/test_train.py` has the three train tests.
- R14: `tests/test_autopilot.py` has the three autopilot tests.
- R16–R17: both are `checks.md` sections, which is the right place, since only reverting the change could fail them.

## Notes

- Gate record `build/round-1.gate.md`: `Verdict: PASS`, `Command: ./check.sh --round`, `Scope: round`, `Exit: 0`, 371.8 s. I didn't read a test count from it.
- `checks.md`, "The marker's reader is gone": I expect it to pass. It combines a negative grep, a `[[shim]]` count and a squeezed-whitespace match of the `older_deploy` entry. The match is robust to a rewrap. The entry is in `.sdlc/deprecations.toml` with the right `where` and `test`.
- `checks.md`, "The docs say two states": I expect it to pass. It uses short-token greps and leaves the tree unchanged. The final `owed|pending` grep is line-scoped, so it is a little fragile if a doc later wraps a sentence. It can fail without the change, so it stands.
- Neither check was run.
- This change adds no reader of agent-written text. The marker reader is removed, so the real-reply rule doesn't apply.
