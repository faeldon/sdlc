I'm changing the order so 733 stacks first and 695 goes on top of it.

- **The overlap doesn't pick an order.** Both changes edit `plugins/factory/scripts/factory.py` and `plugins/factory/scripts/landing.py`, so each overlaps the other, and the "overlapped changes go first" rule favours neither.
- **No dependencies.** Neither change depends on the other, so either order is allowed.
- **Size and risk decide it.** 695 is the larger and riskier change: +298 -229 across 19 paths, five of them sensitive (`autopilot.py`, `landing.py`, `closing.py`, `land_change.py`, `register_github.py`). 733 is +237 -37 across 8 paths, and only `landing.py` is sensitive.

With 695 on top, a red tip from its wide spread of edits doesn't stand under 733's narrower one. If 695 has to be put back, 733 still sits clean on the base branch.

No change has become ready since the train began, so there's nothing to add.

RULING: ORDER 733-a-landing-trusts-only-what-a-patch-round-did, 695-a-feature-change-leaves-agents-md-alone
WHY: the two overlap each other equally (factory.py, landing.py) and neither depends on the other, so the larger, riskier 695 (19 paths, 5 sensitive) goes last, above the narrower 733 (8 paths, 1 sensitive)
