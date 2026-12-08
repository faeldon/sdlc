- KEPT: test: C1: .sdlc/work/312-split-sdlc-py/checks.md:13: the R13 check exits 0 when `scripts/sdlc.py` has no diff, so decide in `END` and let empty input fail

## Notes

- **The defect:** `awk`'s only rule never runs on empty input, so the check exits 0. A full revert of `sdlc.py` would pass it, which contradicts the section's own text: "Only putting the moved code back would bring the net deletions under 600".
- **Why `untouched` doesn't apply:** `checks.md` is this change's own new file, in its untracked change folder. The problem is not pre-existing.
- **The requirement itself is met:** `git diff --numstat` shows 65 added and 807 deleted in `scripts/sdlc.py`, a net 742. Only the check needs fixing, not the code.
- **What I ran:** `git status`, `git diff --numstat`, and both `awk` forms on empty and sample input. The suggested form fails on empty input and passes on 65/807. I did not run the `checks.md` section commands or the gate.
