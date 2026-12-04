I built the change, uncommitted. A builder or resolver session that changes `decisions.md` or `spec.md` now stops the run, and names the file it changed. The tests for this change pass. My one full-suite run had two failures, both in test-suite shape rather than in the feature. I fixed both and they pass now when run by name, but I didn't rerun the whole suite. The gate's own run will show the full result.

**How it works**
- `factory.py agent` reads both files, plus the stop record `runs/edited.md`, just before the session starts. It reads them again the moment the session ends, before the script writes anything itself.
- If anything changed, `agent` reports a `problem` naming the file. It still files the agent's reply so the person can read it.
- It also writes `runs/edited.md` and registers it in the records ledger, the way `runs/parked.md` is. It keeps a copy of the file as it was in `runs/<name>.before`, so the person can restore it.
- `verdicts` and `land-verdicts` then both read a stop (the `rerun` kind, which a mend can't clear) until the person restores the file and removes the record.
- The record is watched along with the two files, so a later session that deletes it trips the check again. A record the script didn't write is a stop too: I added `runs/edited.md` to `RECORD_GLOBS`, so `land` refuses a forged one.
- This answers the intent's open question. The script's own writes (`move`, `write-spec`, `decisions`) and the supervisor's `Edit` that records an answer all happen between sessions, so they never trip the check. No stored hash has to be kept in step.

**Files:** `factory.py` (new `watched_texts()`, `session_edits()` and `edit_problems()`), `run_state.py`, `landing.py`, the factory README's records table and `AGENTS.md`. I wrote `plan.md` for this Tier 1 change because it touches more than a couple of files, and updated it to match what was built.

**Tests added**
- In the new `tests/test_factory_edits.py`:
  - a builder session that ticks a decision stops the run, writes the record and the `.before` copy, and `verdicts` reads a `rerun` stop;
  - a session that creates `spec.md` stops, and the record says it was missing;
  - a reviewer session isn't watched;
  - `write-spec` and an answer written between sessions don't trip the next session;
  - deleting the record trips again, and a forged record is a stop and is refused at landing;
  - `land-verdicts` stops on the record.
- In `tests/test_factory_loop.py`, `test_move_never_trips_the_builder_s_next_session`: `move` doesn't trip the session after it.

All six new tests failed first because the functions didn't exist yet. The two that show something does *not* trip (the reviewer test and the `move` test) can't be shown failing that way, so I never saw them fail on their own logic.

**Test runs**
- The last named run, which included the two fixed shape tests and the change's tests, gave 9 passed.
- The full suite through `factory.py check 276` gave 4532 passed and 2 failed. One failure was a line in `AGENTS.md` over 100 columns; the other was an unused `monkeypatch` fixture in a new test.
- `ruff check .` and `ruff format --check .` are clean.

Nothing was added to `notes.md`. No requirement is untestable and there is no step for a person.

- DECISION: [default] Watch only the builder and resolver sessions, not reviewers who have Bash. Going ahead unless told otherwise.
  - OPTION: builder and resolver only — matches the intent's constraint; a reviewer could still write through Bash unseen
  - OPTION: every agent — catches a reviewer's Bash write; but the supervisor's `decisions` run while parallel reviewers are still going would trip a false stop
  - WHY: reviewers run in parallel and `decisions` runs after each step, so watching them would stop runs that did nothing wrong
- DECISION: [default] Settle the open question by timing: anything written between sessions (the script's commands and the supervisor's `Edit` of an answer) belongs to the run, so no answer needs to go through a script command first. Going ahead unless told otherwise.
  - OPTION: hash before and after each session — no stored hash to keep in step; it relies on the change's own sessions never overlapping a write to its folder
  - OPTION: a stored hash every script write updates — survives a crash mid-session; but every writer, the supervisor's `Edit` included, must update it, or it trips
  - WHY: the supervisor only edits `decisions.md` at a `decide` step, when no session of that change is running
- DECISION: [default] On a detected edit, file the agent's reply and keep `runs/<name>.before`, rather than restoring the file automatically. Going ahead unless told otherwise.
  - OPTION: stop, keep the copy, and let the person restore — nothing is undone without the person seeing it; it needs a manual restore
  - OPTION: restore automatically — no manual step; but it silently discards whatever the agent wrote, which the person might want to read
  - WHY: the folder is untracked during a build, so the copy is the only record of the file as it was

## Evidence

$ uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_fits_100_columns tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_factory_edits.py tests/test_factory_loop.py::test_move_never_trips_the_builder_s_next_session
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
