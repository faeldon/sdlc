I'm keeping the current order: 645 stacks first, then 646.

- **Overlap:** each change overlaps the other, in `check.sh` and `docs/CONTRIBUTING.md`, so the "overlapped goes first" rule doesn't settle the order.
- **Size and reach:** 646 is about three times larger (+300 −27 against +106 −8) and touches more of the repo: `AGENTS.md`, `tests/conftest.py` and the round-gate tests. That makes it the one to stack last.
- **Sensitive paths:** 645 has more of them (`check.sh` and `tests/remote_gate.py`), but its edits are small and confined to the failed-gate and bisect handling. 645's own build notes leave the "static set" to 646, which suggests 646 is meant to build on top of 645, not the reverse.
- **Dependencies:** neither change depends on the other, so either order is allowed.

No change has become ready since the train began, so there is nothing to add.

RULING: CONTINUE
WHY: the two changes overlap each other, so I'm ordering by size. 645 is small and narrow and goes first. 646 is about three times its size and touches `AGENTS.md`, `tests/conftest.py` and the round-gate tests, so it stacks last, on 645's `check.sh`. Neither depends on the other.
