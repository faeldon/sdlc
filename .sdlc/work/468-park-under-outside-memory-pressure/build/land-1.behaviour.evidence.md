# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: efc39a47-e446-48f0-9356-027927794505
Task: land-review

### Call 1

Command:
    ls .sdlc/work/468-park-under-outside-memory-pressure .sdlc/work/468-park-under-outside-memory-pressure/build; git diff --stat 454420eb6e3565aea76ad13d9133dcded07e9693...HEAD
Exit: 0
Output:
     plugins/factory/README.md                          |   15 +-
     plugins/factory/scripts/factory.py                 |  260 ++-
     plugins/factory/scripts/parking.py                 |   52 +
     plugins/factory/scripts/run_state.py               |   64 +-
     plugins/factory/skills/build/SKILL.md              |   12 +-
     scripts/board.html                                 |   29 +-
     scripts/factory_records.py                         |   28 +-
     scripts/sdlc.py                                    |   32 +-
     tests/in_process.py                                |    1 +
     tests/test_autopilot.py                            |   36 +
     tests/test_board.py                                |   66 +
     tests/test_factory_park.py                         |  190 ++
     tests/test_gate_queue.py                           |    9 +-
     tests/test_git_reads.py                            |    1 +
     tests/test_machine.py                              |  285 ++-
     tests/test_metrics.py                              |   62 +
     tests/test_modules.py                              |   16 +-
     tests/test_sdlc.py                                 |   83 +
     tests/test_unrun.py                                |  148 ++
     74 files changed, 6019 insertions(+), 47 deletions(-)

### Call 2

Command:
    uv run --group dev pytest -q tests/test_factory_park.py tests/test_unrun.py tests/test_modules.py tests/test_autopilot.py -n ${SDLC_CPUS:-2} --dist worksteal 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 18%]
    ........................................................................ [ 36%]
    ........................................................................ [ 55%]
    ........................................................................ [ 73%]
    ........................................................................ [ 92%]
    ...............................                                          [100%]
    391 passed in 117.74s (0:01:57)

### Call 3

Command:
    grep -nE '\.flag\b|class: "flag"|reg-problem|deploy-failed' scripts/board.html; for f in plugins/factory/scripts/parking.py plugins/factory/scripts/run_state.py plugins/factory/scripts/factory.py plugins/factory/README.md AGENTS.md; do tr -s '[:space:]' ' ' < "$f" | grep -cE 'PARKED: agent|outside the factory'; done; for p in 'under pressure with whose memory it is' 'start into pressure from outside the factory, and parks' 'Its third `what` names memory held outside the factory'; do grep -cF "$p" plugins/factory/scripts/factory.py; done
Exit: 0
Output:
    234:.reg-problem, .deploy-failed { font-size: 12px; color: var(--stop); margin-top: 6px; overflow-wrap: anywhere; }
    1180:  if (d.state === "failed") out.push(h("p", { class: "deploy-failed" }, d.line || "it failed"), h("p", {}, OWED_HINT));
    1238:  if (reg.problem) return [h("p", { class: "reg-problem" }, reg.problem)];
    1
    1
    1
    1
    1
    1
    1
    1

### Call 4

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_board.py tests/test_metrics.py -n ${SDLC_CPUS:-2} --dist worksteal 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 92%]
    ........................................................................ [ 97%]
    .............................                                            [100%]
    1257 passed, 68 skipped in 172.57s (0:02:52)

