VERDICT: PASS

## Notes

I found nothing Critical or High, so there is no CHANGE. The rework made the change kept last round, so I'm not raising it again.

**The change kept last round (`scripts/sdlc.py:11606`): done**
- `_add_section()` now checks `path.is_dir()` before anything else. If the changelog path is a folder, it runs `_restore_release(rel)` and returns `"<path> is a folder, not a file: name the changelog's file"`, so the release ends with that refusal and no traceback.
- `rel.created` now gets a path only when `not path.exists()`. An existing folder therefore never reaches the `unlink()` in `_restore_release`, so the put-back can't try to remove one.
- In that put-back, `_put_back` passes `report["files"]` to git with `--literal-pathspecs`, so a unit's folder that came from `{name}` is not read as a pattern. `release` refuses a dirty checkout before it starts, so the only edits the put-back can undo are the release's own.
- `test_a_changelog_that_is_a_folder_is_refused` covers the failure scenario from last round (`changelog = "{name}"` resolving to `reader/`). It checks the refusal's wording, a clean `git status`, that HEAD hasn't moved, and that `reader/pkg.json` is still there.

**Trust boundaries, as last round**
- `{name}` and the changelog path both come from the host's own `[release]` config on the base branch. A unit name can reach no path the `changelog` key couldn't already reach. The replacement is plain `str.replace`, so no format string is evaluated.
- The register's copy compares stamps with `_newer()` while the lock is held. A copy that is missing, damaged or stamped in the future never blocks a save, and GitHub is never called under the lock. The rework didn't touch this.

**Low / Info**
- A changelog path that is a tracked dangling symlink: `exists()` is False, so the path is added to `created`. `write_bytes` then follows the link and creates its target, and the put-back removes only the link. This behaviour was already there before the change (the old `is_file()` check did the same), it needs the host to commit such a link itself, and it isn't exploitable beyond what the host's own config already allows. I'm not filing it.

**What I checked and ran**
- I read the intent, last round's security review, the diffs of `scripts/sdlc.py`, `scripts/register_github.py` and `tests/test_release_units.py`, `_release_edits`, `_restore_release` and `_put_back`, and the round-2 gate record (PASS, round scope, exit 0).
- I ran `pytest tests/test_release_units.py -k changelog` in the foreground on one core: 5 passed.
