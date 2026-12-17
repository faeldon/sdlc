All three gaps in 421 are fixed and their tests pass, but not across the full suite. I ran seven test files plus ruff on the changed files. Nothing is committed.

**1. `runs/unrun` is now guarded.**
- It is in `WATCHED`, so a builder or resolver session that edits or deletes it stops the run with a `runs/edited.md` record, the same as for `runs/unrecorded`.
- It is in `RECORD_GLOBS`, so landing refuses a copy the script didn't write.
- If the ledger once vouched for the file and it is now gone, it reads as `UNRUN_FORGED` (nit 2026-12-17-17). A new helper, `ever_vouched()`, checks this.
- A later reviewer's note can't clear that stop: once the vouched file has gone, the script writes new notes unvouched.

**2. The board shows an unrun reply as unrun.** `card_reading()` now reads `runs/unrun` and shows each reply it lists as an `UNRUN` chip (struck through, with a tooltip) instead of PASS. If the note isn't vouched, the card also shows the `UNRUN_FORGED` problem. The board passes the ledger path in. The parser is a pure `read_unrun()`, copied into `factory_records.py` and pinned against `factory.py`'s version in `tests/test_modules.py`. `status` has no round counts (it reads `reading()`, not `card_reading()`), so the board is the only place this shows.

**3. Reading a held change no longer spends its hold (bug 2026-12-11-17).** If the only reason a hold doesn't start is `still waits on …`, `start` now writes nothing and the hold's yes still stands. Any other reason still spends it, as before. Step 0 of the build skill now says which `start` readings write. In the still-waiting case the skill now asks nothing and waits with `hold --wait`. I updated `factory.py`'s docstrings, `holding.py`, the factory README's records table and `AGENTS.md` to match.

**Tests added** (each failed first for the expected reason):
- `test_a_builder_that_deletes_or_edits_the_unrun_note_is_stopped[delete|edit]`: the session stops the run and leaves an `EDITED: runs/unrun` record.
- `test_an_unvouched_unrun_note_is_a_forged_record_at_landing`
- `test_a_vouched_unrun_note_gone_is_forged`: deleted after vouching reads as forged, and a later reply's note doesn't clear it.
- `test_the_board_shows_an_unrun_reply_as_unrun`
- `test_read_unrun_is_the_factorys` (4 cases)
- `test_a_hold_still_waiting_keeps_its_yes`: `held.md` is unchanged byte for byte and the run starts once the change lands; with a changed run beside the wait, the yes is still spent.

**Test runs:** the five files around the change (unrun, holding, modules, factory_edits, evidence_record) passed 345. The board, records_ledger, land, machine, skills and feature_map files passed 1667, with 68 skipped. ruff check and format passed on all seven changed Python files.

The test runs used `env -u SDLC_FACTORY_AGENT_SESSION`. Without it, seven `tell` tests in `tests/test_factory_edits.py` fail. They fail because this shell runs inside an agent session, where `tell` refuses on purpose, not because of this change. I've noted that in `notes.md`.

`plan.md` was written before the code. I updated it once: `only_waiting()` and `STILL_WAITS` live in `factory.py`, not `holding.py`, because `factory.py` calls them and `holding.py` defines no constants.

`notes.md` has two open items:
- a test fixture to unset that environment variable, so the `tell` tests run inside an agent session;
- `UNRUN_FORGED` tells you to "remove it, then rerun", which doesn't fit a missing file. The way back is to restore the last version the script wrote.

- DECISION: [default] Use the existing `UNRUN_FORGED` wording for a vouched `runs/unrun` that is now missing, as the intent says. Going ahead unless told otherwise.
  - OPTION: reuse `UNRUN_FORGED` — matches the intent's Outcome and keeps one message; "remove it" reads oddly for a file that's already gone
  - OPTION: a separate message for the missing file — can say how to restore it; one more string to keep in step with `factory_records.py`
  - WHY: the intent names `UNRUN_FORGED` for this case

- UNTESTABLE: none

## Evidence

```
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_unrun.py tests/test_holding.py tests/test_modules.py tests/test_factory_edits.py tests/test_evidence_record.py
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_records_ledger.py tests/test_land.py tests/test_machine.py tests/test_skills.py tests/test_feature_map.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py scripts/factory_records.py scripts/board.py tests/test_unrun.py tests/test_holding.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py scripts/factory_records.py scripts/board.py tests/test_unrun.py tests/test_holding.py tests/test_modules.py
```
