VERDICT: PASS

- FINDING: Once a vouched `runs/unrun` is deleted, the board shows the reply it listed as its written `PASS` again, because the note that named it is gone. The card does carry the "changed or removed" problem and `verdicts` stops, so nothing counts the PASS, but that chip reads PASS until the note is restored.

## Notes

- **Held change, real `factory.py` in a scratch repo** (`e2e.py`):
  - While 288 was open, `start 008 --for build` gave `why: ["still waits on 288"]` with no `voided`, and `runs/held.md` was unchanged.
  - After 288 closed, the same command gave `starts: true`.
  - After the base branch's factory config changed, it gave `voided` and appended `RELEASED:` to the record.
- **Board, real `sdlc.py board` serving `/state.json` for a scratch repo** (`board.py.run`):
  - With a vouched note listing `code.md`, the code reply showed `UNRUN`, docs stayed `PASS`, and the card had no problems.
  - With the note deleted, the card carried the `UNRUN_CHANGED` problem (see the finding).
- **Named tests:** all of `tests/test_unrun.py`, the two hold tests and the two parsing pins passed (34). This covers the builder-session stop on a deleted or edited note and the landing's own-records list. The suite's result is the gate record `build/round-2.gate.md`, which is green; I didn't rerun it.
- **`checks.md`:** the change folder has none, so there were no acceptance checks to read.
- **`status`:** D3 is settled (`status` shows no round counts), so I didn't raise it again.
- One exploratory `grep` first exited 75 (machine slots short) and ran on its retry. No evidence rests on it.
- The two scratch scripts and their repos are under `/tmp/sdlc-421-behaviour`, outside the worktree.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_unrun.py tests/test_holding.py::test_a_hold_still_waiting_keeps_its_yes tests/test_holding.py::test_a_stop_that_asks_spends_the_yes tests/test_modules.py::test_read_unrun_is_the_factorys tests/test_modules.py::test_ever_vouched_in_is_the_factorys
$ python3 /tmp/sdlc-421-behaviour/e2e.py
$ uv run --group dev python /tmp/sdlc-421-behaviour/board.py.run
```
