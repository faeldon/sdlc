DECISION: READY

**Why:** Every Outcome item is built and tested. All five reviewers return PASS in round 1, with no Critical, High or open findings. The round gate is green. The builder showed each piece can fail by forcing it to pass and watching tests go red. No spec was needed at Tier 1. There is no `decisions.md` and no unticked `notes.md` item.

**Open items:** none. The four nits are optional and not blocking:
- code: `_history_highest` reads `git log --all`.
- test: `land-check` has no refusal case for the `numbers above history` line.
- docs: a host that skips `pr-check` can still set `land = "pr"` with a file register.
- security: a bogus `Close 99999-x` subject on a fetched branch would make the "open and close N" advice huge.

**Decisions to confirm:** none.

- SHOWN: `scripts/closing.py` is a `[review] sensitive` path, and all reviewers ran on it — it is the usual risk signal for the landing.
- SHOWN: the builder added no new tracker method and used the existing `next_guess()`, so the intent's Approach differs from what was built. Core still never calls `gh`, and the Outcome is met.
- SHOWN: branches with no worktree are not counted as used numbers, matching `next_id()`, even though the intent mentions branches. This is deliberate, so a branch like `2024-cleanup` can't inflate the count.
- SHOWN: the `land-check` refusal is tested for the register line only. The numbers line shares the same `required` list but has no refusal test.
- SHOWN: `pr-check` now exits 1 for any repo on a file register. The tests' pull-request fixture was moved to the issues register for this reason, and this is the intended behaviour change.

**For the person at ship:** look first at `cmd_pr_check()` and `_numbers_line()` in `scripts/closing.py`, then the *To switch* and *Its limits* edits in `docs/REFERENCE.md`. The change touches no published interface beyond `pr-check`'s output, which the approved intent names under *Affected*.

- IMPACT: minor — a repo on a file register or with GitHub numbering at or below its used numbers now fails `pr-check`, `land-check` and `train --begin`. Someone holding the previous release newly gets these two checks and has to move the register or raise GitHub's numbers before switching to `land = "pr"`.
