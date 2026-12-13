DECISION: READY

**Why**
All three reviewers passed in round 1, and each outcome in the intent is built and covered by the new test in `tests/test_suite_shape.py`, including negative checks showing the stand-in config really does break a commit without the protection. Only `tests/` changed, and what is left is one minor nit, recorded in `findings.md` (F1).

**Open items**
- None. No reviewer raised an unresolved CHANGE.

**Decisions to confirm**
- SETTLED: D1: the intent asks for "a new test" without naming a file, `tests/test_suite_shape.py`'s docstring covers checks on the suite itself, the test is there, and all three round-1 reviews passed it.

**For the person at ship**
- **Look first:** the `git_identity` and `empty_git_config` fixtures in `tests/conftest.py`, then `test_no_test_reads_the_persons_global_or_system_git_config`.
- **Left open (F1, code reviewer; the behaviour reviewer saw it too):** git still reads its default global ignore file (`~/.config/git/ignore`), and probably the default attributes file. The intent's outcome names git config, which is now isolated, but a broad global ignore could still affect a test's `git add` or `git status`.
- **Full suite:** the gate record is round scope only (`./round-check.sh`, PASS). The builder reports that a full run passed, but its evidence doesn't cite it and no reviewer reran it.
- **Windows:** nobody ran the new `portable` test there, so CI's Windows job is its first run.
- **Published interfaces:** none touched.

- IMPACT: none — only the test harness changes; nothing a user of the plugin receives behaves differently.

There is no `notes.md`, so there are no undone items to dispose of.
