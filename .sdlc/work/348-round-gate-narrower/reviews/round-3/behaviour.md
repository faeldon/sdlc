VERDICT: PASS

The selector does what the spec says on every path I ran, and the change kept last round was made.

## Notes

**The kept change:** a local, loop or alias name passed to a helper is now read from what the caller assigns it. My probe's helper used `rglob`, and `lists()` returned True for `skills/ship/SKILL.md` in the local, loop, alias, keyword, tuple-unpack and comprehension shapes. It returned False for a folder built on `tmp_path`, which is right.

**Selections:**

| Change | New selector | `main`'s selector |
| --- | --- | --- |
| `docs/REFERENCE.md` | 19 files, none of the five landing tests | not run |
| `guide/review.md` | 12 files, including `test_feature_map.py` | not run |
| Code edit to `_spec_band` in `retro.py` | 14 files, neither `test_train.py` nor `test_land.py` | 23 files |
| Docstring edit to `cmd_verdicts` | 28 files | 35 files |
| Comment edit in `parking.py` | 25 files, including `test_factory_agent.py` | 24 files |

The last three rows are scratch edits in a temporary clone, which held this round's selector and tests.

**R12's cap:** the 28 files for `cmd_verdicts` include `test_round_tests.py`, which the cap doesn't count, so this is 27, equal to `PROSE_CAP`. The spec's figure was 20; that is the open default D1/D2 in `decisions.md`, so I don't raise it again.

**Checks:** the change folder has no `checks.md`, so there are no acceptance checks to assess.

**Suite:** the gate record `build/round-3.gate.md` is PASS with `Scope: round`. I did not run the whole suite.

**Limit:** I did not run the tests that only `main`'s selector picks on the scratch edits.

**Worktree:** I edited nothing in it. The clone and probe scripts are in a temporary directory outside the repo.

## Evidence

$ cd <path-to-clone> && SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py

$ cd <path-to-clone> && uv run --group dev pytest tests/test_round_tests.py -q -n auto

$ cd <path-to-clone> && SDLC_CHANGED=guide/review.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py

$ cd <path-to-clone> && uv run --quiet --group dev python <tmp>/tmp.P7hpHq7iVl/probe.py "$PWD"

$ sh <tmp>/tmp.P7hpHq7iVl/run.sh
