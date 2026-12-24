- KEPT: docs: C1: docs/REFERENCE.md:391: the five-minute limit reads as shared by `status` and the board, but each applies it on its own, so GitHub can be asked twice in five minutes; say "each ask", at most twice with both in use

## Notes
- **What I ran:** only read-only commands: `git status`, `git diff` and greps, plus reading `scripts/pr_reading.py`, `pull_readings()` in `scripts/board.py`, the spec's *The board* section, `checks.md` and the gate record (`GATE: PASS`). I ran no tests.
- **Why C1 holds:** the board reads `status`'s cache, but `status` can't see the board's in-memory reading. If the board reads first, `status` asks again. The spec and `pr_reading.py`'s docstring both say this can happen.
- **Keeping the check green:** the proposed wording still contains "at most once every five minutes". The check collapses whitespace before matching, so rewrapping the paragraph is safe.
- **Same shorthand elsewhere, not part of C1:**
  - `docs/FEATURES.md:59` says "read at most once every five minutes".
  - `AGENTS.md:199` and `:342` say "once in `PR_EVERY`".

  The builder could fix these in the same pass, but I didn't count them as changes.
