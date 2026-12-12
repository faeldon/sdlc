- KEPT: code: C1: tests/test_land.py:148: add `@pytest.mark.portable` to both `_sdlc` parity tests (the answers test and the env test), as the spec's *Contracts touched* says; only the guard test has it
- KEPT: test: C2: tests/test_train.py: add an unmarked test showing this file's `_in_process` fixture is on (a script process is refused, or the three stand-ins are in place), since deleting or inverting the fixture fails nothing
- KEPT: test: C3: tests/test_land.py: pin what R3 says a step gets and returns: argv, a `cwd` other than `main` (differing between group members), the env, an empty stdin, and `_run_one`'s third value being stderr, or stdout when stderr is empty
- KEPT: test: C4: .sdlc/work/349-train-tests-in-process/checks.md: add an acceptance check for R12 (grep each of the three files on its own, and join `train_driver.py`'s lines before asserting the old sentence is gone), and checks for R10 and R11 written so they can fail under `sh` on uncommitted work

## Notes

**What I ran:** only reads: `git status`, `git diff`, `cat`, `grep` and `sed -n` over the change folder, the two test files, `tests/in_process.py`, `landing.py`, `factory.py` and the builder and test-reviewer prompts. I ran no tests and no checks. The gate record is `Verdict: PASS`, `Scope: round`, `./round-check.sh`, and the lines it keeps show no test count.

**C1:** I couldn't check that the two tests pass on Windows. From reading them I see nothing that needs a shebang fake, but only CI's Windows job would settle it.

**C4, for the builder:** don't paste the spec's two Verification commands in as they stand.
- **R10:** `git diff --name-only main...HEAD` compares commits only. The work is uncommitted when the checks first run, so it would print nothing whatever changed. Diff the working tree against `git merge-base main HEAD` instead, and include untracked files under those paths.
- **R11:** the command uses `<(…)`, which plain `sh` doesn't accept. Rewrite it without process substitution.
