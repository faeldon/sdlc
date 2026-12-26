# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 38c4d695-d10e-4ea8-8aac-b90f120187b0
Task: build

### Call 1

Command:
    ls .sdlc/work/601-begin-stop-next-step && cat .sdlc/work/601-begin-stop-next-step/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - The board writes nothing.

    ## Open questions

    - Does the next step quote the stop's whole first problem, as the need does, or only its way on?
      Recommended: the whole first problem, so the card and the need agree.

    ## Approach

    In `board.py`'s next step, inside the `landing.get("kind") == "land" and landing.get("stopped")`
    branch, when `landing.get("after") == sdlc.run_records.BEGIN_AFTER` (or the constant the board
    already reads it through), return `the train left it out at begin: <first problem>, then
    /sdlc-factory:land NNN`, taking the problem from the same record `needs_of()` reads; with no
    problem recorded, `the train left it out at begin: bring it up to date with /sdlc:ship NNN from its
    worktree, or sdlc.py resolve, then /sdlc-factory:land NNN`. Every other stop keeps today's words. Add
    a test beside the existing landing-stop next-step test for each case.
    ?? .sdlc/work/601-begin-stop-next-step/
    93f99fda Close 592-offer-hold-and-build
    b4ef2290 Offer both the hold and an immediate build when a change overlaps open ones
    3166bee0 File 2026-12-26-28, 2026-12-26-29

### Call 2

Command:
    grep -n 'stopped' scripts/board.py | head -40; grep -n 'BEGIN_AFTER' -r scripts | head -20
Exit: 0
Output:
    983:    """The stop `factory.py verdicts --record` left in `runs/stopped.md`, as `status` reads it:
    1000:    stopped run, a record that won't read, or a run with neither a record nor a first build under
    1004:    if entry.get("stopped") or (
    1042:    # A run stopped early: the record's reasons, and the words the approve step says them in.
    1085:        "paused": paused, "stopped": False, "problems": [], "moves": None, "early": early,
    1131:        "paused": waits, "stopped": False, "problems": [], "moves": None, "early": None,
    1138:    """A stopped run's track while its supervisor mends the stop (233, `sdlc.mend_running()`):
    1155:        "paused": False, "stopped": False, "problems": [], "moves": None, "early": None,
    1168:    open-ended step, `LAND_OPEN`), and on a stop (a train's `eject` too) the step it stopped after
    1179:    stopped = step in sdlc.run_records.LAND_STOPS
    1180:    at = LAND_AT.get(rec["after"] or "", LAND_AT.get(step, 0)) if stopped else LAND_AT.get(step)
    1183:    named = rec["after"] if stopped else step
    1186:        state = "done" if i < at else "todo" if i > at else "stopped" if stopped else "current"
    1190:    elapsed = max(0, round(now - start)) if not stopped and start is not None else None
    1191:    timed = step not in LAND_OPEN and not stopped
    1211:        "moves": rec["moves"], "step": step, "after": rec["after"] if stopped else None,
    1214:        "paused": False, "stopped": stopped, "early": None,
    1219:        "running": not stopped and fraction is None, "unattended": False,
    scripts/run_records.py:278:BEGIN_AFTER = "begin"
    scripts/sdlc.py:8886:        if stop.get("after") == run_records.BEGIN_AFTER and stop.get("problems"):

### Call 3

Command:
    sed -n 690,760p scripts/board.py; sed -n 8870,8905p scripts/sdlc.py; grep -n 'by hand' scripts/board.py
Exit: 0
Output:
            if stop and mend_running(rec):
                pass  # The supervisor is mending it: nothing of the person's yet.
            elif stop and stop.get("way") in MENDING_WAYS and mend and rec.get("now"):
                # A mend started and left past the agent's own timeout: no session is running it.
                needs.append(
                    f"stopped: mending the {mend['role']} since {mend['since'][11:16]} with no reply: "
                    f"rerun /sdlc-factory:build {rec.get('id')} if no session runs it"
                )
            elif stop:
                way = FACTORY_STOP_NEEDS.get(stop.get("way") or "")
    615:    # the factory, never closed by hand.
    640:        # The record a gate run by hand left (`sdlc.py gate`); a factory run's gate is its own
    690:    # while it runs; a change built by hand has no run to time.
    707:    # A ship by hand under way (245), from its marker, as `status` reads it.
    840:    escalation, an approved READY, a stall, a Ready built by hand, and any other need, whose words
    1395:    a decision that still waits named before it), a ship by hand under way (at its question, the
    1440:    # A ship by hand under way (245): ship's session has it, and asks the person only its question.
    1457:    # A change already shipped, as a landing that stopped at its close is, is closed by hand, not
    1464:            f"/sdlc-factory:land {ident}, or {hand} by hand"
    1531:    # A spec the factory is drafting (319): never a second one by hand.

### Call 4

Command:
    sed -n 1388,1475p scripts/board.py; grep -n 'by hand\|landing stopped at\|the landing stopped' tests/test_board.py | head -30
Exit: 0
Output:
    1845:        "/sdlc:close 016 by hand",
    3371:    assert "the landing stopped at gate" in card["next"], card["next"]
    3376:        "landing stopped at gate"
    3503:    free, is not unattended: a loop that died mid-step, or steps run by hand."""
    3577:    assert card["needs"] == ["landing stopped at gate"], card["needs"]
    3578:    assert card["next"].startswith("the landing stopped at gate")
    3619:    card = {"stage": "test", "column": "needs-you", "needs": ["landing stopped at gate"],
    3630:    step, never the hand-run close or ship; a stopped one names the way on, close by hand for a
    3644:        "the landing stopped at ship: fix what it names, then /sdlc-factory:land 030, or "
    3645:        "/sdlc:close 030 by hand"
    3646:    ), "a shipped change is closed by hand, never shipped again"
    3661:    need = f"landing stopped at begin: {said}"
    3686:    (2026-11-18-19: `/sdlc:close` by hand on a shipped card, `/sdlc:ship` before). The page needs
    3688:    why = "sdlc.py close failed: run /sdlc:close 030 by hand to see why"
    3691:    assert (card["column"], card["needs"]) == ("needs-you", ["landing stopped at close"]), card
    3694:        "the landing stopped at close: fix what it names, then /sdlc-factory:land 030, or "
    3695:        "/sdlc:close 030 by hand"
    3701:    assert (card["column"], card["needs"]) == ("needs-you", ["landing stopped at ship"]), card
    3702:    assert card["next"].endswith("/sdlc-factory:land 031, or /sdlc:ship 031 by hand")
    3751:    why = "sdlc.py close failed: run /sdlc:close 030 by hand to see why"

### Call 5

Command:
    sed -n 3625,3710p tests/test_board.py
Exit: 0
Output:
        assert (card["column"], card["needs"]) == ("needs-you", ["landing stopped at close"]), card
        assert card["land_stop"] == {"after": "close", "problems": [why]}
        assert card["next"] == (
            "the landing stopped at close: fix what it names, then /sdlc-factory:land 030, or "
            "/sdlc:close 030 by hand"
        )
        assert sdlc.run_records.read_land_stop(folder) == card["land_stop"], "as status reads it"
        _landing_at(repo, "stop", stage="test", after="ship", problems=("it broke",),
                    name="031-draft-early")  # fmt: skip
        card = _cards(repo)["031-draft-early"]
        assert (card["column"], card["needs"]) == ("needs-you", ["landing stopped at ship"]), card
        assert card["next"].endswith("/sdlc-factory:land 031, or /sdlc:ship 031 by hand")
        running = _cards(repo)
        _landing_at(repo, "review", name="032-draft-running")
        card = _cards(repo)["032-draft-running"]
        assert (card["column"], card["needs"], card["land_stop"]) == ("landing", [], None)
        assert running, "a landing under way keeps its column"
        css, _ = _page_parts()
        # No look of its own: what `card()` draws is run under node in
        # `test_a_stopped_landings_card_takes_its_columns_look`.

### Call 6

Command:
    grep -n 'left out of the train\|BEGIN_AFTER' plugins/factory/scripts/*.py | head; 
Exit: 0
Output:
    plugins/factory/scripts/train.py:605:    in its `runs/land-step.md` after `begin` (`run_records.BEGIN_AFTER`), so `needs_of()` reads
    plugins/factory/scripts/train.py:617:            tree, folder, "eject", [f"left out of the train: {reason}: {way}"],
    plugins/factory/scripts/train.py:618:            after=factory.run_records.BEGIN_AFTER,

### Call 7

Command:
    sed -n 595,625p plugins/factory/scripts/train.py; grep -n '_left_out\|def .*way' plugins/factory/scripts/train.py | head
Exit: 0
Output:
        problems = []
        for name, reason in left.items():
            tree = Path(state["changes"][name]["worktree"])
            folder = tree / factory.work_rel(tree) / name
            num = name.split("-")[0]
            way = (f"bring it up to date with /sdlc:ship {num} from its worktree or sdlc.py resolve; "
                   f"then /sdlc-factory:land {num}")  # fmt: skip
            factory._record_land(
                tree, folder, "eject", [f"left out of the train: {reason}: {way}"],
                after=factory.run_records.BEGIN_AFTER,
            )  # fmt: skip
            if problem := _record_ejection(folder, "refusal", state.get("began")):
                problems.append(f"{name}: {problem}")
        return problems


    def _bring_up_behind(
    598:    if problems := _record_left_out(state, left):
    603:def _record_left_out(state: dict, left: dict[str, str]) -> list[str]:
    1830:    def stop(reason: str, way_on: str) -> tuple[None, dict]:

### Call 8

Command:
    grep -n 'def _landing_at' -A25 tests/test_board.py; grep -n 'CLOSED =' scripts/board.py
Exit: 0
Output:
    3211-    after: str | None = None,
    3212-    problems: tuple[str, ...] = (),
    3213-    name: str = "030-draft-land",
    3214-) -> Path:
    3215-    """A factory change the approver passed, landing: its record written by `factory.py`'s own
    3216-    writer, at `stage` (`test` before its commit, `shipped` after)."""
    3217-    folder = _worktree(root, name, 1, stage, commit=["src/land.py"], factory=True)
    3218-    _write(folder / "build" / "round-1.md", "Built.\n")
    3219-    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    3220-    _write(folder / "decision.md", "DECISION: READY\n\nIt does what it says.\n")
    3221-    out = {"step": step, "round": rnd, "moves": moves, "limit": 3}
    3222-    _write(
    3223-        folder / factory.run_records.LAND_STEP,
    3224-        factory.land_step_text(out, since, after, list(problems)),
    3225-    )
    3226-    return folder
    3227-
    3228-
    3229-LANDS = {
    96:CLOSED = ("shipped", "dropped")

### Call 9

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_change_left_out_at_begin_names_its_own_way_on 2>&1 | tail -8
Exit: 0
Output:
    E         - the landing stopped at begin: left out of the train: couldn't be brought up to date on main: sdlc.py base refused: it broke: bring it up to date with /sdlc:ship 030 from its worktree or sdlc.py resolve; then /sdlc-factory:land 0
    E         + the landing stopped at begin: fix what it names, then /sdlc-factory:land 030, or /sdlc:close 030 by hand

    tests/test_board.py:3694: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_change_left_out_at_begin_names_its_own_way_on[test]
    FAILED tests/test_board.py::test_a_change_left_out_at_begin_names_its_own_way_on[shipped]
    2 failed in 1.82s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_change_left_out_at_begin_names_its_own_way_on 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 40.48s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_change_left_out_at_begin_names_its_own_way_on 2>&1 | grep -E 'Error|passed|failed' | tail -4
Exit: 0
Output:
    tests/test_board.py:3694: AssertionError
    E       AssertionError: the landing stopped at begin: fix what it names, then /sdlc-factory:land 030, or /sdlc:close 030 by hand
    tests/test_board.py:3694: AssertionError
    2 failed in 0.67s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_change_left_out_at_begin_names_its_own_way_on 2>&1 | grep -E 'Error|passed|failed' | tail -4
Exit: 0
Output:
    tests/test_board.py:3694: AssertionError
    E       AssertionError: the landing stopped at begin: left out of the train: couldn't be brought up to date on main: sdlc.py base refused: it broke: bring it up to date with /sdlc:ship 030 from its worktree or sdlc.py resolve; then /sdlc-fa
    tests/test_board.py:3694: AssertionError
    2 failed in 0.62s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_board.py -k "begin or stopped_landing or landing_card or PRECEDENCE or precedence or next" -n 4 2>&1 | tail -2; uv run --group dev ruff check scripts/board.py tests/test_board.py; uv run --group dev ruff format --check scripts/board.py tests/test_board.py
Exit: 0
Output:
    .............................                                            [100%]
    29 passed in 4.17s
    All checks passed!
    2 files already formatted

### Call 14

Command:
    git grep -n "fix what it names" -- README.md docs plugins/factory/README.md scripts skills plugins/factory/skills
Exit: 0
Output:
    docs/REFERENCE.md:1746:on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
    scripts/board.py:822:    "landing-stopped": "The landing stopped at a step, and waits for you to fix what it names.",
    scripts/board.py:1475:            f"the landing stopped at {landing.get('after') or 'a step'}: fix what it names, then "
    skills/spec/SKILL.md:169:It must exit 0. If it doesn't, fix what it names before reporting. Then mirror the spec and the

### Call 15

Command:
    sed -n 1738,1755p docs/REFERENCE.md
Exit: 0
Output:
    place in a train (`2 of 3`) and
    what it waits on there (`waiting to stack on 140`), the current step timed against closed
    changes' landings (each step's time is kept in `runs/land-times.jsonl` as the next replaces it),
    or, for a step with no history or one that is open-ended (a conflict, a mend, a paid case
    run, a turn in a train), its elapsed time and `running`, never a made-up bar; and a stopped
    landing marked at its step with why, in Landing before its commit and after. Its next step names the
    landing, not `/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you
    (`landing stopped at <step>`), its reasons in the drawer's Yours section, and names the way
    on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
    `/sdlc:close` after. After the landing's yes no session acts on it: `factory.py train --run`,
    started in the background by `/sdlc-factory:land`, takes each step itself, ejects a change the gate
    found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    again as stacked (its own run of them ran out of time, or they changed since the yes) or a
    refused push, recording the stop and the way on in the change's
    `runs/land-step.md`. The landing never edits code: a change whose landing review kept changes, or
    whose build doesn't follow an answer yet (the card's `Answers not built` row, an `unbuilt` signal at the
    landing, as a running patch round is), goes back to `/sdlc-factory:build NNN`, whose patch round
    builds them on its branch behind the person's yes, its decision standing, and lands after. One loop runs at a time, under a run lock in the git common dir

### Call 16

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_change_left_out_at_begin_names_its_own_way_on tests/test_board.py::test_a_stopped_landing_is_in_needs_you tests/test_board.py::test_a_landing_card_names_the_landing_not_close tests/test_board.py::test_a_change_left_out_at_begin_needs_you
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 3.56s

### Call 17

Command:
    uv run --group dev ruff check scripts/board.py tests/test_board.py && uv run --group dev ruff format --check scripts/board.py tests/test_board.py && git status --short
Exit: 0
Output:
    All checks passed!
    2 files already formatted
     M docs/REFERENCE.md
     M scripts/board.py
     M tests/test_board.py
    ?? .sdlc/work/601-begin-stop-next-step/

