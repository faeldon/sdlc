VERDICT: PASS

The `docs/REFERENCE.md` paragraph kept last round was reworked, and it now matches the code. I raise nothing new.

## Notes
- **Kept change:** the paragraph said a bot's and a fork's pull requests are "the person's, listed first", and that anyone else's reads `waits on its author` or `waits on review`. `_unowned_step()` behaves that way, case by case:
  - A stopped pull request (conflict, changes requested or checks failing) from a bot reads `fix or close it on GitHub` and is the person's. A fork's or a member's reads `waits on its author` and is not.
  - Without approval, a bot's or fork's is `/sdlc:review-pr N`. A member's is `waits on review`.
  - With approval but auto-merge off, a bot's or fork's is `merge it on GitHub`. A member's is `waits on its author to merge it`.
  - With auto-merge on, a bot's or fork's is `update its branch on GitHub`. A member's is `waits on its author`.
  - The person's own pull requests are not special-cased. They come out as a member's, so they read as information only, as the paragraph says.
  - `unowned_proposals()` sorts the person's first, then by number, as the paragraph says.
- **R1, branches only named like a change** (such as `120-hotfix`): `_owned_branch()` counts a branch as owned only when it is in `owned`, is `RELEASE_BRANCH`, or matches a record's branch. A fork's is never owned. So a branch only named like a change is listed, as the doc says.
- **Gate:** `build/round-2.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, `Scope: round`). I did not run it again.
- **`checks.md`:** I expect R16, R17 and R18 to pass. Each is a set of `grep` lines for claims the docs, skills and docstrings make. I did not run them. I read `docs/REFERENCE.md`, which carries R18's REFERENCE greps, and spot-checked the `scripts/sdlc.py` docstring. I did not re-read the triage and status skills, `CONTRIBUTING.md`, `FEATURES.md`, `pr_reading.py` or `board.py`, so those greps are unchecked.

## Evidence
I read the reworked REFERENCE paragraph, lines 1862–1895 of `docs/REFERENCE.md`. I compared it line by line with `_unowned_step()`, `unowned_proposals()` and `_owned_branch()` in `scripts/sdlc.py`. I ran `uv run --group dev pytest tests/test_pr_reading.py -q -k unowned`. It gave 12 passed, 145 deselected. This one named test selection is not a rerun of the gate.
