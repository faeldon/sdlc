# 398 — Plan

> Tier 1, but its Approach touches more than a couple of files, so it gets a plan.

## Files to change

- Deleted: `.sdlc/round-tests.py`, `.sdlc/round-corpus.py`, `.sdlc/round-corpus.json`,
  `tests/test_round_tests.py`.
- `round-check.sh`: shebang, a header naming it a stand-in kept until no base names it,
  `set -euo pipefail`, `cd` to its folder, `exec ./check.sh`. Mode 100755 kept.
- `.sdlc/config.toml`: drop `round_check` and its two comment lines; drop `round-check.sh` and
  `.sdlc/round-tests.py` from `[review] sensitive`; reword and rewrap the comment.
- `.sdlc/SDLC.md`: *The gate and the slow gate* says a build round's gate is `./check.sh`.
- `tests/test_windows.py`: the two scripts out of `SCRIPTS`.
- `tests/test_factory_depth.py`: `test_the_gate_itself_is_reviewed_in_depth`, the `check.sh` pin
  that `tests/test_round_tests.py`'s last test held, through `sdlc.risk_paths()` as its
  neighbour does.

## Work order

One slice: the deletion and every edit go together, since the windows tests open the deleted
scripts and the config's `round_check` names the stand-in.

## Tests

- The outcome "a test still pins `check.sh` on `[review] sensitive`":
  `test_the_gate_itself_is_reviewed_in_depth`, seen red with `check.sh` taken off the list.
- Everything else only a revert could break: `checks.md`.

## Rollback

`git revert` undoes it all; nothing is written outside the repo.
