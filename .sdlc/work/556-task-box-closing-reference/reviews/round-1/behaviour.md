Running the last check is done; I'm writing up the behaviour review now.

VERDICT: PASS

## Notes

- **No `checks.md` and no `spec.md`:** this is a Tier 1 change with no acceptance checks to read, so I ran what the intent's Approach and Outcome describe.
- **The named test command:** `tests/test_pull_request.py -k defused` gave 148 passed.
- **The Outcome, run directly against `defused()`:** 360 combinations of 10 marker forms, 3 boxes, 4 reference forms and 3 keywords were each quoted. A second pass added nothing, and the only characters added were backticks.
- **Left as they were:** `see\n- [ ] #12` was unchanged, and a link after a marker still read as a link.
- **Speed:** runs of 5,000 repeated markers, boxes or stars each finished within 0.01 s.
- **Not tried:** I didn't check whether GitHub itself closes an issue through a task box. The intent says this isn't needed.
- **Suite:** I relied on the round's gate record (`build/round-1.gate.md`, PASS, `Scope: round`) and did not run the whole suite.

## Evidence

$ uv run --group dev pytest tests/test_pull_request.py -q -k defused 2>&1 | tail -8
$ uv run --group dev python -B -c 'import runpy; d = runpy.run_path("scripts/trackers/github.py")["Tracker"].defused; [print(repr(t), "->", repr(d(t))) for t in ("Fixes:\n- [ ] #12", "Fixes:\n- [x] #12", "Fixes:\n> * [X] o/r#12", "see\n- [ ] #12")]'
