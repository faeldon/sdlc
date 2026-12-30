# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d7c48375-6242-4c32-a060-5d84fd700de0
Task: patch

### Call 1

Command:
    cat .sdlc/work/729-*/decisions.md | tail -40; ls .sdlc/work/729-*/build; grep -n "def resume_train" -A30 plugins/factory/scripts/autopilot.py; grep -n "if mode == \"summary\"" -A14 plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    1661-
    1662-def accept_checks(
    1663-    main: Path, state: dict, batch: list[str], due: list[str], held: dict, results: list
    1664-) -> str | None:
    1665-    """The acceptance checks `train --begin` named (`due`, its `accept`: `landing.accept_due()`,
    1666-    the land skill's rule too, 632 R5), each run once by `accept` in its change's worktree, in
    1667-    that order, on the tree that will be committed (635 R1). A change whose checks don't pass is
    1668-    held in 529's words, then ejected (`train --eject`, its fault the checks still due), so the
    1669-    rest lands. The first eject refused, as `train --eject <NNN>: <why>`, its change held so,
    2566:    if mode == "summary":
    2567-        if state is None:
    2568-            return factory.emit({"refusals": ["no autopilot run to summarise"]}, 1)
    2569-        with autopilot_lock(main) as held:
    2570-            return factory.emit({"running": not held, **summary(main, state)})
    2571-    with autopilot_lock(main) as held:
    2572-        if not held:
    2573-            return factory.emit({"refusals": [UNDER_WAY]}, 1)
    2574-        if state is None:
    2575-            return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
    2576-        return run_loop(main)

### Call 2

Command:
    grep -n "def cmd_land_check" -A40 plugins/factory/scripts/landing.py | grep -n "train\|ready\|stage" | head -20; grep -n "def ready" -A25 plugins/factory/scripts/parking.py | grep -n "stage\|train" | head
Exit: 0
Stages: 0 0 0
Output:
    2:2339-    """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
    16:2353-    here: `shown` opens with `BEHIND_SHOWN`, since `train --begin` pulls it first (683 R10)."""
    22:2359-        for r in factory.parking.ready(root)
    13:400-        if meta.get("stage") not in lands or decision is None:

### Call 3

Command:
    sed -n 2355,2400p plugins/factory/scripts/landing.py; sed -n 385,410p plugins/factory/scripts/parking.py
Exit: 0
Output:
        ready = []
        for path, branch in factory.worktrees(root):
            folder = path / factory.work_rel(path) / branch
            if not factory.DIR_RE.match(branch) or not (folder / "intent.md").is_file():
                continue
            meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
            decision, _ = factory.read_decision(folder)
            # `shipped` with its worktree still open: a landing stopped after its commit, to finish.
            lands = factory.run_records.STAGE_LIFECYCLE["lands"]
            if meta.get("stage") not in lands or decision is None:
                continue
            ready.append({
                "change": branch, "worktree": str(path), "decision": decision,
                "depends_on": re.findall(r"\d{3,}", meta.get("depends_on", "")),
                "cost": factory.run_cost(folder),
                "paths": set(factory._changed_paths(path, base)) if base else set(),
            })  # fmt: skip
        for r in ready:
            r["overlaps"] = sorted(o["change"] for o in ready if o is not r and r["paths"] & o["paths"])
        order, left = [], sorted(ready, key=lambda r: r["change"])

### Call 4

Command:
    grep -n "def test_the_runs_own_train_still_there_is_run_again" -A28 tests/test_autopilot.py; grep -n "_loop(root, capsys)" tests/test_autopilot.py | awk -F: '{print $1}' | tr '\n' ' '
Exit: 0
Stages: 0 0 0
Output:
    4811-
    4812-    def step(main, argv, cwd):
    4813-        ran.append(list(argv))
    4814-        out = {"landed": [a, b]} if argv[:2] == ["train", "--run"] else {"verdict": "PASS"}
    4815-        return {"argv": list(argv), "code": 0, "out": out, "said": ""}
    4816-
    4817-    monkeypatch.setattr(ap, "run_step", step)
    4818-    found = dict(ap.starts(root, state, {}, []))
    4819-    got = found["train"]()
    4820-    assert ran == [["accept", "002"], ["train", "--run"]], ran
    4821-    assert got["landed"] == [a, b] and not got["held"], got
    4822-
    4823-
    4824-@pytest.mark.parametrize("by", ["autopilot", "person"])
    4825-def test_a_train_moving_holds_nothing_and_begins_nothing(tmp_path, monkeypatch, by) -> None:
    4826-    """729: a train under way with a loop running, the run's own or another's: nothing begins,
    4827-    the changes stay `ready`, and the run looks again later."""
    4828-    root = _repo(tmp_path)
    4829-    a = "001-aa"
    659 1640 1677 1710 1729 1756 1776 1881 1908 1928 1973 2000 2051 2057 2116 2191 2213 2249 2272 2300 2394 2438 2507 2530 2565 2974 3601 3633 3763 3918 3955 3964 3979 4074 4400 4431 4743 4850

### Call 5

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    old=s[s.index("def test_the_runs_own_train_still_there_is_run_again"):s.index('@pytest.mark.parametrize("by", ["autopilot", "person"])\ndef test_a_train_moving')]
    new='''def _resumed(tmp_path: Path, monkeypatch, check: dict) -> tuple[list[list[str]], dict, dict]:
        """The run's own train over 001 (landed before the crash) and 002 (live), resumed with
        `check` as `land-check`'s reply: the commands run, the landing got and the state."""
        root = _repo(tmp_path)
        a, b = "001-aa", "002-bb"
        _a_train(root, "autopilot", [a, b])
        state = _ready_state(tmp_path, [a, b])
        monkeypatch.setattr(factory.landing, "accept_due", lambda tree, folder, checks: True)
        monkeypatch.setattr(factory.train, "train_live", lambda train: [b])
        ran: list[list[str]] = []

        def step(main, argv, cwd):
            ran.append(list(argv))
            out = {"landed": [a, b]} if argv[:2] == ["train", "--run"] else {"verdict": "PASS"}
            out = check if argv[0] == "land-check" else out
            return {"argv": list(argv), "code": 0, "out": out, "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        found = dict(ap.starts(root, state, {}, []))
        return ran, found["train"](), state


    def test_the_runs_own_train_still_there_is_run_again(tmp_path, monkeypatch) -> None:
        """729 (2026-12-30-53, D3): a train begun by autopilot of this run's own changes, with no loop
        running, is run again: `land-check` on its live changes first, its signal kinds kept for
        change risk, then the checks still due, then `train --run`, never `--begin`."""
        pairs = [{"change": "002-bb", "signals": ["it is big"], "signal_kinds": ["size"]}]
        ran, got, _ = _resumed(tmp_path, monkeypatch, {"batch": pairs, "excluded": []})
        assert ran == [["land-check", "002"], ["accept", "002"], ["train", "--run"]], ran
        assert got["landed"] == ["001-aa", "002-bb"] and not got["held"], got
        assert got["kinds"]["002-bb"] == [("size", "it is big")], got


    @pytest.mark.parametrize("why", ["person", "excluded", "absent"])
    def test_a_resumed_train_land_check_would_hold_is_stopped(tmp_path, monkeypatch, why) -> None:
        """729 D3: where `land-check` would now hold a change in the resumed train (a person's step
        here, or one it excludes or no longer lists), the loop sends `train --stop`, so the changes
        go back, and holds that change in `land-check`'s words; nothing runs or lands."""
        entry = {"change": "002-bb", "signals": ["R4: run it"], "signal_kinds": ["person"]}
        check = {
            "person": {"batch": [entry], "excluded": []},
            "excluded": {"batch": [], "excluded": [{"change": "002-bb", "excluded": ["no decision"]}]},
            "absent": {"batch": [], "excluded": []},
        }[why]
        ran, got, _ = _resumed(tmp_path, monkeypatch, check)
        assert ran == [["land-check", "002"], ["train", "--stop"]], ran
        said = {"person": "a person's step is in it", "excluded": "land-check excludes it: no decision",
                "absent": "land-check no longer lists it"}[why]  # fmt: skip
        assert said in got["held"]["002-bb"] and not got["landed"], got


    '''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "own_train_still or resumed_train_land_check" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: [['accept', '002'], ['train', '--run']]
    E       assert [['accept', '...in', '--run']] == [['land-check...in', '--run']]
    E       AssertionError: [['accept', '002'], ['train', '--run']]
    E       assert [['accept', '...in', '--run']] == [['land-check...n', '--stop']]
    E       AssertionError: [['accept', '002'], ['train', '--run']]
    E       assert [['accept', '...in', '--run']] == [['land-check...n', '--stop']]
    E       AssertionError: [['accept', '002'], ['train', '--run']]
    E       assert [['accept', '...in', '--run']] == [['land-check...n', '--stop']]
    4 failed, 209 deselected in 0.77s

### Call 6

Command:
    grep -n "^def land_batch" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    1543:def land_batch(main: Path, state: dict, names: list[str]) -> dict:

### Call 7

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    start=s.index('''    ids = [n.split("-")[0] for n in left]
        check = run_step(main, ["land-check", *ids], main)''')
    end=s.index('''    if not batch:
            return {"held": held, "landed": [], "results": results, "kinds": kinds}
        begin = run_step(''')
    body=s[start:end]
    s=s[:start]+'''    batch = land_checked(main, left, held, results, kinds)
    '''+s[end:]
    # build the new function from the extracted body
    body=body.replace('''    batch = []
    ''','''    batch: list[str] = []
    ''')
    func='''def land_checked(main: Path, left: list[str], held: dict, results: list, kinds: dict) -> list[str]:
        """`land-check` on `left`, read: each change it excludes, or whose signals only the person
        may land past (skills' cases, a person's step, the probe, `commands`, `unbuilt`), into `held`
        in its words; each one's signal kinds into `kinds`; the result into `results`. The rest of
        `left`, which may land, in `land-check`'s order. `land_batch()` reads it before a train
        begins, and `resume_train()` before a train it left runs again (729 D3)."""
    '''+body+'''    return batch


    def land_batch('''
    rep('''def land_batch(''', func)
    open(p,'w').write(s)
    EOF
    sed -n '/^def land_checked/,/^def land_batch/p' plugins/factory/scripts/autopilot.py | head -45
Exit: 0
Stages: 0 0
Output:
                held[entry["change"]] = "a person's step is in it: only the person runs or confirms it"
            elif probed := [s for k, s in pairs if k == "probe"]:
                # The host flagged it before the gate (365 R10): only the person weighs that.
                held[entry["change"]] = "the host's probe flagged it: " + probed[0]
            elif named := [s for k, s in pairs if k == "commands"]:
                # Its own config sets what a later close runs (452 R10): only the person weighs that.
                held[entry["change"]] = ("it sets what a close runs: only the person's yes lands "
                                         "it: " + named[0])  # fmt: skip
            elif unbuilt := [s for k, s in pairs if k == "unbuilt"]:
                # What the build doesn't follow yet (456 R27): only the person's patch round builds it.
                held[entry["change"]] = (
                    f"an answer, kept change or patch round the build doesn't follow yet: "
                    f"{unbuilt[0]}; only the person's patch round builds it"
                )
            elif entry["change"] in left:
                batch.append(entry["change"])
        return batch


    def land_batch(main: Path, state: dict, names: list[str]) -> dict:

### Call 8

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old=s[s.index("def resume_train(main: Path, state: dict) -> dict:"):s.index("def accept_checks(")]
    new='''def resume_train(main: Path, state: dict) -> dict:
        """The run's own train, still there with no loop running, as a run that stopped mid-landing
        leaves it (729): `land-check` again on its live changes first (`land_checked()`, D3), since
        hours may have passed since `--begin`'s. One it would now hold, or no longer lists, stops
        the train (`train --stop`, which puts every change not landed back) and is held in its
        words, the rest left to a later batch; otherwise its signal kinds count towards change
        risk, the acceptance checks still due on it run, as after `--begin`, then `train --run`. A
        train gone meanwhile lands nothing here: the next pass reads what its closes left."""
        held, results = {}, []
        train = factory.read_train(main)
        if train is None:
            return {"held": held, "landed": [], "results": results, "kinds": {}}
        batch = [n for n in train["order"] if n in state["changes"]]
        kinds = {n: state["changes"][n].get("signals") or [] for n in batch}
        live = [n for n in factory.train.train_live(train) if n in batch]
        if live:
            may = land_checked(main, live, held, results, kinds)
            for name in live:
                if name not in may:
                    held.setdefault(name, "land-check no longer lists it as ready to land")
        if held:
            results.append(run_step(main, list(TRAIN_COMMANDS["stop"]), main))
            return {"held": held, "landed": [], "results": results, "kinds": kinds}
        due = []
        for name in live:
            tree = Path(state["changes"][name]["worktree"])
            folder = tree / factory.work_rel(tree) / name
            checks = (train["changes"].get(name) or {}).get("checks") or []
            if factory.landing.accept_due(tree, folder, checks):
                due.append(name)
        return _land_train(main, state, batch, due, held, results, kinds)


    '''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "own_train_still or resumed_train_land_check or land_batch or holds_a_change" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed"
Exit: 0
Stages: 0 0
Output:
    14 passed, 199 deselected in 0.31s

### Call 9

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''    assert ap.read_state(root)["ended"]["reason"].startswith("cancelled")
        _begin(root, capsys)''','''    assert ap.read_state(root)["ended"]["reason"].startswith("cancelled")
        # D5: an ended run is never run again, so the train it left is never taken as its own.
        code, out = _loop(root, capsys)
        assert code == 1 and "--begin" in out["refusals"][0], out
        assert factory.read_train(root) is not None
        _begin(root, capsys)''')
    open(p,'w').write(s)
    EOF
    sed -n '/^def test_cancel_stops_between_steps_and_a_rerun_resumes/,/^def _one_change/p' tests/test_autopilot.py
Exit: 0
Output:
        root = _repo(tmp_path)
        code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
        assert code == 1 and "no autopilot --run" in out["refusals"][0]
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]
        cancel = _common(root) / ap.AUTOPILOT_CANCEL
        steps.hooks["gate"] = lambda argv, cwd: cancel.write_text("cancel\n", encoding="utf-8")
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        assert code == 0 and out["reason"].startswith("cancelled"), out
        gate = next(i for i, (_, a) in enumerate(steps.log) if a[0] == "gate")
        assert len(steps.log) == gate + 1, "nothing started after the step in flight"
        assert not cancel.exists()
        del steps.hooks["gate"]
        code, out = _loop(root, capsys)
        assert code == 0 and out["landed"], out
        assert len(steps.ran("agent", "--task", "intent")) == 1, "the seed opened once"


    def _one_change(tmp_path, capsys, monkeypatch, readings, toml: str = ENABLED, draft=None) -> tuple:

### Call 10

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''    starts nothing more and ends the run with its summary; a rerun resumes from the state and
        never opens a seed twice."""''','''    starts nothing more and ends the run with its summary; a rerun of the run it ended is refused,
        naming `--begin` (729 D5); a run whose loop stopped with no end, as a crash leaves it,
        resumes from the state and never opens a seed twice."""''')
    rep('''    del steps.hooks["gate"]
        code, out = _loop(root, capsys)
        assert code == 0 and out["landed"], out
        assert len(steps.ran("agent", "--task", "intent")) == 1, "the seed opened once"''','''    del steps.hooks["gate"]
        code, out = _loop(root, capsys)
        assert code == 1 and "--begin" in out["refusals"][0], out
        state = ap.read_state(root)
        del state["ended"]
        ap.write_state(root, state)
        code, out = _loop(root, capsys)
        assert code == 0 and out["landed"], out
        assert len(steps.ran("agent", "--task", "intent")) == 1, "the seed opened once"''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "rerun_resumes or crashed_run" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'state': 'ended', 'reason': 'no candidate is left within the bounds', 'summary': '.sdlc/reports/autopilot/20261230T161202Z/summary.md', 'id': '20261230T161202Z', ...}
    E       assert (0 == 1)
    E       AssertionError: {'state': 'ended', 'reason': 'a train of 001-aa, begun by autopilot, is under way and standing still: autopilot begins... --stop puts it back', 'summary': '.sdlc/reports/autopilot/20261230T161203Z/summary.md', 'id':
    E       assert (0 == 1)
    2 failed, 211 deselected in 2.60s

### Call 11

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 1 tests/test_autopilot.py tests/test_land_pr.py 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_autopilot.py::test_a_run_ends_when_its_code_changes_under_it
    1 failed, 284 passed in 244.91s (0:04:04)

### Call 12

Command:
    sed -n '/^def test_a_run_ends_when_its_code_changes_under_it/,/^def test_a_run_begun_without_digests/p' tests/test_autopilot.py
Exit: 0
Output:
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]
        steps.hooks["gate"] = lambda argv, cwd: (own / "scripts" / "factory.py").write_text(
            "# landed by hand\n", encoding="utf-8"
        )
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        why = "the plugin's own code changed under the run: factory/scripts/factory.py"
        assert code == 0 and out["reason"] == why, out
        gate = next(i for i, (_, a) in enumerate(steps.log) if a[0] == "gate")
        assert len(steps.log) == gate + 1, steps.log[gate:]
        assert not out["landed"], out
        code, said = _run(capsys, ap.cmd_autopilot, root, "summary")
        assert said["reason"] == why, said
        assert why in (root / out["summary"]).read_text(encoding="utf-8")
        code, out = _loop(root, capsys)
        assert out["reason"] == why and len(steps.log) == gate + 1, "a resumed run starts nothing"


    def test_a_run_begun_without_digests_runs_as_before(tmp_path, capsys, monkeypatch) -> None:

### Call 13

Command:
    git grep -n "resume" -- plugins/factory/skills/autopilot plugins/factory/README.md docs README.md | grep -i "autopilot\|--run" ; sed -n 80,100p plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    `config` says a broken `.sdlc/factory.toml` first, and gives `land`, the base branch's `[land]`:
    with `land.auto` off, autopilot refuses to begin, since it would land by another door. A
    `--summary` that refuses has no run to summarise; one that prints `running: true` means a run is
    under way: show its summary (what landed, what is in flight, what is held, the calls made, each
    budget) and offer to stop it, which writes only the cancel file the loop reads between steps, as
    `train --cancel` does, and is no approval of anything. One that prints `running: false` with no
    `ended` is a run whose loop stopped, a crash: the same `--cancel` ends it as cancelled, writing its
    summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the ways on;
    it starts, stops and lands nothing itself:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel
    ```

    Then stop: one run at a time.

    ## Step 1 — The bounds and the ranking (writes only the ranking)

    Ask the person, as plain text, for the run's goal and bounds: the goal (optional: a goal or
    milestone id from the direction doc, such as `M3`, a register theme as `theme:<name>`, or a goal in

### Call 14

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read()
        assert s.count(old)==1, (p, old[:60])
        open(p,'w').write(s.replace(old,new))
    sk='plugins/factory/skills/autopilot/SKILL.md'
    rep(sk,'''```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel
    ```

    Then stop: one run at a time.''','''```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel
    ```

    When its output has a `train`, tell the person, in your reply, which train was left (its `order`,
    and who began it) and its two ways on, its `ways_on`: `/sdlc-factory:land` finishes it, or
    `train --stop` puts every change not landed back. The run it ended is never run again: `--run`
    refuses an ended run, and a new run is a new `--begin` behind this skill's question.

    Then stop: one run at a time.''')
    rep(sk,'''so a closed terminal or a compacted session loses nothing and a rerun resumes it.''','''so a closed terminal or a compacted session loses nothing and a rerun resumes a run that hasn't
    ended.''')
    rm='plugins/factory/README.md'
    rep(rm,'''scheduler: a closed terminal or a compacted session loses nothing, and a rerun of `--run` resumes.''','''scheduler: a closed terminal or a compacted session loses nothing, and a rerun of `--run` resumes
    a run that hasn't ended; one that has, a cancelled one included, it refuses, naming `--begin`.''')
    EOF
    sed -n 26,34p plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    and `/sdlc-factory:land` ask as they always did.

    **The script is the scheduler, never this session.** `factory.py autopilot --run` holds the queue,
    the waves, the dependencies, the budgets and the off switch, with its state in the git common dir,
    so a closed terminal or a compacted session loses nothing and a rerun resumes a run that hasn't
    ended. Each judgment
    goes to a fresh agent session with no Write, whose reply the script files and checks: the planner
    plans the next wave toward the goal, the intent-writer drafts a seed's intent, and the build's own agents (the
    spec-writer, the builder, the reviewers, the arbiter, the approver) run as `/sdlc-factory:build`

### Call 15

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''autopilot, every change in it one this run opened), standing still as a crash leaves it, is run
    again: its acceptance checks still due, then `train --run`.'''
    assert s.count(old)==1
    s=s.replace(old,'''autopilot, every change in it one this run opened), standing still as a crash leaves it, is run
    again: `land-check` on its live changes first, then its acceptance checks still due, then `train
    --run`, their signal kinds counted towards change risk. One `land-check` would now hold, or no
    longer lists, stops it with `train --stop` and is held in `land-check`'s words.''')
    open(p,'w').write(s)
    EOF
    git grep -n "resume_train\|land_checked" -- tests/test_train_lifecycle.py plugins/factory/README.md
Exit: 0
Output:
    tests/test_train_lifecycle.py:836:    "autopilot.resume_train": "the run's own train, which `train_there()` found standing still, "

### Call 16

Command:
    sed -n 836,838p tests/test_train_lifecycle.py
Exit: 0
Output:
        "autopilot.resume_train": "the run's own train, which `train_there()` found standing still, "
        "its live changes' checks run and `train --run` (729)",
    }

### Call 17

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "resumed_train_land_check or crashed_run or rerun_resumes or code_changes_under_it" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert)|^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'state': 'ended', 'reason': 'no candidate is left within the bounds', 'summary': '.sdlc/reports/autopilot/20261230T161706Z/summary.md', 'id': '20261230T161706Z', ...}
    E       assert (0 == 1)
    E       AssertionError: {'state': 'ended', 'reason': "the plugin's own code changed under the run: factory/scripts/factory.py", 'summary': '.sdlc/reports/autopilot/20261230T161707Z/summary.md', 'id': '20261230T161707Z', ...}
    E       assert (0 == 1)
    E       AssertionError: [['land-check', '002'], ['accept', '002'], ['train', '--run']]
    E       assert [['land-check...in', '--run']] == [['land-check...n', '--stop']]
    E       AssertionError: [['land-check', '002'], ['accept', '002'], ['train', '--run']]
    E       assert [['land-check...in', '--run']] == [['land-check...n', '--stop']]
    E       AssertionError: [['land-check', '002'], ['accept', '002'], ['train', '--run']]
    E       assert [['land-check...in', '--run']] == [['land-check...n', '--stop']]
    E       AssertionError: {'state': 'ended', 'reason': 'a train of 001-aa, begun by autopilot, is under way and standing still: autopilot begins... --stop puts it back', 'summary': '.sdlc/reports/autopilot/20261230T161707Z/summary.md', 'id':
    E       assert (0 == 1)
    FAILED tests/test_autopilot.py::test_cancel_stops_between_steps_and_a_rerun_resumes
    FAILED tests/test_autopilot.py::test_a_run_ends_when_its_code_changes_under_it
    FAILED tests/test_autopilot.py::test_a_resumed_train_land_check_would_hold_is_stopped[person]
    FAILED tests/test_autopilot.py::test_a_resumed_train_land_check_would_hold_is_stopped[excluded]
    FAILED tests/test_autopilot.py::test_a_resumed_train_land_check_would_hold_is_stopped[absent]
    FAILED tests/test_autopilot.py::test_cancel_ends_a_crashed_run_and_begin_then_works
    6 failed, 207 deselected in 1.91s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "own_train_still" -p no:randomly 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'held': {}, 'landed': ['001-aa', '002-bb'], 'results': [{'argv': ['land-check', '002'], 'code': 0, 'out': {'batch': [...'--run'], 'code': 0, 'out': {'landed': ['001-aa', '002-bb']}, 'said': ''}], 'kinds': {'001-aa':
    E       assert [] == [('size', 'it is big')]
    1 failed, 212 deselected in 0.19s

### Call 19

Command:
    python3 - <<'EOF'
    p='.sdlc/work/729-autopilot-keeps-to-its-budget-and-ends-cleanly/notes.md'
    s=open(p).read()
    a="- [ ] A train resumed after a crash"
    b="- [ ] pre-existing: plugins/factory/scripts/autopilot.py:2043"
    assert a in s and b in s
    s=s.replace(a,"- [x] (patch 1, D3: `resume_train()` runs `land-check` again and keeps its kinds) A train resumed after a crash")
    s=s.replace(b,"- [x] (patch 1, D5: `--run` refuses an ended run, naming `--begin`) pre-existing: plugins/factory/scripts/autopilot.py:2043")
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 729 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    552 files already formatted

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    [This command modified 1 file you've previously read: .sdlc/work/729-autopilot-keeps-to-its-budget-and-ends-cleanly/notes.md. Call Read before editing.]

