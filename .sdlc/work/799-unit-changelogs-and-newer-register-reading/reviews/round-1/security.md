VERDICT: PASS

## Notes

I found nothing Critical or High, so there is no CHANGE.

**Where untrusted data enters**
- **`{name}` in a unit's `changelog`.** The unit's name and its `changelog` path both come from `[release]` in the host's own config, on the base branch where `release` runs. That config could already send a changelog to any path it likes. A name such as `../x` reaches nowhere the `changelog` key couldn't reach before, so this adds no new path traversal. The replacement is plain `str.replace`, so no format string is evaluated and no other brace is read.
- **The register's copy (`sdlc-register.json` in the git common dir).** It is written and read by the same user. `_newer()` trusts a copy only when it parses as complete (`_whole`) and its stamp is in the past. A copy that is missing, damaged or stamped in the future never blocks a save. A planted copy can hold its place only until the next reading starts after its stamp. So it can't block updates for good, and it fakes nothing that writing the file directly couldn't already fake. GitHub is still never called while the lock is held.

**Destructive operations**
- When `_add_section()` fails, `_restore_release()` now runs. It deletes only paths in `rel.created`, which are files the release found missing before writing them. A file that exists but can't be read is never added to that list, so the put-back never deletes someone's own file.
- `unlink(missing_ok=True)` is a no-op for a file that was never written because its folder is missing, and no folder is created.
- `_put_back` uses `--literal-pathspecs`, so a path can't act as a git pathspec pattern.

**Low / Info**
- If the configured changelog path is an existing directory, `is_file()` is false, so the path goes into `created`. The write then fails, and the restore's `unlink` on that directory raises: a traceback rather than a refusal, and nothing is deleted. This is a correctness issue, not a security one.
- In a very contrived case, a tracked dangling symlink used as the changelog would be put back and then unlinked. That put-back-then-unlink order was already there before this change, so it is not filed as something to rework.

**Checks done**
- I read the intent (Tier 1, so there is no spec), the full diff of `scripts/sdlc.py`, `scripts/register_github.py` and `docs/REFERENCE.md`, and the round-1 gate record (PASS, round scope).
- I read the helpers involved: `_release_edits`, `_restore_release`, `_put_back`, `_copy_lock`, `_load`, `_at` and `_whole`.
- I confirmed the copy still has the same shape for older sessions. Every reader of `checked` parses it with `_at()`, which uses `datetime.fromisoformat`. The script requires Python 3.11 or later, where that reads stamps with microseconds.
- No dependency, secret, agent permission, shell call or network call is added. I ran no tests.

**Done well:** the copy is compared and saved while the lock is held, the lock is never held around a call to GitHub, and the put-back is the same one `after_bump` and `prepare` already use.
