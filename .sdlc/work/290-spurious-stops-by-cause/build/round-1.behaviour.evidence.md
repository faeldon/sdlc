# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b4ff90fb-ff16-4d08-b3b8-8c438f8f02c4
Task: review

### Call 1

Command:
    cd .sdlc/work/290-spurious-stops-by-cause && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md | head -80; cat checks.md; cat decisions.md 2>/dev/null | head -30; cat build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: f30062b2fa66e939
    Exit: 0
    Seconds: 396.9
    Waited: 169.2
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/290-spurious-stops-by-cause && uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py tests/test_factory_depth.py -k "cause or mend or autonomy or behaviour or read_leave or stops or pinned or record" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 80%]
    .................                                                        [100%]
    89 passed in 109.66s (0:01:49)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/290-spurious-stops-by-cause && grep -n "cat \|in a shell\|Read tool" plugins/factory/agents/reviewer-behaviour.md; grep -c mend-causes docs/REFERENCE.md docs/RETRO-SCORECARD.md
Exit: 0
Output:
    31:rests on the suite, name that record in prose. A file you read with the Read tool is no command:
    97:cite only a command you ran in a shell, written exactly as you ran it. A file you read with the
    98:Read tool is no command: name it in prose, never as a `$ ` line (the gate record, a review, a
    docs/REFERENCE.md:1
    docs/RETRO-SCORECARD.md:1

