VERDICT: PASS

The kept change was done. `_add_section` in `scripts/sdlc.py` now checks `path.is_dir()` first. For a directory it restores the release's files and returns `"<path> is a folder, not a file: name the changelog's file"`. A path is added to `rel.created` only when `not path.exists()`, so the restore can no longer try to unlink a directory. Your failing scenario (`name="reader"`, `changelog="{name}"`) is now a `changelog failed:` refusal, not a traceback.

`test_a_changelog_that_is_a_folder_is_refused` uses that scenario. It asserts exit 1, a refusal starting `changelog failed: reader is a folder`, a clean `git status`, an unchanged HEAD, and `reader/pkg.json` still in place. It would fail without the fix, because the old code raised `IsADirectoryError`.

## Notes
- The round gate record (`build/round-2.gate.md`) shows `Verdict: PASS`, `Scope: round`, `Exit: 0`.
- I also ran the folder test and the one for a changelog in a missing folder (`-k "folder or written"`). Both passed (2 passed).
- The round-1 nit about a multi-unit partial-write case is still true:
  - NIT: tests/test_release_units.py: add a case where one unit's changelog is written and a later one fails, to pin the put-back of the file already written {tests S low}
- The round-1 nit about line width in `docs/REFERENCE.md` is also still true. The longest added lines are about 99 to 134 characters (the diff lines I measured include a leading `+`):
  - NIT: docs/REFERENCE.md:2815: the edited line runs past the wrap width used around it {docs S low}
