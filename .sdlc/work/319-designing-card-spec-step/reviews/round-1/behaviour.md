VERDICT: CHANGES

- CHANGE: scripts/factory_records.py:503: while `factory.py agent <NNN> --task spec --revise R1` is running, the card reads `waiting on you: spec draft` instead of a running `spec` step. A revision resumes the first session and appends no id to `runs/spec-writer.sessions`. That id already has a `runs/costs.jsonl` row, so `spec_running()` returns None and the old draft reads as waiting. The intent says the card shows waiting only once the draft is in and waits on the person's yes. `022-spec-revising` in `tests/test_board.py` passes only because it writes a second id, `s-2`, which a real revision never writes; the test should use the records a resumed session leaves. One record already written could mark a revision: the `(person, revise)` line in `decisions.md`, newer than `runs/spec-draft.md`.

## Notes

**What works**
- A first draft run through the real `factory.py agent --task spec`, with a stand-in `claude`, shows a running `spec` step under Designing while the session runs.
- Once that session returns, the card shows `spec draft`, paused, with no elapsed time.
- The fixture's `015-draft-filters` reads as running and `016-draft-folders` as waiting.
- The three named tests pass. The whole suite's result is the round 1 gate record, which is green.

**Recheck**
- `--task spec --recheck` also reads `waiting on you` while it runs.
- It resumes the same session, and I found nothing in `cmd_agent` that writes a record when it starts. Under the "nothing new is written" constraint, the board may have no way to tell it apart.
- This is a limit to tell the person about at the landing, not a separate change.

**Also seen**
- The build report says "a revision running over an old draft still shows as running". The run above shows it does not.
- I read the page's wording from `scripts/board.html` (`now:`, `waiting on you:`, `so far · running`) but did not render it in a browser.

**checks.md:** the change has none, so there is nothing to predict.

My two scripts are in `/tmp/behaviour-319-r1/`, and they build their scratch repos in temporary directories. The worktree's `git status` shows only the build's own changes.

## Evidence

$ sh /tmp/behaviour-319-r1/spec-run.sh "$PWD"
$ sh /tmp/behaviour-319-r1/fixture.sh "$PWD"
$ uv run --group dev pytest -q tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_a_run_without_a_record_has_no_track tests/test_board.py::test_the_board_fixture_shows_every_card_state
