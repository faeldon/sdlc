VERDICT: PASS

## Notes

- The rework makes all three changes kept from round 1:
  - **Stop with a remedy that works.** A `runs/unrun` that the ledger once vouched for, and that is now edited or gone, stops with `UNRUN_CHANGED`. That message says to restore the copy `runs/edited.md` names, or to ship by hand if there is no copy. `test_the_changed_note_stop_clears_by_its_own_remedy` follows it for both a delete and an edit: removing the note keeps the stop, and restoring the copy clears it.
  - **"Remove it" only for a note never vouched for.** `UNRUN_FORGED` is kept for that case, and `test_a_never_vouched_note_clears_by_removing_it` shows removal clears it. `factory_records.py` has the same wording, pinned, and the board's reading gives the same problem as `verdicts` for edited, deleted and never-vouched notes.
  - **AGENTS.md.** The exception for a hold that only still waits (`only_waiting()`) is now in the `start --for build` sentence.
- The approving-hold path still behaves as the Approach says. `start` on a hold that only still waits leaves `runs/held.md` unchanged and starts once the changes land, and the selected hold tests pass.
- There is no `checks.md` in this change, so there were no acceptance checks to read.
- I didn't run the suite. Its result for this round is `build/round-2.gate.md`, which is green on attempt 2 (attempt 1 failed in `test_retro.py` on a git temp-file error).
- I ran the tests with `SDLC_FACTORY_AGENT_SESSION` unset, as the change's `notes.md` says some factory tests need inside an agent session.

## Evidence

```
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_unrun.py
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_holding.py -k "waits or waiting or spen or release or skill"
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_modules.py -k "unrun or vouch or records"
```
