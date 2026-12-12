- KEPT: code: C1: scripts/retro.py:921: each cause's dollars are rounded to 4 places separately, so a $0.10 three-way split sums to 0.0999 against a part of 0.1 (breaks R7); keep 6 places in the block, round to 4 only in `_rework_text()`, and add a three-way test
- KEPT: code: C2: scripts/retro.py:924: `rounds` counts `(change, None)` as a round sent back; count only shares with `sent` set, and assert `rounds` 0, `runs` 1 for a rework row with no sender
- KEPT: test: C3: tests/test_retro.py: add an R3 case with a sender outside the `rework` part (a first-round `decided` run) and a later-round `build` follower; no current test covers either
- KEPT: test: C4: tests/test_retro.py: every cause's `rounds` and `changes` is 1 in the R7 fixture; add a case that tells them apart (`rounds` 3, `changes` 2)
- KEPT: test: C5: tests/test_retro.py: the R9 ordering assertion still passes without `rank`; render a block where `other` and `unattributed` have the most dollars and assert they print last
- KEPT: test: C6: tests/test_retro.py: no R5 case separates largest remainder from first-in-`REWORK_CAUSES`; add one `code` and two `test` KEPT lines on $0.10 and assert 0.033333 and 0.066667
- KEPT: test: C7: tests/test_retro.py: no fixture has a change left out of `waste` that has a `rework`-part row; add one and assert the block's `causes`, `n` and sums don't move

## Notes

- **What I ran:** I read `intent.md`, `spec.md`, `plan.md`, the gate record, `git status` and the diff of `scripts/` and `tests/`. I ran no tests; all seven claims settle by reading.
- **Gate:** the build round's `./round-check.sh` passed on attempt 2. Attempt 1 failed on one coverage-line assertion.
- **C1:** the three shares are 0.033334, 0.033333 and 0.033333, and each rounds to 0.0333. Minutes are already in ten-thousandths, so only dollars are affected.
- **C2:** the spec's Design can be read as giving a follower with no sender `sent` R−1. The code sets None, and R4 says no run sent that round back, so not counting it as a round is consistent with R7. The fix must still count `002`'s unrecorded `rework` run, which has `sent` 1 and keeps `unattributed` at `rounds` 1.
- **C6:** with one `code` and two `test` lines, the exact shares are 33333.33 and 66666.67 micro-dollars. The leftover unit goes to `test`, while a first-in-order rule would give it to `code`.
