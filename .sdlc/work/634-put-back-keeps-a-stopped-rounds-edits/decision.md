DECISION: ESCALATE

**Why:** Every requirement, R1 to R10, has code and a test or `checks.md` check that would fail without it. All four reviewers returned PASS, and the round gate passed. The security reviewer found one Medium, though, and it breaks R4 (a left edit never goes into a commit). I won't let it land unseen. A Low in the same area (`unlink` through a symlinked parent, or on a path that became a directory) also stays open for the person.

**Open items**
- Security reviewer, Medium: a staged rename lets part of a left edit into a commit (`_stray_paths()` and `_amend_record()`).
- Security reviewer, Low: `_clear()` and `_give_back()` call `unlink` without guarding against a symlinked parent or a path that is now a directory.

**Decisions to confirm**
- SETTLED: D1: spec R9 says a `leave` path is "neither refused nor staged" and R4 forbids committing a left edit. The code unstages it, and `test_amend_record_leaves_what_it_is_told_to` covers it. The code reviewer found the code matches the default.

**Other reasons to escalate**
- ESCALATED: look: plugins/factory/scripts/train.py `_stray_paths()` and landing.py `_amend_record(leave=…)`. After `git mv a b`, only `b` counts as a left path, so `a`'s staged deletion goes into the `kept` commit. That puts an unreviewed deletion in a commit, against R4 and REVIEW.md's "a commit that stages what the change didn't write". The reviewer proposes counting a rename's or copy's old path as a left path too, plus a test that stops a round after `git mv`. The person decides whether to accept it as built, file it in the register, or send it back for a fix.
  - RISK: medium: an unapproved deletion is committed on the change's landing commit, and a later refused step leaves it there.
- ESCALATED: look: plugins/factory/scripts/train.py `_clear()` and `_give_back()`. `unlink` can follow a symlinked parent and delete outside the worktree. It raises a traceback instead of returning a `why` when a path has become a directory. The reviewer rates the symlink case Low, since a builder able to set it up can already run any shell command. `put_back_from` still names the tree, so no edit is lost.
  - RISK: low: a stray delete outside the worktree in an odd symlink case, or a traceback where a refusal is expected.

**What the person should see at the landing**
- SHOWN: `TRAIN_GIT_BOUND` goes from 546 to 547 for the one added `git status` in the put-back — the budget bump is deliberate.
- SHOWN: the left edits are held in an unreferenced tree, so `git gc` can prune it after about two weeks. It is needed only if a put-back dies between its clear and its re-apply.

**For the person at ship**
- Look first at `train._put_back()` in plugins/factory/scripts/train.py: the order is check, record `put_back_from`, amend, clear, reset, carry, re-apply.
- Then look at `landing._amend_record(leave=…)`.
- The change touches no published interface the person hasn't approved. It adds an `edits` field to `train --eject` and `--stop` output, which the spec's R8 names.

- IMPACT: patch — a train now keeps a stopped round's edits uncommitted where it used to refuse the put-back. No config, command or format changed.

- UNDONE: R6's refusal names `train --eject <NNN>` as the way on, and `--stop` reports the same words (as the spec asks), though a stopped train has no change left to eject: after a `--stop` the way on is to keep or discard the edits and reset the branch by hand. The 581 "won't apply" refusal has the same gap. A wording for `--stop` alone would need `_put_back()` to know its caller. → seed: Give `train --stop` its own refusal wording for left edits that won't apply
- UNDONE: A left path whose staged content differs from its worktree content is carried as the worktree has it (`worktree_tree()` reads the worktree); the staged version is left only as an unreferenced blob. Only a put-back whose git step refuses gives the index back as it was (R7). → dropped: the worktree content is what the person sees and the limit is documented. Carrying the worktree's version loses no work the builder left in its checkout.
