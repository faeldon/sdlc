I merged both files so that 534's release through a pull request keeps working alongside what has since landed on main, including 533's folding of a teammate's commits. No conflict markers remain, ruff passes on `closing.py`, and the targeted tests pass (1426 passed, 1 skipped). I didn't run the full suite; that's left to the train's gate.

**`docs/REFERENCE.md`** (one conflict, *Landing through a pull request*)
- I kept 534's new "A release goes the same way" paragraph.
- I put main's "**To switch**" sentence after it, including "which `/sdlc:setup` offers on a repo tracked on GitHub".

**`scripts/closing.py`** (three conflicts)
- **Module docstring:** combined. It takes 534's list of who calls `_push()` and `_push_change()`, including the release callers. It also keeps 533's text on folding a teammate's commits, now worded as applying to a change's branch only, not `sdlc-release`.
- **New functions:** I kept 534's `_others_commits()` and `_no_rebase_merge()`, followed by main's `_read_fixups()`.
- **534's version of `_foreign_commits()`:** dropped. 533 replaced that body with `_read_fixups()`, `_sort_fixups()` and a new `_foreign_commits()`, so close behaves as 533 built it.
    - 534 had only moved the old listing code into `_others_commits()` so release could share it. Release (`_release_foreign()`) is now its only caller.
    - Close still calls `_no_rebase_merge()`, with 534's wording of the refusal.

Nothing from either spec had to be left out.

**Noticed and left alone:** 532 has the tracker's `defused()` neutralise closing keywords such as "closes #N" in a change's pull request text. The release pull request body in `_tell_release()` uses the release notes without it. If a note carried such a keyword, merging the release could close that issue. I haven't tested whether notes can contain one; it's worth a follow-up.

## Evidence

```
$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md scripts/closing.py
$ uv run --group dev ruff check scripts/closing.py && uv run --group dev ruff format --check scripts/closing.py
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_lifecycles.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_modules.py tests/test_skills.py tests/test_release.py tests/test_release_units.py tests/test_push.py
$ git grep -n -E 'defused|def release_notes' -- scripts && git grep -n -E '_read_fixups|_others_commits\(' -- scripts/closing.py && ! git grep -n -E 'release still pushes' -- docs/REFERENCE.md
```
