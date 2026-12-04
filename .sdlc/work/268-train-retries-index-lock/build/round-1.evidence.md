# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ebbde6fb-4bee-4a63-bb45-cea676f3f432
Task: build

### Call 1

Command:
    ls .sdlc/work/268-train-retries-index-lock && cat .sdlc/work/268-train-retries-index-lock/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      process's moment.

    ## Approach

    - In `landing.py`, tell git's lock message from a refusal where the loop runs a step's command,
      and retry that step (a few tries, a short wait between) before `_land_refused()` records it.
    - Tests in `tests/test_landing*.py` with a fake git that holds the lock for one or every try.

    ## Constraints

    - A retry never forces, removes the lock file, or changes what the step does.
    - `landing.py` is a `[review] sensitive` path: the run reviews at full depth.

    ## Open questions

    - How many tries, and how long a wait? A constant, as `GATE_FIXES` is, or a `[land]` key?
    ?? .sdlc/work/268-train-retries-index-lock/
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands

### Call 2

Command:
    wc -l plugins/factory/scripts/landing.py && grep -n "_land_refused\|def _run_loop\|def _run_step\|RUN_STEPS\|GATE_FIXES\|index.lock\|subprocess\|def _step\|time.sleep\|refus" plugins/factory/scripts/landing.py | head -80; ls tests | grep -i land
Exit: 0
Output:
    1792:    # The base branch moved since the change was gated and reviewed: close would only refuse (it
    1819:            return factory.emit({"change": folder.name, "refusals": [why]}, 1)
    1833:            done = subprocess.run(
    1858:        plain = (closed or {}).get("refusals") or [
    1863:    return factory.emit(closed or {"refusals": [said.strip()[-500:]]}, code)
    1884:    An untracked path it listed, or any with no list, is a stray, not the builder's: refused,
    1888:    folder, refusal = factory.find_change(root, ident)
    1889:    if refusal:
    1890:        return factory.emit({"refusals": [refusal]}, 1)
    1896:                {**out, "refusals": ["no fix was asked for: run land-fix --ask first"]}, 1
    1900:            return factory.emit({**out, "refusals": ["git status couldn't be read"]}, 1)
    1910:            return factory.emit({**out, "refusals": [FIX_STRAYS, why]}, 1)
    1913:            if refusals := _not_already_made(root, folder, n):
    1914:                return factory.emit({**out, "refusals": refusals}, 1)
    1916:            return factory.emit({**out, "refusals": [why]}, 1)
    1923:        return factory.emit({**out, "refusals": [f"{folder.name} isn't shipped: land it first"]}, 1)
    1927:        return factory.emit({**out, "refusals": [why]}, 1)
    1930:        return factory.emit({**out, "refusals": ["git status couldn't be read"]}, 1)
    test_land.py
    test_register_lands.py

### Call 3

Command:
    grep -n "def _run_loop\|RUN_STEPS\|def _loop_step\|def _step\|\"eject\"\|next.*eject\|def cmd_train\|stop\b" plugins/factory/scripts/landing.py | head -60; grep -rn "index.lock\|Another git process" plugins scripts tests | head
Exit: 0
Output:
    2695:            factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
    2696:            if problem := _record_ejection(folder, "stop", state.get("began")):
    2710:# `done` or the first stop that is the person's (147). The loop is this script, never an agent:
    2732:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    2733:    "arbitrate", "mend", "fix", "close", "stop", "done",
    2739:RUN_STEPS = {
    2747:    "eject": (("train", "--eject", "{change}"),),
    2768:# the approver haven't both cleared. A cleared `accept` the loop runs itself, from `RUN_STEPS`.
    2769:RUN_STOPS = ("accept", "stop")
    2775:PUT_BACK = "train --stop to put every change not landed back"
    2805:    """Ask the running loop to stop after the step in flight (R7): it reads the file between
    2875:    step that is the person's (R4), the stop: `next`, `change`, `cause`, `reason`, `way_on`."""
    2879:    def stop(reason: str, way_on: str) -> tuple[None, dict]:
    2883:    if nxt == "stop":
    2884:        return stop(reading.get("reason") or "the train stopped", f"{PUT_BACK}, then {RERUN}")
    2891:            return stop(
    2897:        return stop(
    2902:        return stop(
    2906:    if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:
    tests/test_autopilot.py:119:    after = (_files(folder), sorted(p.name for p in common.iterdir() if p.name != "index.lock"))

### Call 4

Command:
    sed -n 2300,2360p plugins/factory/scripts/landing.py && echo ---- && sed -n 2700,3050p plugins/factory/scripts/landing.py
Exit: 0
Output:
                    if failed or out.get("problem") or out.get("refusals"):
                        why = out.get("problem") or "; ".join(out.get("refusals") or [])
                        why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
                        return _run_end(main, reading, undos, {
                            "next": nxt, "change": name, "cause": None, "reason": why,
                            "way_on": f"fix what it says in {name}'s worktree, then {RERUN}; or "
                                      f"{PUT_BACK}",
                        })  # fmt: skip
                    if result["argv"][:2] == ["train", "--eject"]:
                        undo = {"change": name, "undo": out.get("undo")}
                        if out.get("problems"):  # a row the ejection couldn't record (180 R5)
                            undo["problems"] = out["problems"]
                        undos.append(undo)
                        print(f"train: ejected {name} ({reading.get('cause')}): undo with "
                              f"{out.get('undo')}", file=sys.stderr, flush=True)  # fmt: skip


    def _settle_counter(root: Path) -> None:
        """`.sdlc/last-id` conflicted, as it is whenever two locally numbered changes land one after
        the other: never the builder's, it keeps the higher of the two numbers, as `sdlc.py base` does

### Call 5

Command:
    sed -n 2360,2460p plugins/factory/scripts/landing.py && sed -n 100,125p plugins/factory/scripts/landing.py && sed -n 1445,1540p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if code:
                why = f"sdlc.py ship refused: {said.strip()[-500:]}"
                plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])
                return _land_refused(root, folder, out, why, plain)
            # The nits it takes in, retired as the first run would have, whether or not it got that far.
            nits = factory.named_nits(root, folder)
            if nits:
                retire_nits(folder, nits)
                factory._git(root, "add", "--", (folder / ENTRIES).relative_to(root).as_posix())
            if why := _land_commit(root, folder, by, nits, unreviewed):
                plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
                return _land_refused(root, folder, out, why, plain)
        # Else landed before, its commit made: it stands, and the train stacks it.
        out.update(head=factory._git(root, "rev-parse", "--short", "HEAD"), retired_nits=nits)
        out.update(state="committed", round=factory.land_round(folder) or None)
        return factory.emit(out)


    def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
        """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside

### Call 6

Command:
    grep -n "def _land_commit\|def _train_fail\|def _commit_failed" plugins/factory/scripts/landing.py; sed -n "$(grep -n 'def _land_commit' plugins/factory/scripts/landing.py | cut -d: -f1),+45p" plugins/factory/scripts/landing.py; sed -n "$(grep -n 'def _train_fail' plugins/factory/scripts/landing.py | cut -d: -f1),+25p" plugins/factory/scripts/landing.py; grep -n "GATE_FIXES\|^import\|^from" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/landing.py:48:from contextlib import ExitStack, contextmanager
    plugins/factory/scripts/landing.py:49:from pathlib import Path
    plugins/factory/scripts/factory.py:96:from __future__ import annotations
    plugins/factory/scripts/factory.py:98:import argparse
    plugins/factory/scripts/factory.py:99:import fnmatch
    plugins/factory/scripts/factory.py:100:import getpass
    plugins/factory/scripts/factory.py:101:import hashlib
    plugins/factory/scripts/factory.py:102:import importlib.util
    plugins/factory/scripts/factory.py:103:import json
    plugins/factory/scripts/factory.py:104:import os
    plugins/factory/scripts/factory.py:105:import re
    plugins/factory/scripts/factory.py:106:import shlex
    plugins/factory/scripts/factory.py:107:import shutil
    plugins/factory/scripts/factory.py:108:import socket
    plugins/factory/scripts/factory.py:109:import stat
    plugins/factory/scripts/factory.py:110:import subprocess
    plugins/factory/scripts/factory.py:111:import sys
    plugins/factory/scripts/factory.py:112:import tempfile
    plugins/factory/scripts/factory.py:113:import time
    plugins/factory/scripts/factory.py:114:import tomllib

### Call 7

Command:
    grep -n "_train_fail(\|_land_refused(\|_close_stop(\|def _close_stop" plugins/factory/scripts/landing.py; grep -n "_run_loop\|_run_group\|def test.*run\b\|monkeypatch.setattr(.*landing" tests/test_land.py | head -40; wc -l tests/test_land.py
Exit: 0
Output:
    1512:            return _land_refused(root, folder, out, why, plain)
    1518:            return _land_refused(root, folder, out, why, plain)
    1524:            return _land_refused(root, folder, out, why, plain)
    1532:            return _land_refused(root, folder, out, why, plain)
    1723:def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:
    2069:def _train_fail(root: Path, folder: Path, why: str) -> None:
    3119:        return _land_refused(root, folder, {}, why)
    3140:            return _land_refused(root, folder, {}, why, plain)
    3156:            return _land_refused(root, folder, {}, why, _amend_plain(why, num))
    3178:            return _land_refused(root, folder, {}, why, plain)
    3196:        return _land_refused(root, folder, {}, why, plain)
    3207:        return _land_refused(root, folder, {}, why)
    3229:        return _land_refused(root, folder, {}, why, plain)
    3243:        return _land_refused(root, folder, {}, why, plain)
    3257:        return _land_refused(root, folder, {}, "git status failed in the change's worktree")
    3271:        return _land_refused(root, folder, {}, why, plain)
    3308:        return _land_refused(root, folder, {}, why, plain)
    1064:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    1833:def test_land_refuses_a_change_whose_checks_or_cases_havent_run(
        3887 tests/test_land.py

### Call 8

Command:
    grep -rln "_run_loop\|_run_group\|train.*--run" tests | head; grep -rn "def test.*loop\|_run_group\|_run_one" tests/*.py | head -30
Exit: 0
Output:
    tests/test_board.py:2519:def test_land_step_alone_never_claims_a_live_loop(repo) -> None:
    tests/test_autopilot.py:1463:def test_an_agent_session_never_carries_the_loops_markers(tmp_path, capsys, monkeypatch) -> None:
    tests/test_autopilot.py:1638:def test_the_changes_own_code_never_runs_as_a_loops_child(tmp_path, monkeypatch) -> None:
    tests/test_factory_gate.py:670:def test_two_gates_with_a_limit_of_one_run_one_after_the_other(tmp_path, jobs) -> None:
    tests/test_factory_gate.py:830:def test_two_checks_with_one_slot_run_one_after_the_other(tmp_path) -> None:
    tests/test_factory_loop.py:441:def test_a_stale_record_never_stops_the_loop(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1531:def test_the_step_record_never_reaches_the_loop(tmp_path, capsys) -> None:
    tests/test_next_up.py:369:def test_a_loop_through_a_later_after_title_is_warned(tmp_path: Path) -> None:
    tests/test_modules.py:110:    "_run_one",
    tests/test_modules.py:111:    "_run_group",
    tests/test_playbook.py:237:def test_the_doc_describes_three_loops() -> None:
    tests/test_land.py:2848:def test_the_landing_loop_names_its_mend() -> None:
    tests/test_release.py:224:def test_closed_changes_carries_what_both_outer_loops_read(tmp_path: Path) -> None:
    tests/test_retro.py:4405:def test_a_hand_commit_on_the_base_is_outside_the_loop(tmp_path: Path, hand: bool) -> None:
    tests/test_train.py:1618:def test_the_loop_runs_only_its_named_commands() -> None:
    tests/test_train.py:1645:        factory.landing, "_run_one", lambda main, argv, cwd: (0, next(readings), "")
    tests/test_train.py:1653:    monkeypatch.setattr(factory.landing, "_run_group", group)
    tests/test_train.py:1829:    monkeypatch.setattr(factory.landing, "_run_group", idle)
    tests/test_train.py:2638:def test_the_loop_rechecks_before_it_runs_accept(tmp_path, capsys) -> None:
    tests/test_skills.py:885:def test_retro_closes_its_own_loop_and_release_says_when_one_is_due() -> None:

### Call 9

Command:
    sed -n 1,80p tests/test_train.py && sed -n 1610,1720p tests/test_train.py && sed -n 100,120p tests/test_modules.py
Exit: 0
Output:
        "TRAIN_STEPS",
        "RUN_STEPS",
        "RUN_UNDER_WAY",
        "RUN_EJECTS",
        "RUN_STOPS",
        "RERUN",
        "PUT_BACK",
        "run_lock",
        "_run_env",
        "_run_one",
        "_run_group",
        "_run_plan",
        "_run_end",
        "_run_loop",
        "_rebase_settling",
        "cmd_resolve",
        "cmd_land_verdicts",
        "land_verdict",
        # 185: the train's clearance of a change's acceptance checks, which `agent --task
        # land-checks` asks before it runs and hashes the file it files a judgement of.

### Call 10

Command:
    sed -n 1,40p tests/test_modules.py; grep -n "^def test\|LANDING_NAMES\|^[A-Z_]* = " tests/test_modules.py | head -30
Exit: 0
Output:
    139:AUTOPILOT_NAMES = {
    157:VERDICTS_NAMES = {
    170:PAIRS = [
    185:        LANDING_NAMES,
    267:        pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),
    272:def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
    282:def test_close_push_and_the_lock_live_in_closing() -> None:
    287:def test_close_is_a_sequence_of_named_steps() -> None:
    305:def test_the_landing_lives_in_landing() -> None:
    307:    test_the_named_code_lives_in_its_module(FACTORY_PY, LANDING_PY, LANDING_NAMES)
    310:def test_the_run_state_lives_in_run_state() -> None:
    320:def test_run_state_defines_no_constant() -> None:
    333:def test_the_line_between_script_and_module_holds(
    356:def test_the_modules_are_loaded_by_path(
    398:def test_the_modules_are_bound_live() -> None:
    433:def test_the_modules_read_nothing_while_loading(module: Path, binding: str) -> None:
    455:def test_the_factory_never_loads_sdlc_py(path: Path) -> None:
    482:RECORDS_PY = ROOT / "scripts" / "factory_records.py"
    483:BOARD_PY = ROOT / "scripts" / "board.py"
    484:RETRO_PY = ROOT / "scripts" / "retro.py"

### Call 11

Command:
    sed -n 325,355p tests/test_modules.py; grep -n "time\.\|import time" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
        """R3: a function moves when it is a named entry or only moved code calls it. One the script
        reaches in the module that isn't named should have stayed; one in the script that only the
        module calls should have moved."""
        script_tree, module_tree = _tree(script), _tree(module)
        module_functions = set(_functions(module_tree))
        stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
        assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
        called_by_module = _reached(module_tree, binding)
        called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
        should_move = []
        for name, node in _functions(script_tree).items():
            if name not in called_by_module or name in called_beside:
                continue
            rest = [n for n in script_tree.body if n is not node]
            if not any(name in _named(n) for n in rest):
                should_move.append(name)
        assert not should_move, f"only {module.name} calls these; they should move: {should_move}"


    @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)

### Call 12

Command:
    sed -n 1064,1130p tests/test_land.py; sed -n 1720,1735p plugins/factory/scripts/landing.py; sed -n 1,60p tests/test_land.py | grep -n "def \|import\|factory ="
Exit: 0
Output:
        return factory.emit({"refusals": [why]}, 1)


    def _train_moved(root: Path, folder: Path, state: dict, tip: str) -> int:
        """The base moved under the train: every change not landed re-stacks onto its new tip, is
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import shutil
    14:import subprocess
    15:import sys
    16:from pathlib import Path
    18:import pytest
    19:from train_driver import drive_train
    24:def _load(name: str, path: Path):
    25:    spec = importlib.util.spec_from_file_location(name, path)
    26:    mod = importlib.util.module_from_spec(spec)
    31:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    47:def _git(root: Path, *args: str) -> str:
    54:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:

### Call 13

Command:
    grep -n "^def _ready\|^def _hook\|^def _folder\|^def _repo\|^needs_uv\|^def _land_step\|LAND_STEP\|read_land_step" tests/test_land.py | head; grep -n "def _record_land" -A25 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    3573-    carries its place, `TRAIN: k of n`, and the train's moves; a `wait` what it waits on
    3574-    (`WAITS:`). When the step or round changes, the one replaced (never a stop) is added to
    3575-    `runs/land-times.jsonl` with its seconds since its `SINCE:` and that `since`, for the board's
    3576-    typical times and `sdlc`'s close, which times the landing from the earliest. Each problem
    3577-    is written through `_placeholders()`, as the other records the change commits, so a refusal
    3578-    naming this machine's paths never fails the repo's scan."""
    3579-    path = folder / LAND_STEP
    3580-    try:
    3581-        old = read_land_step(path.read_text(encoding="utf-8", errors="replace"))
    3582-    except OSError:
    3583-        old = None
    3584-    moves = folder / LAND_MOVES
    3585-    out = {
    3586-        "step": step, "round": land_round(folder) or None,
    3587-        "moves": len(moves.read_text(encoding="utf-8").splitlines()) if moves.is_file() else 0,
    3588-        "limit": load_config(root)[0]["land"]["moves"],
    3589-    }  # fmt: skip
    3590-    train = read_train(root)
    3591-    if train and folder.name in train["order"]:
    3592-        out["moves"] = train["moves"]

### Call 14

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    anchor='@pytest.mark.portable\ndef test_train_run_stops_at_an_agents_problem('
    new='''# Git's own words when another git process holds the index (268).
    LOCKED = (
        "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\\n\\n"
        "Another git process seems to be running in this repository"
    )


    def _answers(monkeypatch, results: list[dict]) -> list:
        """Each group the loop runs answers the next of `results` (the last once they run out), its
        waits between tries skipped: the groups run, as `_stubbed_loop()` returns them."""
        answers, ran = iter(results), []
        monkeypatch.setattr(factory.landing, "LOCK_WAIT", 0)

        def group(main: Path, members: list) -> list[dict]:
            ran.append(members)
            answer = {"code": 0, "said": "", "out": None, **next(answers, results[-1])}
            return [{"argv": argv, **answer} for argv, _ in members]

        monkeypatch.setattr(factory.landing, "_run_group", group)
        return ran


    @pytest.mark.portable
    def test_train_run_retries_a_step_that_met_gits_lock(tmp_path, capsys, monkeypatch) -> None:
        """268: a step that fails on git's lock (`index.lock` held by another git process) is run
        again after a wait, and the train goes on when it then succeeds."""
        locked = {"code": 1, "out": {"state": "refused", "refusals": [LOCKED]}}
        ran = _answers(monkeypatch, [locked, {}])
        readings = iter([_step("commit"), {"next": "done"}])
        monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
        capsys.readouterr()
        code = factory.landing._run_loop(tmp_path)
        out = json.loads(capsys.readouterr().out)
        assert code == 0 and out["done"], out
        assert [m[0][0] for m in ran] == [["land", "002-bb", "--by", "auto"]] * 2, ran


    @pytest.mark.portable
    def test_train_run_stops_naming_the_lock_once_its_tries_are_spent(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """268: a step that meets git's lock on every try stops after `LOCK_TRIES`, naming the lock
        as the cause, and the way on is to rerun the landing, never to eject or put back."""
        locked = {"code": 1, "said": LOCKED}
        ran = _answers(monkeypatch, [locked])
        readings = iter([_step("stack", onto="main"), {"next": "done"}])
        monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
        capsys.readouterr()
        code = factory.landing._run_loop(tmp_path)
        out = json.loads(capsys.readouterr().out)
        assert code == 1 and len(ran) == factory.landing.LOCK_TRIES > 1, (out, ran)
        stopped = out["stopped"]
        assert "another git process" in stopped["reason"] and "index.lock" in stopped["reason"], out
        assert factory.landing.RERUN in stopped["way_on"], out
        assert "eject" not in stopped["way_on"] and factory.landing.PUT_BACK not in stopped["way_on"]


    @pytest.mark.portable
    def test_train_run_never_retries_a_refusal(tmp_path, capsys, monkeypatch) -> None:
        """268: a refusal that isn't git's lock stops the loop at once, as before: one try."""
        refused = {"code": 1, "out": {"refusals": ["sdlc.py ship refused: a stray file"]}}
        ran = _answers(monkeypatch, [refused, {}])
        readings = iter([_step("commit"), {"next": "done"}])
        monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
        capsys.readouterr()
        code = factory.landing._run_loop(tmp_path)
        out = json.loads(capsys.readouterr().out)
        assert code == 1 and len(ran) == 1, (out, ran)
        assert out["stopped"]["reason"] == "sdlc.py ship refused: a stray file", out


    '''
    assert s.count(anchor)==1
    s=s.replace(anchor,new+anchor)
    open(p,'w').write(s)

    p='tests/test_land.py'
    s=open(p).read()
    anchor='def _ship_calls(monkeypatch)'
    new='''def test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """268: a landing whose git step meets another git process's `index.lock` refuses naming the
        lock, its record says to rerun the landing, and the train is never told to eject it; with the
        lock gone, the rerun commits. The lock file is never removed by the landing."""
        root = _repo(tmp_path)
        tree = _ready(root, "locked", "locked's one")
        before = _git(tree, "rev-parse", "HEAD")
        told: list[str] = []
        monkeypatch.setattr(factory.landing, "_train_fail", lambda r, f, why: told.append(why))
        lock = tree / _git(tree, "rev-parse", "--git-path", "index.lock")
        lock.write_text("", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "index.lock" in out["refusals"][0], out
        assert lock.is_file(), "the landing never removes git's lock"
        assert told == [], "a lock is no fault of the change's: the train never ejects it for one"
        step = factory.read_land_step((_folder(tree) / factory.LAND_STEP).read_text(encoding="utf-8"))
        assert step["step"] == "stop" and factory.landing.LOCK_PLAIN in step["problems"][0], step
        assert _git(tree, "rev-parse", "HEAD") == before
        lock.unlink()
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"


    '''
    assert s.count(anchor)==1
    s=s.replace(anchor,new+anchor)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "gits_lock or the_lock_once or never_retries_a_refusal" tests/test_land.py::test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected 2>&1 | tail -30
Exit: 0
Output:
            monkeypatch.setattr(factory.landing, "_train_fail", lambda r, f, why: told.append(why))
            lock = tree / _git(tree, "rev-parse", "--git-path", "index.lock")
            lock.write_text("", encoding="utf-8")
            code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
            assert code == 1 and "index.lock" in out["refusals"][0], out
            assert lock.is_file(), "the landing never removes git's lock"
    >       assert told == [], "a lock is no fault of the change's: the train never ejects it for one"
    E       AssertionError: a lock is no fault of the change's: the train never ejects it for one
    E       assert ['sdlc.py shi...d to see why'] == []
    E
    E         Left contains one more item: 'sdlc.py ship refused to ship it: run /sdlc:ship 001 by hand to see why'
    E         Use -v to get more diff

    tests/test_land.py:1115: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_train_run_retries_a_step_that_met_gits_lock
    FAILED tests/test_train.py::test_train_run_stops_naming_the_lock_once_its_tries_are_spent
    FAILED tests/test_train.py::test_train_run_never_retries_a_refusal - Attribut...
    FAILED tests/test_land.py::test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected
    4 failed, 184 deselected in 4.47s

### Call 15

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace("import tempfile\nfrom collections","import tempfile\nimport time\nfrom collections",1)
    old='''def _land_refused(root: Path, folder: Path, out: dict, why: str, plain: str | None = None) -> int:
        """A refusal that stops a landing under way: recorded as its `stop`, then emitted. `plain`
        is what the board shows first when `why` is a tool's raw output: what failed and what to do;
        the raw words are recorded under it, and are the refusal in the output. A train that names
        the change is told (`_train_fail()`), and ejects it."""
        factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
        _train_fail(root, folder, plain or why)
    '''
    new='''# Git's words when another git process holds a lock it needs, `index.lock` most often (268): no
    # fault of the change's, so a train step that meets it is run again (`_run_retried()`), and a
    # landing that stops on it says so and is never ejected for it.
    GIT_LOCK_RE = re.compile(r"index\\.lock|Another git process seems to be running")


    # How many times the loop runs a step that met git's lock, and the seconds it waits before each
    # try after the first: a few seconds in all, the length of another process's `git status`.
    LOCK_TRIES = 4


    LOCK_WAIT = 2.0


    LOCK_PLAIN = "another git process held git's lock (index.lock): rerun the landing once it is done"


    def _land_refused(root: Path, folder: Path, out: dict, why: str, plain: str | None = None) -> int:
        """A refusal that stops a landing under way: recorded as its `stop`, then emitted. `plain`
        is what the board shows first when `why` is a tool's raw output: what failed and what to do;
        the raw words are recorded under it, and are the refusal in the output. A train that names
        the change is told (`_train_fail()`), and ejects it; unless git's lock was the cause
        (`GIT_LOCK_RE`), which is no fault of the change's: then `plain` names the lock, and the way
        on is a rerun (268)."""
        locked = bool(GIT_LOCK_RE.search(why))
        plain = LOCK_PLAIN if locked else plain
        factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
        if not locked:
            _train_fail(root, folder, plain or why)
    '''
    assert s.count(old)==1
    s=s.replace(old,new)

    old='''        for group in groups:
                for result in _run_group(main, group):
    '''
    new='''        for group in groups:
                for result in _run_retried(main, group):
    '''
    assert s.count(old)==1
    s=s.replace(old,new)

    old='''                failed = result["code"] and result["argv"][0] not in ("gate", "accept")
                    if failed or out.get("problem") or out.get("refusals"):
                        why = out.get("problem") or "; ".join(out.get("refusals") or [])
                        why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
                        return _run_end(main, reading, undos, {
    '''
    new='''                failed = result["code"] and result["argv"][0] not in ("gate", "accept")
                    if failed or out.get("problem") or out.get("refusals"):
                        why = out.get("problem") or "; ".join(out.get("refusals") or [])
                        why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
                        if _met_lock(result):
                            return _run_end(main, reading, undos, {
                                "next": nxt, "change": name, "cause": None,
                                "reason": f"another git process held git's lock (index.lock) through "
                                          f"{LOCK_TRIES} tries: {why}",
                                "way_on": f"{RERUN} once the other git process is done",
                            })  # fmt: skip
                        return _run_end(main, reading, undos, {
    '''
    assert s.count(old)==1
    s=s.replace(old,new)

    old='''# A SIGKILL of the loop alone, not its process group,'''
    new='''def _met_lock(result: dict) -> bool:
        """Whether a step's command failed on git's lock (`GIT_LOCK_RE`), in its refusals, its
        problem or its stderr: a red gate or a failed check is never one, as the loop reads them."""
        out = result["out"] or {}
        if not (result["code"] or out.get("problem") or out.get("refusals")):
            return False
        if result["argv"][0] in ("gate", "accept") and not (out.get("problem") or out.get("refusals")):
            return False
        text = "\\n".join([out.get("problem") or "", *(out.get("refusals") or []), result["said"]])
        return bool(GIT_LOCK_RE.search(text))


    def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
        """`_run_group()`, then each command that failed on git's lock run again on its own, after
        `LOCK_WAIT` seconds, until it doesn't or it has had `LOCK_TRIES` tries (268). The same
        command each time: a retry never forces, never removes the lock, never changes the step."""
        results = _run_group(main, group)
        for i, (argv, cwd) in enumerate(group):
            tries = 1
            while tries < LOCK_TRIES and _met_lock(results[i]):
                print(f"train: {' '.join(argv)} met git's lock: trying again", file=sys.stderr,
                      flush=True)  # fmt: skip
                time.sleep(LOCK_WAIT)
                results[i] = _run_group(main, [(argv, cwd)])[0]
                tries += 1
        return results


    # A SIGKILL of the loop alone, not its process group,'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "gits_lock or the_lock_once or never_retries_a_refusal" tests/test_land.py::test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected 2>&1 | tail -30
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 184 deselected in 7.70s

### Call 16

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    out = result["out"] or {}
        if not (result["code"] or out.get("problem") or out.get("refusals")):
            return False
        if result["argv"][0] in ("gate", "accept") and not (out.get("problem") or out.get("refusals")):
            return False
        text = "\\n".join([out.get("problem") or "", *(out.get("refusals") or []), result["said"]])
        return bool(GIT_LOCK_RE.search(text))
    '''
    new='''    out = result["out"] or {}
        words = [out.get("problem") or "", *(out.get("refusals") or [])]
        if result["code"] and result["argv"][0] not in ("gate", "accept"):
            words.append(result["said"])  # never a gate's or a check's: a host's output says anything
        return bool(GIT_LOCK_RE.search("\\n".join(words)))
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 17

Command:
    grep -n "train --run\|refusal stops\|a refusal\|first stop" plugins/factory/README.md | head -20
Exit: 0
Output:
    101:  starts `factory.py train --run` in the background and ends its turn: the loop takes every
    503:                                is a problem in the eject's or stop's output, never a refusal
    663:lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    782:`--fix`, `--eject` and `--stop`; `train --run`, the loop that takes each step, under the run lock,

### Call 18

Command:
    sed -n 98,112p plugins/factory/README.md; sed -n 778,792p plugins/factory/README.md
Exit: 0
Output:
      both cleared, a refused push, a command or agent that fails), naming why and the way on; rerun `/sdlc-factory:land` to go on past it. `train --cancel` stops the loop after the step
      in flight, and one loop runs at a time, under a run lock in the git common dir. Answer
      `yes, with a fix` and name the change, and the fix goes to its own builder, is gated, and every
      reviewer at its depth reads it before it lands; a builder that finds it already made edits
      nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate and
    (`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    `agent` runs first); the changes ready to ship and their order (`ready`); the landing's batch, its
    signals and its question (`land-check`), the train and its next step (`train`, with `--begin`, its
    `--fix`, `--eject` and `--stop`; `train --run`, the loop that takes each step, under the run lock,
    and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`, `land-verdicts`), each
    landing step recorded as it starts in `runs/land-step.md` for the board's landing track
    (`land-verdicts --record` adds a stop and why, a plain line over the tool's words), its acceptance
    checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved, each recording
    its step before the commit; the loop runs `accept` itself only as stacked and cleared, and the
    approver's judgement of changed checks, `agent --task land-checks`); for the eval and the review, which bugs escaped and through which diff
    (`escapes`), the slice of code to look at (`slice`), a report folder (`report-dir`) and the eval's
    scores (`score`). It never imports `sdlc.py`: installed from the marketplace, each plugin is cached
    on its own, so it reads the register and the `Close` commits' trailers with copies of `sdlc.py`'s
    parsing, pinned by tests. For `fresh`, `upgrade`, landing and autopilot (`new`, `status --json`,

### Call 19

Command:
    uv run --group dev pytest -q tests/test_train.py -k "gits_lock or the_lock_once or never_retries_a_refusal or stops_at_a_failed_step or agents_problem or only_its_named_commands" tests/test_land.py::test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected tests/test_land.py::test_a_landing_whose_commit_failed_commits_on_rerun tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......                                                                  [100%]
    7 passed, 245 deselected in 2.51s

### Call 20

Command:
    uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_nothing_local.py tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 38%]
    ........................................................................ [ 76%]
    .............................................                            [100%]
    189 passed in 1.44s

### Call 21

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

### Call 22

Command:
    uv run --group dev pytest -q tests/test_train.py::test_train_run_retries_a_step_that_met_gits_lock tests/test_train.py::test_train_run_stops_naming_the_lock_once_its_tries_are_spent tests/test_train.py::test_train_run_never_retries_a_refusal tests/test_land.py::test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed in 44.29s

### Call 23

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/268-train-retries-index-lock/
     plugins/factory/README.md          |  4 ++-
     plugins/factory/scripts/landing.py | 62 +++++++++++++++++++++++++++++++--
     tests/test_land.py                 | 26 ++++++++++++++
     tests/test_train.py                | 71 ++++++++++++++++++++++++++++++++++++++
     4 files changed, 159 insertions(+), 4 deletions(-)

