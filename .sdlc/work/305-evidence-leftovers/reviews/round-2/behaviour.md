VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:4385: `_through_links()` drops a path's trailing `/` when the main checkout is reached through a symlink. `ls <link>/repo/*.py` is recorded as `ls <path-to-clone>*.py`, while the direct path gives `ls <path-to-clone>/*.py`, so citing `ls <path-to-clone>/*.py` after the linked run is refused with "the session never ran it". `<link>/repo/src/` also becomes `<path-to-clone>/src`. Outcome 2 says the checkout is marked the same whether reached directly or through a symlink. Keep the matched text's trailing `/` in this and the copy at `scripts/factory_records.py:1425`, and test a linked path followed by a glob.

## Notes

Both changes kept from round 1 are made, so I don't raise either again:
- **`cd` to the main checkout:** in a real worktree, both shapes (`cd <main> && pytest -q`, and `cd <main>` followed by `pytest -q`) are now refused.
- **Symlinked path:** with the resolved root that `repo_root()` gives from a linked directory, `<link>/repo/x` and a linked worktree path are now marked, and both copies agree. The trailing-slash case above is a new gap in that rework.

The rest of the end-to-end path behaved as the Approach says:
- A `cd` into the session's own checkout passes in both the main checkout and a worktree, including through the link.
- A `cd` into another directory is still refused.
- A red run is still reported as red.
- `findings_entries()` reads a `$ ` line with no `exit:` line and reports no problem.

The intent names no command to run, and `factory.py agent` would start a paid model session. So my scratch script called the record writer, `evidence_problems()`, both placeholder functions and `findings_entries()` directly, on a scratch repo with a real worktree and symlink. I wrote the script to a scratch directory first and then ran it as its own command, which is the one cited below.

The change has no `checks.md`, so there is nothing to predict. The whole suite's result is this round's gate record, `build/round-2.gate.md`, which passed. I did not run it again. Decision D1 (keep `EXIT_RE`) is already on the ledger as a default, and I don't raise it again.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.TRSZDoYsSu/e2e.py "$PWD" <tmp>/tmp.TRSZDoYsSu
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "cd_into or cd_elsewhere or through_a_symlink"
