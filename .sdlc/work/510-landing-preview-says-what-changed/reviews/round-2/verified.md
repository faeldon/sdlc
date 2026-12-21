- KEPT: docs: C1: plugins/factory/skills/land/SKILL.md:191-193: the Step 2 paragraph has a line of 156 columns, "stop. Ask its `question` literally, as printed; never word your own. It is the short form: one line saying what the yes does, a `⚠ ` line for each fact on". It should be rewrapped near 100 columns.

## Notes
- I read the file and measured line lengths. I ran no tests and did not run the gate.
- The `Settled:` text lists three items: the R4 test, the `read_shown` entry test and the AGENTS.md pointer. They are earlier answers, not this round's changes, so I gave them no lines.
- The prior-round fixes are in the diff:
  - Tests for the R4 `0 gone` and multiples cases are at tests/test_land.py:7730 and 7763.
  - The test for a record whose entry lacks `lines` is at tests/test_land.py:7531, and `read_shown` checks each entry.
  - AGENTS.md:299 adds the `land-check --asking` pointer, and :349 now says "read-only but under `--asking`".
