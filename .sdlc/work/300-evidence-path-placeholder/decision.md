DECISION: READY

**Why:** The round 1 fault, where a citation could borrow another checkout's run, was fixed in round 2 with a test, and all three round 2 reviews pass. The round 2 gate (`./check.sh`) is green. The build departs from the intent's "normalise on both sides" line, and `plan.md` explains why: that approach broke the intent's own no-borrowing outcome.

**Open items**
- None. No CHANGE is unresolved.
- The docs reviewer's README nit (`plugins/factory/README.md:351`) was recorded as minor in `findings.md`.

**Decisions to confirm**
- None open. D1 was settled by an earlier approver, not by you, and the build still follows it: the behaviour brief says to cite a variable as it ran, and the check expands no variables.

**For the person at ship**
- **Start with `_cloned()` and `BARE_CLONE_RE` in `plugins/factory/scripts/evidence.py`.** A bare `<path-to-clone>` stands for the main checkout or this change's own worktree, and is judged on whichever ran later. So a red worktree run followed by a green main-checkout run passes when cited that way.
- **The match is narrower than the first outcome's wording.** A bare `<path-to-clone>` never stands for another change's worktree. A citation that spells that worktree out still matches its runs.
- **Path matching alone would not have saved the 288 and 293 mends.** The plan says their first runs also cited a variable's value in place of the variable. Only the new sentence in `reviewer-behaviour.md` addresses that (D1), so this change relies on the reviewer following it.
- **The negated-pipefail rule** is a small condition in `_part_exit()`.

- IMPACT: patch — the factory's evidence check now accepts a path-placeholder citation it used to refuse, and no longer reads a later pipeline stage's failure as a negated command's; nobody has to do anything differently.

- UNDONE: pre-existing: plugins/factory/scripts/factory.py:4298: `_placeholders()`, given a worktree, doesn't write the main checkout's path as `<path-to-clone>` when that path goes through a symlink. In a scratch repo the path through the link came out as `<tmp>/…/link/repo/x`, while the resolved path came out as `<path-to-clone>/x`. → bug: low: plugins/factory/scripts/factory.py: _placeholders() misses a main checkout path that goes through a symlink
