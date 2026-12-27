# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 723825e8-5325-4be9-91a3-39e0bee0bfce
Task: review

### Call 1

Command:
    cd .sdlc/work/638-board-track-after-a-mend && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; ls build; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 506.0s, ended 2026-12-27T15:04:00Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: e3634c88b1a86d463ff3ea7b175b91f6ac04f5de
    Changed: 9e68eb9bb60a799acd26630f7fb37a656991dc5d6b628d0b5e5db2ccde1b17be
    Remote: round_remote
    Build: e86933442bc7348b
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/638-board-track-after-a-mend && git log --oneline -3; git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) HEAD -- scripts plugins | head -400; cat .sdlc/work/638-board-track-after-a-mend/build/round-1.files
Exit: 0
Output:
    8fa7f01d File 2026-12-27-26
    34e9f168 Close 632-landing-runs-once-on-the-yes
    c9573fba The landing's one yes runs its cases and checks once, on the tree that lands
    13ef1addf0f8e72a51221970cff94ea128dab1b2f2f3324739ac92b82586b5bf  docs/REFERENCE.md
    107dadd920d6d4d40789c0c3fc5090ae0c2c2661960d8ec5ec1167073fefd2cb  plugins/factory/README.md
    81d3b6f634ba01ee6243c4b20978e0c71dfedcf18fc4304f496bdd7f578e7e28  plugins/factory/scripts/factory.py
    0b42659ab38ca9a1c2ebcdc95db986f934460bd9a41ddcc4bfb1b3bb1194dbbf  scripts/board.py
    4dda7b8c28e41c0fb3d53bfec4d64760567433f15f2e96b6eecb278c57e15c0d  scripts/run_records.py
    cb28cc5e7b2596e549c5dd9e2a9f0163509f18ed8327f8f36eecad2520af6367  scripts/sdlc.py
    91182290ab4a6a8c4c0d3c94516120f8877f603517d99df59de41073b7cab264  tests/test_board.py
    092e58b7dab14eb9606438e3f6bca89f77db564174cecc11cd01c2a92529c2d6  tests/test_factory_agent.py
    96bd34bbfcaa0ce48038988526c0f980d105f7c7b7e83678389ae83104f4bc70  tests/test_factory_stop.py

### Call 3

Command:
    git status --short | head; git diff HEAD -- scripts plugins/factory/scripts | head -500
Exit: 0
Stages: 0 0
Output:
             # A stop its supervisor is mending (233): what it waits on, not the stop's way on.
             lines.append(f"{indent}→ the factory is mending the {mend['role']}: wait for it")
    +    elif answer := rec.get("answering"):
    +        lines.append(f"{indent}→ {answer_words(answer)}")
         elif rec.get("stopped"):
             for problem in rec["stopped"]["problems"]:
                 lines.append(f"{indent}⚠ {_cut(problem, STATUS_WIDTH - len(indent) - 2)}")
    @@ -17696,6 +17727,12 @@ def cli_status(root: Path, home: Path, args) -> int:
             )
             # The mend its supervisor started on that stop (233), read as the board reads it.
             rec["mending"] = run_records.mending(Path(root, rec["dir"])) if rec["stopped"] else None
    +        # A builder acting on the person's answer now (638), as the board reads it.
    +        rec["answering"] = (
    +            answer_running(home, f"{rec['id']}-{rec['slug']}")
    +            if rec["stage"] == "build" and not rec["stopped"]
    +            else None
    +        )
             # A park the run left at `build` (222 R16), shown under its line and, past its deadline,
             # a need.
             rec["parked"] = (

### Call 4

Command:
    git diff HEAD --stat; git diff HEAD -- tests | grep '^+def test'; grep -n "answering" scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
     tests/test_board.py                | 151 ++++++++++++++++++++++++++++++++++++-
     tests/test_factory_agent.py        |  13 ++++
     tests/test_factory_stop.py         |   2 +-
     9 files changed, 301 insertions(+), 26 deletions(-)
    +def test_a_decide_after_a_mend_is_paused_where_the_mended_role_sits(repo, role, built, at) -> None:
    +def test_a_decide_after_a_build_shows_as_before(repo) -> None:
    +def test_a_pause_after_a_mend_keeps_the_mended_role(tmp_path) -> None:
    +def test_a_builder_acting_on_an_answer_is_current_on_the_card(repo, task, decided, label) -> None:
    +def test_a_session_on_another_task_is_no_answer(repo) -> None:
    +def test_status_says_a_builder_is_acting_on_an_answer(repo, monkeypatch, capsys) -> None:
    +def test_the_session_record_names_are_the_factorys() -> None:
    +def test_a_decided_session_record_names_its_decision(tmp_path, capsys, monkeypatch) -> None:
    scripts/board.py:673:        entry["answering"] = (
    scripts/board.py:1019:    if answer := entry.get("answering"):
    scripts/board.py:1558:    if (answer := entry.get("answering")) and stage == "build":
    scripts/board.py:1764:    """The board's server on 127.0.0.1:`port`, bound but not yet serving, answering only to the
    scripts/sdlc.py:403:        "idle_minutes": 30,  # a wait longer than this is the person away, not answering
    scripts/sdlc.py:17241:            else "answering, " if rec.get("answering")
    scripts/sdlc.py:17265:    elif answer := rec.get("answering"):
    scripts/sdlc.py:17731:        rec["answering"] = (

### Call 5

Command:
    uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_factory_agent.py -k "answer or mend or decide or session" 2>&1 | tail -8; grep -n "def column\|def needs_of" scripts/sdlc.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .s.s.....sss..s.........s....s.......................................... [ 56%]
    ........................................................                 [100%]
    120 passed, 8 skipped in 10.48s
    9101:def needs_of(rec: dict) -> list[str]:
    9321:def column(entry: dict) -> str:

### Call 6

Command:
    sed -n 1555,1575p scripts/board.py; grep -n "mend_running\|\"mending\"" scripts/board.py | head -20
Exit: 0
Stages: 0 0
Output:
            # look decided there too (465 R11).
            asked = [n.removeprefix("confirm ") for n in entry["needs"] if n.startswith("confirm ")]
            what = " and ".join(filter(None, [", ".join(ids), *asked]))
            return f"{step} for {what}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
        if stage == "test" and (restart := [n for n in entry.get("needs") or []
                                            if n.startswith("restart it: ")]):  # fmt: skip
            # The approach to reconsider, answered with a restart (465 R9): its build offers it.
            return f"{restart[0].removeprefix('restart it: ')} restarts it from its spec"
        if stage == "test" and entry.get("unbuilt"):
            # Answers the build doesn't follow (456 R6): a patch round builds them first.
            return f"/sdlc-factory:build {entry['id']} builds them, then /sdlc-factory:land"
        if "gate it green" in (entry.get("needs") or []):
            # A `gate` reason alone is left: the hand gate, green on the change as it stands, clears it.
            return f"sdlc.py gate {entry['id']}, once its gate's fault is fixed"
    15:`sdlc.mend_running()`), which stays Building, its track at the mended role's step. Its card's step
    138:    "mend": "mending",
    666:        entry["mending"] = (
    1013:    if mend := sdlc.mend_running(entry):
    1180:    """A stopped run's track while its supervisor mends the stop (233, `sdlc.mend_running()`):
    1549:        if mend := sdlc.mend_running(entry):

### Call 7

Command:
    sed -n 1535,1558p scripts/board.py; grep -n "answering\|acting on" tests/test_board.py | head -20
Exit: 0
Stages: 0 0
Output:
                else f"/sdlc:close {entry['id']}"
            )
        if entry.get("stopped"):
            if mend := sdlc.mend_running(entry):
                # A stop its supervisor is mending (233): the person waits, unless its session ended.
                return (
                    f"the factory is mending the {mend['role']}: wait for it, or "
                    f"/sdlc-factory:build {entry['id']} if its session ended"
                )
            return entry["stopped"]["next"]
        if ids and stage == "build":
            return decide
        if (answer := entry.get("answering")) and stage == "build":
    2540:    # 638: a builder acting on the person's answer.
    2542:                "shipping", "waits_on", "held", "held_approves", "answering"}  # fmt: skip
    2735:    gone = "the board isn't answering: is `sdlc.py board` still running?"
    3857:    """2026-11-18-9: two files clicked quickly, the older answering last, show the newer."""
    4905:        assert card["next"] == f"the factory's builder is acting on {said}: wait for it"
    4939:    assert "016" in building and "answering, " in building, out
    4940:    assert "→ the factory's builder is acting on your answer to D12: wait for it" in building

### Call 8

Command:
    sed -n 4850,4910p tests/test_board.py; grep -n "ids = \|ids=" scripts/board.py | sed -n 1,10p
Exit: 0
Stages: 0 0
Output:
        folder = _decide_after(repo, "build")
        fd, record = _answer_session(repo, folder, task, decided, 90)
        try:
            card = _cards(repo)["016-draft-tags"]
            steps = card["progress"]["steps"]
            assert steps[0] == {"name": "build", "state": "current", "label": label}, steps
            assert [s["state"] for s in steps[1:]] == ["todo"] * 5
            assert card["progress"]["paused"] is False and card["progress"]["elapsed"] >= 90
            assert card["progress"]["round"] == 1
            assert card["column"] == "building" and card["needs"] == []
            said = f"your answer to {decided}" if decided else "your direction"
            assert card["next"] == f"the factory's builder is acting on {said}: wait for it"
        finally:
            factory._unlock(fd)
            os.close(fd)
        card = _cards(repo)["016-draft-tags"]
        assert card["progress"]["paused"] is True and card["progress"]["steps"][0]["state"] == "paused"
    887:        ids = [n.removeprefix("decide ") for n in escalation if n.startswith("decide ")]
    894:                ids = []
    1467:    ids = [n.removeprefix("decide ") for n in entry.get("needs") or [] if n.startswith("decide ")]

