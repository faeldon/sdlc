VERDICT: PASS

The change has no end-to-end command to run without a person, since the spec's check needs a live landing dialog. So I ran the closest path its tests exercise, plus the spec's grep check. The impact, question and trailer tests all pass, and no doc still says `yes, with a fix`.

## Notes
- There is no `checks.md` for this change, so there are no acceptance checks to read.
- The gate record `build/round-1.gate.md` shows `GATE: PASS` with exit 0 for `./check.sh`. I did not run the gate myself.
- The selected tests (impact, `yes_with`, question, shown, landed) in `tests/test_land.py`, `tests/test_train.py` and `tests/test_metrics.py` give 47 passed. They cover R1–R7.
- The spec's `rg` check for `yes, with a fix` in `plugins/` and `README.md` prints nothing, so R9 holds.
- I did not run the spec's manual verification (a real `/sdlc-factory:land` dialog with two ready changes). It needs a person and a live host.

## Evidence
$ cat .sdlc/work/275-landing-question-sets-impact/build/round-1.gate.md
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_train.py tests/test_metrics.py -k "impact or yes_with or question or shown or landed"
$ rg -n "yes, with a fix" plugins/ README.md
