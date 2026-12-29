VERDICT: PASS

I read the gate record, the tests and `checks.md`. I ran no tests myself.

- **R1, R2, R5:** `test_both_transports_answer_alike` runs 23 argvs on two fresh states, once through the PATH script and once through the stand-in.
  - The list covers every kind of call R1 names, including the `FAKE_GH_*` knobs, `auth token` with and without `NOAUTH`, and an unmodelled argv.
  - It compares `args`, exit, stdout, stderr and the state file after each call.
  - It patches `fake_gh._unread` to fail, which covers R2's no-input calls.
  - `test_a_bad_argument_is_refused_as_a_process_would` covers the `TypeError` (R5).
- **R3, R4, R6, R7, R8, R9, R11:**
  - `test_a_tracker_call_starts_no_gh_process`
  - `test_the_stand_in_answers_only_for_the_fixtures_gh`
  - `test_a_fault_in_the_fake_is_an_exit`
  - `test_threads_share_one_state`
  - `test_a_hang_knob_in_process_names_the_marker`
  - `test_the_stand_in_is_undone_and_loads_nothing`
  - `test_readiness_asks_through_gh_alone`
  - `test_every_gh_process_the_tracker_starts_is_gh_s` (an AST check)

  Each has a test, and the builder's report shows each one failing when its code is broken: 53 issues where 100 were expected without the lock, `DID NOT RAISE` without the argument check, and so on.
- **R10:** `test_the_real_gh_set_is_named` parses the decorators across `tests/test_*.py` and compares them with `REAL_GH_TESTS`. It failed when a mark was removed.
- **R12:** `test_the_gate_stub_answers_alike_both_ways` and `test_a_gate_run_starts_no_gh_process` are in `tests/test_remote_gate.py`. The builder broke each and saw it fail.
- **R13:** `test_every_gate_module_reaches_all` failed before the `REACHES_ALL` line was added.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS`. It ran `./check.sh --round --remote` (Scope: round, exit 0, 422.6 s, tree unchanged).

## Notes

- Acceptance checks in `checks.md`:
  - **R14 (no test renamed or deleted):** it compares the base's `def test_` names against the tree, and counts removed lines that mention parametrize, `pytest.param` or `ids=`. I expect it to pass, and a rename makes it fail. The builder saw it fail on a rename.
  - **R15 (CONTRIBUTING sentence):** it greps `Tracker._gh`, `real_gh` and `REAL_GH_TESTS` in `docs/CONTRIBUTING.md`. I expect it to pass. The grep tokens are short, so a rewrap can't break it.
  - **R16 (`tests/remote_gate.py` untouched):** `git diff --quiet "$SDLC_BASE"` on that file. I expect it to pass. It leaves the tree unchanged, and only an edit to the file fails it.
- FINDING: the spec says the `real_gh` set collects to 16 items. It collects to 18 (builder's `--collect-only -m real_gh` run). The spec's figure is wrong, not the tests.
- NIT: tests/test_fake_gh.py:119: `test_a_bad_argument_is_refused_as_a_process_would` calls the original through `stand_in.__wrapped__`, which depends on how the stand-in is wrapped {tests S low}
- Tests run: none by me. The gate's pass, plus the builder's per-requirement break-and-restore log, is the evidence.
