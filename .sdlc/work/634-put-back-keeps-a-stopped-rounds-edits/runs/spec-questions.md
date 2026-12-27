
- **Resolved: does a stopped round's diff apply to the pre-train commit, which lacks the stack's
  rebase?** The code answers this: the put-back doesn't assume it applies. It checks, the way
  `_round_diffs()` (`plugins/factory/scripts/train.py`) already checks done rounds: a three-way
  apply in a scratch index on the pre-train commit, after the done rounds' diffs. Where it fails,
  the put-back refuses and names the paths (R6).
- **Resolved, for you to confirm: carry or refuse?** The spec follows the notes' leaning: carry the
  edits where they apply three-way, and refuse naming the paths where they don't. The intent leaves
  this to you. If you want always-refuse instead, R2, R3, R5, R7 and R8 shrink to "refuses naming
  the paths, nothing moved", and R6 becomes the only behaviour.
- **Left for you: what a carried change's next landing does with its left paths.** A later patch
  round records its `BASE-TREE` with the carried edits already in it, so its own diff doesn't count
  them. A left path that the next round doesn't touch again stays uncommitted, and the landing
  refuses it, as it refuses any stray path today. This spec leaves that guard as it is. Making the
  next round claim carried paths would be a change of its own.
- **Named: 614's R11 test reads 581 R15 the other way.** Its docstring says "a change whose round
  left edits is never put back", which treats refusal as the intended behaviour. The intent's
  Outcome takes the stance that the half-way state is the bug, and either end state is fine. This
  spec puts such a change back when its edits apply, and R10 updates that docstring.
- **Notes accounted for.** The Tier 2 reasoning matches the intent's frontmatter. Carrying where
  the edits apply and refusing otherwise is the design: R2 to R6. Keeping a stopped round's edits
  uncommitted and never amended is R4. The notes and the intent don't disagree.
- **Autopilot.** It goes through the same `_put_back()`, so it gets the same behaviour with no
  branch of its own. Autopilot never opens a patch round, so under it the left edits would only be
  someone else's.
- **Nits.** The prompt offered none, the intent names none, and none are taken in.
- **Unread.** The notes and the register entry both point to 614's `notes.md` "in its commit". That
  folder isn't in this checkout (close removed it), so I didn't read it. This spec relies on the
  intent's and the entry's account of it.
