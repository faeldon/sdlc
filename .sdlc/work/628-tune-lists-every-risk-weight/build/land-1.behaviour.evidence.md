# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 45e351e5-6ed7-44d8-9cfb-1a91efd45ffb
Task: land-review

### Call 1

Command:
    cat .sdlc/work/628-tune-lists-every-risk-weight/intent.md; ls .sdlc/work/628-tune-lists-every-risk-weight .sdlc/work/628-tune-lists-every-risk-weight/build; git diff fbbe7c36188426adb7fa7a42c027ac95dbf2b416...HEAD --stat
Exit: 0
Output:
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  51 ++
     .../runs/machine-waits.jsonl                       |   1 +
     .../runs/mend-causes                               |   1 +
     .../628-tune-lists-every-risk-weight/runs/mended   |   1 +
     .../628-tune-lists-every-risk-weight/runs/owed.md  |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .../628-tune-lists-every-risk-weight/runs/step.md  |   6 +
     plugins/factory/README.md                          |   3 +-
     plugins/factory/scripts/autopilot.py               |  21 +-
     plugins/factory/scripts/tuning.py                  |   5 +-
     tests/test_factory_tune.py                         |  30 +-
     37 files changed, 1357 insertions(+), 11 deletions(-)

### Call 2

Command:
    git diff fbbe7c36188426adb7fa7a42c027ac95dbf2b416...HEAD -- plugins tests; head -30 .sdlc/work/628-tune-lists-every-risk-weight/build/round-1.gate.md; ls .sdlc/work/628-tune-lists-every-risk-weight/checks.md; export SDLC_CPUS=2; python3 plugins/factory/scripts/factory.py tune 2>&1 | grep -c risk_weights; python3 plugins/factory/scripts/factory.py tune --json 2>&1 | head -c 600
Exit: 0
Stages: 2 0
Output:
    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c418109b42b17f1391687cd8c08fb722d43d3202
    Changed: 7cfa168cecb6ea52aba4224263a724f9ccdb5d0f818c1abdb5e043ee17f8a647
    Remote: round_remote
    Build: 2d5a93c22d0c9d3e
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    (eval):1: no matches found: .sdlc/work/628-tune-lists-every-risk-weight/checks.md
    28
    usage: factory.py [-h]
                      {config,start,seed,open-seed,spike,fresh,verdicts,decisions,ask,carry,defuse,snapshot,gate,check,park,shots,write-spec,stage,hold,urgent,restart,upgrade,move,rewrite,precheck,agent,sdlc-path,land-check,land,resolve,train,l
    factory.py: error: unrecognized arguments: --json

### Call 3

Command:
    python3 plugins/factory/scripts/factory.py tune 2>&1 | grep -E "risk_weights\.(deploy|stacked|pushed|sensitive)"; SDLC_CPUS=2 uv run --group dev pytest tests/test_factory_tune.py -q -n 0 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    {"key": "autopilot.risk_weights.sensitive", "value": 3, "default": 3, "set": false, "guards_review": true, "figures": []},
    {"key": "autopilot.risk_weights.deploy", "value": 1, "default": 1, "set": false, "guards_review": true, "figures": []},
    {"key": "autopilot.risk_weights.pushed", "value": 2.0, "default": 2.0, "set": false, "guards_review": true, "figures": []},
    {"key": "autopilot.risk_weights.stacked", "value": 1.5, "default": 1.5, "set": false, "guards_review": true, "figures": []},
    ...................                                                      [100%]
    19 passed in 9.74s

