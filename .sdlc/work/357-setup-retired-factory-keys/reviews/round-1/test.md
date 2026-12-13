VERDICT: CHANGES

- CHANGE: tests/test_setup_lifecycle.py:405: R2's "`complete` is false" assertion can't fail. The `repo` fixture is already incomplete with no factory key: `docs.process`, `docs.review`, `permissions`, `attribution` and others are missing, and I confirmed `complete: False` on that fixture. Use the `evals/scaffold.sh set-up` fixture, as `test_a_release_that_changed_nothing_leaves_no_nudge` does. Assert `complete` is true before `gate_jobs = 3` is committed to the base branch and false after it.
- CHANGE: tests/test_setup_lifecycle.py:529: R6 says `proposed` is the working file less the key's line, but no test would fail if it were built from the committed text. Every case leaves the working file identical to the committed one, so `_without_lines(committed, …)` would pass and setup would silently revert a person's uncommitted edit. Add a case that writes an uncommitted extra line (e.g. `mode = 'auto'`) to the base checkout's `factory.toml` and assert `proposed` keeps it and drops only the `gate_jobs` line.

## Notes

- NIT: tests/test_setup_lifecycle.py:516: R5's second half removes the worktree's `factory.toml`, so it can't catch a read of that file that hides a key; give the worktree a file without `gate_jobs` instead, such as `[machine]` with `slots = 8` {tests S med}
- NIT: tests/test_setup_lifecycle.py:491: R4's "no file" case only serves as the baseline and asserts nothing itself; add `assert not _factory_entries(before)` {tests S low}
- NIT: tests/test_skills.py:2804: R8's "no `proposed`: shown with its `fix` and no edit" is checked only by "its `fix`", which `drafts.md` already said before this change; assert "no `proposed`" or "no edit" too {tests S low}

**Well covered:**
- R1: list parity, the outlived-entry rule and the shim's `remove_in`.
- R3: retired keys go to `breaking`.
- R7: the removal, an unrelated addition, and a removal mixed with another edit.
- R9: file, base branch, line, a leading blank line and the default value.
- R10: one table run against both copies.

**Checks:** the change folder has no `checks.md`.

**Run:**
- The gate record (`build/round-1.gate.md`) says `Verdict: PASS`, `Command: ./round-check.sh`, `Scope: round`, exit 0. The part I read shows no pytest count.
- I ran no named test. I ran one throwaway `uv run --group dev python -` script that built the R2 fixture in a temporary directory and called `cmd_readiness` without a factory key. It printed `complete without any factory key: False`.
- The R6 finding comes from reading the tests; I didn't run it as a mutation.
