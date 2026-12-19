# 467 — Plan

> Tier 1, but the Approach reaches `tests/conftest.py`, a new test, `docs/CONTRIBUTING.md` and a
> measure, so the work order is written down.

## Files to change

- `tests/conftest.py`: a session-scoped autouse fixture, `empty_git_template`, beside
  `git_identity`, that makes a template folder under the session's temp root and sets
  `GIT_TEMPLATE_DIR` to it on a `MonkeyPatch.context()` of its own (restored at the session's
  end, and never undone by a test's own `monkeypatch.undo()`), as `git_identity` sets git's
  config. Reuses the `tmp_path_factory.mktemp()` + `MonkeyPatch.context()` shape already there.
- The template holds two empty folders, `hooks/` and `info/`, and no file. Git copies empty
  folders from a template (checked on git 2.50), so every test or script that writes
  `.git/hooks/<name>` or `.git/info/exclude` (`test_adoption.py`, `test_archive.py`,
  `test_retro.py`, `test_retro_hosts.py`, `test_setup_lifecycle.py`, `test_train.py`,
  `test_land.py`) finds its folder as before, and no test file changes. An init writes `HEAD` and
  `config` and six folders, against 18 files and 9 folders from git's default template.
- `tests/test_git_template.py` (new): a repo inited in the suite, by `git init` in-process and
  by a child process, holds no `hooks/*.sample`, no `description`, no `info/exclude`, still has
  `hooks/` and `info/`; and `GIT_TEMPLATE_DIR` is set to an empty-of-files folder. `portable`,
  since Windows CI runs the suite through the same conftest.
- `docs/CONTRIBUTING.md`, *The gate*: one sentence on why the suite sets an empty template.

## Work order

1. Measure before: the base, the full gate via `factory.py check 467`, with
   `PYTEST_ADDOPTS=--basetemp=<fixed>`; count files under the basetemp, read pytest's time.
2. Red: `tests/test_git_template.py`, run by name, fails (sample hooks present).
3. Green: the conftest fixture; rerun the test by name.
4. CONTRIBUTING sentence.
5. Measure after, same command, same worker count (the gate's fixed share).
6. If repo creation still dominates, raise the shared-template-repo decision with the figures.

## Tests

- `test_git_template.py`: Outcome 1 (empty template, set once in conftest, reaching children)
  and Outcome 2 (hook and info folders still there, so a hook written into `.git/hooks/` works).
- The full gate, same tests collected, green: Outcome 5.

## Rollback

Nothing outside the suite: `git revert` undoes it whole.
