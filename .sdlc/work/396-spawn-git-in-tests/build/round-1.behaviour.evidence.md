# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4fe60743-ce61-4709-bf60-acc03657a632
Task: review

### Call 1

Command:
    cd .sdlc/work/396-spawn-git-in-tests && ls && cat intent.md && cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    fd57f076 File 2026-12-16-1
    6c0e01d1 Drop 393-round-selector-precision
    d46c5790 Record why 393-round-selector-precision was dropped

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/396-spawn-git-in-tests && git status --short | head; git diff --stat HEAD | tail; cat .sdlc/work/396-spawn-git-in-tests/notes.md; ls tests | grep -i spawn
Exit: 0
Output:
    A fifth run, on, counted each pytest process's git starts (a throwaway `-p` plugin outside the
    repo, through `PYTEST_ADDOPTS`, recording `Popen._execute_child` and `os.posix_spawn`): 208,708 of
    209,246 git starts took `posix_spawn` (99.7%), in 8 processes (the controller and 7 workers); the
    rest each carried an argument that rules the spawn path out.

    These runs unset `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`: see the second line below.

    ## Left for another change

    - [ ] `.sdlc/round-tests.py`'s `_passed_arguments()` raises `KeyError` when a test file calls a
      helper module's name that isn't a function through the module (`in_process._Guarded(...)`,
      `conftest._WHICH(...)`): `_foreign_callee()` maps any `module.attr` call, and `foreign` holds
      only the module's functions. It broke every `test_round_tests.py` corpus case; this change calls
      `_Guarded` by a `from` import instead.
    - [ ] `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait`'s `{}` and
      `x` cases read `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS` from the environment the
      suite runs in, never unsetting them, so they fail when the gate is run from an agent session
      that exports them (as `factory.py check` from a builder does). They fail the same with the
      switch set, so they are not this change's; a `monkeypatch.delenv` of both would fix them.
    test_spawn_git.py

### Call 3

Command:
    uv run --quiet --group dev pytest tests/test_spawn_git.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................................                                  [100%]
    39 passed in 0.97s

### Call 4

Command:
    SDLC_TESTS_FORK_GIT=1 uv run --quiet --group dev pytest tests/test_spawn_git.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    sssssssssssssssssssssssssssssss.......s                                  [100%]
    7 passed, 32 skipped in 0.34s

