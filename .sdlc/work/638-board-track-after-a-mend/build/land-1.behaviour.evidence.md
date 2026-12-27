# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 88c251d0-3b78-4fbd-8170-4f665119fc72
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/638-board-track-after-a-mend; ls .sdlc/work/638-board-track-after-a-mend .sdlc/work/638-board-track-after-a-mend/build; cat .sdlc/work/638-board-track-after-a-mend/intent.md; git diff e2373f56a2170775cf9fa670a38d6f88a3c900c0...HEAD --stat
Exit: 0
Output:
     .../work/638-board-track-after-a-mend/runs/mended  |    1 +
     .../work/638-board-track-after-a-mend/runs/owed.md |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-ui.sessions                      |    1 +
     .../runs/reviewer-ux.sessions                      |    1 +
     .../runs/session-start.jsonl                       |    7 +
     .../work/638-board-track-after-a-mend/runs/step.md |    6 +
     docs/REFERENCE.md                                  |    4 +
     plugins/factory/README.md                          |    8 +-
     plugins/factory/scripts/factory.py                 |   17 +-
     scripts/board.py                                   |   67 +-
     scripts/run_records.py                             |   28 +
     scripts/sdlc.py                                    |   37 +
     tests/test_board.py                                |  151 +-
     tests/test_factory_agent.py                        |   13 +
     tests/test_factory_stop.py                         |    2 +-
     40 files changed, 3030 insertions(+), 26 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/638-board-track-after-a-mend; git diff e2373f56a2170775cf9fa670a38d6f88a3c900c0...HEAD -- scripts plugins/factory/scripts | head -400; ls .sdlc/work/638-board-track-after-a-mend/checks.md; tail -20 .sdlc/work/638-board-track-after-a-mend/build/round-1.gate.md; head -20 .sdlc/work/638-board-track-after-a-mend/build/land-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --remote
    Remote: land_remote
    Build: 10f4beb34d2664bb
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 723.1
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/638-board-track-after-a-mend; uv run --group dev pytest tests/test_board.py tests/test_factory_agent.py tests/test_factory_stop.py -q -k "mend or answer or decide or direct or stop" -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........s.ss.........ss.........s..............s.....sss..s............ [ 32%]
    .....s.......s.......................................................... [ 65%]
    ........................................................................ [ 97%]
    .....                                                                    [100%]
    208 passed, 13 skipped in 32.78s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/638-board-track-after-a-mend; git diff e2373f56a2170775cf9fa670a38d6f88a3c900c0...HEAD -- tests/test_board.py | grep -E "^\+def test|^\+.*(paused|current|elapsed)" | head -30
Exit: 0
Stages: 0 0 0
Output:
    +def test_a_decide_after_a_mend_is_paused_where_the_mended_role_sits(repo, role, built, at) -> None:
    +    """638: a `decide` recorded after a `mend` keeps its track, paused at the step the mended role
    +    assert states[at] == "paused", states
    +    assert [s for s in states.values() if s != "todo"][-1] == "paused"
    +    assert progress["paused"] is True and progress["round"] == built
    +    assert progress["elapsed"] is None
    +def test_a_decide_after_a_build_shows_as_before(repo) -> None:
    +    """638: a `decide` after any step `AT` places keeps that step's position, paused."""
    +    assert [s["state"] for s in progress["steps"]] == ["paused", *["todo"] * 5]
    +def test_a_pause_after_a_mend_keeps_the_mended_role(tmp_path) -> None:
    +def test_a_builder_acting_on_an_answer_is_current_on_the_card(repo, task, decided, label) -> None:
    +    the card shows the builder's step current, labelled for what it does, with its elapsed time,
    +    no session and the card reads as before, paused on the person."""
    +        assert steps[0] == {"name": "build", "state": "current", "label": label}, steps
    +        assert card["progress"]["paused"] is False and card["progress"]["elapsed"] >= 90
    +    assert card["progress"]["paused"] is True and card["progress"]["steps"][0]["state"] == "paused"
    +def test_a_session_on_another_task_is_no_answer(repo) -> None:
    +        assert progress["paused"] is True and progress["steps"][0]["state"] == "paused"
    +def test_status_says_a_builder_is_acting_on_an_answer(repo, monkeypatch, capsys) -> None:
    +def test_the_session_record_names_are_the_factorys() -> None:

