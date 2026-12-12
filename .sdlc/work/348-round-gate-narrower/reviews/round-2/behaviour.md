VERDICT: PASS

The end-to-end selector does what the spec says on the paths I ran, and last round's behaviour finding is fixed.

## Notes

**Selections:**
- **`docs/REFERENCE.md`:** 19 files, with none of `test_train.py`, `test_land.py`, `test_archive.py`, `test_factory_loop.py` or `test_autopilot.py`.
- **`guide/review.md`:** 12 files, `test_feature_map.py` among them.
- **Code change to `retro.py`'s `_spec_band` (scratch clone):** 14 files, with neither `test_train.py` nor `test_land.py`. The selector on `main` picks 23.
- **Docstring-only edit to `cmd_verdicts` (scratch clone):** 28 files including `test_round_tests.py`. The selector on `main` picks 35.
- **Comment-only edit in `parking.py` (last round's finding):** `test_factory_agent.py` is now selected. `test_mend_causes_decide_nothing` fails on that scratch edit, as it should, so the failed pytest run under Evidence is expected and is not a fault in the build.

**R12's cap:** the spec says at most 20 and the build pins 27. That is the open default D1/D2 in `decisions.md`, so I don't raise it again.

**Checks:** the change folder has no `checks.md`, so there are no acceptance checks to assess.

**Suite:** the gate record `build/round-2.gate.md` is PASS with `Scope: round`. I did not run the whole suite.

**Limit:** I did not run the tests that only `main`'s selector picks on the three scratch edits. I searched the tests and their helpers by pattern for reads of script source, and found no further miss.

**Scratch work:** all edits were made in a temporary clone outside the repo. I edited nothing in the worktree.

## Evidence

$ cd <path-to-clone> && SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py

$ cd <path-to-clone> && uv run --group dev pytest tests/test_round_tests.py -q -n auto

$ cd <path-to-clone> && SDLC_CHANGED=guide/review.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py

$ S=<tmp>/tmp.UuHsqEu4Po; cd $S/c && for w in parking verdicts retro; do git checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py $w $S/c && f=$(git diff --name-only -- scripts plugins) && SDLC_CHANGED=$f SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py > $S/new-$w.txt && SDLC_CHANGED=$f SDLC_FORK=HEAD uv run --quiet --script .sdlc/old-round-tests.py > $S/old-$w.txt && echo "== $w ($f) new $(wc -l < $S/new-$w.txt) old $(wc -l < $S/old-$w.txt)" && cat $S/new-$w.txt && echo "-- only old:" && comm -13 $S/new-$w.txt $S/old-$w.txt | tr '\n' ' ' && echo; done; git checkout -q -- scripts plugins

$ S=<tmp>/tmp.UuHsqEu4Po; git -C $S/c checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py parking $S/c && git -C $S/c diff -- scripts plugins

$ cd <tmp>/tmp.UuHsqEu4Po/c && SDLC_CHANGED=plugins/factory/scripts/parking.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py

$ cd <tmp>/tmp.UuHsqEu4Po/c && uv run --group dev pytest tests/test_factory_agent.py -q -k test_mend_causes_decide_nothing
