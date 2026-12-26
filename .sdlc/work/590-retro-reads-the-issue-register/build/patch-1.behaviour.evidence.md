# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8361560d-2f24-4783-87a8-a711b3d503bf
Task: patch-review

### Call 1

Command:
    cat .sdlc/work/590-*/build/patch-1.md | head -60; git diff 1ec5ec9898f534353540ca1f8579f2ffeac7ac3f --stat; ls .sdlc/work/590-*/; cat .sdlc/work/590-*/build/round-*.gate.md | tail -20
Exit: 0
Output:
    spec.md
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: ec902f291708704c8d4f5c3df87efd553e6ebdf1
    Untracked: 1
    Changed: 02be4827c0f39bf2d8106781e3ecb32cfc5a82181f984ad87ab37ff53dfe3d37
    Build: d45ec345b2d7b2cb
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 463.7s, ended 2026-12-26T04:28:26Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    git diff 1ec5ec9898f534353540ca1f8579f2ffeac7ac3f -- docs/REFERENCE.md scripts/sdlc.py scripts/trackers/github.py tests/test_archive.py; grep -n "TRUSTED" scripts/register_github.py | head; cat .sdlc/work/590-*/checks.md
Exit: 0
Output:
    1012:        if c.get("association") not in TRUSTED:
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs name the issue register's history

    R21: the docs say how the retrospective reads the register span by span, the drops through a pull
    request and the `Sdlc-Seeds` line; only an edit undoing that prose could fail it.

    ```sh
    ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && agents=$(tr -s '[:space:]' ' ' < AGENTS.md) && printf '%s' "$ref" | grep -qF '**Where the register was.**' && printf '%s' "$ref" | grep -qF 'window splits into spans' && printf '%s' "$ref"
    ```

### Call 3

Command:
    ls tests/issue_history.py; git status --short | head; grep -n "register_github" scripts/sdlc.py | head -5; uv run --group dev pytest -q -p no:randomly tests/test_archive.py -k "drop" 2>&1 | tail -4; grep -c "authorAssociation" scripts/trackers/github.py; grep -n '"comments"' scripts/trackers/github.py | head
Exit: 0
Output:
     M tests/conftest.py
     M tests/round_gate.py
    2906:    if register_of(root) is register_github:
    2909:        for detail in register_github.problems(root):
    3053:    on_github = register_github.ids_used(home, day) if register_of(home) is register_github else []
    3223:        if seed and register_of(home) is register_github:
    3226:            number, issue, err = register_github.adopt(home, seed, slug, tier, used)
    .....................                                                    [100%]
    21 passed, 182 deselected in 18.89s
    2
    794:        comments = issue.get("comments") or []
    846:        for c in issue.get("comments") or []:
    858:            "comments": comments,
    921:            {**i, "comments": [
    923:                for c in i.get("comments") or [] if isinstance(c, dict)
    1066:                    "comments": [c.get("body") or "" for c in i.get("comments") or []],
    1165:        if any(marker in (c.get("body") or "") for c in seen.get("comments") or []):
    1230:        asked = any(NEEDS_INFO_MARKER in (c.get("body") or "") for c in seen.get("comments") or [])
    1460:        posted = {self._key(c.get("body") or "") for c in issue.get("comments") or []}
    1548:        marker, body, comments = change["marker"], change["body"], change["comments"]

### Call 4

Command:
    grep -rn "dropped_issues\|issue_drop(" scripts | grep -v "def " | head
Exit: 0
Output:
    scripts/trackers/github.py:17:closed `stage: dropped` issue (`dropped_issues()`), reads alone. It never
    scripts/sdlc.py:9491:    (the tracker's `dropped_issues()`): None unless it was closed as not planned and its body's
    scripts/retro.py:698:    `dropped_issues()` lists that `sdlc.issue_drop()` reads as one (closed as not planned, its
    scripts/retro.py:702:    lister = getattr(found, "dropped_issues", None)

