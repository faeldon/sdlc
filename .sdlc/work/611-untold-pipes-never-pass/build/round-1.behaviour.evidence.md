# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 508364ff-a00e-482b-b3f2-f4ccf9680cfc
Task: review

### Call 1

Command:
    ls .sdlc/work/611-untold-pipes-never-pass .sdlc/work/611-untold-pipes-never-pass/build; cat .sdlc/work/611-untold-pipes-never-pass/intent.md; cat .sdlc/work/611-untold-pipes-never-pass/spec.md 2>/dev/null; cat .sdlc/work/611-untold-pipes-never-pass/build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 431.5s, ended 2026-12-26T13:33:04Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 83e4da4464015fbcb4d5b82a048024c94543741f
    Changed: 8553e369c42fd92f62be03ed95f5800f4084907d8d07388666dd05cb242dea01
    Remote: round_remote
    Build: 1960b0792bf5e5ab
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 2

Command:
    cat .sdlc/work/611-untold-pipes-never-pass/checks.md; echo ----; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_machine.py -k "later_untold or later_told_green or pipe_before_the_final or shlex_cant or every_captured_run or no_stage_line_never or hook_refused_call_leaves or set_v_keeps or no_stage_file_is_left or stage_lines_go" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The judge's docstrings say the new rules

    R9: the words of the old rules (an untold run never outranking a told one, the first unused line
    left for a later call) are gone from `evidence.py`; only a revert would bring them back.

    ```sh
    ! grep -n "never outranks one that tells" plugins/factory/scripts/evidence.py && ! grep -n "first unused line" plugins/factory/scripts/evidence.py && ! grep -n "left for a later call" plugins/factory/scripts/evidence.py
    ```
    ----
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 1.57s

### Call 3

Command:
    ! grep -n "never outranks one that tells" plugins/factory/scripts/evidence.py && ! grep -n "first unused line" plugins/factory/scripts/evidence.py && ! grep -n "left for a later call" plugins/factory/scripts/evidence.py; echo exit=$?
    python3 -I - <<'E'
    import re,importlib.util
    s=importlib.util.spec_from_file_location("e","plugins/factory/scripts/evidence.py")
    E
    grep -n "READING_RE =" -A4 plugins/factory/scripts/evidence.py | head; 
    python3 - <<'E'
    import re,sys
    src=open('plugins/factory/scripts/evidence.py').read()
    m=re.search(r'READING_RE\s*=\s*re\.compile\(\s*(r?["\'].*?)\n\)',src,re.S)
    print(m.group(1)[:400] if m else None)
    E
Exit: 0
Output:
    exit=0
    496:READING_RE = re.compile(
    497-    r"(?<![\w.-])(?:alias\b"
    498-    r"|set\b[^;&|\n]*?\s(?:[-+][a-zA-Z]*v|[-+][a-zA-Z]*o\s+verbose\b)"
    499-    r"|shopt\b[^;&|\n]*\bverbose\b)"
    500-)
    r"(?<![\w.-])(?:alias\b"
        r"|set\b[^;&|\n]*?\s(?:[-+][a-zA-Z]*v|[-+][a-zA-Z]*o\s+verbose\b)"
        r"|shopt\b[^;&|\n]*\bverbose\b)"

