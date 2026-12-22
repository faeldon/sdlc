I merged both conflicts, in `docs/REFERENCE.md` and `scripts/closing.py`, and I had to drop nothing that either spec requires. No conflict markers are left, ruff is clean on `scripts`, and the tests I ran passed (1261 passed, 1 skipped).

The incoming side is 534. The side already stacked (HEAD) is 533 on top of the base branch.

### `docs/REFERENCE.md`, under "Landing through a pull request"
- **From 534:** the paragraph "A release goes the same way", pointing to *Releases*.
- **From HEAD:** the newer "To switch" sentence, which says `/sdlc:setup` offers `pr-check` on a repo tracked on GitHub. 534's copy of that sentence was the older wording.
- **Removed lines stay removed:** 533's removal of "A teammate's commits … aren't taken up" and 534's removal of "A release still pushes the base branch" are both kept.

### `scripts/closing.py`
- **Module docstring (both rewrote the same paragraph):**
  - From 534: `_push_tags()` as a third way into `_push_plan()`, and the forced push's release callers, `_propose_release()` and `_drop_release_branch()`.
  - From 533: teammate fixups are folded in only behind a yes that names each one, and any other commit is refused. I worded this as applying to a change's branch only, since release never folds commits on `sdlc-release`.
- **Close's handling of commits on the change's branch:**
  - 533 replaced the old `_foreign_commits()` with `_read_fixups()`, `_unfetched()`, `_sort_fixups()` and their helpers, plus a new `_foreign_commits()` further down. All of that is kept as built.
  - 534 had only moved part of the old function's body into `_others_commits()` so release could share it. So I dropped 534's copy of the old close function, which 533 replaced.
- **534's helpers:** `_others_commits()` and `_no_rebase_merge()` are kept as built. `_release_foreign()` uses the first. Both close and release use the second.

### Noticed and left alone
- `_others_commits()` now has only release as a caller. Close words its own refusal through `_sort_fixups()` and `_by_hand()`, so the two list foreign commits in separate code.

I didn't run the full suite; the train's gate runs it at the tip.

## Evidence

```
$ ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md scripts/closing.py && grep -nE 'def (_others_commits|_no_rebase_merge|_read_fixups|_foreign_commits|_named)\b|_others_commits\(|_no_rebase_merge\(|_foreign_commits\(|_read_fixups\(' scripts/closing.py && ! grep -n "aren't taken up\|A release still pushes" docs/REFERENCE.md && uv run --group dev ruff check scripts && uv run --group dev ruff format --check scripts
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_pull_request.py tests/test_release_pull_request.py tests/test_proposal_lifecycle.py tests/test_release_lifecycle.py tests/test_lifecycles.py tests/test_modules.py tests/test_skills.py
```
