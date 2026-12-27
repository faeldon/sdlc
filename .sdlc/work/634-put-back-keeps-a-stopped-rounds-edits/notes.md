# Notes

- [x] R6's refusal names `train --eject <NNN>` as the way on, and `--stop` reports the same words → seed: 2026-12-27-29
  (as the spec asks), though a stopped train has no change left to eject: after a `--stop` the way
  on is to keep or discard the edits and reset the branch by hand. The 581 "won't apply" refusal
  has the same gap. A wording for `--stop` alone would need `_put_back()` to know its caller.
- [x] A left path whose staged content differs from its worktree content is carried as the → dropped: the worktree content is what the person sees and the limit is documented. Carrying the worktree's version loses no work the builder left in its checkout.
  worktree has it (`worktree_tree()` reads the worktree); the staged version is left only as an
  unreferenced blob. Only a put-back whose git step refuses gives the index back as it was (R7).
