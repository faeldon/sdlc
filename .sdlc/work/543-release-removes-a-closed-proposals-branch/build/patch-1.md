D2 is built: an untracked file whose name isn't UTF-8, ignored or not, no longer crashes a release after its version files are edited. The 737 tests in the five files I ran pass, and lint is clean.

- BUILT: D2: `_after_bump()` now reads its untracked listings with `errors="replace"`, through one new helper, `_others()` in `scripts/sdlc.py`.

**Two crash points, not one.** D2 names the listing that includes ignored files. `_untracked()`, which `_after_bump()` calls just before it, crashed the same way on a file git doesn't ignore, so it now uses the same helper. Local releases call it too, so they get the fix as well. If git can't give the full listing, nothing is removed, as before.

**Test.** `test_a_name_that_isn_t_utf_8_never_stops_a_proposal` covers an ignored and a visible file, each with `after_bump` succeeding and failing. All four cases failed with `UnicodeDecodeError` before the fix, at one or other of the two places. They now check that the release is proposed, or that its files are put back. macOS doesn't allow such file names, so the test adds the raw bytes to git's real output.

- FINDING: a file with a non-UTF-8 name can still crash a release if `after_bump` stages it (for example with `git add -A`), because `_tracked_changes()` reads the changed files strictly. This was so before this change, and it affects local releases too. Replacing the odd bytes isn't enough there, since those paths are passed back to git. I left it out of this patch and added it to `notes.md`.

## Evidence

```
$ uv run --group dev pytest -q tests/test_release_pull_request.py tests/test_release.py tests/test_modules.py tests/test_windows.py tests/test_suite_shape.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
