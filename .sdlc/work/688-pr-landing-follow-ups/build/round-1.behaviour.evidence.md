# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a4df548d-89e3-4fed-9b46-a410e311e3e1
Task: review

### Call 1

Command:
    cd .sdlc/work/688-pr-landing-follow-ups && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 1 0
Output:
    Nits taken in: 2026-12-30-36, 2026-12-30-37, 2026-12-30-38.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 797cb5976183126757de5684caafc4e3bf07960c
    Changed: 6dc2d671c390dbc9e514819a20231e94a107e8eb3e538da6545f59811919daeb
    Build: 6ac5e55040618818
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 428.8s, ended 2026-12-30T12:09:07Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/688-pr-landing-follow-ups && git status --short | head; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
     M tests/test_archive.py
     M tests/test_land.py
     M tests/test_land_direct_train.py
    4bb6f11d Close 714-pr-landings-run-the-suite-once
    3c758e44 This repo's pull-request landings run the suite once, in CI
    fdb960b3 Close 708-pr-landing-remote-check-is-the-gate
     docs/CONTRIBUTING.md               |  11 ++--
     docs/REFERENCE.md                  |  19 ++++--
     plugins/factory/README.md          |   4 +-
     plugins/factory/scripts/landing.py |  30 ++++++++--
     plugins/factory/scripts/train.py   |  29 ++++++---
     scripts/closing.py                 |  12 ++++
     scripts/trackers/github.py         |  41 ++++++++++++-
     tests/test_archive.py              |  70 ++++++++++++++++++++++
     tests/test_land.py                 |   4 ++
     tests/test_land_direct_train.py    |  41 ++++++++++---
     tests/test_land_pr.py              | 117 ++++++++++++++++++++++++++++++++-----
     tests/test_train.py                |   4 ++
     tests/test_train_lifecycle.py      |   3 +
     13 files changed, 335 insertions(+), 50 deletions(-)

### Call 3

Command:
    git diff plugins/factory/scripts scripts | head -300; uv run --group dev pytest -q -n 2 tests/test_land_pr.py tests/test_land_direct_train.py -k "refus or agent or unknown or red or link or killed or check_links" 2>&1 | tail -8; uv run --group dev pytest -q tests/test_archive.py -k link 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
             "auto_merge": auto == "REBASE",
    @@ -392,8 +428,9 @@ class Tracker:

         def proposal(self, ref: int | str | None, timeout: float | None = None) -> dict:
             """The pull request `ref` (its number, or its branch) as GitHub has it now: `{number, url,
    -        state, head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable,
    -        behind, auto_merge, why}`, `check_runs` each check's word by its name (`check_runs()`).
    +        state, head, sha, approvals, approved, changes_requested, checks, check_runs, check_links,
    +        mergeable, behind, auto_merge, why}`, `check_runs` each check's word by its name
    +        (`check_runs()`) and `check_links` each failing check's own address (`check_links()`).
             `state` is `open`, `merged`, `closed` or, whenever it can't be read or `timeout` seconds
             run out, `unknown` with `why`; `head` is the branch's tip and `sha` the commit it merged
             as; `approved` and `changes_requested` are GitHub's verdict on the reviews, `behind`
    bringing up nodes...
    bringing up nodes...

    ......................................................                   [100%]
    54 passed in 37.30s
    .........                                                                [100%]
    9 passed, 236 deselected in 0.30s

### Call 4

Command:
    git diff docs/REFERENCE.md | grep '^[+-]' | head -40; grep -n "def test.*\(kill\|between\|agent_session\|unknown\)" tests/test_land_pr.py tests/test_land_direct_train.py | head
Exit: 0
Stages: 0 0
Output:
    +  failing, else `waiting`. Missing or unknown waits, never passes. Beside them, `pr_check_links`
    +  holds each failing named check's own link, where GitHub gives one on that commit (688).
    -  each failing check joins its landing gate record, and the train patches it as it patches a red
    +  each failing check, with the link GitHub gives that check (else the pull request's checks page),
    +  joins its landing gate record, and the train patches it as it patches a red
    +**Guarding the gate.** The pull request's own workflow runs this gate, so a change could weaken
    +it: by editing the workflow, or by reporting a check of the same name from somewhere else. Pin
    +each required check to the app that reports it (GitHub Actions, say) in the ruleset, and list
    +`.github/workflows/` under `[review] sensitive`, so a change touching a workflow gets the full
    +review. The plugin checks neither.
    +
    -way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, an agent's
    -session, a base landing here, a question that didn't offer it for every change named, and an offer
    -pr-check no longer makes. It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
    +way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, a base
    +landing here, a question that didn't offer it for every change named, and an offer pr-check no
    +longer makes; in an agent's session `train --begin --by person` or `--by auto` is refused whatever
    +its way (688). It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
    tests/test_land_pr.py:941:def test_a_killed_train_proposes_once(tmp_path, fake, remote, capsys, monkeypatch, kill) -> None:
    tests/test_land_pr.py:1490:def test_a_train_killed_between_the_red_s_two_writes_keeps_the_red(

