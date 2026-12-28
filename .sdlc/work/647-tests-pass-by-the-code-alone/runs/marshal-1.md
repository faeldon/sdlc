The three overlapping changes go first, smallest to largest, and 647 goes last because it is the only one with a sensitive path.

- **The overlapping three:** 648 (+86 −21), 649 (+202 −11) and 650 (+310 −66) each overlap the other two. All three touch `scripts/run_records.py`, and all three touch `plugins/factory/README.md`. Smallest first means each larger change stacks on the smaller ones, and a conflict shows up on the change that brings the most new code.
- **647 last:** it overlaps nothing and is small (+31 −4). But it edits `plugins/factory/scripts/train.py`, which is on the sensitive list, so it is the one risky change.
- **Dependencies:** none of the four depends on another, so this order breaks no dependency.
- **Joining:** no change has become ready since the train began, so there is nothing to add.

RULING: ORDER 648-checks-and-skips-read-what-they-say, 649-echoed-defaults-open-no-patch, 650-holds-wait-only-on-code-they-use, 647-tests-pass-by-the-code-alone
WHY: 648, 649 and 650 all overlap each other on scripts/run_records.py and plugins/factory/README.md, so they go first, smallest to largest. 647 overlaps nothing but edits plugins/factory/scripts/train.py, which is sensitive, so it goes last. No change depends on another.
