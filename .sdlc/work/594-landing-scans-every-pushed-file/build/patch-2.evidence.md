# Evidence: build/patch-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5fb7eed8-5a89-4713-9d47-5dfbfdb45c10
Task: patch

### Call 1

Command:
    cat .sdlc/work/594-landing-scans-every-pushed-file/build/land-5.gate.md | tail -60
Exit: 0
Output:
        remote-gate-time 0.265 tests/test_inbox.py
        remote-gate-time 2.054 tests/test_intake.py
        remote-gate-time 0.236 tests/test_lifecycles.py
        remote-gate-time 2.743 tests/test_metrics.py
        remote-gate-time 8.072 tests/test_patch_round.py
        remote-gate-time 1.313 tests/test_prompts.py
        remote-gate-time 2.570 tests/test_push.py
        remote-gate-time 0.788 tests/test_readiness.py
        remote-gate-time 6.672 tests/test_release.py
        remote-gate-time 6.588 tests/test_resolve.py
        remote-gate-time 15.177 tests/test_round_gate.py
        remote-gate-time 24.441 tests/test_stage_lifecycle.py
        remote-gate-time 429.352 tests/test_train.py
        remote-gate-time 3.493 tests/test_tune.py
        remote-gate-time 4.589 tests/test_unrun.py
        ##[error]Process completed with exit code 1.
        The remote gate's failures:
        FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes, past its 33000
        FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_term_in_a_push
        Remote gate red (red at gate (4): pytest, gate (1): pytest): run 51931543411

### Call 2

Command:
    wc -c plugins/factory/skills/land/SKILL.md; grep -n "def test_a_leak_in_the_folder_is_a_red_landing_gate" -A40 tests/test_train.py | head -60
Exit: 0
Output:
    5531-    text = factory.land_gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    5532-    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    5533-    assert f"{tree.name}/notes.md:1" in text and "    full-ran" not in text, text
    5534-    assert "Command: echo full-ran\n" in text and "Scope:" not in text and "Reused:" not in text
    5535-    assert "someone" not in text and "someone" not in json.dumps(readings)
    5536-
    5537-
    5538-@needs_uv
    5539-def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(tmp_path, capsys) -> None:
    5540-    """484 D6: the scan reads every change of the gated prefix, each folder in its own worktree,
    5541-    so a leak in the first change's folder reddens the tip's gate, the bisection finds the first
    5542-    change, and the second lands."""
    5543-    root = _repo(tmp_path, check="true")
    5544-    aa = _gated(root, capsys, "aa")
    5545-    bb = _gated(root, capsys, "bb")
    5546-    _leaked(aa)
    5547-    _begin(root, capsys)
    5548-    readings = drive_train(factory, root, capsys)
    5549-    assert [r["change"] for r in readings if r["next"] == "eject"] == [aa.name], readings
    5550-    assert readings[-1]["landed"] == [bb.name], readings[-1]

### Call 3

Command:
    grep -n "leak" plugins/factory/scripts/train.py plugins/factory/scripts/patch_round.py plugins/factory/scripts/landing.py | grep -v "^.*leak_lines\b(" | head -30
Exit: 0
Output:
    plugins/factory/scripts/train.py:1664:    """Every line `leak_scan()` refuses, the change folders' first. A landing gate is red while
    plugins/factory/scripts/train.py:1667:    in_folders, pushed = leak_scan(root, folder)
    plugins/factory/scripts/train.py:1671:def leak_scan(root: Path, folder: Path) -> tuple[list[str], list[str]]:
    plugins/factory/scripts/train.py:1672:    """The lines the repo's leak scan refuses at a landing gate in checkout `root`, apart, the
    plugins/factory/scripts/train.py:1677:    outside them (`pushed_leaks()`)."""
    plugins/factory/scripts/train.py:1687:    return in_folders, pushed_leaks(root)
    plugins/factory/scripts/train.py:1690:# `pushed_leaks()`'s hit when git can't list what the landing pushes: refused, never read as clean.
    plugins/factory/scripts/train.py:1694:def pushed_leaks(root: Path) -> list[str]:

### Call 4

Command:
    grep -n "581" plugins/factory/scripts/train.py | head -30; grep -n "changed nothing for a red" plugins/factory/scripts/*.py
Exit: 0
Output:
    451:    """A change put back keeps its train rounds' code (581 R15): each round's diff, `patches` as
    475:# What a train round still running as its change is put back is recorded stopped with (581 R15).
    486:    with it (581 R15). All checked to apply three-way on `back` in an index of their own, so a put
    859:        change whose patch rounds halt the train for the person (581 R11–R13)."""
    864:        """The round the train opens on change `name` for `need` (581 R1, R2), unless its cap or a
    874:    # What the last reading named a round for is named again or not at all (581 R4).
    898:    # its next step before anything else in the train moves (581 R9, R14); a stopped one halts the
    991:            # Patched in place, behind the landing's yes (581 R1): nothing is put back.
    1012:            # Kept lines alone, patched in place (581 R2); every other stop still ejects.
    1030:# The trains whose yes covers patch rounds (581 R1–R3): a person's or an auto batch's. Autopilot's
    1035:# The step a train round's `patch-verdicts` names, as the train's reading names it (581 R17).
    1043:    """What change `folder`'s newest patch round of this train owes the train (581), from its
    1094:    """The train's rounds on a change, as a halt names them (581 R11)."""
    1101:    `need` (581 R11, R12), or None: the cap, `TRAIN_PATCHES`, reached; (a) a red laid on it again
    1137:    """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live
    1293:    # An empty round on a red (581 R10): its prefix gated once more, on the same commit, before
    2030:    # A patch round the train opens on a change behind the landing's yes (581 R17): opened, built,
    2047:# run approved leaving it out; a person's or an auto batch's patches it in place (581 R1). Every
    2240:        # The round's gate and its reviewers in one group (581 R6), the gate only while due.
    plugins/factory/scripts/train.py:1084:            f"{folder.name}'s patch round {k} changed nothing for a red, as patch round "

### Call 5

Command:
    sed -n 975,1030p plugins/factory/scripts/train.py
Exit: 0
Output:
            if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
                # Kept lines alone, patched in place (581 R2); every other stop still ejects.
                kept = [f"land-{n}: {line}" for line in verdict["kept"]]
                return patching(name, {"cause": "review", "kept": kept})
            if verdict["next"] == "stop":
                # Only checks out of time, alone in the round: running them again may land it (529 R12).
                only = verdict["timed_out"] if len(verdict["problems"]) == 1 else None
                late = {"timed_out": only} if only else {}
                return ejecting(name, "; ".join(verdict["problems"]), "review", **late)
            if verdict["next"] == "accept":
                # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
                cleared = factory.landing.checks_clearance(tree, folder, state["changes"][name])
                shown = {"clear": cleared["clear"], "why": cleared["why"]}
                return done(cleared["step"], name, verdict=verdict, checks=shown)
            return done(verdict["next"], name, verdict=verdict)
        # 5. Closed in order.
        return done("close", train_live(state)[0])


    # The trains whose yes covers patch rounds (581 R1–R3): a person's or an auto batch's. Autopilot's

### Call 6

Command:
    grep -rn "def drive_train" -A60 tests/ | grep -n "patch\|leak\|defuse\|eject" | head -20
Exit: 0
Output:
    17:tests/train_driver.py-74-    patch_review=None,
    18:tests/train_driver.py-75-    patch_arbitrate=None,
    31:tests/train_driver.py-88-    HARMLESS` by default). A patch round the train opens (581) runs as the loop runs it:
    32:tests/train_driver.py-89-    `builder(tree, folder, k, reading)` stands in for the builder at `patch-build` and `patch-fix`
    34:tests/train_driver.py-91-    returns None), `patch_review(folder, k, role)` for a reviewer at `patch-check` (PASS by
    35:tests/train_driver.py-92-    default), each reply recorded with the build it read, and `patch_arbitrate(folder, k,
    37:tests/train_driver.py-94-    says comes `before` it (`accept`, `cases`); an `eject` runs `--eject` whatever its cause. With
    40:tests/train_driver.py-97-    every reading, an `eject`'s with what `--eject` printed as `did`."""

### Call 7

Command:
    sed -n 60,200p tests/train_driver.py
Exit: 0
Output:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                        _recorded(reply)
                    with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n}\n")
            elif nxt == "reask":
                n = out["verdict"]["round"]
                for role in out["verdict"]["reask"]:
                    again = reask or mend
                    if again is not None:
                        again(folder, n, role)
                    else:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                        _recorded(reply)
                    with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n} reask\n")
            elif nxt == "close":
                code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
                assert code == 0, done

### Call 8

Command:
    grep -n "^def _begin" -A16 tests/test_train.py; grep -n "^TRAIN_PATCHERS\|TRAIN_PATCHERS =" -A3 plugins/factory/scripts/train.py
Exit: 0
Output:
    966-    """Begin a train over `idents`, or over every ready change."""
    967-    names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
    968-    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    969-    assert code == 0 and out["state"] == "begun", out
    970-    return out
    971-
    972-
    973-def _keeping(name: str):
    974-    """Stand-ins for a landing round in which change `name`'s behaviour check asks for a change
    975-    and the arbiter keeps it; every other reply passes."""
    976-
    977-    def review(folder: Path, n: int, role: str) -> None:
    978-        asks = folder.name == name and role == "behaviour"
    979-        text = verdict(factory, role, "CHANGES", ("bb.txt:1: say more",)) if asks else None
    980-        text = text or verdict(factory, role)
    981-        (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
    1032:TRAIN_PATCHERS = ("person", "auto")
    1033-
    1034-
    1035-# The step a train round's `patch-verdicts` names, as the train's reading names it (581 R17).

### Call 9

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_leak_in_the_folder or test_a_term_in_a_pushed_file" 2>&1 | tail -4; sed -n 1060,1095p plugins/factory/scripts/train.py
Exit: 0
Output:
            return {"next": "patch", "need": {
                "cause": "review", "kept": [f"patch-{k}: {line}" for line in done["kept"]],
            }}  # fmt: skip
        amended = factory.patch_path(folder, k, "amended")
        empty = ask["cause"] == "gate" and amended.read_text(encoding="utf-8").split() == ["none"]
        regate = mine.get("regate")
        if empty and regate and regate["round"] != k:
            why = (
                f"{folder.name}'s patch round {k} changed nothing for a red, as patch round "
                f"{regate['round']} did, and its prefix was gated again: {_rounds_said(rounds)}"
            )
            return {"next": "eject", "reason": why}
        if empty and not regate:
            mine["regate"] = {"round": k, "after": len(state["gates"])}
        return None


    def _rounds_said(rounds: dict[int, dict]) -> str:
        """The train's rounds on a change, as a halt names them (581 R11)."""
        named = ", ".join(f"patch-{k}" for k in rounds)

### Call 10

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_term_in_a_pushed_file" 2>&1 | grep -E "^E|passed|failed" | cut -c1-300 | head -8
Exit: 0
Output:
    2 passed, 400 deselected in 4.31s

### Call 11

Command:
    uv run --group dev pytest -q "tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term]" 2>&1 | grep -E "^E|passed|failed" | cut -c1-200 | head -3
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert (False)
    E        +  where False = <function test_a_term_in_a_pushed_file_is_a_red_landing_gate.<locals>.<lambda> at 0x10c542660>({'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...})

### Call 12

Command:
    grep -n "leak" plugins/factory/skills/land/SKILL.md; grep -n "33000\|budget" tests/test_skills.py | head
Exit: 0
Output:
    311:  leak`) while a change folder it covers or a file it pushes holds a line the leak scan refuses:
    256:    # Each is a budget or a gate, and letting the model trigger one on its own defeats the point
    1634:def test_setup_s_skill_stays_under_its_budget() -> None:
    1795:def test_ship_s_skill_stays_under_its_budget() -> None:
    1797:    210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
    1809:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1824:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:

### Call 13

Command:
    sed -n 305,313p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      base whose round gate passed on the tree that lands, but for the register and its own folder, is
      never named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
      reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`, and
      `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out, in
      `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated, `gate=` on
      its `Sdlc-Landed:` line. Every landing gate, a reused one too, is red with nothing run (`Exit:
      leak`) while a change folder it covers or a file it pushes holds a line the leak scan refuses:
      the record names each file and line, and `factory.py defuse NNN` rewrites a folder's.
    - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the

### Call 14

Command:
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33007 plugins/factory/skills/land/SKILL.md

### Call 15

Command:
    wc -c plugins/factory/skills/land/SKILL.md && uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py && uv run --group dev pytest -q tests/test_skills.py -k budgets
Exit: 0
Output:
       32999 plugins/factory/skills/land/SKILL.md
    All checks passed!
    1 file already formatted
    ..                                                                       [100%]
    2 passed, 659 deselected in 0.30s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_pushed_file_list or test_a_term_in_a_pushed_file or leak"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 395 deselected in 13.18s

### Call 17

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594 2>&1 | grep -v "❯\|^$" | tail -8
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    Plugin directory checks for <path-to-clone>/.claude/worktrees/594-landing-scans-every-pushed-file/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    ⚠ Found 1 plugin directory warning:
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m
    These plugin directory checks do not change the result below.
    The directory also runs a safety scan and a policy review that this command does not.
    ✔ Validation passed

### Call 18

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594 > /dev/null 2>&1
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: 5fb7eed8-5a89-4713-9d47-5dfbfdb45c10
Task: patch-mend
Replaced: 8e468b9b2a794caf

### Call 1

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/594-landing-scans-every-pushed-file/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 2

Command:
    uv run --group dev pytest -q tests/test_skills.py -k budgets
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 659 deselected in 0.48s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_pushed_file_list or test_a_term_in_a_pushed_file or leak"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 395 deselected in 13.77s

### Call 4

Command:
    uv run --group dev ruff check tests/test_train.py
Exit: 0
Output:
    All checks passed!

