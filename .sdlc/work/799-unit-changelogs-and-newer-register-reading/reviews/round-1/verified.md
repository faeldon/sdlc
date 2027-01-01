- KEPT: code: C1: important: scripts/sdlc.py:11606: if a changelog path is an existing directory, `_add_section` records it in `rel.created`. The write then fails, and `_restore_release` calls `unlink` on that directory, which raises outside any handler. The release ends in a traceback instead of the `refusals` reason the intent's Outcome promises.

## Notes

- **The code path:** `path.is_file()` is False for a directory, so the path goes into `rel.created`. `write_bytes` raises `IsADirectoryError`, which `except OSError` catches, and then `_restore_release(rel)` runs. `_put_back` restores the version files first. Then `(home / rel_path).unlink(missing_ok=True)` runs on the directory, with no handler around it.
- **What I ran:** on this macOS machine I created a directory in a temp folder and tried both calls on it. `write_bytes` raised `IsADirectoryError` and `unlink(missing_ok=True)` raised `PermissionError`. That confirms the second exception. Because it escapes, the rest of `_restore_release` (the untracked-file handling) is skipped too.
- **Why it's important and not minor:** the intent's Outcome says a changelog that can't be written "fails the release with the reason in `refusals`, no traceback". This case breaks that directly. It also leaves an uncaught crash where this change set out to add a clean refusal. The fix is small: only add the path to `created` when it doesn't exist (`not path.exists()`).
- **What I didn't check:** how likely `changelog = "{name}"` resolving to a unit's folder is in practice. It doesn't change the verdict, because any directory path reaches the same crash.
- I didn't run the gate or any `checks.md` commands.
