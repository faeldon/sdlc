## Build report: 593, release paths round-trip

A tracked file whose name isn't UTF-8 no longer stops a release partway. The work is uncommitted in the worktree. The full gate passed on remote run 51947445702, after two earlier red runs that were caused by the tests, not the code (details below).

**What changed**
- **One way to read paths from git.** I added `_git_paths(root, *args)` to `scripts/sdlc.py`. It reads git's NUL-separated output so that an odd byte keeps its exact value, and the name goes back to git or the disk as the same bytes.
- **Where it's used:**
  - `_tracked_changes()`.
  - `_others()`: its 543 `replace` reading is gone, so its names match the staged ones the `strays` check compares them with.
  - The `ls-tree` reads in `_put_back()` and `_restore_release()`.
- **Git's error output.** `_put_back()`'s `reset` and `checkout` now go through `_git_err()`, which now reads git's error text with bad bytes replaced. This one wasn't in the Approach: git prints the raw bytes in its own errors (`unable to create file caf\351.lock`), and `_git()`'s strict decode raised on that. Both answers were already ignored.
- **Printed reports.** A new `_json_text()` writes such a byte as JSON's own escape (`\udce9`), so the output stays valid UTF-8 and reads back as the same name. `cmd_release()`'s output and closing's `_emit()` both print through it.
- **Not changed:** `closing._release_unready()`'s `ls-tree`. The Approach listed it, but it only reads the version files and changelogs named in `config.toml`, which TOML keeps UTF-8, so no test could show a difference. `read-tree`, `add -f` and `strays` needed nothing.

**plan.md** says what was built, including the departures above and how the tests work. **notes.md** has two unticked items: `_git()` still reads stderr strictly elsewhere, and `closing._handoff()` reprints a child's JSON with `json.dumps`.

**Tests** (none `portable`)
- `test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[disk|index]`: `after_bump` stages the file, the release commits it, and the report lists the same name.
- `test_release.py::test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back[disk|index]`: `prepare` touches it, the release refuses it by name and puts it back.
- `test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump|prepare × disk|index]`: the same two cases through a pull request; the refused one pushes nothing.
- `test_release_pull_request.py::test_a_stray_named_with_bytes_that_aren_t_utf_8_is_never_taken`: disk only.

**This Mac can't run the disk forms.** Its filesystem refuses such names (errno 92), so those tests skip here and ran on the remote Linux gate. The index forms keep the file in git's index only, which works on any disk. In that form the file has no content on disk, so the release's `git add` commits it as deleted: git still matched the exact name. The content checks run in the disk forms only.

**The two red gate runs**
- Ubuntu's `/bin/sh` (dash) doesn't expand a glob in a redirect, so `>> caf*.lock` created a file literally named `caf*.lock`. The commands now build the name with `printf`.
- The pull-request fixture releases 0.5.0, not 0.4.3. The test now reads the version from the report.

**Prove it can fail** (each break made, the named test run, then the code restored and rerun green)
- `_tracked_changes()` back on `_git()`: `test_a_tracked_name_that_isn_t_utf_8_is_released[index]` failed with `UnicodeDecodeError`.
- `cmd_release`'s print back to plain `json.dumps`: the same test failed with `UnicodeEncodeError`, "surrogates not allowed".
- `_put_back()`'s `ls-tree` back on `_git()`: `test_a_prepare_touching_…[index]` failed with `UnicodeDecodeError` in `_put_back`.
- `_git_err()` without `errors="replace"`: the same prepare test failed with `UnicodeDecodeError` in `_git_err`.
- `_restore_release()`'s `ls-tree` back on `_git()`: `…round_trips_through_a_proposal[after_bump-index]` failed with `UnicodeDecodeError` in `_restore_release`.
- closing's `_emit()` back to plain `json.dumps`: the same test failed with `UnicodeEncodeError` in `_said_waiting`.
- `_others()` without the change: not broken here. Its only test is the stray test, which needs a real file with such a name, so it skips on this Mac. It passed on the Linux gate, but I never ran it against the old code.

**Docs:** `git grep` for the rules this changes found one hit, `docs/REFERENCE.md:150`. It describes host commands' output, which this change doesn't touch, so no doc changed.

- DECISION: [default: spec] The intent's open question: does the commit message or changelog list file names? Neither does; the subject and notes come from the changes' titles. So only the JSON report shows a name, written as JSON's `\udcXX` escape rather than git's `"caf\351.lock"` quoting. Going ahead with the JSON escape unless told otherwise.
  - OPTION: JSON's `\udcXX` escape — valid JSON that reads back as the exact name, so a reader can hand it back to git; less familiar to read than git's form
  - OPTION: git's `core.quotePath` quoting — familiar from `git status`; the printed name no longer equals the name in the report's lists, which feed later steps
  - WHY: the report's `files` and `untracked` are data that gets read back, so the escape has to round-trip

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_release.py tests/test_release_pull_request.py -k "utf_8"
$ uv run --group dev ruff check scripts/sdlc.py scripts/closing.py tests/test_release.py tests/test_release_pull_request.py
```
