VERDICT: PASS

## Notes

I found no Critical or High issue. The change tightens a landing control rather than loosening one.

**Trust boundaries looked at**
- **Edits in a put-back change's worktree.** A person or another process can edit or stage a file there, and the factory then commits that worktree. This is the tampering risk the change exists to close. Before, a staged edit that no patch round made reached the landing's amend with nobody told. Now `unmade_refusal()` refuses it at four points:
  - `_land_readiness()`, after the HEAD-is-the-landing's-commit check and before preflight, staging or committing.
  - `_amend_patch()`, before anything is staged.
  - The train's first step for the change, which runs `!= []`, so a `None` also routes to `land` and is refused there.
  - `land_signals()`, which names the edit, so the batch is never clear.
- **It fails closed.** When git or a round's records won't read, `unmade_edits()` returns `None`, which becomes a refusal in `unmade_refusal()` and a signal in `land_signals()`. Where `unreviewed is None`, the `UNREVIEWED_UNKNOWN` signal already stands, so nothing is said twice and nothing passes.
- **What it leaves out.** Only paths inside the change's own folder and untracked paths the base branch ignores (`_counted_dirty()`) are excluded, and neither can carry an unreviewed edit into the commit. A rename's old path is counted (`olds=True`), so a staged deletion can't slip through either.
- **`cat-file --filters` in `_hashes_at()`.** This runs the smudge or line-ending conversion a checkout would. It doesn't widen trust: a filter's command comes only from git config, never from the repo's content, since `.gitattributes` can only pick a driver that config already defines. Checkout runs the same filters in the same worktree anyway. It also can't make an edit look reviewed when it wasn't. The comparison is now what's on disk against what a checkout of `rev` would write, which is the right equivalence, and the snapshot itself is unchanged.
- **`fixes_unknown`.** It is close's own JSON, carried through the train's state and printed. Its `why` is either a fixed phrase or `str(OSError)` from reading the GitHub register. It carries no secret and decides nothing. `_run_steps` takes only a dict.
- **Removing the `resolve` task.** This removes a builder prompt that gave an agent a free-form edit task on landing, so there is less to attack. `frontmatter_ids()` moved into `train.py`, and its only remaining caller is `cmd_resolve`. I found no stale `factory.frontmatter_ids` caller.

**Medium, Low and Info**
- Info: where a host uses Git LFS, `cat-file --filters` may now fetch LFS objects over the network while the round's hashes are computed. This is a cost to performance and availability, not to security, and it is the same fetch a checkout makes.
- Info: D3 and D4 in `decisions.md` are about what a round's edits count as. Neither is exploitable, since both edits are named before the yes and refused or flagged as `changed since its last review`.

**What I checked and ran**
- I read `intent.md` (Tier 1, so there is no `spec.md`), `decisions.md`, the gate record (PASS, round scope) and the full diff of the scripts, skills and README.
- I read `_land_readiness()`, `_status_entries()`, `_counted_dirty()`, the `_amend_patch()` refusal and `closing.py`'s `fixes_unknown`.
- I ran the change's new tests in `tests/test_land_base.py` with one worker (`SDLC_CPUS=1`), selected with `-k "unmade or edit_no or line_endings or bug"`. All 6 passed.
