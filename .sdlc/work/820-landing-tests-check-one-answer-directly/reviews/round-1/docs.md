VERDICT: PASS

The diff only touches tests: six files under `tests/`, with no production code, config or CLI change. I found no doc that says something false because of it.

I pulled the 28 test functions the diff removes or renames. None is named in `AGENTS.md`, `README.md` or `docs/*.md`, so no doc points at a test that no longer exists. The diff adds no command, key, convention or invariant that a reader would need a doc for. The prompt lists no stale lines.

## Notes
- Done well: the change adds no helper layer or production code, so there is nothing new for the docs to explain.
- Read: `intent.md`, the diff stat, and `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, the last three by a grep for removed test names only. I did not run the tests.
- `AGENTS.md` names `test_no_agent_but_the_builder_runs_checks` and a few other tests. I did not check each one against the diff by hand. The removed-name grep found no match.
