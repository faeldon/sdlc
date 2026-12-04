VERDICT: PASS

The kept change from round 1 is done. `docs/REFERENCE.md:1738-1741` now says that a change whose impact the person changed at the landing carries `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, before any `unreviewed=`. It also says a landing without those fields shipped the approver's impact. The 8 impact tests in `tests/test_land.py` and `tests/test_metrics.py` pass. The rework touched only the docs and `tests/test_land.py`, so I didn't re-run the rest of the end-to-end path.

## Notes
- `checks.md` does not exist for this change, so there is no acceptance check to read.
- The gate record `build/round-2.gate.md` reads `GATE: PASS`. I did not run the gate myself.
- Nothing was left unrun and no hook refused a command.

## Evidence
$ cat .sdlc/work/275-landing-question-sets-impact/build/round-2.gate.md
$ uv run --group dev pytest -q tests/test_land.py tests/test_metrics.py -k "impact"
