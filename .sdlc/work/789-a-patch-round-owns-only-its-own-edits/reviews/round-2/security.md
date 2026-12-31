VERDICT: PASS

## Notes

I found nothing Critical or High in the rework. Every new path still fails closed, and no new signal lets an edit land without being named.

**Trust boundaries checked in this round (STRIDE)**
- **The take-in rule that replaced the floor** (tampering and elevation). A stopped round's paths are now taken in only where they are still uncommitted, meaning `HEAD` (or `REBASE_HEAD` during a rebase) differs from `worktree_tree()` now. They must also agree between the stop's `STOP-TREE:` and the later round's `BASE-TREE:`. All three trees come from vouched records or from git itself, and the record lines accept only 40–64 hex characters, so nothing a record holds can become a `diff-tree` option.
  - I tried a case where someone tries to slip in an edit: a person puts a file back to the stopped round's content after an earlier amend committed a later version of it. The take-in then picks the file up. But it is still named `changed since its last review`, because `_review_reach()` clears a path only from content a review read, and the round opened on content that differs from the commit's. So it lands only on a yes that names it, and never under `auto`.
- **The untracked-file check now skips every owned path (`made`)**, not just the taken-in ones (`landing.py:4220`). This is wider than round 1, so I traced the case it opens up: an untracked file that was there before a round opened, which a later round then changed. That round now owns the file and it isn't refused as a stray. `_review_reach()` still never clears it, since the round opened on content the commit doesn't hold, so `patch_unreviewed()` names it before the yes. That matches the spec's edge case ("an edit made before a round opened, that the round then changed further, stays the round's … named unreviewed"). The skip removes no protection.
- **One owners reading shared by all readers (`put_back_owners()`).** `None` means either "not put back" or "won't read". In both cases each reader reads it again itself (`owners or round_owners(...)`). An unreadable reading is still `None` the second time, so `_patch_item()` gives a reason and `unmade_edits()` returns `None`: it still refuses. A non-put-back change returns `[]` early in `unmade_edits()`, as before.
- **The opening's new wording (`unmade_said`, and the `patch-round.md` side file).** It shows only path names and tree ids that git produced, as the old `unmade` list did. The wording tells the person to put the path back from the named tree, never to delete it. The plugin itself still restores, stashes and removes nothing. Nothing destructive was added.
- **A rerun after an amend that stopped part way.** The rerun reads the same owners, because the take-in now depends on what is uncommitted rather than on which rounds were amended. No path that was refused before now lands unnamed.

**My round-1 nit.** It is no longer true as I wrote it. `owners["taken"]` doesn't exist any more, and the skip now uses the set of all owned paths. The builder widened it on purpose, so that R5's untracked case (a file round 1 added, which round 2 then changed) isn't refused at round 1's amend. Keying it per round would bring that refusal back. So I'm not raising it again.

**What I read and ran**
- I read `intent.md`, `spec.md`, `decisions.md` (D1 is still an open default and has no security bearing), my round-1 review, `build/round-2.md`, and the gate record `build/round-2.gate.md` (PASS, `Scope: round`, remote).
- I read the diffs of `landing.py`, `patch_round.py`, `factory.py` and `patch-round.md`, and the new and reworked tests in `tests/test_land_base.py`.
- I ran 21 tests from `tests/test_land_base.py` on one core (`SDLC_CPUS=1`), all passing. They cover these areas:
  - an `auto` landing never clears over the new signals (R9)
  - an unreadable tree is never clean (R8)
  - taking in a stopped round's edits (R6), and the cases where that is refused (R7)
  - an amend cut short and rerun
  - a take-in happening only once
  - a file an earlier round added that a later round changed (R5)
  - the R4 opening's wording
- No new dependency, secret or path for model output.
