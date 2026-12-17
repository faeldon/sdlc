# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a2672fab-3662-462e-9591-5661b561e98d
Task: land-review

### Call 1

Command:
    ls .sdlc/work/411-*/ .sdlc/work/411-*/build; git diff --stat ec28088ff91b97c9acfbacd386553f2793c21d7a...HEAD
Exit: 0
Output:
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   7 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   2 +
     .../runs/machine-use.jsonl                         |  27 +++
     .../runs/machine-waits.jsonl                       |  41 ++++
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-ui.sessions                      |   1 +
     .../runs/reviewer-ux.sessions                      |   1 +
     .../runs/step.md                                   |   6 +
     docs/REFERENCE.md                                  |   6 +-
     plugins/factory/README.md                          |   9 +-
     plugins/factory/scripts/factory.py                 |   3 +
     scripts/board.html                                 |   2 +-
     scripts/sdlc.py                                    |   2 +-
     tests/test_gate_queue.py                           |   6 +-
     tests/test_machine.py                              |  17 ++
     36 files changed, 852 insertions(+), 12 deletions(-)

### Call 2

Command:
    git diff ec28088ff91b97c9acfbacd386553f2793c21d7a...HEAD -- docs plugins/factory/README.md plugins/factory/scripts scripts tests; cat .sdlc/work/411-*/checks.md; head -20 .sdlc/work/411-*/build/round-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 7c1ec364579b9571
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 484.9
    Waited: 40.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 3

Command:
    uv run --group dev pytest tests/test_machine.py::test_a_fallback_mid_wait_is_announced_once tests/test_gate_queue.py::test_status_says_how_each_held_step_was_admitted tests/test_gate_queue.py::test_the_board_counts_holds_by_admission -q -p no:cacheprovider -n 0 2>&1 | tail -5
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 1.11s

### Call 4

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'so under the default `gate_jobs` a gate on its fixed weight never starts ahead of it'; echo $?; sed -n 5955,5985p plugins/factory/scripts/factory.py
Exit: 0
Output:
                # behind another session doing the same could last until `SLOT_WAIT`, and the slots
                # its session holds already bound it.
                if cores is not None and held == 0 and (taken is not None or mine):
                    reading = _read_cpu()
                    if reading is None:
                        # No reading now: the fixed weight for the rest of the wait (R8).
                        for k in taken or []:
                            _unlock(fds[k])
                        taken, cores, need, turn = None, None, fixed_need, True
                        used.update(weight=need, admitted="weight")
                        what = _slots_text(kind, need)
                        _note_ticket(where, token, weight=need, turn=True)
                        # Said once (411): `cores` is None now, so this branch never runs again.
                        print(f"{change}: no CPU reading now, so this step waits on its fixed "
                              f"weight: {what}", file=sys.stderr, flush=True)  # fmt: skip
                        continue
                    busy = _cpu_busy(where, reading, slots)
                    # A step waiting for cores ahead in line is owed them first: its declared cores
                    # count as in use, so a lighter step behind never overtakes it on CPU (R9).
                    owed = _waiting_cores(where, queue[:place])

