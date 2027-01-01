I fixed the kept change: a changelog path that is an existing folder now gets a `changelog failed:` refusal instead of crashing the release. The full gate (`factory.py check 799`) passed, with no code edited after it.

**What I changed** (`scripts/sdlc.py`, `_add_section()`):
- A changelog path that is a folder is now refused with `<path> is a folder, not a file: name the changelog's file`. The release's files are put back first, as for any other changelog failure.
- A path goes on the release's list of files it created only when nothing was there before (`not path.exists()`), where it used to be "not a file". So the put-back never tries to delete a folder.

**Test added:** `test_a_changelog_that_is_a_folder_is_refused`, in `tests/test_release_units.py`. It sets `changelog = "{name}"` so each unit's changelog resolves to its own folder, `reader/`. Before the fix it failed on the reviewer's crash, a `PermissionError` from deleting `reader/`. Now it checks the `changelog failed: reader is a folder` refusal, a clean checkout, the same HEAD, and that `reader/pkg.json` is still there.

**Each fix broken on purpose:**
- **Folder refused with its own reason:** I disabled the folder check (`if False:`). The test failed its assertion, with the refusal reading `changelog failed: reader couldn't be read or written: Is a directory`. That run also shows the `exists()` change alone already stops the crash.
- **Files put back on a folder:** I removed `_restore_release(rel)` from the folder branch. The test failed its assertion (`'M reader/pkg...iter/pkg.json' == ''`).

I undid both breaks with Edit and the test passes again.

The REFERENCE.md line added last round ("a changelog that can't be written … fails the release with the reason and puts every file back") already covers a folder, so no doc changed.

- UNTESTABLE: none

## Evidence
`uv run --group dev pytest -q tests/test_release_units.py -k folder` before the fix: 1 failed, on `PermissionError: [Errno 1] Operation not permitted: '…/repo/reader'`. Each of the two breaks: 1 failed, on the assertion quoted above. `uv run --group dev pytest -q tests/test_release_units.py` after the fix: 37 passed. `-k "folder or changelog"`: 5 passed. `ruff check` and `ruff format --check` on `scripts/sdlc.py` and `tests/test_release_units.py`: clean, once I rewrapped the new test's assertion. `factory.py check 799`: exit 0, and `claude plugin validate` printed "Validation passed".
