I've made the change, and the full gate passed. On a tests-only diff, a `preflight` or `ship` now lists the untracked files once (in the diff reading it already makes) and the tracked files once, for the docs pass. On any other diff the docs pass asks git nothing. Nothing is committed; the work is uncommitted in the worktree as required.

## Slices built

**One: `_docs_applies()` in `scripts/sdlc.py`**
- **New check order:** the checks that need no file list now run first: (a) a changed path is a listed doc, (e) a changed path lies outside `tests/`, (c) a `CLAUDE.md` or `AGENTS.md` sits above a changed path. Only (b), a doc naming a changed path, needs the checkout's files, so it runs last. The function only ever returns "doesn't apply" when all four fail, so the answer can't change with the order. In practice the listing now happens only on tests-only diffs.
- **Narrower git call:** git is asked for `ls-files --cached` alone, which is the tracked files. The untracked files come from a new `diffed` parameter: every path of the caller's `changed_paths()` reading, which already includes the untracked files.
- **Unchanged callers:** `pull_review.py` still passes its own `files` and is untouched. `factory.py`'s `docs_review()` is also untouched, and the test that keeps it in step with this rule still passes.

**Two: `_passes_report()`** passes `diffed=changed`, the full set of diff paths with the change folder included. A doc inside the change folder is therefore still found, exactly as before.

**About the untracked half:** in `preflight` and `ship`, any untracked file already counts as a changed path. An untracked listed doc is therefore settled by (a) or (e) before (b) runs. Passing `diffed` keeps the answer exactly the same in the one corner left: an untracked doc inside the change's own folder.

## Tests added (`tests/test_git_reads.py`)
- **`test_preflight_lists_the_untracked_files_once`**, run three ways: no doc, a doc on main that doesn't name the test, and one that does.
  - On a tests-only diff it checks one `ls-files --others` and one `--cached`, and that the docs pass applies only when a doc names the test.
  - After a path outside `tests/` is added, the docs pass applies and no `--cached` listing runs.
- **`test_the_docs_pass_reads_untracked_docs_from_the_diff`:** an untracked doc that names the test is found through `diffed`, and is not found without it.
- The `_diff_trio` docstring now says the docs pass lists the tracked files.

Red first: before the change, the first test failed with `(2, 1) == (1, 1)`, because the untracked files were listed twice.

## Breaking the code to prove the tests (Tier 1, from the Approach)
- **Old listing restored** (`--cached --others --exclude-standard`): the three runs of the first test failed with `(2, 1) == (1, 1)`, and the direct test failed with `assert None is not None`.
- **`diffed` left out of `files`:** `test_the_docs_pass_reads_untracked_docs_from_the_diff` failed (1 failed, 3 passed).
- **Early (e) check removed:** the first test failed on "a path outside tests/" and on `(1, 1) == (1, 0)` (3 failed).

Each break was put back with Edit and the tests went green again.

## Notes
- **Non-ASCII file names:** the untracked paths now come from `changed_paths()`, which reads with `core.quotePath=false`. The old listing didn't, so it quoted non-ASCII untracked names and never matched them as files. In `preflight` and `ship` such a doc is already settled earlier, so the answer doesn't change. The tracked listing keeps the old form.
- **Factory's own listing:** `factory.py:1645` still runs its own `ls-files --cached --others --exclude-standard`. That is the factory's separate copy, and the intent says it should behave as before, so I left it.
- **Gate mirror budget:** the `check` run warned that the remote gate mirror's Actions budget runs out around 2026-12-31, before the month resets. Raising it by $1 would carry it through.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: Tier 1 with no `spec.md`, so the behaviour pass has no requirements to check against; the diff is a reordered check and a narrower git call in one helper and its one caller, and the existing docs-pass tests pin the answer.

## Evidence

- **Related suites:** `uv run --group dev pytest -q -n 4 tests/test_git_reads.py tests/test_factory_docs.py tests/test_pull_review.py tests/test_preflight.py`: 327 passed. An earlier run that also included `tests/test_findings.py`: 389 passed.
- **New test file:** `uv run --group dev pytest -q tests/test_git_reads.py`: 44 passed.
- **Lint:** `uv run --group dev ruff check scripts/sdlc.py tests/test_git_reads.py`: clean. `ruff format --check` on both files: clean, after reformatting one long line.
- **Full gate:** `factory.py check 677` reached `✔ Validation passed`, `check.sh`'s last step, with the budget warning above.
- **Docs search:** `git grep -n "ls-files --cached --others"` over `docs`, `README.md`, `scripts` and `plugins` found only the factory's own copy. No doc restates this listing, and the diff adds no count or list that a doc repeats.
