DECISION: ESCALATE

**Why:** The build is sound and every reviewer passed it. The gate is green and the reviewers found no open Critical or High finding. It still departs from the intent's Outcome: the intent asked to isolate each gate, and the build adds only tests. The notes find that git's detached maintenance caused the failures, which 420 already turned off. D1 is a scope call about that departure, so the person has to decide it, not me.

**Open items:**
- code reviewer, NIT: `tests/test_session_temp.py:17` builds the `pytest-of-<user>` name with `getpass.getuser()` instead of reading the folder the session made. It could fail wrongly in an odd environment.
- docs reviewer, NIT: the `tests/test_session_temp.py:1` docstring should point to `test_git_harness.py` for the cause that was found.

**Decisions to confirm:**
- ESCALATED: D1: Skipping the per-gate temp isolation that the intent's Outcome lists is a change of scope, so it is the person's call. The notes support skipping it (pytest's `.lock` already protects live folders, and the cause was git maintenance). They aren't a mandate to drop an Outcome item. When the default had no alternatives, the builder wrote these options already.
  - OPTION: no isolation, pin the lock with a test — `check.sh` stays as it is, and it relies on pytest keeping its lock rule.
  - OPTION: add `--basetemp` per gate in `check.sh` — belt and braces, but it changes the gate command and its cleanup for no failure seen.
  - WHY: the intent's Approach says that if the cause is different, fix that cause instead.
- D2 and D3 are findings that record the same departure. They are ticked when the person decides D1.

**Every other reason you escalate for:**
- ESCALATED: look: `.sdlc/work/444-scratch-repos-survive-a-busy-machine/notes.md` (cause section) and `tests/test_git_harness.py` — The change adds no fix and no `--basetemp` or `TMPDIR`. The intent's premise "even after 420" fails on the notes' evidence, because all four reds ran on trees without 420's config. The person should accept that finding and the Outcome departure.

**For the person at ship:** Look first at the cause analysis in `notes.md`, then at the two new test files, `tests/test_session_temp.py` and the added test in `tests/test_git_harness.py`. Nothing touches a published interface, a secret or a destructive operation.

- IMPACT: none — only tests and notes changed, so nothing anyone receives is different.

- UNDONE: The `.lock` files of killed sessions keep their folders for three days (two from 2026-12-16, `pytest-1260` and `pytest-1284`, are under `pytest-of-<user>` now). That is harmless disk use, and pytest's own rule. → dropped: harmless disk use that pytest cleans up itself after three days, and no change here would alter it.
