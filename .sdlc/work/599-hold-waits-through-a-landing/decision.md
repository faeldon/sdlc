DECISION: READY

**Why:** The change meets both Outcome points. A mid-rebase worktree now reads `waits`, and so does a live or proposed train member that has no branch out. A `Close` commit on the base branch still wins. The code, behaviour and docs reviewers all returned PASS in round 1. The behaviour reviewer swapped in the old `holding.py` and both new tests failed, so each fails without the fix. The round gate recorded PASS. Nothing was raised for the person, and the build follows `plan.md`.

**Open items:** None. The three nits (F1–F3) are weighed minor, below the factory's filing bar. None of them is an open finding.

**Decisions to confirm:** None. There is no `decisions.md` and no open default.

- SHOWN: The `cmd_start()` second guard was left out, as the intent recommended. Ids that name nothing still read `unknown`, and an ejected train member goes back to `unknown`, so a typo'd id still reaches the person. — It is the one open question in the intent, and it was settled as no.
- SHOWN: Three minor nits are recorded in `findings.md`. `_change_trees()` lists worktrees twice, `_being_landed()` uses a `# fmt: skip` comprehension, and one README sentence could use a paragraph break. — They were weighed low value and not filed.

**For the person at ship:** Start with `plugins/factory/scripts/holding.py`: `_change_trees()`, the new `_being_landed()` and `dep_states()`, where the `closed` check comes before the train check. The tests are `test_a_dependency_mid_rebase_still_waits` and `test_a_train_member_with_no_branch_out_still_waits` in `tests/test_holding.py`. The `MEMBER_READERS` row in `tests/test_train_lifecycle.py` pins the new reader. No published interface is touched, and `factory.worktrees()` is unchanged.

- IMPACT: patch — a hold's wait now survives the landing it waits on instead of voiding the person's yes. Nothing anyone holding the previous release must change, and nothing is newly available.

No `notes.md` exists, so there are no `- [ ]` items to give a disposition, and no irreversible paths were named.
