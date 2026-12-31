VERDICT: PASS

## Notes

I found nothing Critical or High. The change narrows what a patch round's amend may stage, and every new signal it adds fails closed and has the kind `unreviewed`.

**Trust boundaries checked (STRIDE)**
- **Records as input** (spoofing and tampering): the reader takes trees only from ledger-vouched records. `DONE-TREE:` comes through `done_record()`, which checks `vouched()`. `STOP-TREE:` comes through `_stop_tree()`, which checks `vouched()` before it reads. `BASE-TREE:` comes through `patch_asks()`. An unvouched or missing stop record means nothing is taken in, so the edit is refused under 780's rule. Both tree patterns accept only 40–64 hex characters, so a record can't put anything else into a `git diff-tree` argument. All git calls go through `factory._git_z` as argument lists, with no shell.
- **A round recorded without a tree** (elevation): such a round keeps 780's wider reading. That reading isn't new, and since every `done` now writes `DONE-TREE:` (or refuses to record the round), a new round can't fall into it by leaving the line out.
- **Approving itself** (repudiation and elevation): a path taken in from a stopped round still goes through `patch_unreviewed()` and `_review_reach()`. The later round's opening content differs from what a review read (the commit's), so the path is never cleared and is named `changed since its last review`. I traced this for three cases: an untracked file, a tracked edit, and a later reviewed round that changed the file further. After-round edits are left out of `owned` and fall into `unmade_edits()`, which refuses them. If any tree, the ask record or `worktree_tree()` won't read, `round_owners()` returns None. `_patch_item()` then gives a reason, `patch_unreviewed()` returns None, the signal is `UNREVIEWED_UNKNOWN`, and `unmade_refusal()` refuses. The narrower `land_signals()` condition (`unreviewed is not None or _asks_read(...)`) drops only a duplicate message: when it does, `UNREVIEWED_UNKNOWN` is already there with the same kind, so the batch still can't clear.
- **Destructive operations:** none added. A refusal still leaves HEAD, the index and the worktree alone. R4's wording tells the person to put the path back from the named tree rather than delete it, so the round's own edit isn't thrown away. No new commit or push.
- **Other readers of `DONE-TREE:`:** `loop_stop()`, the put-back carry in `train.py:696` and `kept_answered()` only look at train rounds. Writing the line for a person's round doesn't bring those rounds into them.

**Medium / Low**
- Low: in `_amend_patch()`, `owners["taken"]` is one set for the whole change, not one per round. So an untracked file that was there before an earlier round k1 opened, and that a stopped round changed and k2 took in, skips k1's `there before patch round k1 opened` check. That loses nothing: the path lands with k2, and `patch_unreviewed()` names it as unreviewed before the yes. Keying the skip by round would make the code say exactly what it means, but it's a nit, not a risk.
- NIT: plugins/factory/scripts/landing.py:4196: the skip uses the change-wide `owners["taken"]` set rather than the paths the round being amended took in; keying `taken` by round would match R6's wording exactly {robustness S low}

**What I ran and read**
- I read `intent.md`, `spec.md`, `decisions.md` (D1 is an open default and doesn't touch security), the gate record `build/round-1.gate.md` (PASS, round scope) and the whole script diff.
- I ran `tests/test_land_base.py -k "no_batch_clears_itself_over_an_edit_its_rounds_dont_own or tree_git_cant_read_is_never_clean or takes_in_a_stopped"` on one core (`SDLC_CPUS=1`): 11 passed. These cover R9 (an `auto` landing never clears over the new signals), R8 (an unreadable tree is never clean) and R6.
- No new dependency, secret or model-output path.
