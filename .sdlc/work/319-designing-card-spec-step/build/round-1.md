A card under Designing now shows a `spec` step. While the spec-writer is still running it reads `now: spec` with `Xm so far · running`. Once the draft is in, it reads `waiting on you: spec draft`. The step comes from files the run already writes, and nothing new is written. I re-ran the three test commands without a pipe: all pass (509 passed, 29 skipped in the board, modules and browser test files), and lint and format are clean. I did not run the full gate; the factory runs it next. Nothing is committed (`HEAD` is still `dd9537a6`).

**How it decides.** The step only appears for a change at `plan` or `design` whose `spec.md` is missing or still a scaffold.
- **Running:** the newest id in `runs/spec-writer.sessions` has no row in `runs/costs.jsonl` yet, and that file was written less than `AGENT_TIMEOUT` ago. The elapsed time counts from that file's last-modified time. This is the same rule the seed cards already use.
- **Waiting on you:** `runs/spec-draft.md` exists and no newer session is running. So a revision running over an old draft still shows as running.
- **Anything else** (session finished with no draft, session too old, spec already written, card at `build`): the card reads exactly as before.

**Your open question.** I took the `runs/spec-writer.sessions` line as the sign the spec-writer has started, not the draft file being missing. The draft file only tells "running" apart from "waiting".

**Changes**
- `scripts/factory_records.py`: new `spec_running(folder, now)`, which works out the running case above and returns its start time.
- `scripts/board.py`: new `_spec_progress()`, checked in `_progress()` after the mend, stop and landing cases. It returns a one-step `spec` track, and the board's module docstring now says so.
- `scripts/board.html` needed no change: it already shows a paused step as `waiting on you:` and a running time as `… so far · running`, built with `textContent`.
- `plan.md` is written. The build followed it.

**Tests**
- `test_a_designing_card_shows_its_spec_step` (new) covers seven cards: running (elapsed ≥ 120s, Designing column), waiting (paused, no elapsed time, Designing), a revision over an old draft (running), and session finished, session too old, spec written and at `build`, which all show no track as before. I saw it fail first because the card had no track.
- `test_a_run_without_a_record_has_no_track`: I changed this existing test. It asserted that a card with a running spec-writer shows nothing, which is the behaviour this change replaces. It now covers a finished session with no draft, which still shows no track.
- `test_the_board_fixture_shows_every_card_state` now requires one card with the spec step running and one waiting. I added this check after building the fixture, so I never saw it fail.
- The board fixture has two new cards for the UI and UX reviewers' screenshots: `015-draft-filters` (running) and `016-draft-folders` (draft waiting). I added a comment to `build.sh` saying the running state comes from the copied file's last-modified time.

No `notes.md` items, no `checks.md`, no decisions to raise.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_a_run_without_a_record_has_no_track -q
$ uv run --group dev pytest tests/test_board.py::test_the_board_fixture_shows_every_card_state -q
$ uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py tests/test_board_browser.py
$ uv run --group dev ruff check scripts/board.py scripts/factory_records.py tests/test_board.py && uv run --group dev ruff format --check scripts/board.py scripts/factory_records.py tests/test_board.py
