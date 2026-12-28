# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d33658b9-a73b-4a40-b0c9-c2cb21934e05
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended; ls .sdlc/work/652-checks-written-to-run-unattended; git diff e21d3fceb39185aaa5c9170ce365a7f2d2f83c1c...HEAD --stat; cat .sdlc/work/652-checks-written-to-run-unattended/intent.md; cat .sdlc/work/652-checks-written-to-run-unattended/checks.md; ls .sdlc/work/652-checks-written-to-run-unattended/build; cat .sdlc/work/652-checks-written-to-run-unattended/build/round-*.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    round-1.panel.md
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 1016327b0854a1e2dd4076a25765fc6d04c1c177
    Untracked: 1
    Changed: 87e17e6af7241f87f1458c4dd6cd2fdf0d4deb5e037ba8dee7497bdc4c2d30d8
    Build: 519c9e94f35808ef
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 564.6s, ended 2026-12-28T03:44:00Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended; cat .sdlc/work/652-checks-written-to-run-unattended/spec.md | sed -n 1,170p; cat .sdlc/work/652-checks-written-to-run-unattended/build/land-1.gate.md | head -20
Exit: 0
Stages: 0 0
Output:
    GATE: FAIL

    ## Attempt 1

    Verdict: FAIL
    Command: ./check.sh --failed --remote
    Scope: bisect
    Bisects: 653-chromium-on-the-browser-shard/build/land-1.gate.md attempt 1
    Remote: bisect_remote
    Build: d2b5d569df41ab0f
    Exit: 1
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 306.0
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

        SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 1.0 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $124 would carry it there
        Pushed the scratch commit to the gate mirror (20261228T035726Z-b0246220)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended; git diff e21d3fceb39185aaa5c9170ce365a7f2d2f83c1c...HEAD -- plugins scripts templates docs ':!*.sdlc*'
Exit: 0
Output:
    @@ -2108,7 +2108,7 @@ MERGE_BASE_WARNING = (
     # (605): warned, never refused.
     PHRASE_GREP_WARNING = (
         "greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't "
    -    "fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'"
    +    "fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
     )
     # A `grep` option taking the next word as its value, so it is never read as a pattern or a file.
     GREP_VALUE_OPTIONS = {"-e", "-f", "-m", "-A", "-B", "-C", "-d", "-D", "--regexp", "--file",
    diff --git a/templates/checks.md b/templates/checks.md
    index 625f7c49..97f2a3ca 100644
    --- a/templates/checks.md
    +++ b/templates/checks.md
    @@ -15,5 +15,5 @@
     <Why only a revert could fail it, in a sentence.>

     ```sh
    -<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    +<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, `grep -qF 'token' <file>`; a phrase a rewrap can split, `grep -qzE 'a[[:space:]]+b' <file>`; or an absence, `grep -cF 'x
     ```

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended; grep -c 'tr -s' docs/REFERENCE.md; export SDLC_CPUS=2; uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py -k "off_list or checks_told or snapshot" 2>&1 | tail -4; uv run --group dev pytest -q tests/test_land.py -k precheck 2>&1 | tail -3; uv run --group dev pytest -q tests/test_train.py -k read_only_command tests/test_acceptance.py 2>&1 | tail -3; uv run --group dev pytest -q tests/test_defaults.py -k "checks or template" 2>&1 | tail -3; uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -3; sed -n 20,62p .sdlc/work/652-checks-written-to-run-unattended/build/land-1.gate.md; cat .sdlc/work/652-checks-written-to-run-unattended/build/land-accept.md
Exit: 0
Output:
    Verdict: PASS
    Build: 68231c64fb7da28b
    By: precheck

    - The builder is told its checks must pass the read-only list: exit 0, passed, 0.0s
        (no output)
    - The docs name the off-list tell and no tr shape: exit 0, passed, 0.0s
        (no output)

    ## Attempt 2

    Verdict: PASS
    Build: 2d738c9bcb404be2
    By: train

    - The builder is told its checks must pass the read-only list: exit 0, passed, 0.0s
        (no output)
    - The docs name the off-list tell and no tr shape: exit 0, passed, 0.0s
        (no output)

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended; wc -c plugins/factory/skills/build/SKILL.md; grep -n "build.*31" tests/test_skills.py | head; grep -n "^## Attempt\|^Verdict\|^Scope\|^Bisects" .sdlc/work/652-checks-written-to-run-unattended/build/land-1.gate.md; uv run --group dev pytest -q tests/test_skills.py -k budgets 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
       31696 plugins/factory/skills/build/SKILL.md
    1891:# 552 R3: build's came down from 51,000 when its prose was cut to 31,466 bytes.
    1893:FACTORY_BUDGETS = {"sdlc-factory:build": 31_700, "sdlc-factory:land": 33_000}
    3:## Attempt 1
    5:Verdict: FAIL
    7:Scope: bisect
    8:Bisects: 653-chromium-on-the-browser-shard/build/land-1.gate.md attempt 1
    ..                                                                       [100%]
    2 passed, 707 deselected in 0.07s

