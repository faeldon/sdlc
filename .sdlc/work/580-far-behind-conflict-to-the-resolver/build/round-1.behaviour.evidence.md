# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 598b339e-452c-4122-9d3a-a2e806bdfe87
Task: review

### Call 1

Command:
    cd .sdlc/work/580-far-behind-conflict-to-the-resolver && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
    Changed: 13902614696d56f21c7d1236c9159f75258ac3442da69e6da68d736c4be9f83d
    Remote: round_remote
    Build: 9248e0a4111df399
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    65452162 File 2026-12-26-5, 2026-12-26-6, 2026-12-26-7, 2026-12-26-8
    82ad3385 Close 555-factory-lands-through-prs
    54eaa4d9 The factory lands through pull requests
    db60fbae File 2026-12-26-4
    d8a72172 Close 558-register-on-github-issues
     plugins/factory/README.md            |   5 +-
     plugins/factory/scripts/factory.py   |  33 ++++---
     plugins/factory/scripts/landing.py   |  38 ++++++--
     plugins/factory/scripts/train.py     |  48 ++++++---
     plugins/factory/skills/land/SKILL.md |  10 +-
     tests/test_factory_gate.py           |  32 ++++++
     tests/test_land.py                   | 184 ++++++++++++++++++++++++++++++++---
     tests/test_land_pr.py                |  46 +++++++++
     tests/test_train_lifecycle.py        |  14 ++-
     9 files changed, 347 insertions(+), 63 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/580-far-behind-conflict-to-the-resolver && uv run --group dev pytest -q -n ${SDLC_CPUS:-2} --dist worksteal tests/test_land.py -k "behind or fresh or kept or begin_move or reviewed_again" tests/test_land_pr.py -k "behind or fresh or kept or begin_move or reviewed_again or close_subject" 2>&1 | tail -15; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_train_lifecycle.py 2>&1 | tail -4; ! grep -rnE "can't settle left out|left out of the train, as it was|leaves out one whose conflict git can't settle|never resolved by an agent" plugins/factory scripts docs README.md AGENTS.md; echo grep-exit $?; grep -c to_resolve plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 12.06s
    bringing up nodes...

    ...........................................                              [100%]
    43 passed in 20.89s
    grep-exit 0
    1

### Call 3

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_land.py tests/test_land_pr.py tests/test_factory_gate.py -k "far_behind or fresh_refuses or begin_move or close_subject or kept_far" 2>&1 | tail -5; grep -n "BEHIND_SAID =" -A4 plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 11.80s
    1202:BEHIND_SAID = (
    1203-    "brought up to date on the base before its first stack, a conflict git can't settle resolved "
    1204-    "at that stack by the landing agent and reviewed again"
    1205-)
    1206-# What the gate's clause says of a reused gate (484 R9): whether one is reused is decided after

