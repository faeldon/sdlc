DECISION: READY

**Why**
All three reviewers passed round 1, and the change touches only three test files. The behaviour reviewer dropped or emptied overrides in a scratch copy: all 16 attempts turned the new static test red, and the three failing-editor cases it ran failed too. The unchanged copy passed `test_resolve.py` and `test_train.py`, and the round gate is green.

**Open items**
None. No reviewer asked for a change. The code reviewer's two nits are recorded as `minor` in `findings.md`.

**Decisions to confirm**
None. The change has no `decisions.md`.

**For the person at ship**
- **Look first:** `GIT_PASSED` and `test_each_override_is_passed_where_it_is_set` in `tests/test_modules.py`. It compares exactly, so a later git call that passes overrides will need a row.
- **Two sites rest on the static test alone:** the landing close step's `rebase --onto`, and the `.sdlc/last-id` path of `cmd_resolve` in `sdlc.py`. The failing editor can't catch a lost override at either one.
- **A known gap from the nits:** the new test reads only top-level functions, so an override passed from a class method would not be pinned. None is passed from one today.
- **Full suite:** the build gate ran at round scope (`./round-check.sh`), so the landing gate is the full check.
- **Builder's figures:** the behaviour reviewer got 48 and 31 failed train tests where `notes.md` says 3 and 18. The tests still fail either way. The builder's report also says 6 of the 15 drops passed 333's test before, but the table in `notes.md` shows 7.
- **Published interfaces:** none touched.

- IMPACT: none — only tests changed, so nothing a user of the plugin receives behaves differently

`notes.md` has no unticked items, so there are no `UNDONE` lines.
