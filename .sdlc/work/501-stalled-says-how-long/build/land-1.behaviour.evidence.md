# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d8d205f0-e7f7-496f-9707-a4b994d76bb2
Task: land-review

### Call 1

Command:
    cd .sdlc/work/501-stalled-says-how-long && ls; cat intent.md; cat checks.md 2>/dev/null; cat build/round-*.gate.md | tail -20; git diff 62446a276419faf02e08f1b6da22a570e3c6d758...HEAD --stat
Exit: 0
Output:
     .../501-stalled-says-how-long/runs/costs.jsonl     |  14 +
     .../501-stalled-says-how-long/runs/land-step.md    |   6 +
     .../runs/machine-use.jsonl                         |  63 +++
     .../runs/machine-waits.jsonl                       |  35 ++
     .sdlc/work/501-stalled-says-how-long/runs/owed.md  |   5 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-ui.sessions                      |   2 +
     .../runs/reviewer-ux.sessions                      |   2 +
     .../runs/session-start.jsonl                       |  12 +
     .sdlc/work/501-stalled-says-how-long/runs/step.md  |   6 +
     docs/REFERENCE.md                                  |   5 +-
     scripts/board.html                                 |   2 +-
     scripts/board.py                                   |   9 +-
     scripts/sdlc.py                                    |  28 +-
     skills/status/SKILL.md                             |   2 +-
     tests/test_board.py                                |  12 +-
     tests/test_stalled.py                              |  19 +-
     48 files changed, 1551 insertions(+), 15 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/501-stalled-says-how-long && git diff 62446a276419faf02e08f1b6da22a570e3c6d758...HEAD -- scripts tests
Exit: 0
Output:
    @@ -143,7 +156,9 @@ def test_status_prints_a_stalled_section(tmp_path, capsys) -> None:
         section = out.split("■ Stalled: 1", 1)
         assert len(section) == 2, out
         body = section[1].split("\n■ ", 1)[0]
    -    assert "reopen-drafts" in body and "stalled at gate since" in body, body
    +    # 501: how long it has sat, never a clock time.
    +    assert "reopen-drafts" in body and "stalled at gate for 30 minutes:" in body, body
    +    assert "UTC" not in body, body
         assert "/sdlc-factory:build 008" in body
         assert "■ Building: 0" in out

    @@ -166,7 +181,7 @@ def test_board_state_carries_stalled(tmp_path, capsys) -> None:
         assert card["stalled"]["step"] == "gate" and card["column"] == "stalled", card
         # 457 R2, R6, R8: the card says its stall in its one row, its command in the drawer.
         row = card["yours"]
    -    assert row["state"] == "stalled" and row["words"].startswith("Stalled at gate since "), row
    +    assert row["state"] == "stalled" and row["words"] == "Stalled at gate for 30 minutes", row
         assert row["command"] == card["stalled"]["command"], row
         page = (Path(sdlc.__file__).parent / "board.html").read_text(encoding="utf-8")
         assert '{ key: "stalled", label: "Stalled"' in page

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_stalled.py tests/test_board.py::test_the_deploy_drawer_is_built_by_h tests/test_board.py::test_yours_carries_the_detail_problems_and_command -n 2 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............................                                            [100%]
    29 passed in 32.66s

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py -k "yours or row_state" -n 2 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..                                                                       [100%]
    2 passed in 0.72s

