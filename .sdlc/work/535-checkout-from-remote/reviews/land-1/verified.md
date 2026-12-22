- KEPT: code: C1: scripts/closing.py:2263 (`_read_proposal`): after `checkout`, a teammate's commit on the open pull request isn't offered for folding, and close instead prints a force-push that would delete it
- KEPT: docs: C2: docs/REFERENCE.md:1689: add under **Its limits** that `checkout` refuses a branch with a teammate's commits on top of its `Close`, and say how to go on

## Notes

**What I ran:** only read-only commands: `git diff f42d4078…HEAD` and `git status`, and reads of the change's records and of `scripts/closing.py`, `scripts/sdlc.py`, `scripts/trackers/github.py`, `docs/REFERENCE.md` and `tests/test_checkout.py` (its function list). I ran no tests and not the gate, so both calls come from reading the code.

**C1:** the path holds from end to end.
- A checkout's entry has `pushed` and maybe `url`, but no `number`. Once the head moves, `_read_proposal()` returns before setting `c.answer` or the number.
- `_sort_fixups()` then takes the "nothing is proposed" branch and lists no fixups.
- The commits land in `c.foreign`, with `_by_hand()`'s `--force-with-lease` back to the `Close` commit.
- A branch refreshed on another machine would still be refused as rewritten with the suggested fix, because none of what this machine pushed is under its tip.
- **Entry with no `url`:** this happens when GitHub couldn't be read at checkout. Matching on the link alone doesn't cover it, so the builder needs the second half of C1's fix: cover that entry too, or don't suggest removing the commits for it. C1's proposed test would settle the behaviour.

**C2:** `_checkout_commit()` reads a `Close` only at the branch's tip. With a teammate's commit on top, it looks for `intent.md` in a tree where the `Close` has already removed it, and refuses. The suggested remedy works: once close folds the commits on the proposing machine, the tip is a `Close` again.
