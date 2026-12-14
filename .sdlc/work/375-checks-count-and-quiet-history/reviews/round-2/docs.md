VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:681: the `reviewer-code` row could say it "reads `checks.md`, never runs it", as the `reviewer-test` and `reviewer-behaviour` rows do {docs S low}

**The kept change was made:** `docs/REFERENCE.md:319` now says "every measured block that held 2 seconds or more adds the cores it used to". This matches `_use_end()` (`wall >= HISTORY_MIN_WALL`, 2.0) and the factory README's machine-history paragraph. The rest of that paragraph is unchanged and still holds.

**Done well:** the rework is exactly the one-line edit asked for. The reference and the factory README now give the same floor.

D1 (the 2.0 s floor) is still an open default in `decisions.md`. If the person picks another value, change the number in both docs.

**Read:**
- **Change folder:** `decisions.md`, the round 1 `reviews/round-1/docs.md` and `verified.md`.
- **Diff:** `git status`, `git diff --stat`, and the diffs of `docs/REFERENCE.md`, `plugins/` and `tests/`.
- **Docs:** lines 290–350 of `docs/REFERENCE.md`. I also grepped `docs/`, `README.md`, `AGENTS.md`, the factory README and `factory.py` for the history wording, and checked the reviewer rows in the factory README.
- **Commands:** only `git`, `ls`, `cat`, `sed` and `grep`. I ran no tests or gate.
