VERDICT: PASS

This change closes the gap it set out to close: a private file added after a patch round stops is now refused at landing. It adds no new way in for untrusted input, and it never makes the landing accept more than it did before.

## Notes

**Where untrusted data comes in, and what it can reach:**
- **The worktree's untracked files.** These are what this change guards. Before it, `_patch_wrote()` answered `True` for every path in a stopped or set-aside round that its ask record didn't list. That let any file the person added later be committed and pushed with the change. Now a round wrote a path only when one of two records it left says so:
  - its vouched snapshot names the path (a done or stopped round), or
  - the tree in its vouched `ASIDE-TREE:` line holds the path (a round set aside).

  If neither record exists, or git can't read it, the answer is `False` and the landing refuses. This only ever narrows what gets committed.
- **The snapshot and aside records.** Both are read only when `factory.vouched()` holds for them, so an agent's edit can't make a file count as the round's. The tree id passes `PATCH_ASIDE_TREE_RE` (hex, 40–64 characters), so it can't be read as a git option. The path goes to git as a list argument after `--`, with `--literal-pathspecs`, so there is no shell and no pathspec magic.
- **A stopped round's new snapshot.** It is read by `_patch_wrote()` alone. `patch_snapshot()`, `patch_unamended()`, `patch_unreviewed()` and `built_lines()` all still start from `done_patches()`, which requires a vouched done record. So a stop can't pass as done, as built or as reviewed. `test_a_stopped_rounds_snapshot_makes_it_no_done_round` pins this for both a person's stop and a train's.
- **Comment order in `register_github`.** `_newest()` now orders by creation time, then id, where before it went by id first. The `TRUSTED` association filter is unchanged, and both fields come from GitHub, not from whoever wrote the comment. So the order can't be steered to pick a non-member's mark.
- **The cost parser.** It is pure: no subprocess, no import of either script. The totals keep the same shape: `runs` is `len(rows)`, and the tokens and duration sums apply the same `int` checks as before. Nothing about the person leaks into it.

**Medium / Low:**
- **Low: when the snapshot is taken.** The snapshot is written when `patch-verdicts --record` runs, not at the moment the round's stop condition arose. If a session dies between the two, a file the person adds before the next `--record` lands in the stopped round's snapshot and is accepted. Before this change every such file was accepted, so this is still a strict improvement. It is in the same class as the "added while the round was open" case the intent already settled. No fix needed.
- **Info: line breaks in path names.** A path containing a newline could forge a line in the `<digest>  <path>` snapshot format. Only an agent could create such a name, and done rounds already had this format. Out of scope here.
- `_stop_hashes()` catches `OSError` alone. That covers `read_bytes()` and `is_file()`, which is all `_tree_hashes()` can raise. A failing git call yields fewer paths, which errs toward refusing. This matches the constraint that a stop is always recorded.

- NIT: plugins/factory/scripts/landing.py:3573: the aside record is read with `errors="replace"`, while `read_snapshot_file()` just above reads strict UTF-8. Both readers are vouched, so either works, but one way of reading would be clearer {robustness S low}

**Done well:** a failed read means "didn't write it" on every branch. A base-less stop is still recorded, and `test_a_stop_with_no_base_branch_is_recorded_alone` pins that. The tests drive the real `_record_patch_end()`, `stop_train_round()` and `train._set_aside()` rather than writing the records by hand.

**What I checked and ran:**
- Read `intent.md`, `decisions.md`, `notes.md`, the round-1 gate record (PASS, `Scope: round`) and the full diff.
- Searched for every reader of `"snapshot"` and `done_patches()`, and read `_landing_hashes()`, `_tree_hashes()`, `_git_z()` and `read_snapshot_file()`.
- Ran the change's new and edited landing tests: 11 passed, with one worker. I did not run the whole check.
- There is no `spec.md`: this is a Tier 1 change.
