VERDICT: PASS

## Notes

The one change kept from round 1 is done, and the rework adds no new security risk.

**The kept change.** `pull()`'s handler at `scripts/trackers/github.py:788` is `except (ValueError, KeyError, TypeError, AttributeError):` again. That matches the base commit, where it was at line 783. `git diff` no longer has a hunk in `pull()`. The diff to `github.py` now touches only the module docstring, `ALLOWS_QUERY`, `proposal()`'s docstring, `_allows()` and `allow_auto_merge()`. The round-1 nit with the same wording is also done, so neither needs raising again.

**What the rework changed:**
- **`scripts/trackers/github.py`:** only the line described above was restored. The `--repo` path is unchanged:
  - `GITHUB_REPO_RE` (`scripts/sdlc.py:16822`) is matched in full before any `gh` call.
  - The repo name crosses as a single argv element, with no shell.
  - Before any write, the name must match `nameWithOwner` from the same settings query.
  - The PATCH goes to `repos/<repo>` alone.
- **`skills/setup/drafts.md`:** the Step 2 line was rewrapped and Step 5's wording changed. The write still runs only when the chosen yes carried `offer`, and Step 5 still passes `--repo <repo>` from `auto_merge.repo`. No new command and no new `allowed-tools` rule.
- **`tests/test_pull_review.py`:** a new parametrized test covers the two cases round 1 named: a string `author` and a null `state`. Both now return `{why}` from `pull()` instead of raising.

**What I ran and read:**
- `build/round-2.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, scope round, exit 0). I didn't run the gate myself.
- I ran the new test in `tests/test_pull_review.py`, plus `tests/test_pull_request.py -k "allow_auto_merge or pr_check_for_setup or proposal_of_none"`, in the foreground with 2 workers. 2 passed and 22 passed.
- I read the intent, the spec, my round-1 security review, and the reworked paths in `git diff`.

**Medium, Low or Info findings:** none new.
