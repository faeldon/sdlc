# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5b49250d-b24a-46b0-8b94-296b578bb9b1
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/671-sdlc-commands-read-git-once/.sdlc/work/671-sdlc-commands-read-git-once && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -100 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    grep -qE '^TRAIN_GIT_BOUND = ([0-9]{1,2}|[1-4][0-9]{2}|5[0-3][0-9]|54[0-6])$' tests/test_train.py
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 7b6a9de936adeefbaf6c16967c4960f8f36a61d8
    Changed: 4a11ce39100dd8d398943ccb96fb8ae584893cbeac39000ac563d480e68b543b
    Build: 37e62ecc716d902a
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 700.8s, ended 2026-12-29T02:33:16Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/671-sdlc-commands-read-git-once && sed -n 100,200p .sdlc/work/671-sdlc-commands-read-git-once/spec.md; git log --oneline -3; git diff --stat $(git merge-base HEAD main) | tail -20; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
      No named row rises. The same run shows whether a second checkout's `load_config()` still detects the base often enough to revisit the `_TRUNKS` key.
    - **The person's: the remote gates** (`./check.sh --remote` against the mirror). They are not needed to prove this change.

    3c47abd0 File 2026-12-29-5, 2026-12-29-6
    30bb39fc File 2026-12-29-1, 2026-12-29-2, 2026-12-29-3, 2026-12-29-4
    2a4fada8 Close 666-close-refuses-when-github-is-unreachable
     scripts/board.py                |  56 +++--
     scripts/sdlc.py                 | 467 ++++++++++++++++++++++++----------------
     tests/test_board.py             |   4 +-
     tests/test_config_resolution.py |   4 +-
     tests/test_evals.py             |  11 +-
     tests/test_findings.py          |   6 +-
     tests/test_folder_ignores.py    |   3 +-
     tests/test_git_reads.py         | 312 +++++++++++++++++++++++++++
     tests/test_next_up.py           |   4 +-
     tests/test_preflight.py         |  26 +++
     tests/test_sdlc.py              |   4 +-
     tests/test_train.py             |   5 +-
     12 files changed, 681 insertions(+), 221 deletions(-)
    SDLC_CPUS=1

### Call 3

Command:
    B=$(git merge-base HEAD main); git diff --quiet $B -- tests/in_process.py scripts/closing.py plugins/factory/; echo closing_exit=$?; git diff $B -- scripts/sdlc.py scripts/board.py | grep -cE '^\+[A-Za-z_][A-Za-z0-9_]*(:[^=]*)? *= *(\{\}|\[\]|set\(\)|dict\(\))'; git diff $B -- tests/ | grep -oE '^-[[:space:]]*def test_[A-Za-z0-9_]+' | grep -oE 'test_[A-Za-z0-9_]+' | while read -r n; do grep -rqE "def $n\(" tests/ || echo MISSING $n; done; grep -nE '^TRAIN_GIT_BOUND' tests/test_train.py; git diff $B -- tests/test_train.py | head -30
    timeout 800 uv run --group dev pytest tests/test_git_reads.py tests/test_preflight.py tests/test_folder_ignores.py -q -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Output:
    6709:TRAIN_GIT_BOUND = 494
    diff --git a/tests/test_train.py b/tests/test_train.py
    index 17af83dc..6802de32 100644
    --- a/tests/test_train.py
    +++ b/tests/test_train.py
    @@ -6704,8 +6704,9 @@ COMPARED = ("next", "change", "state", "verdict", "refusals")
     # reading is kept a commit a process (`_base_file()`) and shown with the argv the base's other
     # readers give, the bound that exactly. 546 with the marshal's plan and its call on the red tip
     # (596), each reply read and its checked record vouched, the bound that exactly. 547 with the
    -# put-back's one `git status` for the edits left outside the ejected change's folder (634).
    -TRAIN_GIT_BOUND = 547
    +# put-back's one `git status` for the edits left outside the ejected change's folder (634). 494
    +# once each `sdlc.py` command asks git each question once (671), the bound that exactly.
    +TRAIN_GIT_BOUND = 494


     @needs_uv
    ........................................................................ [ 50%]
    ........................................................................ [100%]
    144 passed in 14.75s

### Call 4

Command:
    for c in status "preflight"; do echo "== $c"; uv run --quiet --script scripts/sdlc.py $c 2>&1 | head -15; echo exit=$?; done
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py status 2>&1 | head -15; echo ==; uv run --quiet --script scripts/sdlc.py preflight 2>&1 | head -25
Exit: 0
Output:
    ■ Factory: enabled

    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 2
        671  T2 build      0d  sdlc-commands-read-git-once  checks intent notes spec  · 3 undone  · behind main by 4: /sdlc:ship brings it up to date  · touched 0m ago
                                  671 — One sdlc.py command asks git each question once
        672  T2 build      0d  close-and-retro-read-committed-text-once intent spec  · behind main by 4: /sdlc:ship brings it up to date  · touched 2m ago
                                  672 — Close and the retrospective read committed text once

    ■ Ready: 0

    ==
    usage: sdlc.py preflight [-h] [--preview] [--fixes] [--question] [--context]
                             [--nits] [--bugs] [--closing N] [--split N]
                             [--changed D<n>] [--shipping]
                             id
    sdlc.py preflight: error: the following arguments are required: id

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py preflight 671 2>&1 | head -40; echo exit=$?; uv run --quiet --script scripts/sdlc.py status --json 2>&1 | head -c 300
Exit: 0
Stages: 0 0
Output:
      },
      "nits": {
        "path": ".sdlc/work/inbox.md",
        "nits": [],
        "problems": []
      },
      "closes": {
        "change": "671-sdlc-commands-read-git-once",
        "closes": []
      },
      "checks": {
        "change": "671-sdlc-commands-read-git-once",
        "path": "checks.md",
        "exists": true,
        "checks": [
          {
            "name": "No new cache, no closing edit, no test lost",
            "command": "git diff --quiet \"$SDLC_BASE\" -- tests/in_process.py scripts/closing.py plugins/factory/\ngit diff \"$SDLC_BASE\" -- scripts/sdlc.py scripts/board.py | grep -cE '^\\+[A-Za-z_][A-Za-z0-9_]*(:[^=]*)? *= *(\\{\\}|\\[\\]|s
    exit=0
    {"next_up": {"items": [{"rule": "nits", "label": "nits", "title": "[tests] 1 open, cost S", "id": null, "kind": "nit", "theme": "tests", "age_days": 0, "command": "/sdlc:intent pay down the [tests] nits", "group": "ready"}, {"rule": "idea",

