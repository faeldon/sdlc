Both fixes are in and the full gate passes. Nothing is committed.

**What changed**
- **Symlink refusal:** `_record_write()` in `plugins/factory/scripts/factory.py` now refuses to append to a record path that is a symlink. It raises `OSError`, which every caller already drops, so the file the link points to is never opened and the link is left alone. Where `os.O_NOFOLLOW` exists, the open uses it too, so a link swapped in after the check is also refused. On Windows that flag doesn't exist, so the `is_symlink()` check does the work there.
- **One small addition beyond the Approach:** the open also passes `O_BINARY` where the platform has it. Without it, Windows would turn `\n` into `\r\n` underneath the `newline="\n"` text wrapper. On other platforms it changes nothing.
- **Dead regexes removed:** the earlier `SINCE_RE` (the looser `\S+` one, around line 2160) and the earlier `FENCE_RE` (around 2209) are gone. The later bindings are the ones every function already read when called, so no match changes. I left a one-line comment at the hold's regexes saying its `SINCE:` line uses the `SINCE_RE` bound further down.

**Tests**
- `tests/test_machine.py::test_a_record_append_never_follows_a_symlink` puts a symlink at a record path pointing to a file outside the tree. It shows the append raises `OSError`, the outside file is unchanged and the link is untouched. It also shows appends to a missing file and then an existing one still land in order. I saw it fail first ("DID NOT RAISE OSError"), then pass after the fix. It skips on a platform that can't make symlinks, so it isn't marked `portable`.
- The "bound once" requirement could only break if someone added a binding back, so it's an acceptance check in `.sdlc/work/409-record-appends-never-follow-a-link/checks.md`, not a suite test. It also checks that the strict `SINCE_RE` is the one left. It passes.
- Named tests: 2 passed (the new one and `test_a_history_that_cannot_be_written_never_stops_a_step`). The full `factory.py check 409` run: ruff clean, 6363 passed and 76 skipped, and both plugin validations passed.

There's no `plan.md`: this is Tier 1 and touches only one source file plus a test. Nothing was added to `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_machine.py::test_a_record_append_never_follows_a_symlink tests/test_machine.py::test_a_history_that_cannot_be_written_never_stops_a_step -q
$ test "$(grep -c '^SINCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && test "$(grep -c '^FENCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && grep -qF 'SINCE_RE = re.compile(r"^SINCE: (\d{4}-' plugins/factory/scripts/factory.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 409
