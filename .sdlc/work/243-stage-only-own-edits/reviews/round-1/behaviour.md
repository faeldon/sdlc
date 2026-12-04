VERDICT: PASS

## Notes
- The spec names no command a person would run, so I ran the closest paths, which are the change's own tests for R1–R10.
  - All seven named tests exist: three in `tests/test_sdlc.py`, three in `tests/test_register_lands.py`, one in `tests/test_skills.py`.
  - The resolve tests in `test_sdlc.py`, `test_register_lands.py`, `test_push.py`, `test_resolve.py` and the portable R6 test all pass.
  - `test_push.py` passed with no edits to its tests, which covers R10.
- The round's gate record, `build/round-1.gate.md`, says `GATE: PASS`. I did not run the whole suite myself.
- There is no `checks.md` in the change folder, so there were no acceptance checks to read.
- I raised no PREEXISTING failures.

## Evidence
$ head -3 .sdlc/work/243-stage-only-own-edits/build/round-1.gate.md
```
GATE: PASS

## Attempt 1
```
exit: 0

$ uv run --group dev pytest -q -n 4 tests/test_register_lands.py tests/test_push.py tests/test_resolve.py tests/test_skills.py -k "resolve or register or close or push or conflict or rerun" 2>&1 | tail -8; echo "exit: $?"
```
68 passed in 8.25s
```
exit: 0 (this is `tail`'s code, not pytest's; the output shows 68 passed)

$ uv run --group dev pytest -q tests/test_sdlc.py -k "resolve" 2>&1 | tail -8; echo "exit: $?"
```
10 passed, 290 deselected in 5.74s
```
exit: 0 (this is `tail`'s code, not pytest's; the output shows 10 passed)

$ uv run --group dev pytest -q -m portable tests/test_register_lands.py 2>&1 | tail -4; echo "exit: $?"
```
1 passed, 14 deselected in 0.76s
```
exit: 0 (this is `tail`'s code, not pytest's; the output shows 1 passed)

$ grep -c "def test_resolve_continue_stages_edits_outside\|def test_resolve_outside_never\|def test_resolve_refusal_names\|def test_ship_conflict_says_edits\|def test_close_commits_only_its_own\|def test_close_leaves_a_register\|def test_a_failed_close_commit_keeps" tests/*.py | grep -v ":0"; echo "exit: $?"
```
tests/test_sdlc.py:3
tests/test_register_lands.py:3
tests/test_skills.py:1
```
exit: 0
