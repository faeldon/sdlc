Proposed order: **699, 715, 690**.

- **699** goes first. It is a +4/−4 doc edit to `docs/FEATURES.md`, overlaps no other change and touches no sensitive path. Landing it first means it doesn't wait behind anything.
- **715** goes second. It is medium-sized (+315/−19) and edits two sensitive paths: `scripts/register_github.py` and `scripts/trackers/github.py`. Its only overlap is with 690, on `docs/CONTRIBUTING.md` and `tests/test_register_github.py`.
- **690** goes last. It is the large, risky one (+2146/−1832, sensitive `scripts/closing.py`, 21 paths), and stacking it on top of 715 is what "large or risky last" asks for. If 690's gate goes red, the two smaller changes underneath can still close cleanly.

None of the three depends on another, so this order breaks no dependency. No change has become ready since the train began, so there's nothing to add.

RULING: ORDER 699-review-commands-weighed, 715-register-edits-reach-their-issue, 690-release-and-record-landings-in-their-own-modules
WHY: 699 is a tiny doc edit that overlaps nothing, so it goes first; 690 is by far the largest change, edits the sensitive closing.py, and overlaps 715 on CONTRIBUTING.md and test_register_github.py, so it stacks last, on top of 715; none depends on another.
