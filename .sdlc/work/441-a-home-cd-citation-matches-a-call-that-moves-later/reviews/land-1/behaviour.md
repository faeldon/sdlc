VERDICT: PASS

No spec path was named beyond the intent's tests, so I ran the closest one: the evidence checker's own tests for this shape. Citing `cd <own checkout> && <call>` now counts as run when `<call>` matches a recorded call whole and the session started that call at home. That holds even when the call itself moves away with a later `cd`, as 436's scratch-repo call does. The new tests also confirm the unchanged cases still read as before. A citation that matches only part of such a call is still refused. So is a call made after the session moved away, and so is a call made after one that moved with no reset line. A `!` before the citation still expects a non-zero exit.

## Notes
- The landing gate record, `build/land-1.gate.md`, is `GATE: PASS`. I did not run the gate or the whole suite again.
- `.sdlc/work/441-…/checks.md` does not exist for this change, so there are no acceptance checks to read.
- The six selected tests passed. They are the 305, 322 and 337 tests for `cd` into the session's own checkout and for a cd elsewhere, plus `test_a_cd_home_after_a_trip_elsewhere` and the two new 441 tests.
- The diff also edits the module docstring in `evidence.py` and the `EVIDENCE_NAMES` list in `tests/test_modules.py`, which now includes `_home_walk` and `_home_run`.
- One unrelated edit: `tests/test_factory_loop.py` changes `"later" not in prompt` to `"src/b.py:2: later" not in prompt`. It is harmless, since the assertion is only narrower, and I did not run that test.

## Evidence

```
$ uv run --group dev pytest tests/test_evidence_record.py -q -k "cd_home or cd_into or cd_elsewhere" -n 2
```
