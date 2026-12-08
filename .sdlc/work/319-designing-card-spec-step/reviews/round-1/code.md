VERDICT: CHANGES

- CHANGE: [correctness] scripts/board.py:670: a revision of the spec reads `waiting on you: spec draft` while the spec-writer is still running. `--revise` and `--recheck` resume the same session and append nothing to `runs/spec-writer.sessions` (`resumed` in `cmd_agent()`, `plugins/factory/scripts/factory.py`). That id already has a `runs/costs.jsonl` row, so `spec_running()` returns None and the old draft reads as waiting. Test case `022-spec-revising` (`tests/test_board.py`) uses a second id `s-2`, which the factory never writes for a revision. Fix, still read-only: also read running when `decisions.md` holds a `(person, revise):` line, is newer than `runs/spec-draft.md` and is younger than `AGENT_TIMEOUT`, timed from its mtime. Rebuild case 022 with the real shape (one id with its cost row, the revise line written after the draft).
- CHANGE: [correctness] scripts/board.py:586: an upgraded run's track is now replaced, although the intent says every other card reads as today. `sdlc.py upgrade` puts the change at `stage: plan` with a scaffold `spec.md`, and its spec-writer then appends a session. `_spec_progress()` therefore matches and returns the one-step `spec` track before `runs/step.md` is read. This drops the round and the paused build track that 112 R13 keeps (`test_an_upgrade_pauses_the_step_track`, which has no spec-writer session and so doesn't catch it). Fix: have `_spec_progress()` return None when `runs/step.md` exists, since only a first draft records no step. Add a test with `STEP: spec`, stage `plan`, a scaffold spec and a spec-writer session, once running and once with its draft in.
- DECISION: [default] A `--recheck` (the skill sending a draft back once, before showing it) leaves no record while it runs, so the card will read `waiting on you: spec draft` during it. Assuming this is accepted and stated in `_spec_progress()`'s docstring.
  - OPTION: accept and document it — nothing new is written; the card is wrong for the length of one automatic recheck
  - OPTION: have `factory.py agent` touch `spec-writer.sessions` when it resumes — recheck and revise both read running; it adds a write the intent ruled out and reaches `factory.py`
  - WHY: the intent says the step is read from what the run already writes

## Notes

- NIT: scripts/factory_records.py:1846: `seed_draft()` still spells out inline the running rule that `spec_running()` now holds; have it call `spec_running(folder, now)` so the two can't drift {refactor S med}
- NIT: scripts/board.py:569: `_progress()`'s docstring still says the track comes from `runs/step.md` or a first build, and doesn't mention the spec step {docs S low}
- PREEXISTING: [correctness] scripts/factory_records.py:1854: a seed card also reads `waits` while its spec-writer is resumed for a revision or recheck, because the resumed id already has a cost row

**Done well:** the step is read entirely from existing records through `factory_records.py`, the page needed no new code, and the stale-session and returned-without-draft cases are both tested.

**What I ran:** `uv run --group dev pytest -q tests/test_board.py::test_a_designing_card_shows_its_spec_step` (1 passed). The gate record `build/round-1.gate.md` is PASS. I confirmed both findings by reading `factory.py` and `sdlc.py`, not by running a reproduction.
