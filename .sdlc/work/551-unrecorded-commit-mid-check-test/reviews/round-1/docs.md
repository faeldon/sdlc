VERDICT: PASS

## Notes

No doc needed to change. The diff only adds a third case, `_unmerged`, to `test_a_commit_after_unrecorded_verified_is_never_lost` in `tests/test_pull_request.py`, and widens that test's docstring. No command, flag, key, path, default or behaviour changes. None of the four docs names the test or lists its cases, and there are no stale lines.

Done well: the updated docstring now covers both windows, a commit made after the check and one made while the rest of the checks run. The comment in `during` says why only that step's `_unmerged()` is patched.

Read: `intent.md`, `decisions.md`, `build/round-1.md`, `git status` and `git diff`. For docs, I used the `AGENTS.md` loaded in context and searched it, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for `test_a_commit_after_unrecorded`, `test_pull_request` and `--unrecorded`, rather than reading the other three in full. The only hits are `docs/REFERENCE.md:408` and `:450`, which describe close's behaviour, and that is unchanged. I found no `CLAUDE.md` or `AGENTS.md` in `tests/`. There is no `spec.md` or `plan.md` for this Tier 1 change.
