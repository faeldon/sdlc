# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b24dac60-2db4-4fdf-b5e5-29f021c28ed8
Task: patch

### Call 1

Command:
    sed -n 640,850p scripts/board.py; grep -n "Landing stopped at" scripts/*.py scripts/board.html tests/*.py docs/*.md plugins/factory/README.md | cut -c1-200
Exit: 75
Output:
    516-cards-say-whats-happening: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 2

Command:
    grep -n "function actionRow" -A 40 scripts/board.html; grep -n "^def _decided\|^ROW_STATES\|^def _land\|yours\b" tests/test_board.py | head -50; ls .sdlc/work/516-cards-say-whats-happening .sdlc/work/516-cards-say-whats-happening/reviews
Exit: 75
Output:
    516-cards-say-whats-happening: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 3

Command:
    grep -n "Landing stopped at" scripts/*.py scripts/board.html tests/*.py docs/*.md plugins/factory/README.md | cut -c1-220; grep -n "^def _decided\|^ROW_STATES\|yours\b" tests/test_board.py | head -50; grep -n "function actionRow" -A 40 scripts/board.html
Exit: 0
Output:
    1075-}
    1076-
    1077-// The change drawer's head (457 R13, R14), from the card alone, so the two never disagree: its
    1078-// number with two neutral lowercase pills, its mode and its column; its title, its number left to
    1079-// the line above; the card's own row, only while it waits on the person, then its size line and
    1080-// foot; and, when the change has a GitHub issue, a button that opens it in a new tab, its number
    1081-// the id as an integer. `openDrawer()` places each part.
    1082-function drawerHead(c) {
    1083-  const col = COLUMNS.find((x) => x.key === c.column);
    1084-  return {
    1085-    meta: [h("span", { class: "num" }, c.id),
    1086-      h("span", { class: "d-pill" }, c.mode === "factory" ? "factory" : "by hand"),
    1087-      col ? h("span", { class: "d-pill" }, col.label.toLowerCase()) : null].filter(Boolean),
    1088-    title: (c.title || "").replace(/^\d+\s*—\s*/, "") || c.change,
    1089-    under: [actionRow(c), sizeLine(c), footEnd(c)].filter(Boolean),
    1090-    link: c.issue ? h("a", { class: "d-issue", href: c.issue, target: "_blank", rel: "noopener noreferrer" },
    1091-      icon("github", "GitHub"), `GitHub issue #${parseInt(c.id, 10)}`) : null,
    1092-  };
    1093-}
    1094-

### Call 4

Command:
    grep -n "def put_back" -A 32 scripts/sdlc.py; grep -n "^def column" -A 75 scripts/sdlc.py; grep -n "^def needs_of" -A 60 scripts/sdlc.py; grep -n "^def patch_reading\|patch_round" plugins/factory/scripts/landing.py plugins/factory/scripts/train.py | head
Exit: 0
Output:
    7850-        elif stop:
    7851-            way = FACTORY_STOP_NEEDS.get(stop.get("way") or "")
    7852-            needs.append(f"stopped: {way or f'read {run_records.STOPPED.as_posix()}'}")
    7853-        elif (park := rec.get("parked")) and rec.get("now") and rec["now"] >= park["deadline"]:
    7854-            # Stamps in one fixed UTC form compare as text.
    7855-            needs.append(f"parked past its deadline: free {park['resource']}")
    7856-        needs += pending
    7857-    elif stage == "test" and rec.get("decision") == "ESCALATE":
    7858-        needs += pending
    7859-        if n := len(rec.get("assumed") or []):
    plugins/factory/scripts/landing.py:10:readers `patch_round.py`'s (500), each reached as `factory.train.<name>` and
    plugins/factory/scripts/landing.py:11:`factory.patch_round.<name>`. This repo lists the file in `[review] sensitive`, read from the base
    plugins/factory/scripts/landing.py:17:also calls stays there, and one only `train.py` or `patch_round.py` calls goes there. So
    plugins/factory/scripts/landing.py:2255:        for k in factory.patch_round.patch_amended(root, folder)
    plugins/factory/scripts/landing.py:2621:    elif meta.get("stage") == "shipped" and factory.patch_round.patch_unamended(root, folder):
    plugins/factory/scripts/landing.py:2806:        words = factory.patch_round.read_patch_words(folder, d)
    plugins/factory/scripts/landing.py:2820:    _, paths = factory.patch_round._patch_diff(root, ask["base"])
    plugins/factory/scripts/landing.py:2841:    for k in factory.patch_round.patch_unamended(root, folder):
    plugins/factory/scripts/landing.py:2872:    for k in factory.patch_round.patch_unamended(root, folder):
    plugins/factory/scripts/train.py:714:        if mine.get("pre") is None and factory.patch_round.patch_unamended(tree, folder):

### Call 5

Command:
    grep -rn "Landing stopped at\|landing-stopped" --include=*.md --include=*.py --include=*.html . | grep -v "^./.sdlc/work"
Exit: 0
Output:
    tests/test_board.py:3142:    assert "landing-stopped" not in css and "landing-stopped" not in script
    tests/test_board.py:6767:    ("landing-stopped", {"stage": "test", "decision": "READY", "progress": LAND_STOP,
    tests/test_board.py:6769:     "stop", "Landing stopped at gate · fix it, then land again"),
    tests/test_board.py:6770:    ("landing-stopped", {"stage": "shipped", "decision": "READY",
    tests/test_board.py:6773:     "stop", "Landing stopped at a step · fix it, then land again"),
    tests/test_board.py:6870:    assert stop["yours"]["words"] == "Landing stopped at gate · fix it, then land again · 1 more"
    docs/REFERENCE.md:1119:a stopped landing (`Landing stopped at gate · fix it, then land again`), an open escalation
    .sdlc/work/516-cards-say-whats-happening/build/patch-1.ask.md:1:KEPT: land-1: ux: scripts/board.py:759: during a patch round on a change whose landing stopped or was put back, the card's red row still says "Landing stopped at <step> · fix i
    .sdlc/work/516-cards-say-whats-happening/reviews/land-1/ux.md:3:- CHANGE: scripts/board.py:759: during a patch round on a change whose landing stopped or was put back, the card's red row still says "Landing stopped at <step> · fix it, then
    .sdlc/work/516-cards-say-whats-happening/reviews/land-1/verified.md:1:- KEPT: ux: C1: scripts/board.py:759: during a patch round on a change whose landing stopped or was put back, the card's red row still says "Landing stopped at <step> · f
    scripts/board.py:720:    "landing-stopped": "The landing stopped at a step, and waits for you to fix what it names.",
    scripts/board.py:760:        state, icon = "landing-stopped", "stop"
    scripts/board.py:761:        words = f"Landing stopped at {stop.get('after') or 'a step'} · fix it, then land again"

### Call 6

Command:
    grep -n "in patch round" -B12 -A6 scripts/board.py; grep -n '"put_back"\|put_back' scripts/board.py tests/test_board.py | head -30; grep -n "KIND: land\|land_stop\"\]" tests/test_board.py | head -20; grep -n "^def _land\|^def _landing\|^def _put_back" -A14 tests/test_board.py | head -90
Exit: 0
Output:
    2685-    """A factory change the approver passed, landing: its record written by `factory.py`'s own
    2686-    writer, at `stage` (`test` before its commit, `shipped` after)."""
    2687-    folder = _worktree(root, name, 1, stage, commit=["src/land.py"], factory=True)
    2688-    _write(folder / "build" / "round-1.md", "Built.\n")
    --
    3673:def _land_steps_written(path: Path) -> set[str]:
    3674-    """Each step `path` records by name: the third argument of a `_record_land()` call."""
    3675-    import ast
    3676-
    3677-    return {
    3678-        node.args[2].value
    3679-        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
    3680-        if isinstance(node, ast.Call)
    3681-        and getattr(node.func, "id", getattr(node.func, "attr", None)) == "_record_land"
    3682-        and len(node.args) > 2
    3683-        and isinstance(node.args[2], ast.Constant)
    3684-    }
    3685-
    3686-
    3687-@pytest.mark.portable

### Call 7

Command:
    sed -n 2686,2715p tests/test_board.py; sed -n 2825,2850p tests/test_board.py; sed -n 3774,3812p tests/test_board.py
Exit: 0
Output:
        assert f"033  {'draft-back':<28} → /sdlc:close 033" in out, out
        assert _cards(repo)["033-draft-back"]["next"] == "/sdlc:close 033"


    @pytest.mark.portable
    def test_status_places_each_change_under_its_board_column(repo, monkeypatch, capsys) -> None:
        """151 R9: one change built by hand and one by the factory at each of the six states, each
        under the `status` heading that is its board column's label."""
        made = {}
        for n, state in enumerate(("planned", "designing", "building", "ready", "landing")):
            made[_hand_at_state(repo, state, f"09{n}-hand-{state}")] = state
            if state != "landing":
                made[_factory_at_state(repo, state, f"08{n}-fac-{state}")] = state
        made[_landing_at(repo, "gate", stage="test", name="084-fac-landing").name] = "landing"
        spec = _worktree(repo, "095-hand-spec", 2, "plan")
        _write(spec / "spec.md", "# spec\n\n## Requirements\n\n- R1. Written.\n")
        made["095-hand-spec"] = "needs-you"
        made[_stopped_run(repo, "085-fac-stopped").name] = "needs-you"
        # 245 R8: an escalated change ship works on, and one at ship's question.
        made[_escalated(repo, "086-fac-shipping", "test").name] = "landing"

### Call 8

Command:
    uv run --group dev pytest -q tests/test_board.py -k "being_patched"
Exit: 1
Output:
    repo = PosixPath('<tmp>/pytest-of-<user>/pytest-4009/test_a_stopped_landing_being_p0/repo')

        @pytest.mark.portable
        def test_a_stopped_landing_being_patched_says_wait_from_its_files(repo) -> None:
            """516, patch round 1, read through `_cards()`: a landing's own stop record beside a patch
            round's ask record gives the waiting row, and the round's end the asking one."""
            folder = _landing_at(repo, "stopped", "test", after="gate", problems=("the gate was red",))
            _patch_at(repo, folder, 1)
            card = _cards(repo)[folder.name]
    >       assert card["land_stop"] and card["patching"], (card["land_stop"], card["patching"])
    E       AssertionError: (None, {'round': 1, 'steps': [{'name': 'build', 'state': 'current', 'label': 'build'}, {'name': 'gate', 'state': 'todo', 'label': 'gate'}, {'name': 'review', 'state': 'todo', 'label': 'review'}], 'step': 'build', 'la
    E       assert (None)

    tests/test_board.py:7285: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_stopped_landing_being_patched_says_wait[test-False]
    FAILED tests/test_board.py::test_a_stopped_landing_being_patched_says_wait[shipped-True]
    FAILED tests/test_board.py::test_a_stopped_landing_being_patched_says_wait_from_its_files
    3 failed, 691 deselected in 31.16s

### Call 9

Command:
    grep -n "LAND_STOPS\|\"eject\"\|\"stop\"" scripts/run_records.py | head; sed -n 3105,3126p tests/test_board.py
Exit: 0
Output:
        assert card["next"] == (
            "the landing stopped at ship: fix what it names, then /sdlc-factory:land 030, or "
            "/sdlc:close 030 by hand"
        ), "a shipped change is closed by hand, never shipped again"
        (folder / factory.run_records.LAND_STEP).unlink()
        assert _cards(repo)["030-draft-land"]["next"] == "/sdlc:close 030"


    @pytest.mark.portable
    def test_a_stopped_landing_is_in_needs_you(repo) -> None:
        """2026-11-18-17: a landing that stopped moves its card to Needs you, before its commit and
        after, its `needs you:` line naming the step it stopped after, and its next step the way on
        (2026-11-18-19: `/sdlc:close` by hand on a shipped card, `/sdlc:ship` before). The page needs
        no look of its own for it: the column's is the stop's."""
        why = "sdlc.py close failed: run /sdlc:close 030 by hand to see why"
        folder = _landing_at(repo, "stop", after="close", problems=(why,))
        card = _cards(repo)["030-draft-land"]
        assert (card["column"], card["needs"]) == ("needs-you", ["landing stopped at close"]), card
        assert card["land_stop"] == {"after": "close", "problems": [why]}
        assert card["next"] == (

### Call 10

Command:
    uv run --group dev pytest -q tests/test_board.py -k "being_patched"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 691 deselected in 1.56s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_board.py -k "being_patched" 2>&1 | grep -E "^E  |passed|failed"
Exit: 0
Output:
    E       AssertionError: {'state': 'landing-stopped', 'icon': 'stop', 'words': 'Landing stopped at gate · fix it, then land again', 'path': None, ...}
    E       assert ('landing-sto...n land again') == ('landing-sto...ing it, wait')
    E
    E         At index 2 diff: 'Landing stopped at gate · fix it, then land again' != 'Landing stopped at gate · patch round 2 is fixing it, wait'
    E         Use -v to get more diff
    E       AssertionError: {'state': 'landing-stopped', 'icon': 'stop', 'words': 'Landing stopped at gate · fix it, then land again', 'path': None, ...}
    E       assert ('landing-sto...n land again') == ('landing-sto...ing it, wait')
    E
    E         At index 2 diff: 'Landing stopped at gate · fix it, then land again' != 'Landing stopped at gate · patch round 2 is fixing it, wait'
    E         Use -v to get more diff
    E       AssertionError: assert 'Landing stop...en land again' == 'Landing stop...xing it, wait'
    E
    E         - Landing stopped at gate · patch round 1 is fixing it, wait
    E         + Landing stopped at gate · fix it, then land again
    3 failed, 691 deselected in 1.00s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_board.py -k "being_patched" 2>&1 | grep -E "^E  |passed|failed"
Exit: 0
Output:
    E       AssertionError: assert 'The landing ...hat it names.' == 'The landing ... wait for it.'
    E
    E         - The landing stopped at a step, and patch round 2 is running to fix it: wait for it.
    E         + The landing stopped at a step, and waits for you to fix what it names.
    E       AssertionError: assert 'The landing ...hat it names.' == 'The landing ... wait for it.'
    E
    E         - The landing stopped at a step, and patch round 2 is running to fix it: wait for it.
    E         + The landing stopped at a step, and waits for you to fix what it names.
    2 failed, 1 passed, 691 deselected in 0.80s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_board.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ......sss.........ss.................................ss...s.sssssssss..s [ 20%]
    .........................s..........................................s... [ 31%]
    s.s.....sss..s.......sssssssss..s..ss.........ss.....s.........ss....... [ 41%]
    .......ss......sssssssss..s................sssss.ss..s......sss..s.....s [ 51%]
    ss..s....sss..s...sss..s..sss..s..ss..s..s.............................. [ 62%]
    ........................................................................ [ 72%]
    ........................................................................ [ 82%]
    ........................................................................ [ 93%]
    ..............................................                           [100%]
    607 passed, 87 skipped in 104.07s (0:01:44)

### Call 14

Command:
    uv run --group dev ruff check scripts plugins tests
Exit: 1
Output:
    E501 Line too long (101 > 100)
       --> scripts/board.py:730:101
        |
    728 | }
    729 | # A stopped landing's hover while a patch round runs on it (516), by the round's number.
    730 | PATCHING_WHY = "The landing stopped at a step, and patch round {} is running to fix it: wait for it."
        |                                                                                                     ^

    Found 1 error.

### Call 15

Command:
    uv run --group dev ruff check scripts plugins tests
Exit: 0
Output:
    All checks passed!

### Call 16

Command:
    uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    254 files already formatted

### Call 17

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ......sss.........ss.................................ss...s.sssssssss..s [ 20%]
    .........................s..........................................s... [ 30%]
    s.s.....sss..s.......sssssssss..s..ss.........ss.....s.........ss....... [ 40%]
    .......ss......sssssssss..s................sssss.ss..s......sss..s.....s [ 50%]
    ss..s....sss..s...sss..s..sss..s..ss..s..s.............................. [ 60%]
    ........................................................................ [ 70%]
    ........................................................................ [ 80%]
    ........................................................................ [ 90%]
    .....................................................................    [100%]
    630 passed, 87 skipped in 106.57s (0:01:46)

### Call 18

Command:
    grep -n "yours\|action row\|Needs you" .sdlc/work/516-cards-say-whats-happening/plan.md; sed -n 758,775p scripts/board.py
Exit: 0
Output:
    21:  lists every non-running deploy under Needs you with its tail.
    84:- R8: `test_a_waiting_deploy_card_and_drawer_say_its_yours`, plus the existing
        escalation = [
            n for n in own if n.startswith(ESCALATION_NEEDS) or n in ESCALATION_ONLY
        ] if entry.get("stage") == "test" and entry.get("decision") == "ESCALATE" else []  # fmt: skip
        unbuilt = [n for n in own if n.startswith("build answers ")] if entry.get("unbuilt_row") else []
        icon, covered, why = None, [], None
        if stop:
            state, icon = "landing-stopped", "stop"
            words = f"Landing stopped at {stop.get('after') or 'a step'} · "
            if patching := entry.get("patching"):
                words += f"patch round {patching['round']} is fixing it, wait"
                why = PATCHING_WHY.format(patching["round"])
            else:
                words += "fix it, then land again"
            covered = [n for n in own if n.startswith("landing stopped at ")]
        elif escalation:
            state, icon, covered = "escalated", "flag", escalation
            ids = [n.removeprefix("decide ") for n in escalation if n.startswith("decide ")]
            parts: list[str] = []

