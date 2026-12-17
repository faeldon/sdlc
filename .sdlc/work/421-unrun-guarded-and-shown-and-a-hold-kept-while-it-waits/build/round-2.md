I've fixed all three kept changes and the nit from round 1, and the tests I ran pass. A note the ledger once vouched for, then edited or deleted, now gets a stop message whose instructions actually clear it. I didn't run the whole suite; the gate does that next.

**What I did for each item:**
- **C1 / C2 (code, ux):** a new message, `UNRUN_CHANGED`, covers a `runs/unrun` the ledger vouched for that is now edited or missing. It says to restore the version the script wrote, from the `runs/unrun.<session>.before` copy that `runs/edited.md` names, then rerun; with no copy, ship it by hand. `UNRUN_FORGED` ("remove it, then rerun") now applies only to a note the ledger never vouched for. `unrun_replies()` picks between the two, and `factory_records.py` has pinned copies of both strings. Removing a vouched note still doesn't clear the stop, on purpose: a new test shows that restoring the copy does.
- **C3 (docs):** `AGENTS.md` now says `start --for build` spends a hold only when it doesn't start for a reason other than still waiting on its changes (`only_waiting()`).
- **Nit (code, `factory_records.py`):** the board now warns about a deleted vouched note. A new pinned helper, `ever_vouched_in()`, checks the ledger, so a deleted vouched note shows `UNRUN_CHANGED`, the same problem `verdicts` stops on. An edited one does too, and a never-vouched one shows `UNRUN_FORGED`.

`plugins/factory/README.md`'s records table now gives both ways out.

**Tests:**
- New: `test_the_changed_note_stop_clears_by_its_own_remedy[delete|edit]` follows the message. A builder deletes or edits the note, removing it leaves the stop in place, and restoring the copy `runs/edited.md` names clears it.
- New: `test_a_never_vouched_note_clears_by_removing_it`.
- New: `test_ever_vouched_in_is_the_factorys`.
- Changed: `test_the_board_shows_an_unrun_reply_as_unrun` now also covers the deleted note and a never-vouched one.
- Changed: `test_an_unvouched_unrun_note_is_a_stop` (from 419) and `test_a_vouched_unrun_note_gone_is_forged` now expect `UNRUN_CHANGED`, since both notes had been vouched before they were changed.
- I wrote the code before the tests this round. The new tests assert `UNRUN_CHANGED`, which didn't exist before this round, but I didn't run them against the old code to see them fail.
- Runs: 272 passed for the unrun, modules, factory_edits and holding files; then 999 passed and 68 skipped for unrun, modules, board, land, records_ledger and evidence_record. ruff check and format pass after formatting `tests/test_unrun.py`.
- The pytest runs again unset `SDLC_FACTORY_AGENT_SESSION`, because the `tell` tests refuse inside an agent session.

I updated `plan.md` for `UNRUN_CHANGED` and `ever_vouched_in()`, and ticked the wording item in `notes.md`. The other note (a fixture so the `tell` tests run inside an agent session) is still open.

- BUILT: D2: a vouched `runs/unrun` that was later edited or removed stops with its own message, `UNRUN_CHANGED`, which says to restore the version the script wrote from the copy `runs/edited.md` names, or ship by hand; `UNRUN_FORGED` stays for a note never vouched.

- UNTESTABLE: none

## Evidence

```
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_unrun.py tests/test_modules.py tests/test_factory_edits.py tests/test_holding.py
$ uv run --group dev ruff format tests/test_unrun.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_unrun.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_unrun.py tests/test_modules.py
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_unrun.py tests/test_modules.py tests/test_board.py tests/test_land.py tests/test_records_ledger.py tests/test_evidence_record.py
```

I made no code change for this red gate. Its one failure doesn't look caused by this change, and the test passes when run again.

Round 2's gate failed one test out of 6434: `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo`. It failed while setting up, before checking anything: `git add -A` inside its pytest temp repo stopped with `unable to create temporary file: No such file or directory`. It runs only retro's own code. This change doesn't touch `scripts/retro.py` or `tests/test_retro.py`, which `git diff --stat` shows empty for both, and its temp repo uses neither the records ledger nor the factory.

- **Rerun:** the same test alone passed (1 passed).
- **Disk:** the temp volume has 216Gi free, so space didn't cause it.
- **Likely cause:** something else deleted a file or folder under the temp dir mid-test. Other builds share this machine, and the gate ran 6,400+ tests in parallel. I didn't confirm this.

If the next gate fails the same way, a person should look at the machine rather than this change. I haven't edited `plan.md` or `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
$ git diff --stat -- scripts/retro.py tests/test_retro.py
```
