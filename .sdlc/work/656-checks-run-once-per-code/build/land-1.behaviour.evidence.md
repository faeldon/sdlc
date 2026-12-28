# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a00de7a3-fcaa-49ba-848b-422628f82d5b
Task: land-review

### Call 1

Command:
    ls .sdlc/work/656-checks-run-once-per-code .sdlc/work/656-checks-run-once-per-code/build; cat .sdlc/work/656-checks-run-once-per-code/intent.md; cat .sdlc/work/656-checks-run-once-per-code/checks.md; git diff 7f23dec0964bba8ec0409000061fbff99a309316...HEAD --stat
Exit: 0
Output:
     .../656-checks-run-once-per-code/runs/costs.jsonl  |    5 +
     .../656-checks-run-once-per-code/runs/land-step.md |    7 +
     .../runs/land-times.jsonl                          |    1 +
     .../runs/machine-use.jsonl                         |   66 +
     .../runs/machine-waits.jsonl                       |    1 +
     .../work/656-checks-run-once-per-code/runs/owed.md |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    5 +
     .../work/656-checks-run-once-per-code/runs/step.md |    6 +
     docs/REFERENCE.md                                  |    6 +-
     plugins/factory/README.md                          |   13 +-
     plugins/factory/agents/builder.md                  |   14 +-
     plugins/factory/scripts/factory.py                 |  109 +-
     tests/test_factory_gate.py                         |  118 +-
     tests/test_factory_seed.py                         |   26 +
     tests/test_machine.py                              |    5 +-
     34 files changed, 2336 insertions(+), 51 deletions(-)

### Call 2

Command:
    cat .sdlc/work/656-checks-run-once-per-code/build/round-1.gate.md; git diff 7f23dec0964bba8ec0409000061fbff99a309316...HEAD -- plugins/factory/scripts/factory.py
Exit: 0
Output:
         starts = folder / run_records.SESSION_STARTS
    -    trusted = starts.read_text(encoding="utf-8") if vouched(main, folder, starts) else None
    +    carried = False
    +    if vouched(main, folder, starts):
    +        with suppress(OSError):
    +            trusted = starts.read_text(encoding="utf-8")
    +            _vouch(main, change, change / run_records.SESSION_STARTS, trusted)
    +            carried = True
         for rel in SEED_MOVES:
    +        if rel == run_records.SESSION_STARTS and not carried:
    +            continue
             if (folder / rel).is_file():
                 (change / rel).parent.mkdir(parents=True, exist_ok=True)
                 shutil.move(folder / rel, change / rel)
    -    if trusted is not None:
    -        with suppress(OSError):
    -            _vouch(main, change, change / run_records.SESSION_STARTS, trusted)
         # The design notes go to the worktree's ignored `.sdlc/reports/`, where the change's later
         # spec runs read them, never into its folder, which is committed (486 R10). A rerun finds
         # them moved. The ones filed with the group's entries are in them, and go once they are there

### Call 3

Command:
    export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_factory_seed.py tests/test_factory_gate.py -k "656 or already or passed or open_seed or carr or vouch or stale or check" 2>&1 | tail -15; git diff 7f23dec...HEAD -- tests/test_factory_gate.py tests/test_factory_seed.py | grep '^+def test'
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 63%]
    .........................................                                [100%]
    113 passed in 38.72s
    +def test_a_check_on_code_whose_round_gate_passed_runs_nothing(tmp_path, capfd) -> None:
    +def test_a_check_on_code_a_green_check_passed_runs_nothing(tmp_path, capfd) -> None:
    +def test_a_check_runs_again_on_what_never_passed(tmp_path, capfd, since) -> None:
    +def test_a_check_row_without_its_code_is_read_as_before(tmp_path, capfd) -> None:
    +def test_open_seed_carries_no_session_rows_it_couldnt_vouch(tmp_path, capsys, monkeypatch) -> None:

