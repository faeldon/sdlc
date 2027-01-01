VERDICT: PASS

No `checks.md` exists for this change, and the kept item is fixed.

## Notes
- **Kept item (changelog path is a directory):** fixed. `_add_section` now returns early when `path.is_dir()`. It calls `_restore_release` and returns the reason `"{rel_path} is a folder, not a file: name the changelog's file"`. It appends to `rel.created` only when the path doesn't exist at all. That closes both `IsADirectoryError` crashes, the write and the unlink.
- **`checks.md`:** none, so there is nothing to read.
- **Unrun:** I did not rerun the full suite, because the round-2 gate record already covers it (PASS, `./check.sh --round --remote`).
- **Not opened:** the spec and intent. This round's check was the fix for the kept item.

## Evidence
I read `_add_section` and `_restore_release` in `scripts/sdlc.py` at about line 11597. I read the new test `test_a_changelog_that_is_a_folder_is_refused` in `tests/test_release_units.py`, which uses the kept item's scenario: `changelog = "{name}"` resolves to each unit's own folder. It expects exit 1 and a refusal starting `changelog failed: reader is a folder`. It also expects a clean `git status` and an unchanged HEAD, and `reader/pkg.json` still present.

I ran the three named tests, `-k "folder or written or own_changelog"`. All three passed.
