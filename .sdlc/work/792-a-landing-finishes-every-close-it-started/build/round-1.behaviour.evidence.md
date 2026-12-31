# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eef9a95a-2e30-459e-94b4-3d9a633884ae
Task: review

### Call 1

Command:
    cd .sdlc/work/792-a-landing-finishes-every-close-it-started && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    grep -qzE 'writes[[:space:]]+the[[:space:]]+landed[[:space:]]+text[[:space:]]+and[[:space:]]+labels[[:space:]]+over[[:space:]]+it' docs/REFERENCE.md
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 78be15a7cc3505141d28b5b9fbff50991ccb8bfb
    Changed: 83a8caf65dd631c751f82892db79e63c7ce29279d4cf1529f7fc04da28c69fcc
    Build: df514f20f107163f
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 494.5s, ended 2026-12-31T05:24:44Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/792-a-landing-finishes-every-close-it-started && git status --short | head; grep -n 'finish`' plugins/factory/README.md plugins/factory/skills/land/resume.md | head; grep -n "train's state" plugins/factory/README.md; grep -n 'already closed\|counts as archived\|landed text and labels' docs/REFERENCE.md | head; export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_status.py tests/test_archive.py tests/test_train.py -k "unfinish or finish or landed or closed or stage" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
     M scripts/land_change.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
    plugins/factory/README.md:311:  landed with its worktree standing, and the train's next step is `finish`, before any other: `land
    plugins/factory/skills/land/resume.md:26:**A landed change's `finish`.** A change whose `Close` reached the base branch while its close
    plugins/factory/skills/land/resume.md:28:worktree standing, and the train's next step is `finish`, before any other: `land <NNN> --close`
    plugins/factory/skills/land/resume.md:133:- `finish`: the loop runs it on the yes, as *A landed change's `finish`* above says.
    405:  on that commit, never committed, their tree named in the train's state before the branch moves
    605:  hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
    1291:common dir, beside the train's state, so it never rides a change's branch and outlives the session's
    2390:`run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    396:Changing `base` in a repo that has already closed changes points every history reader at the new
    2505:  `main`, close closes the issue itself and says why. An issue GitHub already closed, as a direct
    2506:  landing's push or a merged pull request closes it, counts as archived only once it holds the
    2507:  landed text and labels: otherwise close writes the landed text and labels over it, and closes or
    bringing up nodes...
    bringing up nodes...

    ...............................                                          [100%]
    31 passed in 9.22s

### Call 3

Command:
    export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_land_direct_train.py tests/test_land_pr.py tests/test_train_loop.py tests/test_direct_landing.py -k "finish or unfinished or killed or unknown or archive or landed" 2>&1 | tail -6; grep -c "def test.*finish" tests/test_land_direct_train.py tests/test_land_pr.py tests/test_train_loop.py tests/test_train.py tests/test_status.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............................................s                            [100%]
    44 passed, 1 skipped in 61.73s (0:01:01)
    tests/test_land_direct_train.py:4
    tests/test_land_pr.py:7
    tests/test_train_loop.py:1
    tests/test_train.py:3
    tests/test_status.py:1

