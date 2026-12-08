VERDICT: PASS

## Notes

Each outcome in the intent has a test that would fail without it. I judged that by reading the code; I didn't revert the change and rerun the tests.

**Only a person's `accept` counts as a stop** is covered by `tests/test_land.py::test_only_a_persons_accept_is_a_stop`.
- It writes all four kinds into one record: `precheck`, train, autopilot and a person's.
- It checks each attempt's `By:` line and that the count is 1. Without the writer change the `By:` lines don't match, and without the reader change the count would be 3.
- It sets `LOOP_MARKERS` directly, which is what `take_markers()` fills in a loop's child process.
- `tests/test_modules.py` pins `TRAIN_BY` and `AUTOPILOT_BY` between `factory.py` and `factory_records.py`.

**A person's rerun after a refused commit asks for `accept`** is covered by `test_a_persons_rerun_after_a_refused_commit_asks_for_accept`.
- It reproduces the refusal with a git hook, then edits `checks.md`.
- It checks that the rerun is refused and `HEAD` hasn't moved, and that it commits once `accept` passes.

**Other landings behave as before.** The existing `test_an_auto_landing_with_passed_checks_commits_on_rerun` shows that a rerun with checks already passed and nothing edited still commits without a second `accept`.

There is no `checks.md`, so there were no checks to judge.

**Gate record** (`build/round-1.gate.md`):
- Attempt 2 is `Verdict: PASS`, exit 0. Its saved output tail doesn't include a test count.
- Attempt 1 failed with `1 failed, 5191 passed, 30 skipped`. The failure was `test_each_command_sits_beside_its_handler[factory]`, which the builder fixed before attempt 2.

**Tests I ran:** `uv run --group dev pytest -q tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun` gave 3 passed.
