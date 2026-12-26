# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e538e68d-9d01-4303-acdc-3582906b908a
Task: review

### Call 1

Command:
    ls .sdlc/work/591-groom-the-register .sdlc/work/591-groom-the-register/build; cat .sdlc/work/591-groom-the-register/build/round-2.gate.md | head -30; grep -n "_landed_commits\|def _seed_moves\|def _cites_path" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 10c0d4b01f1ba2ab1f89839d7e9b2b7da6989d06
    Untracked: 20
    Changed: 72140f8e1ca930f1d3f7d6ed73edd7b78d53aee0cc385935c26c329b0c6eace6
    Build: 30d4384cee4b23b6
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 398.4s, ended 2026-12-26T12:55:01Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    12748:def _cites_path(cited: str, path: str, work: str) -> bool:
    12759:def _landed_commits(home: Path, trunk: str, since: str) -> list[dict]:
    12809:def _seed_moves(
    12821:    (`_landed_commits()`), and each first-parent commit's place (0 the newest). A fixed number of
    12829:    landed = _landed_commits(home, trunk, earliest["sha"])

### Call 2

Command:
    sed -n 12740,12870p scripts/sdlc.py; cat .sdlc/work/591-groom-the-register/checks.md; git diff --stat HEAD~0 | tail -3; git status --short | head
Exit: 0
Stages: 0 0
Output:
    R21: the reference, the process map and the README each name the groom; only a revert of the
    docs could drop one.

    ```sh
    r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && for s in 'groom_after_changes = 10' 'sdlc.py groom' '■ Groom due: <why> /sdlc:idea --groom' '`GROOM_RECORD`, `sdlc-groomed.json` in the git common dir' 'on its `Retire` commit. A groom of th
    ```
     tests/test_retro.py                                |  10 +
     tests/test_skills.py                               |  49 +-
     17 files changed, 683 insertions(+), 47 deletions(-)
     M .claude/settings.json
     M .sdlc/setup.json
     M README.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M evals/fixtures/product/change/.claude/settings.json
     M evals/fixtures/set-up/change/.claude/settings.json
     M scripts/retro.py

### Call 3

Command:
    grep -n "plan.md\|inbox.md" tests/test_groom.py | head; uv run --quiet --script scripts/sdlc.py groom 2>&1 | head -c 1500; echo; uv run --quiet --script scripts/sdlc.py groom 2>&1 | grep -c '"moved": true'; uv run --group dev pytest tests/test_groom.py -q -n 2 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
          "cites": {
            "paths": [
              "plan.md"
            ],
            "names": []
          },
          "changes": [],
          "names_touched": [],
          "gone": [],
          "named_by": [],
          "taken_by": "597-plan-is-the-builders-choice",
          "moved": false
        },
        {
          "i
    21
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 6.26s

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py groom 2>&1 | python3 -I -c "
    import json,sys;d=json.load(sys.stdin)
    for s in d['seeds']:
      if s['moved']: print(s['id'],s['cites']['paths'],s['taken_by'],[c.get('change') for c in s['changes']][:3])
    print(len(d['seeds']))"
Exit: 0
Stages: 0 0
Output:
    2026-12-24-30 ['/sdlc-factory:tune', '.sdlc/factory.toml'] None []
    2026-12-26-15 [] 591-groom-the-register []
    2026-12-26-19 ['scripts/run_records.py', 'plugins/factory/scripts/machine_pool.py', 'scripts/sdlc.py', 'scripts/board.html'] 598-agents-room-follows-remote-gates ['584-spike-on-a-seed', '586-register-and-gate-wording', '581-landing-yes-cove
    2026-12-26-20 ['plugins/factory/scripts/factory.py', 'sdlc.py'] 602-warn-before-actions-budget-runs-out ['575-remote-runs-when-it-pays', '558-register-on-github-issues', '555-factory-lands-through-prs']
    2026-12-26-21 ['plugins/factory/scripts/factory.py', 'state.json'] 602-warn-before-actions-budget-runs-out ['575-remote-runs-when-it-pays', '558-register-on-github-issues', '579-agents-md-map-of-pointers']
    2026-12-26-23 ['scripts/register_github.py'] 610-trust-what-is-committed-and-trusted ['558-register-on-github-issues', '587-pin-what-no-test-proves', '585-triage-adopts-the-filed-issue']
    2026-12-26-27 ['plugins/factory/scripts/train.py'] 596-marshal-plans-the-train ['555-factory-lands-through-prs', '580-far-behind-conflict-to-the-resolver', '583-left-out-at-begin-needs-you']
    2026-12-26-33 ['tests/test_patch_round.py'] 596-marshal-plans-the-train ['581-landing-yes-covers-patch-rounds', '605-tests-moved-past-and-phrase-greps']
    2026-12-26-34 ['tests/test_metrics.py', 'tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command'] 609-tests-pin-what-605-left ['584-spike-on-a-seed', '605-tests-moved-past-and-phrase-greps']
    2026-12-26-35 ['tests/in_process.py', 'sdlc.py', 'factory.py'] 609-tests-pin-what-605-left ['575-remote-runs-when-it-pays', '558-register-on-github-issues', '555-factory-lands-through-prs']
    2026-12-26-36 ['tests/test_deploy.py', 'scripts/closing.py', 'closing.py'] 609-tests-pin-what-605-left ['558-register-on-github-issues', '579-agents-md-map-of-pointers', '584-spike-on-a-seed']
    2026-12-26-30 ['trackers/github.py'] None ['558-register-on-github-issues', '585-triage-adopts-the-filed-issue', '590-retro-reads-the-issue-register']
    2026-12-26-31 ['scripts/sdlc.py', 'intent.md'] 610-trust-what-is-committed-and-trusted ['558-register-on-github-issues', '555-factory-lands-through-prs', '579-agents-md-map-of-pointers']
    2026-12-26-32 ['plugins/factory/scripts/train.py'] 610-trust-what-is-committed-and-trusted ['555-factory-lands-through-prs', '580-far-behind-conflict-to-the-resolver', '583-left-out-at-begin-needs-you']
    2026-12-26-38 ['plugins/factory/scripts/factory.py'] None ['575-remote-runs-when-it-pays', '558-register-on-github-issues', '579-agents-md-map-of-pointers']
    2026-12-26-39 ['plugins/factory/scripts/evidence.py'] None ['607-piped-runs-count-as-evidence']
    2026-12-26-40 ['plugins/factory/scripts/evidence.py'] None ['607-piped-runs-count-as-evidence']
    2026-12-26-41 ['plugins/factory/scripts/evidence.py'] None ['607-piped-runs-count-as-evidence']
    2026-12-26-42 ['plugins/factory/scripts/evidence.py'] None ['607-piped-runs-count-as-evidence']
    34

### Call 5

Command:
    git log --first-parent --name-only --format=%h%x20%s main -300 2>/dev/null | grep -n "inbox.md" | grep -v "^.*\.sdlc/work/inbox.md" | head; git log --name-only --format= main | grep "inbox.md" | sort | uniq -c
Exit: 0
Stages: 0 0 0 0
Output:
    1637:templates/inbox.md
     900 .sdlc/work/inbox.md
       9 templates/inbox.md
       1 tests/fixtures/board/changes/inbox.md
      17 work/inbox.md

