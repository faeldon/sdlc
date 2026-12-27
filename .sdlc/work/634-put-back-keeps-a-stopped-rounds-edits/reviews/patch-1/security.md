VERDICT: PASS

- NIT: plugins/factory/scripts/train.py:496: `_stray_paths()` can list a path twice. This happens after `git mv a b` when a new untracked `a` is then made: git prints `R  b\0a` and also `?? a`, so `left`, `put_back_from.paths` and the output's `edits.paths` hold `["a", "a", "b"]`. The git calls and the `unlink(missing_ok=True)` handle the repeat without harm, so only the record is wrong. Remove duplicates with `sorted(set(...))` {robustness S low}

## Notes

**What this round changes.** Only D2. `_status_entries(olds=True)` now lists a rename's or copy's old path as an entry of its own. Two places set the flag: `train._stray_paths()`, and `landing._amend_record()` whenever it is given `leave`. The other callers (`landing.py:3183`, `:3460`, `train.py:301`, `:4256`, `factory.py:6227`) still call it with no flag and read status as before. The `sdlc.py` callers use their own copy of the function, which this round doesn't touch.

**Trust boundary.** The paths a stopped builder round leaves in the worktree, a model's output and so untrusted, reach `git restore --staged`, `checkout`, `rm --cached`, `apply` and `unlink`. All the git calls take argument lists. The unstage, the clear and the give-back pass `--literal-pathspecs` and put `--` before the paths, and so does `_index_entries()`. An old path from `git status -z` is read as raw bytes and never goes through a shell.

**D2 is fixed.** After `git mv a b`, the old path `a` carries the code `R ` and is listed in `leave`:
- `_amend_record()` puts it in `staged` and runs `restore --staged` on it, so the amend no longer commits `a`'s deletion.
- `_clear()` checks `a` out from `kept`, which still holds it.
- `_reapply()` applies the deletion again from the diff of `head` to `edits`, then unstages it.

The new test checks the outcome: the stacked commit still holds `bb.txt`, the worktree shows `D bb.txt` and `?? moved.txt`, and nothing else. I ran it and it passed. The builder's report also shows that taking out either flag makes the test fail.

**Edge cases I traced:**
- **Rename into the change folder** (old path outside, new path inside). `a` is a left path and is unstaged. The new path is staged with the folder, so the commit adds a copy and never the deletion. That is the folder's own content, as it was before.
- **Rename out of the change folder.** The old path is in the folder and is staged with it. Same as before.
- **Copy entries.** These appear only under `status.renames=copies`. The old path of a copy is unchanged, so restoring or checking it out does nothing, and its diff is empty. No harm.
- **Old path made again** (tested in a scratch repo). Git prints the path twice. Nothing goes wrong, but the record repeats the path (the NIT above).
- **Wider effect on `_amend_record()`.** With `leave` given, an old path that is *not* in `leave` now counts as dirty, and is refused as a stray when it lies outside the folder. Both `leave` callers take `leave` from `_stray_paths()`, which reads with the same flag, so the two lists match. Where they didn't, the result would be a refusal, never a stray commit, so the change can only tighten.

**Settled, not raised again.** D1 (unstaging a `leave` path) and D3 (the `unlink` through a symlinked parent, which you filed as a bug).

**What I checked and ran:**
- Read `decision.md`, `decisions.md`, my round-1 security review, `build/patch-1.md` and `build/patch-1.gate.md` (PASS, round scope).
- Read the round's diff against `5b6eb73d` and the code around it: `_put_back`, `_stray_paths`, `_left_diff`, `_clear`, `_reapply`, `_give_back`, `_amend_record`, `_counted_dirty`.
- Checked in a scratch repo how git prints and unstages the "old path made again" case.
- Ran `tests/test_train.py::test_an_eject_never_commits_a_renamed_path_s_deletion` alone: it passed.
- I did not run the gate.
