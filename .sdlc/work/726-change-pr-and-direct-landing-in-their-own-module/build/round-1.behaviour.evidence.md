# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1e5c249e-7b9c-4d39-8274-b12aa07262ed
Task: review

### Call 1

Command:
    cd .sdlc/work/726-*/ && ls . build reviews 2>/dev/null; cat intent.md | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || git merge-base HEAD main) | tail -15
Exit: 0
Output:
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules
    aa54f0c5 A release's and a record's landing each have a module of their own
    1bfc0cbd Close 715-register-edits-reach-their-issue
     tests/test_factory_depth.py       |    7 +-
     tests/test_feature_map.py         |    1 +
     tests/test_land_direct_train.py   |    9 +-
     tests/test_modules.py             |   82 +-
     tests/test_pr_reading.py          |    5 +-
     tests/test_proposal_lifecycle.py  |   27 +-
     tests/test_pull_request.py        |   66 +-
     tests/test_record_pull_request.py |    4 +-
     tests/test_register_lands.py      |    2 +-
     tests/test_sdlc.py                |    8 +-
     tests/test_skills.py              |   24 +-
     tests/test_stage_lifecycle.py     |   10 +-
     tests/test_windows.py             |    5 +-
     tests/test_work_folder.py         |    1 +
     25 files changed, 272 insertions(+), 2097 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/726-*/ && git status --short | head -30; wc -l scripts/closing.py scripts/land_change.py; grep -n "land_change" .sdlc/config.toml | head; uv run --quiet --script scripts/sdlc.py status 2>&1 | head -15; uv run --quiet --script scripts/sdlc.py vet 2>&1 | tail -5; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_modules.py tests/test_pull_request.py tests/test_land_direct_train.py tests/test_proposal_lifecycle.py 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 5
        693  T2 build      0d  defaults-confirmed-not-asked checks intent spec  · behind main by 2: /sdlc:ship brings it up to date  · touched 7m ago
                                  693 — A default is confirmed at the landing, not asked on its own, and an overturned call is recorded
        722  T2 build      0d  posting-a-review-is-its-own-command-no-rule-allows checks intent spec  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago
                                  722 — Posting a pull request review is a command of its own, which no skill rule allows
        726  T1 build      0d  change-pr-and-direct-landing-in-their-own-module intent notes  · 1 undone  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago
                                  726 — A change's pull request and direct landing have a module of their own
        729  T1 build      0d  autopilot-keeps-to-its-budget-and-ends-cleanly intent  · behind main by 2: /sdlc:ship brings it up to date  · touched 0m ago
    ■ Problems: 0
        none ✅
    ........................................................................ [ 67%]
    .........................s.............................................. [ 75%]
    ........................................................................ [ 84%]
    ........................................................................ [ 92%]
    .................................................................        [100%]
    856 passed, 1 skipped in 331.94s (0:05:31)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/726-*/ && uv run --quiet --script scripts/sdlc.py pr-check --help 2>&1 | head -5; git show HEAD:scripts/closing.py | wc -l; grep -c "alias\|= closing\." scripts/closing.py | head -1; grep -n "land_change\|_close_pr" scripts/closing.py | head
Exit: 0
Output:
    usage: sdlc.py pr-check [-h] [--setup]

    options:
      -h, --help  show this help message and exit
      --setup     also the facts setup's landing question shows, and its
        4769
    0
    11:which `_through_pr()` reads), `cmd_close()` hands the change to `land_change.py`'s `_close_pr()`
    18:The ways of landing. A change lands here by its local merge, and in `land_change.py` by its pull
    19:request or its direct landing, from `_close_pr()` (726); a release through a pull request (534)
    22:request's entry (`_close_pr()`, `_release_pr()`, `_record_pr()`) keeps one contract: an entry takes
    47:`_push_plan()`, and by `land_change.py`'s `_push_direct()`, a direct landing's (682) one push of its
    49:called by `land_change.py`'s `_propose()` for a change's own branch, by `land_release.py`'s
    1360:    share; `_close_target()` finds the change, `_close_refusals()` and `_close_preview()` check
    1398:    pull request instead (`_close_pr()`); `unrecorded` and `approved` are that way's flags, and
    1418:        return sdlc.land_change._close_pr(c)
    1431:    _close_preview(c)

