The change is built and left uncommitted. Each init in the suite now writes 2 files instead of 18. On one full run the files left in pytest's temp folder fell from 212,167 to 153,587 (−28%), with no sample hooks left (51,282 before). Pytest's time went from 401 s to 383 s, one run each, so that drop is within normal run-to-run variation.

## What was built (Tier 1, with a `plan.md` because the Approach touches several files)

1. **The empty template.** A new session-wide fixture in `tests/conftest.py`, `empty_git_template`, sets `GIT_TEMPLATE_DIR` for the whole run, so child processes get it too. It points at a folder holding only empty `hooks/` and `info/` subfolders. It is set the same way `git_identity` sets git's config, so a test's own `monkeypatch.undo()` can't remove it, and only the suite ever sets it. I checked on git 2.50 that git copies empty folders from a template, so a test or script that writes a hook or `info/exclude` still finds its folder. Because of that, no other test file changed (the `[default]` below).
2. **`tests/test_git_template.py`** (new, marked `portable`), proving the first two Outcomes:
   - the variable is set and its folder holds no file;
   - a `git init` and a `git init --bare` run from the test make no sample hooks, no `description` and no `info/exclude`, and still have `hooks/` and `info/`;
   - the same holds for a repo a child process inits;
   - a hook written into a new repo's `.git/hooks/` runs and refuses the commit.
   
   Before the fixture, 3 of the 4 failed for the expected reason (sample hooks present, variable unset). After it, all 4 pass.
3. **`docs/CONTRIBUTING.md`**, *The gate*: a few sentences on why the suite sets the template.

## The measure

Same worktree and base, both runs through `factory.py check 467` with 7 workers and `PYTEST_ADDOPTS=--basetemp=/tmp/t467/<before|after>`.

| | before | after |
|---|---|---|
| files left under the basetemp | 212,167 | 153,587 |
| `hooks/*.sample` files | 51,282 | 0 |
| `description` files | 3,663 | 0 |
| repos inited (`.git/HEAD` count) | 3,663 | 3,667 |
| pytest result | 1 failed, 7191 passed, 69 skipped in 401.20 s | 1 failed, 7197 passed, 69 skipped in 382.97 s |

- **The failure in both runs is caused by the measure, not the change.** `test_session_temp.py::test_a_finishing_session_never_removes_a_live_sessions_temp_folder` starts a nested pytest, which inherited my `PYTEST_ADDOPTS` and refused the `--basetemp`. The gate itself runs without that variable.
- **Same tests collected.** The 6 extra tests are my 4 new ones plus 2 `test_windows.py` tests that are parametrized over every test file.
- **The count is a lower bound.** It only sees files still in the temp folder when the run ends, not ones tests delete or write elsewhere.
- **Removed:** after counting I deleted both temp trees under `/tmp/t467/`. The two logs are still there.

## The shared template repo: not built

A repo copied from a shared template writes the same `.git` files (`HEAD`, `config`, index, refs, objects) as an init plus a first commit. So it would save git processes, not files, and this change is about file churn. I'm going ahead without it (the first `[default]` below) and haven't edited any fixture.

`plan.md` is unchanged since it was written and says what was built. Nothing is left in `notes.md`.

- DECISION: [default: scope] Leave out the shared template repo copied per test? Going ahead without it unless told otherwise.
  - OPTION: leave it out — copying a template repo writes the same `.git` files as an init plus a first commit, so it doesn't reduce the file count; after this change `.git` contents are 107,765 of 153,587 files, 57,156 of them objects; no fixture is touched while 465, 466 and the 2026-12-19-27 change also edit tests
  - OPTION: build it for fixtures whose first commit is the same — saves git processes and some time; edits up to ~70 fixture files, with conflict risk against the other changes editing tests
  - WHY: the Outcome allows it only "if the measure shows it still pays", and for files it doesn't
- DECISION: [default: spec] Put empty `hooks/` and `info/` folders in the template instead of editing each test that writes into `.git/hooks/` or `.git/info/`? Going ahead with the folders in the template unless told otherwise.
  - OPTION: folders in the template — no test file changes; every hook writer (`test_train.py`, `test_land.py`, `test_archive.py`, `test_retro.py`, `test_retro_hosts.py`, `test_setup_lifecycle.py`, `test_adoption.py`) and `test_retro_hosts.py`'s `info/exclude` write keep working; costs 2 empty folders per init
  - OPTION: make the folder in each test — saves two folders per repo; edits about 8 test files that other changes are also editing
  - WHY: the Outcome accepts "the folder is made where one is needed", and the Problem names other changes editing tests at the same time

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_git_template.py
$ uv run --quiet --group dev ruff check tests/conftest.py tests/test_git_template.py && uv run --quiet --group dev ruff format --check tests/conftest.py tests/test_git_template.py
$ find /tmp/t467/before -type f | wc -l && find /tmp/t467/after -type f | wc -l && find /tmp/t467/before -type f -path '*/hooks/*.sample' | wc -l && find /tmp/t467/after -type f -path '*/hooks/*.sample' | wc -l && grep -h "passed" /tmp/t467/before.log /tmp/t467/after.log
```
