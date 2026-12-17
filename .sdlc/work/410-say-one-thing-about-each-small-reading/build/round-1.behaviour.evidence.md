# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6acd6a77-c08b-4b36-a5a4-171b6c957704
Task: review

### Call 1

Command:
    cd .sdlc/work/410-say-one-thing-about-each-small-reading && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## Docs read a missing serves: line as no problem

    R7: only a revert of the rewording could bring back a sentence calling a missing `serves:` line a
    problem or required, or take away REFERENCE.md's new one.

    ```sh
    ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'reports a missing line' &&
    ! tr -s '[:space:]' ' ' < skills/setup/SKILL.md | grep -qF 'for a missing `serves:` line' &&
    ! tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'every open change needs a `serves:` line' &&
    ! grep -qF 'owes no `serves:` line' scripts/sdlc.py &&
    ! grep -qF 'serves: missing' scripts/sdlc.py &&
    ! tr -s '[:space:]' ' ' < scripts/retro.py | grep -qF '(`unlinked`, from before the doc)' &&
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'with no line reads as serving no outcome' &&
    tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -qF 'with none reads as serving no outcome'
    ```
    cf42efcb Retire 2026-12-17-1
    97585f37 Close 406-no-build-after-the-decision-goes-unreviewed
    943341b3 A build made after the approver's decision is never handed back unreviewed

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/410-say-one-thing-about-each-small-reading && head -20 .sdlc/work/410-*/build/round-1.gate.md; git status --short | head -20
Exit: 75
Output:
    410-say-one-thing-about-each-small-reading: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/410-say-one-thing-about-each-small-reading && for c in 'serves: missing' 'owes no `serves:` line'; do grep -n -F "$c" scripts/sdlc.py; done; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF 'with no line reads as serving no outcome'; tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -oF 'with none reads as serving no outcome'; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'reports a missing line'; tr -s '[:space:]' ' ' < skills/setup/SKILL.md | grep -cF 'for a missing `serves:` line'; tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -cF 'every open change needs a `serves:` line'; tr -s '[:space:]' ' ' < scripts/retro.py | grep -cF '(`unlinked`, from before the doc)'
Exit: 75
Output:
    410-say-one-thing-about-each-small-reading: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 4

Command:
    git status --short | head
Exit: 75
Output:
    410-say-one-thing-about-each-small-reading: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 5

Command:
    grep -n -F -e 'serves: missing' -e 'owes no `serves:` line' scripts/sdlc.py; grep -n "COMMAND_RE =" -A3 scripts/metrics.py; grep -n "target" scripts/trackers/github.py | sed -n 1,10p
Exit: 75
Output:
    410-say-one-thing-about-each-small-reading: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 6

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF -e 'with no line reads as serving no outcome' -e 'reports a missing line'
Exit: 0
Output:
    (eval):1: no such file or directory: docs/REFERENCE.md

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/410-say-one-thing-about-each-small-reading && sh -c '! tr -s "[:space:]" " " < docs/REFERENCE.md | grep -qF "reports a missing line" && ! tr -s "[:space:]" " " < skills/setup/SKILL.md | grep -qF "for a missing \`serves:\` line" && ! grep -qF "owes no \`serves:\` line" scripts/sdlc.py && ! grep -qF "serves: missing" scripts/sdlc.py && ! tr -s "[:space:]" " " < scripts/retro.py | grep -qF "(\`unlinked\`, from before the doc)" && tr -s "[:space:]" " " < docs/REFERENCE.md | grep -qF "with no line reads as serving no outcome" && echo ALLOK'
Exit: 0
Output:
    ALLOK

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused tests/test_metrics.py tests/test_guard.py tests/test_sdlc.py -k "serves or product_doc or refused or command or guard or metrics" 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 19%]
    ........................................................................ [ 38%]
    ........................................................................ [ 57%]
    ........................................................................ [ 77%]
    ........................................................................ [ 96%]
    ..............                                                           [100%]
    374 passed in 5.71s

