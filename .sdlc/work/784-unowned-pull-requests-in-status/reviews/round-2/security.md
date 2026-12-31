VERDICT: PASS

## Notes

I found nothing Critical or High in this round, and nothing Medium. The one change kept from last round (REFERENCE.md's `■ Pull requests no change owns` paragraph) is done. The paragraph now matches what `_unowned_step()` returns:
- **Bots:** a stopped pull request reads `fix or close it on GitHub`. It is the only stopped one that is the person's.
- **Forks and anyone else's:** a stopped one reads `waits on its author`.
- **Unstopped bot and fork pull requests:** they go through review-pr, then `merge it on GitHub` or `update its branch on GitHub`.
- **Unstopped member pull requests:** they read `waits on review`, `waits on its author to merge it` or `waits on its author`.

**Trust boundaries this round touches.** The rework (D3, from the person's R1) changes only which of the repo's own pull requests a change owns. I checked each part with STRIDE:
- **Spoofing: forks.** A fork still can't pass for a change or for one of the plugin's own branches.
  - `_owned_branch()` returns False for any fork before it looks at the branch name.
  - `remote_proposals()` now filters forks when it builds `listed`, so a fork can't get a `sdlc.py checkout N` line.
  - The new rule only moves pull requests out of "owned". It adds no new way for one to become owned.
- **Spoofing: a confusable checkout line.** Before this round, a member's branch `120-hotfix` beside change `120-sort-drafts` got `sdlc.py checkout 120` under On the remote. That line resolves to another change. Now `_numbered_otherwise()` drops it from both `remote_proposals()` and `remote_changes()`, so this round takes a confusable line away.
- **Tampering: inputs to `_numbered_otherwise()`.** The `ended` set holds commit subjects with the `Close ` or `Drop ` prefix cut off, so it can contain arbitrary text. `_number()` returns -1 for anything that isn't a change's name, so such text can never match a real number, which is always 0 or more because the name being checked matched `DIR_RE` first. No branch name or subject reaches a shell, a git argument, a path or a command. The `command` field is still built only from an int's `sdlc.py checkout N` or `/sdlc:review-pr N`.
- **Information disclosure: what newly gets listed.** The pull requests this round adds are the repo's own, and they appear with the same `_plain_words()`-cut title and author as before, and no branch name.
- **Denial of service.** `_numbered_otherwise()` costs one pass over the set of ended names for each candidate branch. That set comes from the `_ended_on_base()` walk the code already did, and the walk still runs only when a branch named like a change is present. GitHub is asked no more often than before.
- **Destructive operations.** None. The board still writes nothing, and `board.py` only passes the worktree list it already holds to `owned_changes()`.

**Low, carried from round 1.** `_unowned_lines()` still prints `p['url']` without passing it through `_plain_words()`. I recorded this last round as a nit (`{robustness S low}`), and the rework didn't touch it, so I'm not raising it again.

**Done well:** `unowned_proposals()` stays pure because ownership is worked out first and passed in as `owned`. The broken-run evidence shows both new guards (`_numbered_otherwise()`, and owning by `owned` rather than by name) fail their tests when turned off.

**What I checked and ran:**
- Read `intent.md` and `decisions.md` (D3 decided, R1), the round-2 gate record (PASS, scope round), the round-2/3 build report, and the rework's diff of `scripts/sdlc.py`, `scripts/board.py` and `docs/REFERENCE.md`.
- Read `_number()`, `DIR_RE` and `_ended_on_base()`.
- Ran `uv run --group dev pytest -q -p no:randomly -n $SDLC_CPUS tests/test_pr_reading.py -k "no_change_owns or teammate_s or number_is_another or fork"`: 39 passed.
