All five KEPT changes and both nits are in. The tests they touch pass on the final code, and nothing is left of the broken runs. I didn't run the full suite.

## KEPT changes

- **C1, a failed fetch read as a rewrite:** `_read_fixups()` now keeps the fetch's result. A failure says `couldn't fetch <branch> from <remote>: <stderr>`, offers no force command, and stops before the commits are sorted. It says "Nothing there was changed", not "Nothing was changed", because it can follow a refused push, when the local branch has already moved.
  - Red before the fix: both cases of `test_a_branch_that_can_t_be_fetched_is_no_rewrite`, which said "Somebody rewrote".
- **C2, forged trailers:** `_read_commit()` collapses every kind of line break in the author's name and the subject, and strips whitespace from the email.
  - Red before the fix: `test_an_author_s_name_forges_no_trailer`, which covers nine separators. It read back `by=autopilot` where `by=person` was true.
- **C3, the work folder in another case:** the path comparison ignores case, and the refusal still shows the path as the teammate spelled it.
  - Red before the fix: the `.SDLC/…` and `.sdlc/Work/…` cases of `test_a_fixup_under_the_work_folder_is_refused`, which were folded with exit 0.
- **C4, the check that proved nothing:** `checks.md` now looks for whole words. In `docs/REFERENCE.md` it reads only the *Landing through a pull request* section. The whole-file search the reviewer suggested would still have passed without this change, because the board's section already says "folds" and "folded".
  - It exits 1 with the fold words replaced in either file. That section has no such word at `HEAD`.
- **C5, "writes and fetches nothing":** `skills/close/pull-request.md` and three docstrings in `closing.py` now say what `--check` fetches: only a teammate's commits, into a folder it removes, and never the base branch. A search finds the old wording nowhere else.

## Nits

- **Control characters in the preview:** `_one_line()` quotes any path that isn't printable, in the folded and deleted lines and in the refusal. It also escapes non-ASCII characters in those paths, unlike the reviewer's version, because U+2028 splits a preview line too.
  - Red before the fix: all three cases of `test_a_path_can_t_hide_another_in_the_preview`. They went red again with the quoting taken off the deleted lines.
- **Dropping a waiting change that has a fixup:** `test_a_drop_folds_no_fixup` passed at once, since the behaviour was already right. It went red with the branch for dropped changes disabled.

## Tests, plan and what's left

- **Test helper:** `_fixup()` now commits through git's index, so odd path spellings work on any filesystem.
- **Test counts:**
  - pull request and proposal tests: 207 passed, 1 skipped
  - modules, skills, Windows, docs and defaults tests: 1216 passed
  - adoption and archive tests: 221 passed
- **`plan.md`:** it names the new helpers and tests.
- There is no `notes.md`, and I raised no decisions.

- PERSON: on a scratch GitHub repo, push a commit to a waiting pull request from a second account and check that close folds and credits it, the maintainer
- PERSON: run the close skill's cases with `sdlc.py run-cases` (paid) and check they pass, the maintainer

## Evidence

```
$ uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q
$ uv run --group dev pytest tests/test_modules.py tests/test_skills.py tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_defaults.py -q
$ uv run --group dev pytest tests/test_adoption.py tests/test_archive.py -q
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 533
$ ! git grep -n -e "writes and fetches nothing" -e "not even a fetch" -- docs skills README.md AGENTS.md scripts
```
