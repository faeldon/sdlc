VERDICT: PASS

- FINDING: The intent's Outcome says an unrun reply shows as unrun in "the board's and `status`'s round counts", but `status` shows no round counts. `card_reading()` is called only from `scripts/board.py:473`, so this change shows unrun on the board alone. No code change is needed, but that part of the intent's premise doesn't hold.

## Notes

- Tier 1, no spec. The Approach names no command to run end to end, so I ran the closest path: the change's own tests in `tests/test_unrun.py`, `tests/test_holding.py` and `tests/test_modules.py`, selected by `-k "unrun or hold_still_waiting or read_unrun"`. All 29 selected tests passed.
- That selection covers:
  - a builder deleting or editing `runs/unrun`
  - a vouched note that is later missing
  - the landing's forged-record list
  - the board's `UNRUN` reading
  - the pinned `read_unrun()` copy
  - `start` on a still-waiting hold, and on a hold whose run changed
- I ran them with `SDLC_FACTORY_AGENT_SESSION` unset, as the builder did, because this session sets it and `tell` refuses under it.
- The change has no `checks.md`, so there are no acceptance checks to predict.
- The full suite's result for this round is the gate record `build/round-1.gate.md` (`./check.sh`, PASS). I didn't rerun it.
- I didn't open the board in a browser. The `.chip.UNRUN` style and tooltip are read from the diff only.
- `git diff -- tests/test_holding.py tests/test_unrun.py` was refused twice with exit 75 (machine slots short), so it never ran. The verdict doesn't rest on it.

## Evidence

```
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -p no:cacheprovider tests/test_unrun.py tests/test_holding.py tests/test_modules.py -k "unrun or hold_still_waiting or read_unrun"
```
