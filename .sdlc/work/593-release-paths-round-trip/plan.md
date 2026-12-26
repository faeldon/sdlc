# Plan

> How 593 is built, written after reading the release's code: what changes, in what order, and
> which test proves each part of the Approach.

## Files to change

- `scripts/sdlc.py`
  - New `_git_paths(root, *args) -> list[str] | None` beside `_git()`: git run with `-z` output,
    `encoding="utf-8", errors="surrogateescape"`, `git_env()`, the NUL-split names, None when git
    fails. Never memoized (the names are read while the release's files stand edited).
  - `_tracked_changes()`: `diff --name-only -z HEAD` through `_git_paths()`.
  - `_others()`: through `_git_paths()`, dropping `errors="replace"` (543's lossy names couldn't
    match the round-tripped ones `strays` is compared with).
  - `_put_back()`: its `ls-tree -z` through `_git_paths()`, and its `reset` and `checkout` through
    `_git_err()`: git's own stderr names a path's raw bytes (`unable to create file caf\351.lock`
    comes out unquoted), which `_git()`'s strict decode raises on. Both answers were ignored
    already.
  - `_restore_release()`: its `ls-tree -z` through `_git_paths()`.
  - `_git_err()`: `errors="replace"`, since it only returns git's words, for a person to read.
  - New `_json_text(obj)`: `json.dumps(…, indent=2, ensure_ascii=False)` with a lone surrogate
    written as JSON's own `\udcXX` escape (`backslashreplace`), so the printed report is valid
    UTF-8 and valid JSON, and reads back as the same name. Used by `cmd_release()`'s `emit`.
- `scripts/closing.py`
  - `_emit()` prints through `sdlc._json_text()` (every report a proposed release prints goes
    through it).
  - `read-tree`, `add -f` and `strays` need no change: they take the round-tripped `str`s, which
    `subprocess` turns back into the original bytes (`os.fsencode`).
  - `_release_unready()`'s `ls-tree` is left on `_git()`: it reads only the plan's files, the
    version files and changelogs `config.toml` names, which are UTF-8 by TOML's rule, before any
    host command runs. (A departure from the Approach, which listed it: no test could show it.)
- Reused: `_git()`'s `check=True` pattern, `git_env()`.

Nothing a release writes into its commit message, changelog or pull request names a file: the
subject and notes come from the changes' titles. Only the JSON report shows a name.

## Work order

1. **Local release, after_bump and prepare.** Test first in `tests/test_release.py`: a tracked file
   named `caf\xe9.lock`, staged by `after_bump` (committed) and touched by `prepare` (put back and
   refused), on disk where the filesystem takes the name (skipped where it refuses, as macOS's
   does), and held in git's index alone with `skip-worktree` everywhere, so the round trip is shown
   on every POSIX disk. Held in the index alone the file has no text on disk, so the release's
   `git add` commits it gone, and `prepare`'s put-back can't check its text out: those two are
   asserted on disk alone. Then `_git_paths()`, its callers, `_git_err()` and `_json_text()`.
2. **Through a pull request.** Test first in `tests/test_release_pull_request.py`: the same name
   through `after_bump` (proposed) and `prepare` (refused, nothing pushed), and a stray with such a
   name that `git add -A` sweeps in, refused (disk alone). Then `_emit()`.

## Tests

- `test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[disk|index]`: after_bump; the
  release completes, its commit names the file by its bytes, the report lists it as the same name.
- `test_release.py::test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back[disk|index]`:
  refused naming it, nothing staged, on disk its text back.
- `test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal`
  `[after_bump|prepare × disk|index]`: proposed with the name, or refused with nothing pushed.
- `test_release_pull_request.py::test_a_stray_named_with_bytes_that_aren_t_utf_8_is_never_taken`
  (disk alone): `_others()`' names match the staged ones, so `strays` refuses it.
- Never `portable`: Windows refuses such a name.

## Rollback

`git revert` undoes it all: no data, record or format is written that the old code can't read.
