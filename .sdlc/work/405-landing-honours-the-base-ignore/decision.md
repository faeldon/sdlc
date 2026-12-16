DECISION: READY

**Why:** All five reviewers returned `VERDICT: PASS` in round 1. The plan's single slice is built and tested: `test_a_landing_leaves_out_what_the_base_ignores`. D1 and D2 are both ticked as seen by the person. The one open item is the builder's own note about a related signal that the intent scoped out.

**Open items:** none. No CHANGE is unresolved.

**Decisions to confirm:** none. D1 and D2 are ticked, and there are no open defaults.

**For the person at ship:**
- Start with `plugins/factory/scripts/landing.py`, which is on `[review] sensitive`. Read `_base_ignored()`. It must read the ignore rules only from the base's committed tree, never from the worktree. Failures must fall back to refusing as today. Also read the three callers: `_untracked_outside()`, `_ship_args()` (which adds `--leave`) and `_amend_record()`.
- `factory.py` also changes: `ls-tree` goes into `_GIT_KEPT` and `check-ignore` into `_GIT_PASSED`. The intent's Affected list didn't name this file. The person saw and accepted it as D2.
- No published interface is touched beyond what the intent covers.

- IMPACT: patch — a landing's own ignored gate output no longer stops its train; nothing anyone receives changes otherwise.

- UNDONE: The review-staleness signal (`land_unreviewed()`, through `factory._tree_hashes()` and `_changed_with_fork()`) still counts an untracked file the base ignores as "changed since its last review", and the build-round snapshot records it. So a gate's output written before the commit takes an `auto` landing away (the gate is the person's), and a relanded change carrying such output asks the person. This change covers the untracked and dirty checks alone, as its intent scopes; the test lands as the person for that reason. → seed: The review-staleness signal honours the base branch's ignore rules
