# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e5439d03-1e0f-4fe9-978b-771ec6c30dfb
Task: review

### Call 1

Command:
    cd .sdlc/work/466-gate-scratch-folder && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Seconds: 239.4
    Waited: 372.9
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/466-gate-scratch-folder && cat check.sh; git diff --stat HEAD~1 2>/dev/null | tail -5; ls .sdlc/work/466-gate-scratch-folder; grep -n "scratch" -ril tests | head
Exit: 0
Output:
     .sdlc/work/inbox.md                                |  15 -
     check.sh                                           |  13 +
     docs/CONTRIBUTING.md                               |  26 +
     tests/test_round_gate.py                           |  66 ++
     48 files changed, 105 insertions(+), 2352 deletions(-)
    build
    decisions.md
    intent.md
    plan.md
    runs
    tests/test_factory_docs.py
    tests/test_retro_hosts.py
    tests/test_harness.py
    tests/test_evidence_record.py
    tests/conftest.py
    tests/test_metrics.py
    tests/factory_helpers.py
    tests/round_gate.py
    tests/test_factory_agent.py
    tests/test_train.py

### Call 3

Command:
    SDLC_SCRATCH=/nonexistent/x ./check.sh; echo "rc=$?"
Exit: 0
Output:
    SDLC_SCRATCH is not a folder that can be written: /nonexistent/x
    rc=2

### Call 4

Command:
    uv run --group dev pytest tests/test_round_gate.py -q -n 2 -k "scratch or SDLC" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...                                                                      [100%]
    3 passed in 1.38s

