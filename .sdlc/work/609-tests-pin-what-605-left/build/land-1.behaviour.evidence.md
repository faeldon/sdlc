# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0ddc5a8f-497e-481e-b206-2a315cd04ef1
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/609-tests-pin-what-605-left; ls .sdlc/work/609-tests-pin-what-605-left .sdlc/work/609-tests-pin-what-605-left/build; cat .sdlc/work/609-tests-pin-what-605-left/intent.md; git diff b1dfdd0a3e58d99056878cc3604183a568b54f20...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/docs.md                        |   9 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../609-tests-pin-what-605-left/runs/costs.jsonl   |   5 +
     .../609-tests-pin-what-605-left/runs/land-step.md  |   7 +
     .../runs/land-times.jsonl                          |   2 +
     .../runs/machine-use.jsonl                         |  29 ++
     .../runs/machine-waits.jsonl                       |   3 +
     .../609-tests-pin-what-605-left/runs/mend-causes   |   1 +
     .sdlc/work/609-tests-pin-what-605-left/runs/mended |   1 +
     .../work/609-tests-pin-what-605-left/runs/owed.md  |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   4 +
     .../work/609-tests-pin-what-605-left/runs/step.md  |   7 +
     tests/in_process.py                                |   5 +-
     tests/test_deploy.py                               |  26 ++
     tests/test_metrics.py                              |   5 +-
     32 files changed, 882 insertions(+), 2 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/609-tests-pin-what-605-left; git diff b1dfdd0a3e58d99056878cc3604183a568b54f20...HEAD -- tests; cat .sdlc/work/609-tests-pin-what-605-left/checks.md; head -30 .sdlc/work/609-tests-pin-what-605-left/build/round-1.gate.md
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 558.0s, ended 2026-12-26T13:02:43Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 7769d92a748b16ea5f4aa89255d8e3c77679cf86
    Changed: 48e3c18d2f46e70f854a591ea22374d453e17e5515443bd86b326b9b1c6f18e3
    Remote: round_remote
    Build: b95fabac4407127e
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/609-tests-pin-what-605-left; uv run --group dev pytest -q -p no:cacheprovider tests/test_deploy.py::test_a_deploy_whose_lock_is_held_at_its_close_commit_is_stopped tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command 2>&1 | tail -5; grep -n "PS_WRITES =" -A6 scripts/metrics.py | head -12; grep -n "def _shell" scripts/metrics.py
Exit: 0
Output:
    ..................................                                       [100%]
    34 passed in 1.02s
    895:PS_WRITES = ("set-content", "out-file", "add-content", "new-item")
    896-PS_WRITE_ALIASES = ("ac", "ni")
    897-# `uv run`'s options that take a value, so the value isn't the program.
    898-UV_VALUED = (
    899-    "--group", "--only-group", "--with", "--with-requirements", "--python", "-p", "--project",
    900-    "--directory", "--extra", "--package", "--env-file",
    901-)  # fmt: skip
    924:def _shell(command: str, check: str | None, tool: str = "Bash") -> tuple[bool, bool, bool]:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/609-tests-pin-what-605-left; sed -n 1725,1750p tests/test_metrics.py; sed -n 924,960p scripts/metrics.py
Exit: 0
Output:
                writes = writes or bool(SCRIPT_WRITES.search(m.group(3)))
        shell = HEREDOC_RE.sub(lambda m: m.group(0).split("\n", 1)[0], command)
        for row in shell.splitlines():
            for words in _segments(row):
                words = _program(words)
                if not words:
                    continue
                program, rest = words[0], words[1:]
                if INTERPRETERS.match(program) and "-c" in rest[:-1]:
                    writes = writes or bool(SCRIPT_WRITES.search(rest[rest.index("-c") + 1]))
                elif (
                    program in ("tee", "patch")
                    or (program == "git" and _subcommand(rest) == "apply")
                    or (program in ("sed", "perl") and any(
                        re.match(r"^-[A-Za-z]*i", w) or w == "--in-place" for w in rest
                    ))
                ):  # fmt: skip
                    writes = True
                elif program.lower() in PS_WRITES or (
                    tool == "PowerShell" and program.lower() in PS_WRITE_ALIASES

