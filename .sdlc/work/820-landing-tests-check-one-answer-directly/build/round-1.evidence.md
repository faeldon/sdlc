# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 55707008-ba6f-4102-9b5c-b2824adb2b2c
Task: build

### Call 1

Command:
    ls .sdlc/work/820-*/ && cat .sdlc/work/820-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ---
    id: 820
    slug: landing-tests-check-one-answer-directly
    tier: 2
    impact:
    stage: build
    created: 2027-01-01
    opened: 2027-01-01T05:34Z
    updated: 2027-01-01
    idea: [2027-01-01-10, 2027-01-01-11]
    depends_on:
    serves: none
    origin: self
    ---

    # 820 — Landing tests check one answer directly, not with a whole landing

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/.sdlc/work/820-*/ && wc -l *.md && ls build runs && cat intent.md plan.md && git status --short && git log --oneline -3
Exit: 0
Output:
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    ?? ../
    29c46cf3 Retrospective 2027-01-01
    ce538709 Close 811-query-change-records
    c7471277 Query a repo's change records, and see when a test last failed

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly && wc -l tests/test_train_marshal.py tests/test_train_gate.py tests/test_pull_request.py tests/test_train_patch.py tests/test_factory_gate.py tests/in_process.py tests/train_helpers.py tests/train_driver.py && echo $SDLC_CPUS && grep -n "^def \|^async def \|^@pytest.mark.parametrize\|^@pytest.fixture\|^    ids=" tests/test_train_marshal.py
Exit: 0
Output:
    1459:def test_a_fault_naming_three_changes_falls_back(tmp_path, capsys) -> None:
    1481:def test_a_proven_pair_opens_both_rounds_at_once(tmp_path, capsys, monkeypatch) -> None:
    1509:@pytest.mark.parametrize("why", ["cap", "loop", "round"])
    1510:def test_a_pair_that_would_halt_takes_the_serial_path(tmp_path, capsys, monkeypatch, why) -> None:
    1535:def test_a_pair_builds_each_round_on_its_own_stack(tmp_path, capsys) -> None:
    1555:def test_a_pairs_run_plan_joins_its_groups(tmp_path) -> None:
    1579:def test_the_loop_runs_a_pairs_steps_in_one_group(tmp_path, capsys, monkeypatch) -> None:
    1609:def test_independent_faults_are_patched_together_and_gated_once(tmp_path, capsys) -> None:
    1635:def test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again(tmp_path, capsys) -> None:
    1683:def _taking_the_lowers(names: list[str], seen: dict[int, bool] | None = None):
    1698:def _set_aside_now(tmp_path: Path, capsys) -> tuple[Path, list[Path], Path]:
    1714:def test_train_aside_is_refused_unless_the_reading_named_it(tmp_path, capsys, monkeypatch) -> None:
    1744:def test_setting_aside_reads_each_path_literally(tmp_path, capsys) -> None:
    1769:def test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop(
    1798:def test_a_red_tip_after_a_pair_with_none_of_its_lines_takes_todays_path(tmp_path, capsys) -> None:
    1829:def test_a_red_tip_after_a_pair_runs_the_upper_round_again(tmp_path, capsys) -> None:
    1869:def test_a_restack_conflict_after_a_pair_resolves_as_serial(tmp_path, capsys) -> None:
    1896:def _raising(tree: Path, folder: Path, k: int, reading: dict) -> str:
    1907:@pytest.mark.parametrize("way", ["stop", "eject", "put back", "--stop"])
    1908:def test_a_pair_ends_on_every_way_out(tmp_path, capsys, way) -> None:

### Call 4

Command:
    grep -n "def addition_refusal\|def _no_additions\|NO_ADDITION\|def order_refusal\|def marshal_check\|def _fault_refusal\|def _loops\|def _reusable_build\|def reusable_gate\|def _matching_attempt\|def bisect_for\|def land_rest_for\|def _train_build\|def _run_plan\|def _run_group\|PAIRED_FAULTS =" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/train.py:2222:def _train_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    plugins/factory/scripts/train.py:2289:def _reusable_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    plugins/factory/scripts/train.py:2402:def reusable_gate(state: dict, name: str) -> dict | None:
    plugins/factory/scripts/train.py:2443:def _matching_attempt(tree: Path, folder: Path, name: str, stacked: str) -> dict | None:
    plugins/factory/scripts/train.py:2465:def land_rest_for(tree: Path, base: str, found: dict | None) -> tuple[str, dict] | None:
    plugins/factory/scripts/train.py:2533:def bisect_for(tree: Path, state: dict, name: str) -> tuple[str, dict, str] | None:
    plugins/factory/scripts/train.py:2993:PAIRED_FAULTS = 2
    plugins/factory/scripts/train.py:3037:def _loops(state: dict, row: dict | None) -> bool:
    plugins/factory/scripts/train.py:3071:def marshal_check(main: Path, cfg: dict, state: dict, trees: dict[str, Path], call: dict,
    plugins/factory/scripts/train.py:3118:def order_refusal(cfg: dict, state: dict, idents: list[str]) -> str | None:
    plugins/factory/scripts/train.py:3233:def _fault_refusal(state: dict, trees: dict[str, Path], call: dict, name: str,
    plugins/factory/scripts/train.py:3470:NO_ADDITION_AUTOPILOT = "autopilot's train takes no addition"
    plugins/factory/scripts/train.py:3471:NO_ADDITION_BEFORE = "a train begun before 604 takes no addition"
    plugins/factory/scripts/train.py:3474:def _no_additions(state: dict) -> str | None:
    plugins/factory/scripts/train.py:3478:        return NO_ADDITION_AUTOPILOT
    plugins/factory/scripts/train.py:3480:        return NO_ADDITION_BEFORE
    plugins/factory/scripts/train.py:3511:def addition_refusal(main: Path, cfg: dict, state: dict, ready: list[dict], lines: list[dict],
    plugins/factory/scripts/train.py:3931:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    plugins/factory/scripts/train.py:3964:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:

### Call 5

Command:
    sed -n 3465,3580p plugins/factory/scripts/train.py
Exit: 0
Output:
            r, refused = addition_refusal(main, cfg, state, ready, lines, ident)
            if refused is None:
                _join(state, r, call)
                outcome = "joined"
            elif refused[0] == "next":
                _propose_next(state, name, refused[1])
                outcome = f"proposed for the next landing: {refused[1]}"
            else:
                outcome = f"refused: {refused[1]}"
            said.append({"change": name, "outcome": outcome})
        return said


    def _join(state: dict, r: dict, call: dict) -> None:
        """Ready change `r` added on top of the train (R9): `train --begin`'s entry, with no findings
        the person saw, `by: auto` and the call that added it (`joined`), at the end of the order."""
        name = r["change"]
        entry = _member_entry(r, [])
        state["changes"][name] = {**entry, "by": "auto", "joined": {"call": call["k"],
                                                                     "on": call["change"]}}  # fmt: skip

### Call 6

Command:
    grep -n "def change_entry" -A40 plugins/factory/scripts/landing.py | head -60; grep -n "is off on the base branch" plugins/factory/scripts/*.py
Exit: 0
Output:
    2520-        probe=probe,
    2521-        named=named,
    2522-        owners=owners,
    2523-    )
    2524-    if pre is None:
    2525-        signals = [f"preflight couldn't be read: {said.strip()[-300:]}"]
    2526-        kinds = ["unread"]
    2527-    entry = {
    2528-        "change": r["change"], "worktree": r["worktree"], "decision": r["decision"],
    2529-        "impact": read_impact(folder), "signals": signals, "signal_kinds": kinds,
    2530-        "overlaps": r["overlaps"],
    2531-        "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
    2532-        "build": bool(base) and factory.train.build_due(worktree, base),
    2533-    }  # fmt: skip
    2534-    # Only a change with a probe signal carries the key, so an unset probe changes nothing
    2535-    # (365 R2).
    2536-    if "probe" in kinds:
    2537-        entry["probe"] = signals[kinds.index("probe")]
    plugins/factory/scripts/autopilot.py:2717:            "land.auto is off on the base branch: autopilot never lands by another door"
    plugins/factory/scripts/landing.py:2024:        add("auto_off", "land.auto is off on the base branch")

### Call 7

Command:
    sed -n 2010,2030p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if unreviewed is None:
            add("unreviewed", UNREVIEWED_UNKNOWN)
        elif unreviewed:
            add("unreviewed", f"changed since its last review: {', '.join(unreviewed)}")
        # An edit on a put-back change no patch round owns (780, 789), which the landing refuses; one
        # that won't read is said only where `no snapshot` doesn't already ask for the same reason, a
        # round's ask record that won't read, and not where a round's tree won't (789 R8).
        unmade = unmade_edits(worktree, folder, owners)
        if unmade is None and (unreviewed is not None or _asks_read(worktree, folder)):
            add("unreviewed", f"{UNMADE_SAID}: unread, as git or a patch round's records won't read")
        elif unmade:
            add("unreviewed", *unmade_said(worktree, folder, unmade, " before the yes", owners))
        if not cfg["land"]["auto"]:
            add("auto_off", "land.auto is off on the base branch")
        if n := len((pre.get("undone") or {}).get("items") or []):
            add("undone", f"undone notes to dispose of: {n}")
        # Checks that passed on the build as it stands are no signal (308 D3): the train still runs
        # them again as stacked.
        if n := sum(not c["passed"] for c in parts["checks"]):
            add("checks", f"acceptance checks to run: {n}")

### Call 8

Command:
    cat tests/in_process.py | sed -n 1,305p
Exit: 0
Stages: 0 0
Output:
            return code, _json(out), err or out

        def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
            results = []
            for argv, cwd in group:
                code, out, err = _step(factory, sdlc, main, argv, cwd)
                results.append({"argv": argv, "code": code, "said": err, "out": _json(out)})
            return results

        return _run_one, _run_group


    def in_process(monkeypatch, factory, sdlc) -> None:
        """Turn the in-process mode on for one test: the three stand-ins, and the guard that fails a
        script process started from this process (R7)."""
        monkeypatch.setattr(factory, "_sdlc", sdlc_stand_in(factory, sdlc))
        run_one, run_group = step_stand_ins(factory, sdlc)
        monkeypatch.setattr(factory.train, "_run_one", run_one)
        monkeypatch.setattr(factory.train, "_run_group", run_group)
        monkeypatch.setattr(subprocess, "Popen", _Guarded)

### Call 9

Command:
    grep -n "^def \|^class " tests/train_driver.py && sed -n '/^def drive_train/,/^def [a-z_]*(/p' tests/train_driver.py | head -120 && sed -n '/^def meet/,/^def /p' tests/train_driver.py && sed -n '/^def fake_claude/,/^def /p' tests/train_driver.py | head -80
Exit: 0
Stages: 0 0
Output:
        replying nothing (596 R12); `meet`, a rendezvous `meet()` gives, met before any `sleep`.
        Returns a reader of the calls it finished, each with `agent`, `change`, `start`, `end`,
        `prompt`, `markers`, the loops' markers (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held,
        by name (228 R2), and `met`, whether its `meet` was met (`None` with none)."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir(exist_ok=True)
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
        log = tmp_path / "agents.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
        monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

        def calls() -> list[dict]:
            if not log.exists():
                return []
            return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

        return calls

### Call 10

Command:
    sed -n 3900,4000p plugins/factory/scripts/train.py
Exit: 0
Output:
        def stop(reason: str, way_on: str) -> tuple[None, dict]:
            return None, {"next": nxt, "change": name, "cause": reading.get("cause"),
                          "reason": reason, "way_on": way_on, "record": True}  # fmt: skip

        if nxt == "stop":
            return stop(reading.get("reason") or "the train stopped", f"{PUT_BACK}, then {RERUN}")
        if nxt == "reask":
            roles = (reading.get("verdict") or {}).get("reask") or []
            asks = ", ".join(f"factory.py agent {num} --task land-reask --role {r}" for r in roles)
            return stop(
                f"{name}'s landing reply from {', '.join(roles)} still won't read after its mend: "
                "asking afresh is a fresh session of each, a paid run, behind your prompt",
                f"{asks}, then {RERUN}; or {RERUN} to leave {num} out",
            )
        if nxt == "accept":
            # Read again from `checks.md` as it is now, just before the run (R9): a file edited since
            # the reading is never run on the reading's word.
            said, now = reading.get("checks") or {}, _clearance_now(main, reading)
            if not (said.get("clear") and now["clear"]):

### Call 11

Command:
    grep -n "TRAIN_RUN_ENV" plugins/factory/scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/autopilot.py:2321:        if k not in (factory.AUTOPILOT_RUN_ENV, factory.train.TRAIN_RUN_ENV)
    plugins/factory/scripts/factory.py:7860:# The loops' markers this process was started with (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`),
    plugins/factory/scripts/factory.py:7870:    for name in (AUTOPILOT_RUN_ENV, train.TRAIN_RUN_ENV):
    plugins/factory/scripts/factory.py:8031:    This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
    plugins/factory/scripts/factory.py:8047:        AUTOPILOT_RUN_ENV, train.TRAIN_RUN_ENV, *ROUND_ENV, *BISECT_ENV, MACHINE_HELD,
    plugins/factory/scripts/factory.py:13978:    if loop_marker(train.TRAIN_RUN_ENV):
    plugins/factory/scripts/train.py:55:life, tells its children by `TRAIN_RUN_ENV`, ejects only a gate's fault and the marshal's put-back
    plugins/factory/scripts/train.py:812:    nothing, but in the loop's own children (`TRAIN_RUN_ENV`). Each call keeps git's answers for
    plugins/factory/scripts/train.py:838:    if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
    plugins/factory/scripts/train.py:3779:# frees it however the loop ends; its children are told by `TRAIN_RUN_ENV`, as `sdlc.py`'s
    plugins/factory/scripts/train.py:3786:TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"
    plugins/factory/scripts/train.py:3913:    return {**factory.loop_env(), TRAIN_RUN_ENV: lock}

### Call 12

Command:
    sed -n 13965,13995p plugins/factory/scripts/factory.py; sed -n 830,845p plugins/factory/scripts/train.py; grep -n "def train_running" -A12 plugins/factory/scripts/*.py
Exit: 0
Output:
            if begin or eject or stop or run or patch or aside:
                return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
            return factory.emit({"under_way": factory.read_train(main) is not None, "running": True})
        if run:
            return _train_run(main)
        if way and not begin:
            return factory.emit({"refusals": ["--way goes with --begin alone"]}, 1)
    plugins/factory/scripts/train.py:3883:def train_running(root: Path) -> bool:
    plugins/factory/scripts/train.py-3884-    """Whether a `train --run` holds the run lock now: a probe, lets it go at once."""
    plugins/factory/scripts/train.py-3885-    with run_lock(root, probe=True) as held:
    plugins/factory/scripts/train.py-3886-        return not held
    plugins/factory/scripts/train.py-3887-
    plugins/factory/scripts/train.py-3888-
    plugins/factory/scripts/train.py-3889-def _train_cancel(main: Path) -> int:
    plugins/factory/scripts/train.py-3890-    """Ask the running loop to stop after the step in flight (R7): it reads the file between
    plugins/factory/scripts/train.py-3891-    steps, removes it and exits `cancel`, the train still under way."""
    plugins/factory/scripts/train.py-3892-    where = factory._slot_dir(main)
    plugins/factory/scripts/train.py-3893-    if where is None or not train_running(main):
    plugins/factory/scripts/train.py-3894-        return factory.emit({"refusals": ["no train --run is under way: nothing to cancel"]}, 1)
    plugins/factory/scripts/train.py-3895-    (where / TRAIN_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")

### Call 13

Command:
    sed -n 190,360p tests/train_driver.py; grep -n "def _loop\b\|def _loop(" -A15 tests/train_helpers.py
Exit: 0
Output:
    # `exit:` line, its result an error with `Exit code <n>` when that exit isn't 0.
    def bash_calls(reply, tag):
        cmd, n = None, 0
        for line in reply.splitlines():
    328:def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    329-    """`train --run` in process, its own steps each a subprocess: exit, JSON, progress lines."""
    330-    capsys.readouterr()
    331-    code = factory.train.cmd_train(root, run=True)
    332-    said = capsys.readouterr()
    333-    return code, json.loads(said.out), said.err
    334-
    335-
    336-def _stubbed_loop(
    337-    tmp_path: Path, capsys, monkeypatch, reading: dict, result: dict | None = None
    338-) -> tuple[int, dict, list]:
    339-    """`train --run` over a train that names `reading` once and `done` after, its steps' commands
    340-    answering `result` (exit 0 and no JSON when None), with no process started: the loop's own
    341-    stops, apart from the commands they follow. Returns its exit, its JSON and the groups run."""
    342-    readings = iter([reading, {"next": "done"}])
    343-    ran: list = []

### Call 14

Command:
    grep -n "def loop_marker" -A22 plugins/factory/scripts/factory.py
Exit: 0
Output:
    7878-
    7879-
    7880-def loop_env() -> dict[str, str]:
    7881-    """The environment for a loop's own `factory.py` child: this one with the markers this process
    7882-    was started with put back, to which the loop adds its own."""
    7883-    return {**os.environ, **LOOP_MARKERS}
    7884-
    7885-
    7886-def autopilot_running(root: Path) -> bool:
    7887-    """Whether this process is one of a live `autopilot --run`'s children in this repo: the env
    7888-    names this repo's lock file, and another descriptor holds that lock now. A lock file that
    7889-    isn't there, or an env naming any other path, is never a run."""
    7890-    said, where = loop_marker(AUTOPILOT_RUN_ENV), _slot_dir(root)
    7891-    if not said or where is None:
    7892-        return False
    7893-    lock = where / run_records.AUTOPILOT_RUN_LOCK
    7894-    try:
    7895-        if Path(said).resolve() != lock.resolve():
    7896-            return False
    7897-        fd = os.open(lock, os.O_RDWR)

### Call 15

Command:
    grep -n "def test_autopilot_s_train_never_opens_a_round" -A40 tests/test_train_patch.py; sed -n 1,80p tests/test_train_patch.py | grep -n "import\|from\|_ruling\|^    _"
Exit: 0
Stages: 0 0
Output:
    24:    _folder,
    27:from train_driver import drive_train, fake_claude, verdict
    28:from train_helpers import (
    33:    _adding,
    34:    _begin,
    35:    _claiming,
    36:    _closes,
    37:    _fixing,
    38:    _git,
    39:    _keeping,
    40:    _keeping_all,
    41:    _loop,
    42:    _ready,
    43:    _red_middle,
    44:    _repo,
    45:    _run,
    46:    _saying_more,
    47:    _state_file,
    48:    _three,
    49:    _undoing,

### Call 16

Command:
    sed -n 2990,3140p plugins/factory/scripts/train.py
Exit: 0
Output:
        change may have a train patch round running, or done but not yet amended in."""
        names, why = _order_names(state, idents)
        if why:
            return why
        live = train_live(state)
        if twice := sorted({n for n in names if names.count(n) > 1}):
            return f"ORDER names {', '.join(twice)} twice"
        if out := [n for n in names if n not in live]:
            return f"ORDER names {', '.join(out)}, which isn't live"
        if left := [n for n in live if n not in names]:
            return f"ORDER leaves out {', '.join(left)}, which is live"
        for i, name in enumerate(names):
            for dep in state["changes"][name].get("depends_on") or []:
                if later := next((n for n in names[i + 1 :] if factory.names_change(n, dep)), None):
                    return f"ORDER puts {name} before {later}, which it depends on"
        limit = cfg["land"].get("batch", factory.DEFAULTS["land"]["batch"])
        if len(names) > limit:
            return f"ORDER holds {len(names)} changes, past [land] batch = {limit}"
        for name in live:
            tree = Path(state["changes"][name]["worktree"])

### Call 17

Command:
    sed -n 3180,3290p plugins/factory/scripts/train.py; grep -n "^MARSHAL_ANSWERS" -A8 plugins/factory/scripts/train.py
Exit: 0
Output:
        own = {n: _whole_lines(_own_reds(trees, n, red)) if red else set() for n in names}
        proofs: dict[str, list[str]] = {}
        for said in evidence:
            line = said.strip()
            if len(line) < EVIDENCE_MIN:
                return {}, (f"EVIDENCE {line!r} is shorter than {EVIDENCE_MIN} characters: quote a "
                            "whole line")  # fmt: skip
            if line not in tail:
                where = _red_said(red) if red else "?"
                return {}, f"EVIDENCE {line!r} isn't a whole line of the red output of {where}"
            hits = [n for n in names if line in own[n] or _names_path(line, only[n])]
    2987:MARSHAL_ANSWERS = {
    2988-    "plan": ("ORDER", "CONTINUE"),
    2989-    "fault": ("FAULT", "CONTINUE"),
    2990-}
    2991-RULING_ANSWERS = ("CONTINUE", "PUT BACK", "STOP", "ORDER")
    2992-# The most changes one `FAULT` may lay a red tip on (614 R1): two, whose rounds run at once.
    2993-PAIRED_FAULTS = 2
    2994-
    2995-

### Call 18

Command:
    grep -n "_take_adds(" -B12 plugins/factory/scripts/train.py | sed -n 1,60p; grep -n "def _begin" -A8 tests/train_helpers.py; grep -n '"batch"' plugins/factory/scripts/factory.py | head -3
Exit: 0
Stages: 0 0
Output:
    3536-    if len(kept) >= limit:
    3537-        return r, ("refused", f"past [land] batch = {limit}")
    3538-    entry = factory.landing.change_entry(r, cfg, probe=False)
    3539-    if said := [*entry["excluded"], *entry["signals"]]:
    3540-        return r, ("next", "; ".join(said))
    3541-    return r, None
    3542-
    3543-
    3544:def _take_adds(main: Path, cfg: dict, state: dict, call: dict, adds: list) -> list[dict]:
    172:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    173-    """Begin a train over `idents`, or over every ready change, by the person once the question
    174-    is asked (`ask_first()`), as the land skill does."""
    175-    names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
    176-    if by == "person":
    177-        ask_first(factory, root, capsys, names)
    178-    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    179-    assert code == 0 and out["state"] == "begun", out
    180-    return out
    340:    "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},
    1285:            key in ("batch", "moves", "behind")

### Call 19

Command:
    sed -n 28,60p tests/test_train_patch.py
Exit: 0
Output:
        _keeping_all,
        _loop,
        _ready,
        _red_middle,
        _repo,
        _run,
        _saying_more,
        _state_file,
        _three,
        _undoing,
        factory,
        sdlc,
    )

    # A fixture of the family's, found by its name.
    ejecting = train_helpers.ejecting

    # A train begun by the person or a batch is refused in an agent's session (688), and a builder
    # may run this suite in one: each test here runs as the person unless it sets the marker.
    pytestmark = pytest.mark.usefixtures("as_the_person")

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train_marshal.py")
    s = p.read_text()
    start = s.index("@needs_uv\ndef test_with_land_auto_off_nothing_joins(")
    end = s.index("@needs_uv\ndef test_a_stop_takes_no_addition(")
    new = '''@needs_uv
    def test_addition_refusal_answers_each_kind_of_addition(tmp_path, capsys) -> None:
        """604 R4-R7: `addition_refusal()` on one train's state, one input changed at a time: a train
        autopilot began, or one begun before 604 (no `ready_at_begin`), takes no addition; one whose
        `depends_on:` names a change neither in the train nor closed on the base branch, or one past
        `[land] batch`, is refused; with `[land] auto` off it is proposed for the next landing, its
        reason the `auto_off` signal; and one depending on a live change of the train joins."""
        root, trees, names = _of_two(tmp_path, capsys)
        state = factory.read_train(root)
        cfg = factory.load_config(root)[0]

        def answer(on: str, state: dict = state, cfg: dict = cfg) -> tuple:
            _depends(trees[2], on)
            ready = factory.parking.ready(root)
            r, said = factory.train.addition_refusal(root, cfg, state, ready, [], "003")
            return (r and (r["change"], r["depends_on"])), said

        joins = (names[2], ["001"])
        assert answer("001") == (joins, None)
        autopilot = {**state, "by": "autopilot"}
        assert answer("001", autopilot) == (None, ("refused", factory.train.NO_ADDITION_AUTOPILOT))
        before = {k: v for k, v in state.items() if k != "ready_at_begin"}
        assert answer("001", before) == (None, ("refused", factory.train.NO_ADDITION_BEFORE))
        why = f"{names[2]} depends on 004, which is neither in this train nor closed on main"
        assert answer("004") == ((names[2], ["004"]), ("refused", why))
        two = {**cfg, "land": {**cfg["land"], "batch": 2}}
        assert answer("001", cfg=two) == (joins, ("refused", "past [land] batch = 2"))
        off = {**cfg, "land": {**cfg["land"], "auto": False}}
        assert answer("001", cfg=off) == (joins, ("next", "land.auto is off on the base branch"))


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    grep -n "_depends\|_keeping\b\|_keeping,\|_closes\|fake_claude\|_loop(" tests/test_train_marshal.py | head -30
Exit: 0
Stages: 0 0
Output:
    204:    calls = fake_claude(tmp_path, monkeypatch)
    207:    code, out, _ = _loop(root, capsys)
    394:    _depends(trees[2], "001")
    409:    calls = fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": "RULING: CONTINUE\n"}})
    567:    calls = fake_claude(tmp_path, monkeypatch, {"marshal": {"exit": 1}})
    569:    code, out, _ = _loop(root, capsys)
    938:    calls = fake_claude(tmp_path, monkeypatch, {
    942:    code, out, _ = _loop(root, capsys)
    947:    code, out, _ = _loop(root, capsys)
    1011:    body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    1036:    fake_claude(tmp_path, monkeypatch)
    1037:    code, out, err = _loop(root, capsys)
    1115:    fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": _ruling_adding("003")}})
    1116:    code, out, err = _loop(root, capsys)
    1140:        _depends(trees[2], on)
    1261:    _depends(later, "001")
    1513:    calls = fake_claude(tmp_path, monkeypatch, {
    1519:    code, out, err = _loop(root, capsys)
    1550:        assert "Patched (patch-1): " in _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    1599:    message = _git(root, "log", "-1", "--format=%B", _closes(root)[names[2]])

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train_marshal.py")
    s = p.read_text()
    start = s.index("@needs_uv\n@pytest.mark.real_processes\ndef test_the_loop_runs_a_pairs_steps_in_one_group(")
    end = s.index("@needs_uv\ndef test_independent_faults_are_patched_together_and_gated_once(")
    new = '''@needs_uv
    @pytest.mark.real_processes
    def test_a_pairs_build_group_starts_both_builders_together(tmp_path, capsys, monkeypatch) -> None:
        """614 R5: the reading that names `patch-build` over two proven faults plans one group, and
        the loop's real `_run_group()` starts the two builders' sessions together, each in its own
        worktree. Its pool fits both, whatever this machine's cores (355). The train is driven to that
        reading in process; only the group runs real children."""
        root, trees = _two_faults(tmp_path)
        (root / ".sdlc" / "factory.toml").write_text("[machine]\\nslots = 24\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "machine.slots = 24")
        names = [t.name for t in trees]
        for tree in (trees[0], trees[2]):
            (_folder(tree) / "runs").mkdir(exist_ok=True)
            (_folder(tree) / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
        reply = "Removed it.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"
        both = meet(tmp_path / "met", 2)
        calls = fake_claude(tmp_path, monkeypatch, {
            f"{names[0]}:builder": {"run": ["rm", "-f", "bad-a.txt"], "reply": reply, "meet": both},
            f"{names[2]}:builder": {"run": ["rm", "-f", "bad-b.txt"], "reply": reply, "meet": both},
        })  # fmt: skip
        with monkeypatch.context() as m:
            in_process.in_process(m, factory, sdlc)
            _begin(root, capsys, "person")
            reading = drive_train(factory, root, capsys, marshal=_ruling(fault=FAULT_PAIR),
                                  until=lambda r: r["next"] == "patch-build")[-1]  # fmt: skip
        assert (reading["change"], reading["with"]["change"]) == (names[0], names[2]), reading
        [group], stopped = factory.train._run_plan(root, reading)
        assert stopped is None, stopped
        ran = factory.train._run_group(root, group)
        assert [r["code"] for r in ran] == [0, 0], ran
        builders = [c for c in calls() if c["agent"] == "builder"]
        assert sorted(c["change"] for c in builders) == [names[0], names[2]], builders
        assert all(c["met"] for c in builders), ("together", builders)


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    p = Path("tests/in_process.py")
    s = p.read_text()
    s = s.replace("test_train_marshal.py::test_the_loop_runs_a_pairs_steps_in_one_group", "test_train_marshal.py::test_a_pairs_build_group_starts_both_builders_together")
    p.write_text(s)
    EOF
    grep -rn "test_the_loop_runs_a_pairs_steps_in_one_group\|test_a_fault_naming_three\|test_a_plan_that_breaks_a_dep\|test_with_land_auto_off\|test_an_addition_whose_dep\|test_an_addition_past_the_batch\|test_autopilots_train_takes_no" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/820-landing-tests-check-one-answer-directly" | head
Exit: 0
Stages: 1 1 0
Output:
    (eval):51: no matches found: --include=*.py

### Call 22

Command:
    git grep -n "test_the_loop_runs_a_pairs_steps_in_one_group\|test_a_fault_naming_three\|test_a_plan_that_breaks_a_dep\|test_with_land_auto_off\|test_an_addition_whose_dep\|test_an_addition_past_the_batch\|test_autopilots_train_takes_no" -- ':!.sdlc/work/820-landing-tests-check-one-answer-directly' ; git diff --stat
Exit: 0
Output:
    .sdlc/retros/2027-01-01.md:682:| tests.test_train_marshal::test_the_loop_runs_a_pairs_steps_in_one_group |  | 0 | — | — | — |
     tests/in_process.py         |   2 +-
     tests/test_train_marshal.py | 397 ++++++++++++++++++--------------------------
     tests/test_train_patch.py   |  15 +-
     3 files changed, 174 insertions(+), 240 deletions(-)

### Call 23

Command:
    uv run --group dev ruff check tests/test_train_marshal.py tests/test_train_patch.py tests/in_process.py && uv run --group dev ruff format --check tests/test_train_marshal.py tests/test_train_patch.py; time uv run --group dev pytest -q -p no:randomly tests/test_train_marshal.py -k "test_addition_refusal_answers_each_kind_of_addition or test_a_plan_past_the_batch_limit_is_refused or test_a_plan_that_adds_or_drops_a_change_is_refused or test_marshal_check_refuses_a_fault_past_the_pair or test_fault_evidence_is_a_whole_line_of_its_length or test_a_fault_quoting_a_line_not_in_the_red_still_bisects or test_a_fault_on_a_path_another_live_change_edits_still_bisects or test_a_repeated_patcher_and_broken_pair_calls_the_marshal or test_with_no_marshal_reply_the_train_lands_as_today or test_a_train_from_before_the_marshal_lands_as_before or test_autopilots_train_meets_the_marshals_checks or test_a_pairs_build_group_starts_both_builders_together" 2>&1 | tail -30
Exit: 0
Stages: 0
Output:
    626 |     ], a)  # fmt: skip
        |

    E501 Line too long (101 > 100)
       --> tests/test_train_marshal.py:625:101
        |
    623 |     _crafted(root, [
    624 |         {"key": "gate 002-bb/build/land-1.gate.md attempt 1", "cause": "gate", "hit": b, "after": a},
    625 |         {"key": "gate 001-aa/build/land-1.gate.md attempt 2", "cause": "gate", "hit": a, "after": b},
        |                                                                                                     ^
    626 |     ], a)  # fmt: skip
    627 |     review, arbitrate = _keeping_once(b)
        |

    Found 3 errors.
    [*] 1 fixable with `--fix`.
    ............                                                             [100%]
    12 passed, 46 deselected in 44.10s
    uv run --group dev pytest -q -p no:randomly tests/test_train_marshal.py -k  2  22.57s user 18.16s system 91% cpu 44.660 total
    tail -30  0.00s user 0.00s system 0% cpu 44.659 total

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train_marshal.py")
    s = p.read_text()
    s = s.replace("    _keeping,\n    _keeping_once,", "    _keeping_once,")
    old = '''    _crafted(root, [
            {"key": "gate 002-bb/build/land-1.gate.md attempt 1", "cause": "gate", "hit": b, "after": a},
            {"key": "gate 001-aa/build/land-1.gate.md attempt 2", "cause": "gate", "hit": a, "after": b},
        ], a)  # fmt: skip
    '''
    new = '''    _crafted(root, [
            {"key": "gate 002-bb/build/land-1.gate.md attempt 1", "cause": "gate", "hit": b,
             "after": a},
            {"key": "gate 001-aa/build/land-1.gate.md attempt 2", "cause": "gate", "hit": a,
             "after": b},
        ], a)  # fmt: skip
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests/ && uv run --group dev ruff format --check tests/; git status --short
Exit: 0
Output:
    All checks passed!
    245 files already formatted
     M tests/in_process.py
     M tests/test_train_marshal.py
     M tests/test_train_patch.py
    ?? .sdlc/work/
    [This command modified 1 file you've previously read: tests/test_train_marshal.py. Call Read before editing.]

### Call 25

Command:
    grep -n "^def \|^@pytest.mark.parametrize\|^@pytest.fixture\|^    ids=\|^@needs_uv\|^@pytest.mark.usefixtures\|^from\|^import" tests/test_train_gate.py
Exit: 0
Output:
    1852:def test_bisect_for_names_the_tip_red_only_when_every_condition_holds(tmp_path, _commands) -> None:
    1878:def test_bisect_remote_alone_bisects_nothing(tmp_path, _commands) -> None:
    1890:def test_without_bisect_check_every_prefix_runs_check(tmp_path, _commands) -> None:
    1904:def test_a_bisect_pass_is_no_tip_gate_line() -> None:
    1918:def test_train_run_says_a_gate_was_reused(tmp_path, capsys, monkeypatch) -> None:
    1940:def _fresh_before_begin(root: Path, tree: Path) -> None:
    1947:@needs_uv
    1948:@pytest.mark.parametrize("moved", [False, True], ids=["still", "rebased"])
    1949:def test_a_train_of_one_is_gated_at_its_tip(tmp_path, capsys, moved) -> None:
    1969:@needs_uv
    1970:@pytest.mark.usefixtures("ejecting")
    1971:def test_a_train_of_one_whose_commit_fails_the_check_is_ejected(
    2005:@needs_uv
    2006:def test_a_green_train_of_one_records_its_tip_gate(tmp_path, capsys, monkeypatch) -> None:
    2025:@needs_uv
    2026:def test_a_landing_with_no_check_says_it_ran_no_gate(tmp_path, capsys, monkeypatch) -> None:
    2043:def test_the_loop_reports_released_holds(tmp_path, capsys, monkeypatch) -> None:
    2071:def test_the_loop_names_each_bug_its_closes_couldn_t_read(tmp_path, capsys, monkeypatch) -> None:
    2095:def test_the_land_skill_reports_each_bug_close_couldn_t_read() -> None:
    2111:def _counted_readings(monkeypatch, calls: list) -> list[tuple[int, int]]:

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train_gate.py")
    s = p.read_text()
    def cut(start, end):
        global s
        a = s.index(start); b = s.index(end, a)
        s = s[:a] + s[b:]
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:80]
        s = s.replace(old, new)
    # R13
    cut("@needs_uv\n@pytest.mark.usefixtures(\"ejecting\")\ndef test_a_kept_landing_change_ejects_only_its_change(",
        "@needs_uv\n@pytest.mark.usefixtures(\"ejecting\")\ndef test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh(")
    rep('''    """A change ejected by its landing review, fixed and brought up to date with the base by hand,
        then landed again: already in place, its stack moves nothing, and the new landing opens a
        round of its own, never judged by the ejected round's kept change. Two changes, the second
        ejected, are enough (416)."""
        root, trees = _three(tmp_path, check="true", n=2)
        _begin(root, capsys)

        review, arbitrate = _keeping(trees[1].name)

        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
        assert [e["change"] for e in first["ejected"]] == [trees[1].name], first
    ''', '''    """R8: a landing review that keeps a change in change 2 ejects change 2 alone, on its old
        base, and 1 lands. Then change 2, fixed and brought up to date with the base by hand, is
        landed again: already in place, its stack moves nothing, and the new landing opens a round of
        its own, never judged by the ejected round's kept change. Two changes, the second ejected, are
        enough (416)."""
        root, trees = _three(tmp_path, check="true", n=2)
        base = _git(root, "rev-parse", "main")
        _begin(root, capsys)

        review, arbitrate = _keeping(trees[1].name)

        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
        assert [e["change"] for e in first["ejected"]] == [trees[1].name], first
        assert first["landed"] == [trees[0].name], first
        assert "kept 1 change" in first["ejected"][0]["reason"], first["ejected"]
        assert _git(trees[1], "rev-parse", "HEAD^") == base, "its old base"
        assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 1
    ''')
    rep('''    with the check's record named; 1 lands. (A change after the ejected one re-stacks and lands:
        `test_a_kept_landing_change_ejects_only_its_change`, 310.)"""''',
    '''    with the check's record named; 1 lands. 511 R5: the check is written with `git merge-base
        HEAD main`, which as stacked lies below change 1. (A change after the ejected one re-stacks
        and lands: `tests/test_train_loop.py::test_train_run_stops_at_a_kept_change_and_resumes`.)"""''')
    rep('''        "# Checks\\n\\n> Acceptance checks.\\n\\n## No aa.txt\\n\\n```sh\\ntest ! -f aa.txt\\n```\\n",
            encoding="utf-8",
        )''', '''        "# Checks\\n\\n> Acceptance checks.\\n\\n## Leaves aa.txt alone\\n\\n```sh\\n"
            'git diff --quiet "$(git merge-base HEAD main)" HEAD -- aa.txt\\n```\\n',
            encoding="utf-8",
        )''')
    rep('''    2's ejection alone; 1 lands. (A change after the ejected one re-stacks and lands:
        `test_a_kept_landing_change_ejects_only_its_change`, 416.)"""''',
    '''    2's ejection alone; 1 lands. (A change after the ejected one re-stacks and lands:
        `tests/test_train_loop.py::test_train_run_stops_at_a_kept_change_and_resumes`.)"""''')
    # R10 merge-base test
    cut("@needs_uv\ndef test_a_check_on_merge_base_fails_as_stacked(",
        "@needs_uv\ndef test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change(")
    # R10 leave it out
    rep('''@needs_uv
    @pytest.mark.parametrize("then", ["run it again", "leave it out"])
    def test_a_stacked_check_out_of_time_pauses_the_train(tmp_path, capsys, monkeypatch, then) -> None:
        """529 R11, R12: change 2's check passes alone and runs out of time once stacked: the loop
        stops with cause `review`, ejecting nothing, and says it ran out of time, which check, its
        limit and the record, never that it failed or to ship it by hand; its way on is that rerun
        first, then leaving it out. A rerun that passes lands both with no ejection; the landing
        rerun instead leaves change 2 out, as any review stop does."""''',
    '''@needs_uv
    def test_a_stacked_check_out_of_time_pauses_the_train(tmp_path, capsys, monkeypatch) -> None:
        """529 R11, R12: change 2's check passes alone and runs out of time once stacked: the loop
        stops with cause `review`, ejecting nothing, and says it ran out of time, which check, its
        limit and the record, never that it failed or to ship it by hand; its way on is that rerun
        first, then leaving it out. A rerun that passes lands both with no ejection. (Leaving it out
        is any review stop's eject: `tests/test_train_loop.py::
        test_train_run_stops_at_a_kept_change_and_resumes`.)"""''')
    rep('''    if then == "run it again":
            warm.write_text("", encoding="utf-8")
            code, ran = _run(capsys, factory.cmd_accept, trees[1], "002")
            assert (code, ran["verdict"], ran["timed_out"]) == (0, "PASS", False), ran
            code, out, _ = _loop(root, capsys)
            assert (code, out.get("done")) == (0, True) and not out["ejected"], out
            assert out["landed"] == [t.name for t in trees], out
            return
        code, ejected = _run(capsys, factory.train.cmd_train, root, eject=two)
        assert code == 0 and ejected["cause"] == "review", ejected
        code, out, _ = _loop(root, capsys)
        assert (code, out["landed"]) == (0, [trees[0].name]), out
        assert [(e["change"], e["reason"]) for e in out["ejected"]] == [(two, why)], out
    ''', '''    warm.write_text("", encoding="utf-8")
        code, ran = _run(capsys, factory.cmd_accept, trees[1], "002")
        assert (code, ran["verdict"], ran["timed_out"]) == (0, "PASS", False), ran
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True) and not out["ejected"], out
        assert out["landed"] == [t.name for t in trees], out
    ''')
    p.write_text(s)
    EOF
    git grep -n "test_train_run_stops_at_a_kept_change_and_resumes" tests/test_train_loop.py | head -2
Exit: 0
Stages: 0 0
Output:
    tests/test_train_loop.py:418:def test_train_run_stops_at_a_kept_change_and_resumes(tmp_path, capsys, monkeypatch) -> None:

### Call 27

Command:
    sed -n 2215,2560p plugins/factory/scripts/train.py
Exit: 0
Output:
        red (`_tip_red()`), and its record is still there; None otherwise, which runs `check`, or,
        where the pull requests' named checks are the gate (`landing.pr_gated()`, 708 R4), `pr_rest`."""
        if factory.landing.pr_gated(tree, state):
            return None
        live = _gating(state)
        if name not in live or name == live[-1]:
            return None
        red = _tip_red(state)
        where = state["changes"][live[-1]].get("worktree")
        if red is None or not where:
            return None
        tip = Path(where)
        record = (tip / factory.work_rel(tip) / red["file"]).absolute()
        if not record.is_file():
            return None
        command = factory._base_command(tree, state["base"], "bisect_check")
        if command is None:
            return None
        told = (str(record), str(red["attempt"]))
        return command, dict(zip(factory.BISECT_ENV, told, strict=True)), _red_said(red)

### Call 28

Command:
    grep -n "_train_build(\|_reusable_build(\|def _read_builds\|trees = {\|trees: dict\[str, Path\] = " plugins/factory/scripts/train.py | head -20; grep -n "_reusable_build\|_train_build\|reusable_gate(\|land_rest_for\|bisect_for(" tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_train_gate.py:1112:    assert factory.train.reusable_gate(state, tree.name) is None
    tests/test_train_gate.py:1130:    found = factory.train.reusable_gate(state, tree.name)
    tests/test_train_gate.py:1136:        assert factory.train.reusable_gate(changed, tree.name) is None, key
    tests/test_train_gate.py:1139:    assert factory.train.reusable_gate(state, tree.name) is None, "runs/land-resolved"
    tests/test_train_gate.py:1215:    assert factory.train.reusable_gate(state, bb.name) is None
    tests/test_train_gate.py:1760:    assert factory.train.bisect_for(tmp_path, state, "b") is None, "a tip runs check"
    tests/test_train_gate.py:1791:    command, env, said = factory.train.bisect_for(tmp_path, state, "a")
    tests/test_train_gate.py:1818:    """564 R3, R4: `bisect_for()` gives the base branch's `bisect_check`, the absolute path of the
    tests/test_train_gate.py:1825:    assert factory.train.bisect_for(tmp_path, state, "a") is None, "the key unset"
    tests/test_train_gate.py:1827:    command, env, said = factory.train.bisect_for(tmp_path, state, "b")
    tests/test_train_gate.py:1832:    assert factory.train.bisect_for(tmp_path, state, "c") is None, "never at the tip"
    tests/test_train_gate.py:1834:    assert factory.train.bisect_for(tmp_path, state, "a") is not None, "a bisect isn't the red"
    tests/test_train_gate.py:1836:    assert factory.train.bisect_for(tmp_path, state, "a") is None, "a green tip"
    tests/test_train_gate.py:1839:    assert factory.train.bisect_for(tmp_path, state, "a") is None, "its record gone"
    tests/test_train_gate.py:1845:    prefix below a red tip is no bisect (`bisect_for()` None), so its gate runs `check`."""
    tests/test_train_gate.py:1849:    assert factory.train.bisect_for(tmp_path, state, "a") is None
    tests/test_train_gate.py:1851:    assert factory.train.bisect_for(tmp_path, state, "a")[0] == "narrow", "the local command"
    tests/test_train_lifecycle.py:876:    "train._train_build": "whether the live changes' tip is built",
    tests/test_train_lifecycle.py:877:    "train._reusable_build": "the earlier build the live changes' tip may stand on",
    tests/test_train.py:747:    for steps in (factory.train._train_gate, factory.train._train_build):

### Call 29

Command:
    grep -n "def _train_stop\|def _stop_train\|if stop:" -A25 plugins/factory/scripts/train.py | head -60; grep -n "def _sensitive" -A10 plugins/factory/scripts/factory.py
Exit: 0
Output:
    2926-        )
    2927-        if why:
    2928-            problems.append(f"couldn't put {name} back: {why}")
    2929-            continue
    2930-        if problem := _carry_fix(tree, folder, _fix_of(state, name)):
    2931-            problems.append(f"{name}: {problem}")
    2932-        if mine.get("pre"):
    2933-            factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
    2934-            if problem := _record_ejection(folder, "stop", state.get("began")):
    1735:def _sensitive(root: Path, base: str) -> list[str]:
    1736-    return _review_list(root, base, "sensitive")
    1737-
    1738-
    1739-def _irreversible(root: Path, base: str) -> list[str]:
    1740-    return _review_list(root, base, "irreversible")
    1741-
    1742-
    1743-def _base_command(root: Path, base: str, key: str) -> str | None:
    1744-    """`[commands] <key>` as the base branch holds it (`check`, `build`, `build_when`), never this
    1745-    checkout's: a change can't edit the gate it is judged by. None when the base branch names

### Call 30

Command:
    grep -n "def _git_z" -A22 plugins/factory/scripts/factory.py; grep -n "def _git_call" -A30 plugins/factory/scripts/factory.py | head -45
Exit: 0
Stages: 0 0
Output:
    851-    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    852-    key = (str(root), kind, args)
    853-    if cls == "keep" and memo is not None and key in memo:
    854-        return memo[key]
    855-    if cls == "write":
    856-        _git_forget()
    857-    try:
    858-        if kind == "z":
    859-            # Bytes, decoded with no newline translation, so a `\r` in a path stays (753).
    860-            done = subprocess.run(
    861-                ["git", "-C", str(root), *args], stdout=subprocess.PIPE,
    862-                stderr=subprocess.DEVNULL, env=git_env(),
    863-            )  # fmt: skip
    864-            answer = (done.returncode, done.stdout.decode("utf-8"))
    865-        else:
    866-            done = subprocess.run(
    867-                ["git", "-C", str(root), *args], stdout=subprocess.PIPE,
    868-                stderr=subprocess.DEVNULL, encoding="utf-8", env=git_env(),
    869-            )  # fmt: skip
    870-            answer = (done.returncode, done.stdout)

### Call 31

Command:
    sed -n '/^def test_bisect_check_is_read_from_the_base_branch_alone/,/^def _remote_record/p' tests/test_train_gate.py; sed -n '/^def _gate_entry/,/^def test_bisect_remote_alone_bisects_nothing/p' tests/test_train_gate.py
Exit: 0
Output:
        state = _bisect_state(["a", "b", "c"], gates, c={"worktree": str(tip)})
        assert factory.train.bisect_for(tmp_path, state, "a") is None, "the key unset"
        _commands["bisect_check"] = "narrow"
        command, env, said = factory.train.bisect_for(tmp_path, state, "b")
        record = tip / ".sdlc" / "work" / "c" / "build" / "land-1.gate.md"
        assert command == "narrow" and said == "c/build/land-1.gate.md attempt 3"
        assert env == {"SDLC_RED_GATE": str(record.absolute()), "SDLC_RED_ATTEMPT": "3"}
        assert Path(env["SDLC_RED_GATE"]).is_absolute()
        assert factory.train.bisect_for(tmp_path, state, "c") is None, "never at the tip"
        gates.append(_gate_entry("c", "PASS", 4, **_bisected("c", 3)))
        assert factory.train.bisect_for(tmp_path, state, "a") is not None, "a bisect isn't the red"
        gates.append(_gate_entry("c", "PASS", 5))
        assert factory.train.bisect_for(tmp_path, state, "a") is None, "a green tip"
        gates.pop()
        record.unlink()
        assert factory.train.bisect_for(tmp_path, state, "a") is None, "its record gone"


    @pytest.mark.portable
    def test_bisect_remote_alone_bisects_nothing(tmp_path, _commands) -> None:

### Call 32

Command:
    sed -n 1743,1790p plugins/factory/scripts/factory.py; grep -n "_BASE_FILES" plugins/factory/scripts/factory.py | head; grep -n "def pr_gated" -A15 plugins/factory/scripts/landing.py
Exit: 0
Output:
    1167:    no base branch or its commit has no such file: read once a commit a process (`_BASE_FILES`),
    1176:    if key is not None and key in _BASE_FILES:
    1177:        return _BASE_FILES[key]
    1180:        _BASE_FILES[key] = text
    1484:def pr_gated(root: Path, state: dict | None = None) -> bool:
    1485-    """Whether a landing's gate is its pull requests' named checks (708 R2): `gate_checks()` names
    1486-    some."""
    1487-    return bool(gate_checks(root, state))
    1488-
    1489-
    1490-def gate_checks(root: Path, state: dict | None = None) -> list[str]:
    1491-    """The checks a landing's pull requests are gated by (708 R2), or []: the base branch's
    1492-    committed config says `[git] land = "pr"` and names a `pr_checks` list of check names, and
    1493-    the train, `state`, wasn't begun `--way direct`. Read at the branch on every call, as
    1494-    `through_pr()` reads it, never stored in the train's state, so a change can't set its own
    1495-    gate; a config that won't parse names none, and `pr_refusals()` refuses it."""
    1496-    if (state or {}).get("way") == "direct":
    1497-        return []
    1498-    base = (state or {}).get("base") or factory._base(root)
    1499-    text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None

### Call 33

Command:
    grep -n "def test_land_remote_is_read_from_the_base_branch_alone" -B4 -A40 tests/test_factory_gate.py; grep -n "def _in_a_train" -A40 tests/test_factory_gate.py | head -60
Exit: 0
Stages: 0 0
Output:
    891-
    892-@pytest.mark.parametrize(
    893-    "case", ["round", "full round", "land build", "land_rest", "bisect", "leak", "check", "hand"]
    894-)
    895-def test_land_remote_runs_only_where_a_landing_runs_check(tmp_path, capfd, monkeypatch, case):
    896-    """572 R6: `land_remote` never runs in a build round (with `round_check` or without), under
    897-    `gate --land --build`, at a landing that runs `land_rest`, at a bisected prefix, at a
    898-    leak-red gate, under `factory.py check` or under `sdlc.py gate`."""
    899-    capsys = capfd  # `check` and `sdlc.py gate` write through the fd; `_run` reads either
    900-    root = _change(tmp_path)
    901-    ran = tmp_path / "remote-ran"
    902-    extra = 'round_check = "echo round-ran"\n' if case == "round" else ""
    903-    extra += 'build = "echo build-ran"\n' if case == "land build" else ""
    904-    _land_remote_config(root, _marker(ran), extra=extra)
    905-    if case in ("land_rest", "bisect", "leak"):
    906-        _in_a_train(monkeypatch, rest="echo rest-ran" if case == "land_rest" else None,
    907-                    bisect="echo bisect-ran" if case == "bisect" else None,
    908-                    leaks=["a leak"] if case == "leak" else ())  # fmt: skip
    909-    if case in ("round", "full round", "check", "hand"):
    910-        _build_report(root, 1)

### Call 34

Command:
    sed -n 910,940p tests/test_factory_gate.py; grep -n "def _gate_config\|def _marker\|def _gate_landing\|def _land_lines\|def _land_remote_config\|def _change\b\|def _change(" -A14 tests/test_factory_gate.py | head -100; grep -n "bisect_remote" plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    727-
    728-
    729:def _land_lines(root: Path) -> list[str]:
    730-    return _attempt_lines(root / ".sdlc" / "work" / NAME, "land-1.gate.md")
    731-
    732-
    733-def test_a_remote_landing_gate_holds_one_agent_slot(tmp_path, capsys, monkeypatch) -> None:
    734-    """572 R2: where a landing's gate would run `check` and the base branch names `land_remote`,
    735-    the remote runs first, holding one agent slot (`step: remote-gate`, weight 1) at the landing's
    736-    level, and no gate's, told an agent's share in `SDLC_CPUS`."""
    737-    root = _change(tmp_path)
    738-    seen, ran = tmp_path / "remote", tmp_path / "check-ran"
    739-    _land_remote_config(root, f"{_seen_holds(root, seen)}; echo remote-ran", _marker(ran))
    740-    _cores(monkeypatch, 18)
    741-    folder = root / ".sdlc" / "work" / NAME
    742-    (folder / "runs").mkdir()
    743-    code, out = _gate_landing(root, capsys)
    8126:    `check` and `bisect_remote` before a bisected prefix's `bisect_check` (572). The host's other
    8405:    "bisect": ("bisect_remote", "bisect_check"),
    8884:    branch's `[commands] land_remote` and `bisect_remote` first, as a round's `round_check` tries

### Call 35

Command:
    sed -n 8395,8420p plugins/factory/scripts/factory.py; sed -n 8880,8930p plugins/factory/scripts/factory.py; sed -n '/^def _bisect_remote_config/,/^# ---/p' tests/test_factory_gate.py | sed -n 1,80p; grep -n "def _gate_config" -A16 tests/test_factory_gate.py
Exit: 0
Output:
    def test_a_remote_bisect_fallback_runs_bisect_check_here(tmp_path, capsys, monkeypatch) -> None:
        """572 R5: on the remote's 75, `bisect_check` runs here on a gate's share, told the same red,
        in one attempt: its `Command:` and `Exit:`, `Scope: bisect` and `Bisects:`, no `Remote:`,
        the remote's output first in its tail, and a `why` naming `bisect_remote`, 75 and
        `bisect_check`."""
        root = _change(tmp_path)
        told, local = tmp_path / "told", tmp_path / "local"
        check = f"{_seen_holds(root, local)}; {_told(told)}; echo local-said"
        _bisect_remote_config(root, "echo remote-said; exit 75", check)
        _in_a_train(monkeypatch, bisect=check)
        _cores(monkeypatch, 18)
        code, out = _gate_landing(root, capsys)
        assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "bisect"), out
        why = "[commands] bisect_remote couldn't run (exit 75), so [commands] bisect_check ran here: "
        why += "no reason printed"
        assert out["why"] == why and "remote" not in out, out
        holds, cpus = _read_holds(local)
        assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("gate", "gate", 4)], holds
        assert cpus == "12" and told.read_text(encoding="utf-8") == "/x/land-1.gate.md|1"
        lines = _land_lines(root)

### Call 36

Command:
    grep -n "REMOTE_PAIRS\[" -B3 -A10 plugins/factory/scripts/factory.py | head -60; grep -n "def _gate_config\|def _on_main\|def _change(" -A12 tests/test_factory_gate.py tests/factory_helpers.py | head -60
Exit: 0
Stages: 0 0
Output:
    tests/factory_helpers.py-313-    _git(root, "checkout", "-q", NAME)
    tests/factory_helpers.py-314-
    tests/factory_helpers.py-315-
    tests/factory_helpers.py-316-def _on_base(root: Path, factory_toml: str) -> None:
    tests/factory_helpers.py-317-    """`factory_toml` committed on the base branch too (`_on_main()`), where `reviewers`, `[light]`
    tests/factory_helpers.py-318-    (569 D8), `[models]` and the rest of what shapes a run are read from, and left in the change's
    --
    tests/factory_helpers.py:329:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    tests/factory_helpers.py-330-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    tests/factory_helpers.py-331-    whose own checkout then has no config of its own."""
    tests/factory_helpers.py-332-    _git(root, "checkout", "-q", "main")
    tests/factory_helpers.py-333-    (root / ".sdlc").mkdir(exist_ok=True)
    tests/factory_helpers.py-334-    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    tests/factory_helpers.py-335-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    tests/factory_helpers.py-336-    _git(root, "add", ".sdlc/config.toml")
    tests/factory_helpers.py-337-    _git(root, "commit", "-q", "-m", "gate")
    tests/factory_helpers.py-338-    _git(root, "checkout", "-q", NAME)
    tests/factory_helpers.py-339-
    tests/factory_helpers.py-340-
    tests/factory_helpers.py-341-def _gate(root, capsys) -> tuple[int, dict]:

### Call 37

Command:
    grep -n "REMOTE_PAIRS" plugins/factory/scripts/*.py | head; grep -n "def _remote_first\|def _try_remote\|remote_key" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:8402:REMOTE_PAIRS = {
    plugins/factory/scripts/factory.py:8513:    """Whether the step `at` names (a `REMOTE_PAIRS` key, or `check`) runs here rather than on its
    plugins/factory/scripts/factory.py:8698:    pair = REMOTE_PAIRS.get(at)
    plugins/factory/scripts/factory.py:8885:    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
    8436:def _keep_remote_warning(root: Path, remote_key: str, text: str | None, timed_out: bool) -> None:
    8446:            note = {"text": text, "remote": remote_key, "at": _utc_now()}
    8512:def remote_pays(rows: list, at: str, remote_key: str) -> tuple[bool | None, float, float]:
    8514:    remote `remote_key` (575 R1-R4, R6): True when its local figure is under `REMOTE_PAYS` times
    8518:    over = measured_overhead(rows, remote_key)
    8524:def weighed_text(local_key: str, local: float, remote_key: str, over: float, here: bool) -> str:
    8527:    return f"{local_key} {local:.1f}s here, {remote_key} {over:.1f}s overhead, so {way}"
    8699:    remote_key, local_key = pair or (None, None)
    8700:    remote = _base_command(root, base, remote_key) if remote_key else None
    8708:        here, local_s, over = remote_pays(rows, at, remote_key)

### Call 38

Command:
    sed -n 2195,2221p plugins/factory/scripts/train.py; sed -n 2674,2700p plugins/factory/scripts/train.py; grep -n "def _repo\b\|def _repo(" -A12 tests/train_helpers.py | head -20; grep -n "def _config" -A12 tests/train_helpers.py
Exit: 0
Output:
    74-    root.mkdir()
    75-    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    76-    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    77-    (root / ".sdlc" / "work").mkdir(parents=True)
    78-    (root / INBOX).write_text(REGISTER, encoding="utf-8", newline="\n")
    79-    body = f"[commands]\ncheck = {json.dumps(check)}\n" if check is not None else ""
    80-    config = _config(body, light)
    89:def _config(body: str, light: bool = True) -> str:
    90-    """A base branch's `.sdlc/config.toml` holding `body`, as a test writes it whole after
    91-    `_repo()`; with `light`, the light listing first (`LIGHT_LISTED`), so a key appended after
    92-    `body` still lands under its last table. A body with a `[review]` table of its own passes
    93-    `light=False`."""
    94-    return LIGHT_LISTED.lstrip("\n") + "\n" + body if light else body
    95-
    96-
    97-def _ready(
    98-    root: Path,
    99-    slug: str,
    100-    edit: dict[str, str],
    101-    tier: int = 1,

### Call 39

Command:
    sed -n '/^def test_a_leak_under_the_tip_ejects_the_change_that_holds_it/,/^@needs_uv/p' tests/test_train_gate.py; sed -n '/^def _fresh_before_begin/,/^def test_a_landing_with_no_check_says_it_ran_no_gate/p' tests/test_train_gate.py; grep -n "def ejecting" -A12 tests/train_helpers.py
Exit: 0
Output:
        assert _git(root, "show", f"{own}:{rel}/build/land-1.gate.md").startswith("GATE: PASS")
        record = _git(root, "show", f"{own}:{rel}/runs/land-train.md").splitlines()
        assert any(ln.startswith("TIP GATE: PASS ") for ln in record), record


    @needs_uv
    def test_a_landing_with_no_check_says_it_ran_no_gate(tmp_path, capsys, monkeypatch) -> None:
    201:def ejecting(monkeypatch) -> None:
    202-    """A train that ejects a gate's fault and stops on kept lines, as autopilot's does (581 R3),
    203-    for the tests of the ejection itself: a person's or an auto train patches in place instead."""
    204-    monkeypatch.setattr(factory.train, "TRAIN_PATCHERS", ())
    205-
    206-
    207-def _three(
    208-    tmp_path: Path, check: str | None = None, n: int = 3, light: bool = True
    209-) -> tuple[Path, list[Path]]:
    210-    """A host with three ready changes (or the first `n`), each editing a file of its own; with
    211-    `light`, the default, each reviewed at the light depth (`_repo()`)."""
    212-    root = _repo(tmp_path, check, light)
    213-    slugs = ("aa", "bb", "cc")[:n]

### Call 40

Command:
    cat > /tmp/820_gate_edit.py <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_train_gate.py")
    s = p.read_text()
    def cut(start, end):
        global s
        a = s.index(start); b = s.index(end, a)
        s = s[:a] + s[b:]
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:100]
        s = s.replace(old, new)

    # R14
    cut('@needs_uv\ndef test_a_train_of_one_runs_the_build_before_it_lands(', '@needs_uv\ndef test_a_red_build_stops_the_train(')
    cut('@needs_uv\n@pytest.mark.parametrize(\n    "build, when", [(None, None), ("true", "^nothing/")], ids=["no-build", "none-calls"]\n)\ndef test_no_build_runs_unless_a_change_calls_for_it(',
        '@needs_uv\ndef test_a_build_rounds_gate_never_runs_the_build(')
    rep('''@needs_uv
    def test_a_build_rounds_gate_never_runs_the_build(''', '''@needs_uv
    def test_train_build_names_the_build_only_when_due(tmp_path, capsys, monkeypatch) -> None:
        """185 R13, R15: `_train_build()` names `build` at the tip of a train whose base branch sets a
        build a change calls for; none with no `[commands] build`, even for a change `build_due()`
        would say calls for it, and none when no change calls for it."""
        root = _build_repo(tmp_path, build="true", when=".")
        tree = _ready(root, "bb", {"bb.txt": "bb\\n"})
        _begin(root, capsys)
        state, trees = factory.read_train(root), {tree.name: tree}
        build, real = factory.train._train_build, factory._base_command
        assert build(root, state, trees) == {"next": "build", "change": tree.name}
        with monkeypatch.context() as m:
            m.setattr(factory, "_base_command",
                      lambda where, base, key: None if key == "build" else real(where, base, key))
            m.setattr(factory.train, "build_due", lambda where, base: True)
            assert build(root, state, trees) is None, "no [commands] build"
        with monkeypatch.context() as m:
            m.setattr(factory, "_base_command", lambda where, base, key: (
                "^nothing/" if key == "build_when" else real(where, base, key)))
            assert build(root, state, trees) is None, "no change calls for it"
        assert build(root, state, trees) == {"next": "build", "change": tree.name}


    @needs_uv
    def test_a_build_rounds_gate_never_runs_the_build(''')

    rep('''@needs_uv
    @pytest.mark.parametrize("moved", [False, True], ids=["still", "rebased"])
    def test_a_train_of_one_is_gated_at_its_tip(tmp_path, capsys, moved) -> None:
        """217 R1: a one-change train whose stacked commit is its pre-train commit reads `gate`
        (prefix 1 of 1) before it ever reads `close`: never touched since its build, or brought onto
        a base that moved before `--begin`."""
        root = _repo(tmp_path, check="true")
        tree = _ready(root, "aa", {"aa.txt": "aa\\n"})
        if moved:
            _fresh_before_begin(root, tree)
    ''', '''@needs_uv
    def test_a_train_of_one_is_gated_at_its_tip(tmp_path, capsys) -> None:
        """217 R1: a one-change train whose stacked commit is its pre-train commit reads `gate`
        (prefix 1 of 1) before it ever reads `close`, here brought onto a base that moved before
        `--begin`. One never touched since its build: `test_a_green_train_of_one_records_its_tip_gate`."""
        root = _repo(tmp_path, check="true")
        tree = _ready(root, "aa", {"aa.txt": "aa\\n"})
        _fresh_before_begin(root, tree)
    ''')

    # R15
    rep('''@needs_uv
    def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(''', '''@needs_uv
    @pytest.mark.usefixtures("ejecting")
    def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(''')

    # R8
    rep('''    before=None,
    ) -> tuple[Path, list[dict]]:''', '''    before=None,
        until=None,
    ) -> tuple[Path, list[dict]]:''')
    rep('''    bb's worktree before the rerun begins. Returns bb's worktree and the second train's
        readings."""''', '''    bb's worktree before the rerun begins; the second train is driven until `until(reading)`
        holds, when given. Returns bb's worktree and the second train's readings."""''')
    rep('''    del aa
        return bb, drive_train(factory, root, capsys)''', '''    del aa
        return bb, drive_train(factory, root, capsys, until=until)''')
    rep('''    [
            ("src/more.py", None, "same"),
            ("docs/bb.md", ["docs/"], "same"),
            ("docs/bb.md", None, "moved"),
            ("docs/bb.md", None, "batch"),
        ],
        ids=["build-when", "sensitive", "moved-base", "changed-batch"],
    )''', '''    [("src/more.py", None, "same"), ("docs/bb.md", None, "moved")],
        ids=["build-when", "moved-base"],
    )''')
    rep('''    """427: the build runs in full when the fix touches a `build_when` or sensitive path, the
        base moved, or the batch changed; nothing is reused."""''', '''    """427: the build runs in full when the fix touches a `build_when` path, or the base moved;
        nothing is reused. The rest of what the reuse can't take:
        `test_reusable_build_answers_each_earlier_build`."""''')
    cut('def _ran_in_full(bb: Path, readings: list[dict]) -> None:', 'def _rewrite_build(')
    cut('@needs_uv\n@pytest.mark.parametrize(\n    "before",', 'def test_a_stack_matches_only_the_same_changes_in_the_same_order(')
    rep('''def _build_failed(tree: Path) -> None:
        _rewrite_build(tree, "BUILD: PASS", "BUILD: FAIL", vouch=False)
        _rewrite_build(tree, "Verdict: PASS", "Verdict: FAIL")


    ''', '''@needs_uv
    @pytest.mark.usefixtures("ejecting")
    def test_reusable_build_answers_each_earlier_build(tmp_path, capsys, monkeypatch) -> None:
        """427: `_reusable_build()` at the tip of a train rerun after a docs-only fix gives the earlier
        landing's green build; none when the fix's path is sensitive, `build_when` is unset or no
        valid regex (every change calls for the build, `build_due()`), the earlier record isn't
        vouched, its attempt failed, ran another command than the base branch's `[commands] build`, or
        itself reused another's; and none at a tip re-stacked with 001 under it, whose own stack
        matches the train but the earlier build's doesn't."""
        until = lambda r: r["next"] not in ("commit", "stack", "marshal")  # noqa: E731
        bb, _ = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", until=until)
        root, folder = bb.parents[2], _folder(bb)
        path = factory.land_build_path(folder, 1)

        def answer(state: dict) -> object:
            """`_reusable_build()`'s answer on `state`, or the exception it raised."""
            trees = {n: Path(state["changes"][n]["worktree"]) for n in state["order"]}
            try:
                return factory.train._reusable_build(root, state, trees)
            except Exception as e:  # noqa: BLE001
                return e

        state = factory.read_train(root)
        found = answer(state)
        assert isinstance(found, dict), found
        assert (found["round"], found["attempt"], found["command"]) == (1, 1, "true"), found
        real, sensitive = factory._base_command, factory._sensitive
        for why, said in {"build_when unset": None, "build_when no regex": "("}.items():
            with monkeypatch.context() as m:
                m.setattr(factory, "_base_command", lambda where, base, key, said=said: (
                    said if key == "build_when" else real(where, base, key)))  # fmt: skip
                assert answer(state) is None, why
        with monkeypatch.context() as m:
            m.setattr(factory, "_sensitive", lambda where, base: [*sensitive(where, base), "docs/"])
            assert answer(state) is None, "the fix's path is sensitive"
        text = path.read_text(encoding="utf-8")
        for why, rewrites in {
            "unvouched": [("Exit: 0", "Exit: 0 ", False)],
            "failed": [("BUILD: PASS", "BUILD: FAIL", False), ("Verdict: PASS", "Verdict: FAIL", True)],
            "other command": [("Command: true", "Command: make slow", True)],
            "itself reused": [("Exit: 0\\n", "Exit: 0\\nReused: land-0 attempt 1, build 0\\n", True)],
        }.items():
            for old, new, vouch in rewrites:
                _rewrite_build(bb, old, new, vouch)
            assert answer(state) is None, why
            factory._vouch(bb, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\\n")
            assert answer(state) == found, f"{why}, put back"

        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0, out
        code, out = _run(capsys, factory.train.cmd_train, root, begin=["1", "2"], by="person")
        assert code == 0 and out["order"][-1] == bb.name, out
        drive_train(factory, root, capsys, until=until)
        state = factory.read_train(root)
        live = factory.train.train_live(state)
        stacked = state["changes"][bb.name]["stacked"]
        assert factory.train._stack_matches(bb, stacked, state["base_tip"], live), "re-stacked"
        assert answer(state) is None, "the batch changed"


    ''')

    # R12
    rep('''    ["code-move", "build-due", "unvouched", "newest-fails", "other-command", "pruned",
         "no-worktree", "untracked"],
    )  # fmt: skip
    def test_reusable_gate_refuses(tmp_path, capsys, case) -> None:
        """484 R2: no reuse, so the train names its `gate`, when the base moved by code, a build is
        due, the round record isn't vouched, the newest attempt on the tree that lands is a FAIL, its
        command isn't the base's `check` now, its tree object is gone, it has no `Worktree:`, or a
        path was untracked as it ran (`Untracked:`), which a check reading git's index never saw
        (217 R2)."""
        root = _repo(tmp_path, check="true")
        if case == "build-due":
            slow = '[commands]\\ncheck = "true"\\nbuild = "true"\\n'
            _commit(root, {".sdlc/config.toml": _config(slow)}, "a slow gate")
        tree = _gated(root, capsys, tracked=case != "untracked")
        if case == "code-move":
            _move(root, 1)
        else:
            _file_an_idea(root, capsys, 1)
        _begin(root, capsys)
        # Each record rewritten once `land` has committed it, as it would refuse an unvouched one.
        drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")
        if case == "unvouched":
            _rewrite_round(tree, "Exit: 0", "Exit: 0 ", vouch=False)
        elif case == "newest-fails":
            _rewrite_round(tree, "Verdict: PASS", "Verdict: FAIL")
        elif case == "other-command":
            _rewrite_round(tree, "Command: true", "Command: make check")
        elif case == "pruned":
            _rewrite_round(tree, f"Worktree: {_round_tree(tree)}", "Worktree: " + "ab" * 20)
        elif case == "no-worktree":
            _rewrite_round(tree, f"Worktree: {_round_tree(tree)}\\n", "")
        readings, state = _gate_named(root, capsys)''', '''    ["code-move", "untracked"],
    )  # fmt: skip
    def test_reusable_gate_refuses(tmp_path, capsys, case) -> None:
        """484 R2: no reuse, so the train names its `gate`, when the base moved by code, or a path
        was untracked as it ran (`Untracked:`), which a check reading git's index never saw (217 R2).
        The rest of what refuses a reuse: the rows of
        `test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict`."""
        root = _repo(tmp_path, check="true")
        tree = _gated(root, capsys, tracked=case != "untracked")
        if case == "code-move":
            _move(root, 1)
        else:
            _file_an_idea(root, capsys, 1)
        _begin(root, capsys)
        readings, state = _gate_named(root, capsys)''')
    rep('''    """484 R2: a train of one whose base moved only by an `inbox-commit` stands on its round gate;
        a conflict resolved while stacking (`conflict` or `replayed` in its entry, or
        `runs/land-resolved` in its folder) never does."""''', '''    """484 R2: a train of one whose base moved only by an `inbox-commit` stands on its round gate;
        never when a build is due, the round record isn't vouched, the newest attempt on the tree that
        lands is a FAIL, its command isn't the base's `check` now, its tree object is gone, or it has
        no `Worktree:`; nor when a conflict was resolved while stacking (`conflict` or `replayed` in
        its entry, or `runs/land-resolved` in its folder)."""''')
    rep('''    assert found["tree"] == _round_tree(tree) and found["command"] == "true", found
        for key in ("conflict", "replayed"):''', '''    assert found["tree"] == _round_tree(tree) and found["command"] == "true", found

        def answer() -> object:
            """`reusable_gate()`'s answer on the state, or the exception it raised."""
            try:
                return factory.train.reusable_gate(state, tree.name)
            except Exception as e:  # noqa: BLE001
                return e

        with monkeypatch.context() as m:
            m.setattr(factory.train, "build_due", lambda where, base: True)
            assert answer() is None, "a build is due"
        folder, ran_on = _folder(tree), _round_tree(tree)
        path = factory.gate_path(folder, 1)
        text = path.read_text(encoding="utf-8")
        for why, (old, new, vouch) in {
            "unvouched": ("Exit: 0", "Exit: 0 ", False),
            "newest fails": ("Verdict: PASS", "Verdict: FAIL", True),
            "other command": ("Command: true", "Command: make check", True),
            "pruned": (f"Worktree: {ran_on}", "Worktree: " + "ab" * 20, True),
            "no worktree": (f"Worktree: {ran_on}\\n", "", True),
        }.items():
            _rewrite_round(tree, old, new, vouch)
            assert answer() is None, why
            factory._vouch(tree, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\\n")
            assert answer() == found, f"{why}, put back"
        for key in ("conflict", "replayed"):''')

    # R11
    cut('@needs_uv\ndef test_a_remote_round_pass_is_reusable(', '@needs_uv\ndef test_a_remote_round_gate_taken_before_the_report_runs_land_rest(')
    rep('''@needs_uv
    @pytest.mark.parametrize("case", ["unset", "other-digest"])
    def test_a_round_scope_gate_runs_check_without_its_remainder(tmp_path, capsys, case) -> None:
        """484 R4: with `land_rest` unset, or the round's `Changed:` digest not the landing's own
        list's, the landing gate runs `check` as before, and nothing says a gate was reused."""
        root = _round_scoped(tmp_path, None if case == "unset" else "echo rest-ran")
        tree = _gated(root, capsys)
        _file_an_idea(root, capsys, 1)
        _begin(root, capsys)
        if case == "other-digest":
            drive_train(factory, root, capsys, until=lambda r: r.get("next") == "stack")
            [line] = [x for x in factory.gate_path(_folder(tree), 1).read_text("utf-8").splitlines()
                      if x.startswith("Changed: ")]  # fmt: skip
            _rewrite_round(tree, line, "Changed: " + "0" * 64)
        readings''', '''@needs_uv
    def test_a_round_scope_gate_runs_check_without_its_remainder(tmp_path, capsys) -> None:
        """484 R4: with `land_rest` unset, the landing gate runs `check` as before, and nothing says a
        gate was reused. The round's `Changed:` digest not the landing's own list's:
        `test_land_rest_for_runs_only_on_the_rounds_own_digest`."""
        root = _round_scoped(tmp_path, None)
        tree = _gated(root, capsys)
        _file_an_idea(root, capsys, 1)
        _begin(root, capsys)
        readings''')
    rep('''@needs_uv
    @pytest.mark.usefixtures("ejecting")
    def test_a_red_land_rest_ejects_the_change(''', '''@needs_uv
    def test_land_rest_for_runs_only_on_the_rounds_own_digest(tmp_path, capsys) -> None:
        """484 R4: `land_rest_for()` gives the base branch's `land_rest`, told the landing's own changed
        paths and fork in `ROUND_ENV`, for a round attempt whose `Changed:` digest is those paths';
        for one whose digest is another's, None, which runs `check`."""
        root = _round_scoped(tmp_path, "echo rest-ran")
        tree = _gated(root, capsys)
        lines = factory.gate_path(_folder(tree), 1).read_text(encoding="utf-8").splitlines()
        [changed] = [x[len("Changed: ") :] for x in lines if x.startswith("Changed: ")]
        fork = _git(tree, "merge-base", "main", "HEAD")
        found = {"scope": "round", "changed": changed}
        told = dict(zip(factory.ROUND_ENV, ("aa.txt", fork), strict=True))
        assert factory.train.land_rest_for(tree, "main", found) == ("echo rest-ran", told)
        other = {**found, "changed": "0" * 64}
        assert factory.train.land_rest_for(tree, "main", other) is None


    @needs_uv
    @pytest.mark.usefixtures("ejecting")
    def test_a_red_land_rest_ejects_the_change(''')

    # R9
    cut('@needs_uv\ndef test_bisect_check_is_read_from_the_base_branch_alone(', '# ------------------------------------------------ a landing gate and a bisect run remotely (572)')
    cut('@needs_uv\ndef test_a_remote_tip_gate_covers_the_train_and_lands_gate_full(', '@needs_uv\n@pytest.mark.usefixtures("ejecting")\ndef test_a_red_remote_tip_is_bisected_remotely(')
    cut('@needs_uv\ndef test_bisect_remote_is_read_from_the_base_branch_alone(', 'def _remote_record(')
    rep('''@pytest.mark.portable
    def test_bisect_remote_alone_bisects_nothing(''', '''@needs_uv
    def test_bisect_for_reads_bisect_check_from_the_base_branch_alone(tmp_path, capsys) -> None:
        """564 R2, R4: `bisect_for()` reads `bisect_check` from the base branch alone: one only the
        change's own checkout names gives None, so the prefix runs `check`; once the base branch
        names one, that command."""
        root = _repo(tmp_path, check="true")
        own = f'[commands]\\ncheck = "true"\\nbisect_check = {json.dumps(NARROW)}\\n'
        aa = _ready(root, "aa", {"aa.txt": "aa\\n", ".sdlc/config.toml": _config(own)})
        tip = _tip_record(tmp_path)
        state = _bisect_state(["a", "b", "c"], [_gate_entry("c", "FAIL")], c={"worktree": str(tip)})
        assert factory.train.bisect_for(aa, state, "a") is None, "the change's own bisect_check"
        based = '[commands]\\ncheck = "true"\\nbisect_check = "narrow"\\n'
        _commit(root, {".sdlc/config.toml": _config(based)}, "the base's bisect_check")
        assert factory.train.bisect_for(aa, state, "a")[0] == "narrow"


    @pytest.mark.portable
    def test_bisect_remote_alone_bisects_nothing(''')
    p.write_text(s)
    PYEOF
    python3 /tmp/820_gate_edit.py && uv run --group dev ruff check tests/test_train_gate.py; uv run --group dev ruff format --check tests/test_train_gate.py
Exit: 1
Output:
        -                   lambda where, base, key: None if key == "build" else real(where, base, key))
    659 +         m.setattr(
    660 +             factory,
    661 +             "_base_command",
    662 +             lambda where, base, key: None if key == "build" else real(where, base, key),
    663 +         )
    664 |         m.setattr(factory.train, "build_due", lambda where, base: True)
    665 |         assert build(root, state, trees) is None, "no [commands] build"
    666 |     with monkeypatch.context() as m:
        -         m.setattr(factory, "_base_command", lambda where, base, key: (
        -             "^nothing/" if key == "build_when" else real(where, base, key)))
    667 +         m.setattr(
    668 +             factory,
    669 +             "_base_command",
    670 +             lambda where, base, key: "^nothing/" if key == "build_when" else real(where, base, key),
    671 +         )
    672 |         assert build(root, state, trees) is None, "no change calls for it"
        |

    1 file would be reformatted

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train_gate.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:100]
        s = s.replace(old, new)
    rep('''    build, real = factory.train._train_build, factory._base_command
        assert build(root, state, trees) == {"next": "build", "change": tree.name}
        with monkeypatch.context() as m:
            m.setattr(factory, "_base_command",
                      lambda where, base, key: None if key == "build" else real(where, base, key))
            m.setattr(factory.train, "build_due", lambda where, base: True)
            assert build(root, state, trees) is None, "no [commands] build"
        with monkeypatch.context() as m:
            m.setattr(factory, "_base_command", lambda where, base, key: (
                "^nothing/" if key == "build_when" else real(where, base, key)))
            assert build(root, state, trees) is None, "no change calls for it"''', '''    build, real = factory.train._train_build, factory._base_command

        def based(**said):
            return lambda where, base, key: said[key] if key in said else real(where, base, key)

        assert build(root, state, trees) == {"next": "build", "change": tree.name}
        with monkeypatch.context() as m:
            m.setattr(factory, "_base_command", based(build=None))
            m.setattr(factory.train, "build_due", lambda where, base: True)
            assert build(root, state, trees) is None, "no [commands] build"
        with monkeypatch.context() as m:
            m.setattr(factory, "_base_command", based(build_when="^nothing/"))
            assert build(root, state, trees) is None, "no change calls for it"''')
    rep('''    real, sensitive = factory._base_command, factory._sensitive
        for why, said in {"build_when unset": None, "build_when no regex": "("}.items():
            with monkeypatch.context() as m:
                m.setattr(factory, "_base_command", lambda where, base, key, said=said: (
                    said if key == "build_when" else real(where, base, key)))  # fmt: skip
                assert answer(state) is None, why''', '''    real, sensitive = factory._base_command, factory._sensitive

        def based(**said):
            return lambda where, base, key: said[key] if key in said else real(where, base, key)

        for why, when in {"build_when unset": None, "build_when no regex": "("}.items():
            with monkeypatch.context() as m:
                m.setattr(factory, "_base_command", based(build_when=when))
                assert answer(state) is None, why''')
    rep('''    (prefix 1 of 1) before it ever reads `close`, here brought onto a base that moved before
        `--begin`. One never touched since its build: `test_a_green_train_of_one_records_its_tip_gate`."""''',
    '''    (prefix 1 of 1) before it ever reads `close`, here brought onto a base that moved before
        `--begin`. One never touched since its build:
        `test_a_green_train_of_one_records_its_tip_gate`."""''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests/test_train_gate.py && uv run --group dev ruff format --check tests/test_train_gate.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_train_gate.py. Call Read before editing.]

### Call 42

Command:
    uv run --group dev ruff check tests/ -q && time uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_land_remote_is_read_from_the_base_branch_alone tests/test_train_gate.py -k "test_land_remote_is_read or test_train_build_names_the_build_only_when_due or test_a_train_of_one_is_gated_at_its_tip or test_a_leak_under_the_tip or test_reusable_build_answers_each_earlier_build or test_reusable_gate_refuses or test_reusable_gate_finds or test_a_round_scope_gate_runs_check_without or test_land_rest_for_runs_only or test_bisect_for_reads or test_a_change_landed_again or test_failing_acceptance_checks_as_stacked or test_a_stacked_check_out_of_time or test_a_reply_still_unreadable" 2>&1 | tail -40
Exit: 0
Stages: 0
Output:
            for one whose digest is another's, None, which runs `check`."""
            root = _round_scoped(tmp_path, "echo rest-ran")
            tree = _gated(root, capsys)
            lines = factory.gate_path(_folder(tree), 1).read_text(encoding="utf-8").splitlines()
            [changed] = [x[len("Changed: ") :] for x in lines if x.startswith("Changed: ")]
            fork = _git(tree, "merge-base", "main", "HEAD")
            found = {"scope": "round", "changed": changed}
            told = dict(zip(factory.ROUND_ENV, ("aa.txt", fork), strict=True))
    >       assert factory.train.land_rest_for(tree, "main", found) == ("echo rest-ran", told)
    E       AssertionError: assert ('echo rest-r...63ffbea670b'}) == ('echo rest-r...63ffbea670b'})
    E
    E         At index 1 diff: {'SDLC_CHANGED': '.sdlc/last-id\naa.txt', 'SDLC_FORK': 'd469b079c3c3d76804657e4d8203a63ffbea670b'} != {'SDLC_CHANGED': 'aa.txt', 'SDLC_FORK': 'd469b079c3c3d76804657e4d8203a63ffbea670b'}
    E         Use -v to get more diff

    tests/test_train_gate.py:1361: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train_gate.py::test_land_rest_for_runs_only_on_the_rounds_own_digest
    1 failed, 15 passed, 63 deselected in 29.36s
    uv run --group dev pytest -q -p no:randomly  tests/test_train_gate.py -k  2>&  14.14s user 11.90s system 88% cpu 29.497 total
    tail -40  0.00s user 0.00s system 0% cpu 29.496 total

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train_gate.py")
    s = p.read_text()
    old = 'told = dict(zip(factory.ROUND_ENV, ("aa.txt", fork), strict=True))'
    assert s.count(old) == 1
    s = s.replace(old, 'told = dict(zip(factory.ROUND_ENV, (".sdlc/last-id\\naa.txt", fork), strict=True))')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly -rA tests/test_train_gate.py -k "test_land_rest_for_runs_only or test_reusable_build_answers" 2>&1 | grep -E "PASSED|FAILED|passed|failed"
Exit: 0
Stages: 0 0
Output:
    PASSED tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build
    PASSED tests/test_train_gate.py::test_land_rest_for_runs_only_on_the_rounds_own_digest
    2 passed, 75 deselected in 4.53s

### Call 44

Command:
    for t in test_a_fixup_under_the_work_folder_is_refused test_a_changed_command_is_asked_again test_a_path_can_t_hide_another_in_the_preview test_a_diverged_branch_is_refused test_a_finish_stopped_at_any_step_runs_the_deploy_once test_a_rerun_resumes_from_any_stop test_a_fold_resumes_from_any_stop test_pr_check_says_whether_github_requires_the_named_checks test_pr_check_says_what_auto_merge_would_wait_on test_pr_check_names_each_prerequisite_unmet test_only_a_base_that_is_behind_is_marked_behind test_allow_auto_merge_refuses_a_name_not_owner_slash_repo test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal test_a_change_s_paths_leave_out_the_base_it_landed_on test_the_retrospective_counts_the_review_wait test_prose_with_no_pair_is_sent_as_it_is test_close_check_reads_each_named_check_on_the_pushed_head; do grep -n "def $t" tests/test_pull_request.py; done
Exit: 0
Output:
    2846:def test_a_fixup_under_the_work_folder_is_refused(
    2266:def test_a_changed_command_is_asked_again(
    2900:def test_a_path_can_t_hide_another_in_the_preview(
    2777:def test_a_diverged_branch_is_refused(tmp_path, fake, remote, capsys, monkeypatch, how) -> None:
    1724:def test_a_finish_stopped_at_any_step_runs_the_deploy_once(
    1223:def test_a_rerun_resumes_from_any_stop(
    2670:def test_a_fold_resumes_from_any_stop(
    3144:def test_pr_check_says_whether_github_requires_the_named_checks(
    3364:def test_pr_check_says_what_auto_merge_would_wait_on(
    3207:def test_pr_check_names_each_prerequisite_unmet(
    3239:def test_only_a_base_that_is_behind_is_marked_behind(
    3807:def test_allow_auto_merge_refuses_a_name_not_owner_slash_repo(
    2954:def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal(
    2983:def test_a_change_s_paths_leave_out_the_base_it_landed_on(
    2995:def test_the_retrospective_counts_the_review_wait(
    604:def test_prose_with_no_pair_is_sent_as_it_is(text) -> None:
    1362:def test_close_check_reads_each_named_check_on_the_pushed_head(

### Call 45

Command:
    grep -n "def _overlaps\|def _one_line\|def _required_line\|def _waits_line\|def _read_proposal" scripts/land_change.py; sed -n '/^def _overlaps/,/^def /p' scripts/land_change.py; sed -n '/^def _one_line/,/^def /p' scripts/land_change.py; grep -n "land_change" tests/test_pull_request.py | head -5
Exit: 0
Stages: 0 0
Output:
        """Whether a file at `path` is in `folder`, or takes the place of it or of a folder it is in.
        Case is ignored, since a filesystem that ignores it has one folder for every spelling: a
        symlink at `.SDLC` there replaces `.sdlc/` with all it holds, what git ignores included."""
        one, other = f"{path.casefold()}/", f"{folder.casefold()}/"
        return one.startswith(other) or other.startswith(one)


    def _holds(main: Path, what: str, env: dict | None = None) -> bool:
    def _one_line(path: str) -> str:
        """`path` as one line shows it: quoted, all but ASCII escaped, when it holds anything that
        doesn't print, so a name can't add lines to a preview and push others past its cut."""
        return path if path.isprintable() else json.dumps(path)


    def _by_hand(c: sdlc.closing._Close) -> str:
    38:    return sdlc.land_change if hasattr(sdlc.land_change, name) else sdlc.closing
    122:    line, tip = sdlc.land_change._base_line(root, "main", "origin")
    1190:    out = sdlc.land_change._credited(message, "me@x.org", authors)
    1192:    assert sdlc.land_change._credited(out, "me@x.org", authors) == out, "twice is once"
    1209:    credited = sdlc.land_change._credited

### Call 46

Command:
    sed -n 2250,2310p tests/test_pull_request.py; echo ------; sed -n 1700,1790p tests/test_pull_request.py
Exit: 0
Output:
        assert not (root / "deployed").exists() and out["deploy"]["ran"] is False


    def test_nothing_that_finishes_is_forced(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R19: no git command of the finishing run forces, resets hard, pushes or commits."""
        root = _repo(tmp_path)
        _, branch = _proposed(root, capsys, monkeypatch)
        _merge(tmp_path, remote, fake, branch)
        ran = _spied(monkeypatch)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        bad = [a for a in ran if a[0] in ("push", "commit", "commit-tree", "stash", "rebase")
               or {"--force", "-f", "-D", "--hard"} & set(a)]  # fmt: skip
        assert not bad and ["branch", "-d", branch] in ran, bad


    def _more(tree: Path) -> str:
        """Another ship of a proposed change: a commit its pull request doesn't hold."""
        (tree / "thing.txt").write_text("the change, fixed\n", encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "the fix")
        return _git(tree, "rev-parse", "HEAD")

### Call 47

Command:
    grep -n "FINISHING\|STOPS\b\|STOPS =" tests/test_pull_request.py; sed -n 1195,1262p tests/test_pull_request.py; echo -----; sed -n 2650,2700p tests/test_pull_request.py
Exit: 0
Output:
        whole = getattr(_owner(stop), stop)

        def killed(*args, **more):
            if not before:
                whole(*args, **more)
            raise Stopped

        with monkeypatch.context() as m:
            m.setattr(_owner(stop), stop, killed)
            with pytest.raises(Stopped):
                _yes(root, "001", capsys, monkeypatch)
        entry = _record(root)[branch]
        unsaid = stop == "_folded" or (stop, before) == ("_save", True)
        assert ("folded" in entry) is (not unsaid and stop != "_tell_github"), entry
        assert _asked(root, capsys, monkeypatch)["asks"] is unsaid
        _once(root, remote, branch, fake, _yes(root, "001", capsys, monkeypatch))
        assert _line(remote, branch) == [f"Close {branch}", f"ship {branch}", "init"]
        assert _git(remote, "show", f"{branch}^:thing.txt") == "the change\nfixed"
        assert _body(remote, f"{branch}^").count("Co-authored-by") == 1
        assert "Held" not in _git(remote, "show", f"{branch}^:.sdlc/work/inbox.md")

### Call 48

Command:
    grep -n "_rewritten(\|\"amended\"" tests/*.py | head; sed -n 3080,3420p tests/test_pull_request.py
Exit: 0
Output:
        root = _repo(tmp_path, READY + '[git]\nland = "pr"\npr_checks = ["check"]\n')
        fake.set(
            land={
                "rules": CHECKED,
                "branch": "protected",
                "reviews": "on",
                "status_checks": {"contexts": ["check"]},
            },
            allows={"autoMergeAllowed": False},
        )
        capsys.readouterr()
        sdlc.land_change.cmd_pr_check(root, setup=setup)
        calls = fake()["calls"]
        assert any("required_pull_request_reviews" in c[1] for c in calls if c[:1] == ["api"]), calls
        assert calls and not _writes(calls), _writes(calls)


    def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R29: a GitHub that didn't answer is `unknown`, which fails nothing by itself."""
        root = _repo(tmp_path, READY)

### Call 49

Command:
    sed -n 1790,1870p scripts/land_change.py; grep -n "merge_requirements" scripts/*.py scripts/trackers/*.py tests/test_pull_request.py | head; grep -n "def merge_requirements" -A30 scripts/trackers/github.py | head -50
Exit: 0
Stages: 0 0
Output:
    660-        checks, reviews = ruled_checks(rules), ruled_reviews(rules)
    661-        why = None if isinstance(rules, list) else said or "GitHub listed no rules for the branch"
    662-        seen, said = self._read("api", f"{repo}/branches/{branch}", timeout=timeout)
    663-        protected = seen.get("protected") if isinstance(seen, dict) else None
    664-        if protected is True:
    665-            path = f"{repo}/branches/{branch}/protection"
    666-            found, said = self._read("api", f"{path}/required_status_checks", timeout=timeout)
    667-            if found is not None:
    668-                checks |= protected_checks(found)
    669-            elif "not enabled" not in said:
    670-                why = why or said or "GitHub said nothing of the branch's required checks"
    671-            reviewed = f"{path}/required_pull_request_reviews"
    672-            found, said = self._read("api", reviewed, timeout=timeout)
    673-            if isinstance(found, dict):
    674-                reviews = max(reviews, _count(found.get("required_approving_review_count")))
    675-            elif "not enabled" not in said:
    676-                why = why or said or "GitHub said nothing of the branch's required reviews"
    677-        elif protected is None:
    678-            why = why or said or "the branch's protection couldn't be read"
    679-        return {"checks": sorted(checks), "reviews": reviews, "whole": why is None, "why": why}

### Call 50

Command:
    sed -n 2030,2080p scripts/land_change.py; grep -n "def tracker\b\|def tracker(" -A10 scripts/sdlc.py | head -20; grep -n "sdlc.tracker(\|\.tracker(" tests/test_pull_request.py | head -5; grep -n "^def fake\|^def remote\|def _repo(" -A20 tests/test_pull_request.py | head -70
Exit: 0
Stages: 0 0
Output:
    699-    """The bare repo the fake `gh` reads an open pull request's head from."""
    700-    monkeypatch.setenv("FAKE_GH_REMOTE", str(_bare(tmp_path)))
    701-    return _bare(tmp_path)
    702-
    703-
    704-def _shipped(
    705-    root: Path, slug: str = "thing", held: str = "", closes: str = "", fixes: str = ""
    706-) -> tuple[Path, str]:
    707-    """A change opened in its worktree, shipped and committed there, as /sdlc:ship leaves it, with
    708-    `held` in its entries.md, and `closes` and `fixes` on its intent."""
    709-    assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    710-    branch = next(b for _, b in sdlc.worktrees(root) if b.endswith(f"-{slug}"))
    711-    tree = root / ".claude" / "worktrees" / branch
    712-    folder = tree / ".sdlc" / "work" / branch
    713-    text = intents.written((folder / "intent.md").read_text(encoding="utf-8"))
    714-    text = text.replace("impact:\n", "impact: none\n", 1)
    715-    if closes:
    716-        text = text.replace("origin:", f"closes: {closes}\norigin:", 1)
    717-    if fixes:
    718-        text = text.replace("origin:", f"fixes: {fixes}\norigin:", 1)

### Call 51

Command:
    sed -n 3790,3848p tests/test_pull_request.py; echo ----; sed -n 575,640p tests/test_pull_request.py; echo ----; sed -n 1355,1420p tests/test_pull_request.py; grep -n "def _found" -A8 scripts/land_change.py
Exit: 0
Output:
    ) -> None:
        """708 R6: with `pr_checks` unset, close's report is as it was."""
        root = _repo(tmp_path)
        _proposed(root, capsys, monkeypatch)
        _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert "pr_checks" not in out and "pr_gate" not in out, out


    def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R15: exit 0, `proposed`, with the approvals, the checks and auto-merge said and nothing
        refused; nothing is pushed or committed."""
    1778:def _found(name: str, state: bool | None, do: str) -> dict:
    1779-    """One line of `pr-check`: `met`, `unmet` or, when it can't be told, `unknown`, with what to do
    1780-    unless it is met."""
    1781-    said = {True: "met", False: "unmet", None: "unknown"}[state]
    1782-    return {"name": name, "state": said, **({} if state else {"do": do})}
    1783-
    1784-
    1785-def _numbers_line(main: Path, found, unread: str | None) -> dict:
    1786-    """`pr-check`'s `numbers above history` (595): met when GitHub's next issue number stands above

### Call 52

Command:
    sed -n 216,260p scripts/land_change.py; grep -n "def _allow" -A8 tests/test_pull_request.py
Exit: 0
Output:
        """The base branch's commit the merged change sits on, or None while this repo doesn't hold
        it: the one before the change's first commit, or before the one commit a wrong merge made."""
        sha = (c.answer or {}).get("sha")
        if not sdlc.closing._held_here(c.main, sha):
            return None
        ours = sdlc._git(c.main, "show", "-s", "--format=%s", sha) == f"Close {c.branch}"
        back = int((c.entry or {}).get("commits") or 1) + 1 if ours else 1
        return sdlc._git(c.main, "rev-parse", "--verify", "-q", f"{sha}~{back}")


    def _plans(c: sdlc.closing._Close) -> dict:
    3741:def _allow(root: Path, capsys, repo: str = REPO_NAME) -> tuple[int, dict]:
    3742-    capsys.readouterr()
    3743-    code = sdlc.cmd_allow_auto_merge(root, repo)
    3744-    return code, json.loads(capsys.readouterr().out)
    3745-
    3746-
    3747-PATCH = ["api", "-X", "PATCH", f"repos/{REPO_NAME}", "-F", "allow_auto_merge=true"]
    3748-
    3749-

### Call 53

Command:
    grep -n "_defused_in_time\|DEFUSE\b\|DEFUSE " tests/*.py; grep -rn "from test_pull_request import\|import test_pull_request" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_adoption.py:21:import test_pull_request as pr
    tests/test_direct_landing.py:13:import test_pull_request as pr
    tests/test_checkout.py:13:import test_pull_request as pr
    tests/test_fake_gh.py:19:import test_pull_request as pr
    tests/test_intake.py:219:    import test_pull_request as pr
    tests/test_land_pr.py:891:    import test_pull_request as pr
    tests/test_land_direct_train.py:17:import test_pull_request as pr
    tests/test_pr_reading.py:17:import test_pull_request as pr
    tests/test_proposal_lifecycle.py:17:import test_pull_request as pr
    tests/test_record_pull_request.py:14:import test_pull_request as pr
    tests/test_register_github.py:746:    import test_pull_request as tpr
    tests/test_register_github.py:765:    import test_pull_request as tpr
    tests/test_register_github.py:785:    import test_pull_request as tpr
    tests/test_register_github.py:810:    import test_pull_request as tpr
    tests/test_register_github.py:913:    import test_pull_request as tpr
    tests/test_register_github.py:1035:    import test_pull_request as tpr
    tests/test_register_github.py:1050:    import test_pull_request as tpr
    tests/test_register_github.py:1082:    import test_pull_request as tpr
    tests/test_register_github.py:1098:    import test_pull_request as tpr
    tests/test_register_github.py:1122:    import test_pull_request as tpr

### Call 54

Command:
    grep -ohE "\b(pr|tpr)\.[A-Za-z_]+" tests/*.py | sort -u | tr '\n' ' '
Exit: 0
Stages: 0 0 0
Output:
    pr._bare pr._break_base pr._close pr._closers pr._dropped pr._fixup pr._git pr._line pr._merge pr._only_the_base_read pr._owner pr._proposed pr._push_theirs pr._record pr._refs pr._remote_asks pr._repo pr._shipped pr._spied pr._teammate pr.

### Call 55

Command:
    cat > /tmp/820_pr_edit.py <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:120]
        s = s.replace(old, new)

    # R25
    rep('''@pytest.mark.portable
    @pytest.mark.parametrize(
        "text",
        [
            "see #12",''', '''PROSE = [
            "see #12",''')
    rep('''        "Fix:\\n" + "* " * 40 + "x",
        ],
    )  # fmt: skip
    def test_prose_with_no_pair_is_sent_as_it_is(text) -> None:
        """532 R4: byte for byte, where no keyword stands right before a reference. 587: within a
        time limit, so a long run of `* ` (which a `*` marker named without its box would match in
        ways that grow fourfold per two stars) fails the case rather than hanging the gate."""
        assert _defused_in_time(text) == text


    # A child Python that loads the GitHub tracker by path and prints `defused()` of the JSON text on
    # its stdin: a regex can't be stopped from the process running it, but a child can be killed.
    DEFUSE = (
        "import importlib.util, json, sys\\n"
        "spec = importlib.util.spec_from_file_location('github_tracker', sys.argv[1])\\n"
        "mod = importlib.util.module_from_spec(spec)\\n"
        "spec.loader.exec_module(mod)\\n"
        "print(json.dumps(mod.Tracker.defused(json.load(sys.stdin))))\\n"
    )


    def _defused_in_time(text: str, seconds: float = 30) -> str:
        """`Tracker.defused(text)`, run in a child killed after `seconds`, which fails the test."""
        path = ROOT / "scripts" / "trackers" / "github.py"
        try:
            done = subprocess.run(
                [sys.executable, "-c", DEFUSE, str(path)], input=json.dumps(text),
                capture_output=True, text=True, encoding="utf-8", timeout=seconds,
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            pytest.fail(f"defused() took over {seconds}s on {text[:40]!r}…")
        assert done.returncode == 0, done.stderr
        return json.loads(done.stdout)
    ''', '''        "Fix:\\n" + "* " * 40 + "x",
    ]  # fmt: skip


    @pytest.mark.portable
    def test_prose_with_no_pair_is_sent_as_it_is() -> None:
        """532 R4: byte for byte, where no keyword stands right before a reference. 587: within a
        time limit, so a long run of `* ` (which a `*` marker named without its box would match in
        ways that grow fourfold per two stars) fails the case rather than hanging the gate."""
        for text, sent in zip(PROSE, _defused_in_time(PROSE), strict=True):
            assert sent == text, text


    # A child Python that loads the GitHub tracker by path and prints `defused()` of each text in the
    # JSON list on its stdin, a line each as it goes: a regex can't be stopped from the process
    # running it, but a child can be killed, and the lines it printed say which text it was on.
    DEFUSE = (
        "import importlib.util, json, sys\\n"
        "spec = importlib.util.spec_from_file_location('github_tracker', sys.argv[1])\\n"
        "mod = importlib.util.module_from_spec(spec)\\n"
        "spec.loader.exec_module(mod)\\n"
        "for text in json.load(sys.stdin):\\n"
        "    print(json.dumps(mod.Tracker.defused(text)), flush=True)\\n"
    )


    def _defused_in_time(texts: list[str], seconds: float = 30) -> list[str]:
        """`Tracker.defused()` of each of `texts`, run in one child killed after `seconds`, which
        fails the test naming the text it was on."""
        path = ROOT / "scripts" / "trackers" / "github.py"
        try:
            done = subprocess.run(
                [sys.executable, "-c", DEFUSE, str(path)], input=json.dumps(texts),
                capture_output=True, text=True, encoding="utf-8", timeout=seconds,
            )  # fmt: skip
        except subprocess.TimeoutExpired as e:
            said = e.stdout or ""
            said = said.decode("utf-8", "replace") if isinstance(said, bytes) else said
            text = texts[min(len(said.splitlines()), len(texts) - 1)]
            pytest.fail(f"defused() took over {seconds}s on {text[:40]!r}…")
        assert done.returncode == 0, done.stderr
        return [json.loads(line) for line in done.stdout.splitlines()]
    ''')

    # R26
    rep('''    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
        _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert out.get("pr_gate") in (None, "waiting"), out''', '''    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
        code, out = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert code == 1 and "couldn't read pull request" in out["refusals"][0], out
        assert "pr_gate" not in out, out''')

    # R20 rerun
    rep('''@pytest.mark.parametrize("stop", ["_push_change", "_tell_github", "_save"])
    @pytest.mark.parametrize("before", [True, False])
    def test_a_rerun_resumes_from_any_stop(''', '''# Each stop, killed before or after it, but before `_push_change`, which equals after `_save`:
    # nothing is written between the two.
    @pytest.mark.parametrize(
        "stop, before",
        [
            ("_save", True),
            ("_save", False),
            ("_push_change", False),
            ("_tell_github", True),
            ("_tell_github", False),
        ],
    )
    def test_a_rerun_resumes_from_any_stop(''')
    # R20 fold
    rep('''@pytest.mark.parametrize("stop", ["_folded", "_save", "_push_change", "_tell_github"])
    @pytest.mark.parametrize("before", [True, False])
    def test_a_fold_resumes_from_any_stop(''', '''# Each stop, killed before or after it, but before `_push_change`, which equals after `_save`:
    # nothing is written between the two.
    @pytest.mark.parametrize(
        "stop, before",
        [
            ("_folded", True),
            ("_folded", False),
            ("_save", True),
            ("_save", False),
            ("_push_change", False),
            ("_tell_github", True),
            ("_tell_github", False),
        ],
    )
    def test_a_fold_resumes_from_any_stop(''')
    # R20 deploy
    rep('''FINISHING = ["_step_take_base", "_step_shape", "_step_archive", "_step_record_landing",
                 "_step_remove_worktree", "_note_deploying"]  # fmt: skip


    @pytest.mark.parametrize("stop", FINISHING)
    @pytest.mark.parametrize("before", [True, False])
    def test_a_finish_stopped_at_any_step_runs_the_deploy_once(
        tmp_path, fake, remote, capsys, monkeypatch, stop, before
    ) -> None:
        """R19: killed before or after each step, the rerun finishes and the deploy ran once."""
        if (stop, before) == ("_step_remove_worktree", False):
            pytest.skip("with its worktree gone there is no change left to find, as a local close")
        root''', '''# Left out, each the same stop as the one it equals, since nothing is written between the two:
    # before `_step_shape`, after `_step_take_base`; before `_step_archive`, after `_step_shape`;
    # before `_step_record_landing`, after `_step_archive`; before `_note_deploying`, before
    # `_step_record_landing`. After `_step_remove_worktree` there is no change left to find, as a
    # local close.
    @pytest.mark.parametrize(
        "stop, before",
        [
            ("_step_take_base", True),
            ("_step_take_base", False),
            ("_step_shape", False),
            ("_step_archive", False),
            ("_step_record_landing", False),
            ("_step_remove_worktree", True),
            ("_note_deploying", False),
        ],
    )
    def test_a_finish_stopped_at_any_step_runs_the_deploy_once(
        tmp_path, fake, remote, capsys, monkeypatch, stop, before
    ) -> None:
        """R19: killed before or after each step, the rerun finishes and the deploy ran once."""
        root''')

    # R17
    rep('''@pytest.mark.parametrize("old, new", CHANGED, ids=["deploy", "cleanup"])
    @pytest.mark.parametrize("fetched", [False, True])
    def test_a_changed_command_is_asked_again(''', '''@pytest.mark.parametrize(
        "old, new, fetched",
        [(*CHANGED[0], False), (*CHANGED[1], True)],
        ids=["deploy", "cleanup-fetched"],
    )
    def test_a_changed_command_is_asked_again(''')

    # R19
    rep('''@pytest.mark.parametrize("how", ["amended", "rebased", "reset", "merged"])''',
        '''@pytest.mark.parametrize("how", ["rebased", "reset", "merged"])''')
    rep('''    listed = {"amended": "Theirs instead", "reset": theirs}.get(how, "Their fixup")''',
        '''    listed = theirs if how == "reset" else "Their fixup"''')

    # R16
    rep('''OURS = ".sdlc/work/001-thing/spec.md"


    @pytest.mark.parametrize(
        "path",
        [
            OURS,
            ".sdlc/work/inbox.md",
            ".sdlc/work/002-other/notes.md",
            # The same folder where the filesystem ignores case.
            ".SDLC/work/001-thing/intent.md",
            ".sdlc/Work/inbox.md",
            # A symlink in place of the folder's parent, which takes everything in it away there.
            ".SDLC",
        ],
    )
    @pytest.mark.parametrize("reverted", [False, True])
    def test_a_fixup_under_the_work_folder_is_refused(''', '''OURS = ".sdlc/work/001-thing/spec.md"
    # Every spelling of a path in or in place of the work folder: the change's own, the register,
    # another change's, the same folder where the filesystem ignores case, and a symlink in place of
    # the folder's parent, which takes everything in it away there.
    IN_THE_WORK_FOLDER = [
        OURS,
        ".sdlc/work/inbox.md",
        ".sdlc/work/002-other/notes.md",
        ".SDLC/work/001-thing/intent.md",
        ".sdlc/Work/inbox.md",
        ".SDLC",
    ]


    @pytest.mark.portable
    def test_overlaps_holds_every_spelling_of_the_work_folder() -> None:
        """533 R6: `_overlaps()` holds a path in the work folder, however it is spelled, and one that
        takes the place of a folder it is in; never a folder that only starts with its name, another
        folder beside it, or a path outside."""
        overlaps = sdlc.land_change._overlaps
        for path in IN_THE_WORK_FOLDER:
            assert overlaps(path, ".sdlc/work") is True, path
        for path in (".sdlc/workshop/x", ".sdlc/reports/notes.md", "fix.txt"):
            assert overlaps(path, ".sdlc/work") is False, path


    @pytest.mark.parametrize(
        "path, reverted",
        [(OURS, False), (".SDLC", False), (".sdlc/work/inbox.md", True)],
    )
    def test_a_fixup_under_the_work_folder_is_refused(''')
    rep('''    """533 R6: the change's folder, the register and another change's folder never ride on a
        fixup, however its path is spelled, not even when a later one takes it back; nor does a path
        that replaces the folder they are in, so what git ignores there, which no commit holds, stays
        whatever the person answers."""''', '''    """533 R6: the change's folder and the register never ride on a fixup, not even when a later
        one takes it back; nor does a path that replaces the folder they are in, so what git ignores
        there, which no commit holds, stays whatever the person answers. Every spelling of the folder:
        `test_overlaps_holds_every_spelling_of_the_work_folder`."""''')

    # R18
    rep('''@pytest.mark.parametrize("sep", ["\\n", "\\r", "\\u2028"])
    def test_a_path_can_t_hide_another_in_the_preview(
        tmp_path, fake, remote, capsys, monkeypatch, sep
    ) -> None:
        """533 R13: a path holding line breaks is quoted on one line, so nothing after it is pushed
        past the preview's cut; one deleted, too. The report's `fold` holds each as it is."""
        root = _repo(tmp_path)
        clone = _teammate(tmp_path, remote)
        old = f"old{sep}.txt"
        _fixup(clone, "main", {old: "kept here\\n"}, "A file")
        _git(root, "pull", "-q", "--ff-only", "origin", "main")
        _, branch = _proposed(root, capsys, monkeypatch)
        long = f"a{sep * 45}b"''', '''@pytest.mark.portable
    def test_one_line_quotes_each_line_break() -> None:
        """533 R13: `_one_line()` quotes a path holding any line break, each alone, and returns a
        printable one as it is."""
        one_line = sdlc.land_change._one_line
        for sep in ("\\n", "\\r", "\\u2028"):
            assert one_line(f"old{sep}.txt") == json.dumps(f"old{sep}.txt"), repr(sep)
        assert one_line("old file.txt") == "old file.txt"


    def test_a_path_can_t_hide_another_in_the_preview(tmp_path, fake, remote, capsys, monkeypatch):
        """533 R13: a path holding line breaks is quoted on one line, so nothing after it is pushed
        past the preview's cut; one deleted, too. The report's `fold` holds each as it is. Both paths
        hold `\\n`, `\\r` and `\\u2028`: git's output is read as bytes, where a switch to text would turn
        up only as a `\\r`."""
        seps = "\\n\\r\\u2028"
        root = _repo(tmp_path)
        clone = _teammate(tmp_path, remote)
        old = f"old{seps}.txt"
        _fixup(clone, "main", {old: "kept here\\n"}, "A file")
        _git(root, "pull", "-q", "--ff-only", "origin", "main")
        _, branch = _proposed(root, capsys, monkeypatch)
        long = f"a{seps * 15}b"''')

    # R24
    a = s.index('def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal(')
    b = s.index('def _wip(changes: list[dict]) -> dict:')
    c = s.index('def test_a_change_s_paths_leave_out_the_base_it_landed_on(')
    d = s.index('def test_a_window_with_no_pull_request_says_nothing_of_them(')
    wip = s[b:c]
    merged = '''def test_a_change_landed_after_review_is_dated_measured_and_counted(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R23: with a two-day review, the landing's date is GitHub's merge, `measured_at` the
        proposal's, and the retrospective's span ends there. R24: counted back from `commits=`, what
        landed under it while it waited isn't its own. R25: the retrospective counts how many landed
        through a PR and their median wait, approvals and rounds `unmeasured`, in a window that has
        one."""
        root, branch = _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch)
        (rec,) = sdlc.closed_changes(root, None, "main")
        assert rec["name"] == branch and rec["close_date"] == "2027-01-05"
        assert rec["close_at"].startswith("2027-01-05T09:00:00")
        assert rec["measured_at"].startswith("2027-01-03T09:00:00")
        # Two changes built one after the other, the first landing two days after it was proposed: a
        # span that ended at the landing would cover the second's.
        second = {**rec, "close_at": "2027-01-05T09:30:00+00:00",
                  "measured_at": "2027-01-05T09:30:00+00:00"}  # fmt: skip
        totals = {"elapsed": 60, "agent": 1, "response": 1, "away": 1}
        rows = [{**r, "metrics": {**r["metrics"], "coverage": "full", "totals": totals}}
                for r in (rec, second)]  # fmt: skip
        assert _wip(rows)["max"] == 1
        assert _wip([{**r, "measured_at": r["close_at"]} for r in rows])["max"] == 2

        base = sdlc._change_base(root, branch, rec["sha"], rec["close_sha"])
        assert _git(root, "show", "-s", "--format=%s", base) == "Theirs"
        paths = sdlc.change_paths(root, rec)
        assert "thing.txt" in paths and "theirs.txt" not in paths

        cfg = sdlc.load_config(root)[0]
        out = sdlc.retro.retro(root, cfg, date(2027, 1, 6))
        assert out["pull_requests"] == {
            "landed": 1, "review_wait_hours": 48.0, "approvals": "unmeasured", "rounds": "unmeasured",
        }  # fmt: skip
        monkeypatch.chdir(root)
        capsys.readouterr()
        sdlc.retro.cmd_retro(root, False, True)
        report = capsys.readouterr().out
        assert "Landed through a pull request: 1" in report and "48.0 hours" in report


    '''
    s = s[:a] + merged + wip + s[d:]
    p.write_text(s)
    PYEOF
    python3 /tmp/820_pr_edit.py && uv run --group dev ruff check tests/test_pull_request.py; uv run --group dev ruff format --check tests/test_pull_request.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_pull_request.py. Call Read before editing.]

### Call 56

Command:
    cat > /tmp/820_pr_edit2.py <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:120]
        s = s.replace(old, new)

    rep('''    past the preview's cut; one deleted, too. The report's `fold` holds each as it is. Both paths
        hold `\\n`, `\\r` and `\\u2028`: git's output is read as bytes, where a switch to text would turn
        up only as a `\\r`."""''', '''    past the preview's cut; one deleted, too. The report's `fold` holds each as it is. Both paths
        hold a newline, a carriage return and a line separator: git's output is read as bytes, where
        a switch to text would turn up only as the carriage return."""''')

    # R21: required checks
    rep('''@pytest.mark.parametrize(
        "land, state, said",
        [
            ({"rules": RULED}, "met", None),
            ({"rules": RULED[:1], "branch": "protected",
              "status_checks": {"contexts": ["check"], "checks": [{"context": "lint"}]}}, "met", None),
            ({"rules": RULED[:1] + [{"type": "required_status_checks", "parameters": {
                "required_status_checks": [{"context": "check"}]}}]}, "unmet", "lint"),
            ({"rules": RULED[:1], "branch": "protected", "status_checks": "off"}, "unmet",
             "check, lint"),
            ({"rules": "fail"}, "unknown", "boom"),
            ({"rules": [], "branch": "protected", "status_checks": "denied"}, "unknown", "Not Found"),
            ({"rules": [], "branch": "fail"}, "unknown", "boom"),
        ],
    )  # fmt: skip
    def test_pr_check_says_whether_github_requires_the_named_checks(
        tmp_path, fake, remote, capsys, land, state, said
    ) -> None:
        """708 R12: with `pr_checks` on the base, `required checks` is `met` only when a ruleset or
        classic protection requires each named check, `unmet` naming the rest and the way on, and
        `unknown` with why when GitHub can't say; exit 1 on `unmet`, as any prerequisite."""
        root = _repo(tmp_path, READY + '[git]\\nland = "pr"\\npr_checks = ["check", "lint"]\\n')
        fake.set(land=land)
        code, out, lines = _pr_check(root, capsys)
        line = lines["required checks"]
        assert line["state"] == state, line
        assert [p["name"] for p in out["prerequisites"]] == [*REQUIRED, "required checks"]
        if state == "unmet":
            assert code == 1 and said in line["do"] and "ruleset" in line["do"], line
            assert "git.pr_checks" in line["do"], line
        elif state == "unknown":
            assert said in line["do"], line
        else:
            assert "do" not in line
        calls''', '''def test_pr_check_says_whether_github_requires_the_named_checks(
        tmp_path, fake, remote, capsys
    ) -> None:
        """708 R12: with `pr_checks` on the base, a ruleset requiring `check` alone leaves `required
        checks` `unmet`, naming `lint` and the way on: exit 1, as any prerequisite. The other readings
        of GitHub's rules: `test_merge_requirements_read_into_each_pr_check_line`."""
        root = _repo(tmp_path, READY + '[git]\\nland = "pr"\\npr_checks = ["check", "lint"]\\n')
        fake.set(land={"rules": RULED[:1] + [{"type": "required_status_checks", "parameters": {
            "required_status_checks": [{"context": "check"}]}}]})  # fmt: skip
        code, out, lines = _pr_check(root, capsys)
        line = lines["required checks"]
        assert line["state"] == "unmet", line
        assert [p["name"] for p in out["prerequisites"]] == [*REQUIRED, "required checks"]
        assert code == 1 and "lint" in line["do"] and "ruleset" in line["do"], line
        assert "git.pr_checks" in line["do"], line
        calls''')

    # R21: auto-merge waits on
    rep('''@pytest.mark.parametrize(
        "land, state",
        [
            ({"rules": CHECKED}, "met"),
            ({"rules": [{"type": "pull_request",
                         "parameters": {"required_approving_review_count": 1}}]}, "met"),
            ({"rules": [], "branch": "protected", "reviews": "on"}, "met"),
            ({"rules": [{"type": "pull_request",
                         "parameters": {"required_approving_review_count": 0}}]}, "unmet"),
            ({"rules": [], "branch": "protected", "reviews": "off", "status_checks": "off"}, "unmet"),
            ({"rules": "fail"}, "unknown"),
            ({"rules": [], "branch": "protected", "reviews": "denied"}, "unknown"),
        ],
    )  # fmt: skip
    def test_pr_check_says_what_auto_merge_would_wait_on(
        tmp_path, fake, remote, capsys, land, state
    ) -> None:
        """782 R5: `auto-merge waits on` is `met` when the base branch requires a check or an approving
        review, by a ruleset or classic protection; `unmet` when both were read and neither is, saying
        each pull request is then merged by hand, the ruleset check that fixes it and that such a
        check can refuse an admin's direct landing; `unknown` with why otherwise. Advice: exit 0."""
        root = _repo(tmp_path, READY)
        fake.set(land=land)
        code, _, by_name = _pr_check(root, capsys)
        line = by_name["auto-merge waits on"]
        assert code == 0 and line["state"] == state, line
        if state == "met":
            assert "do" not in line, line
        elif state == "unmet":
            assert "by hand" in line["do"] and "ruleset on main" in line["do"], line
            assert "direct landing" in line["do"] and "bypass" in line["do"], line
        else:
            assert line["do"] and "by hand" not in line["do"], line
    ''', '''def test_pr_check_says_what_auto_merge_would_wait_on(tmp_path, fake, remote, capsys) -> None:
        """782 R5: `auto-merge waits on` is `unmet` when the rules were read and require neither a
        check nor an approving review, saying each pull request is then merged by hand, the ruleset
        check that fixes it and that such a check can refuse an admin's direct landing. Advice: exit
        0. The other readings of GitHub's rules: `test_merge_requirements_read_into_each_pr_check_line`."""
        root = _repo(tmp_path, READY)
        fake.set(land={"rules": [{"type": "pull_request",
                                  "parameters": {"required_approving_review_count": 0}}]})  # fmt: skip
        code, _, by_name = _pr_check(root, capsys)
        line = by_name["auto-merge waits on"]
        assert code == 0 and line["state"] == "unmet", line
        assert "by hand" in line["do"] and "ruleset on main" in line["do"], line
        assert "direct landing" in line["do"] and "bypass" in line["do"], line


    # Each reading of GitHub's rules for `main`, the line of `pr-check` it is read into, that line's
    # state, and what its `do` says (None where a met line has none).
    REQUIREMENTS = [
        ({"rules": RULED}, "required checks", "met", None),
        ({"rules": RULED[:1], "branch": "protected",
          "status_checks": {"contexts": ["check"], "checks": [{"context": "lint"}]}},
         "required checks", "met", None),
        ({"rules": RULED[:1], "branch": "protected", "status_checks": "off"}, "required checks",
         "unmet", "check, lint"),
        ({"rules": "fail"}, "required checks", "unknown", "boom"),
        ({"rules": [], "branch": "protected", "status_checks": "denied"}, "required checks",
         "unknown", "Not Found"),
        ({"rules": [], "branch": "fail"}, "required checks", "unknown", "boom"),
        ({"rules": CHECKED}, "auto-merge waits on", "met", None),
        ({"rules": [{"type": "pull_request", "parameters": {"required_approving_review_count": 1}}]},
         "auto-merge waits on", "met", None),
        ({"rules": [], "branch": "protected", "reviews": "on"}, "auto-merge waits on", "met", None),
        ({"rules": [], "branch": "protected", "reviews": "off", "status_checks": "off"},
         "auto-merge waits on", "unmet", "by hand"),
        ({"rules": "fail"}, "auto-merge waits on", "unknown", "boom"),
        ({"rules": [], "branch": "protected", "reviews": "denied"}, "auto-merge waits on", "unknown",
         "Not Found"),
    ]  # fmt: skip


    @pytest.mark.portable
    def test_merge_requirements_read_into_each_pr_check_line(tmp_path, fake) -> None:
        """708 R12, 782 R5: each reading of GitHub's rules and protection, by the GitHub tracker's
        `merge_requirements()`, reads into `required checks` (`pr_checks` naming `check` and `lint`)
        and `auto-merge waits on`: `met` with no `do`, `unmet` naming what is missing and the way on,
        `unknown` with why GitHub couldn't say; and no call it makes writes."""
        root = _repo(tmp_path, READY, remote=False)
        found = sdlc.tracker(root, sdlc.load_config(root)[0])
        lc = sdlc.land_change
        for land, name, state, said in REQUIREMENTS:
            fake.set(land=land, calls=[])
            read = found.merge_requirements("main", lc.LAND_FACTS_TIMEOUT)
            lines = {"required checks": lc._required_line(read, "main", ["check", "lint"]),
                     "auto-merge waits on": lc._waits_line(read, "main")}  # fmt: skip
            line = lines[name]
            assert line["state"] == state, (land, line)
            if said is None:
                assert "do" not in line, (land, line)
            else:
                assert said in line["do"], (land, line)
            if state == "unmet" and name == "required checks":
                assert "ruleset" in line["do"] and "git.pr_checks" in line["do"], line
            if state == "unknown":
                assert "by hand" not in line["do"], line
            assert fake()["calls"] and not _writes(fake()["calls"]), _writes(fake()["calls"])
    ''')

    # R22
    rep('''@pytest.mark.parametrize(
        "name, broken, do",
        [
            ("tracker", lambda r, f, m: _set_config(r, '[archive]\\ntarget = "none"\\n'), "github"),
            ("numbers", lambda r, f, m: _set_config(r, '[archive]\\ntarget = "none"\\n'), "github"),
            ("remote", lambda r, f, m: _git(r, "remote", "rename", "origin", "up"), "release.remote"),
            ("gh signed in", lambda r, f, m: m.setenv("FAKE_GH_SIGNED_OUT", "1"), "gh auth login"),
            ("rebase merging", lambda r, f, m: f.set(allows={"rebaseMergeAllowed": False}), "GitHub"),
            ("git", lambda r, f, m: m.setattr(sdlc.land_change, "GIT_NEEDED", (99, 0)),
             "99.0 or later"),
            ("base branch", lambda r, f, m: _git(r, "commit", "-q", "--allow-empty", "-m", "mine"),
             "/sdlc:publish"),
            ("base branch", lambda r, f, m: _behind_theirs(r), "git pull --ff-only"),
            ("closes", lambda r, f, m: _half_closed(r), "/sdlc:close 001"),
            ("deploys", lambda r, f, m: _open_deploy(r), "sdlc.py deployed 000"),
            ("register", lambda r, f, m: _set_config(r, GITHUB), "/sdlc:setup register"),
            ("numbers above history", lambda r, f, m: _last_id(r, 7, m, 5), "open and close 2 "),
        ],
    )  # fmt: skip
    def test_pr_check_names_each_prerequisite_unmet(
        tmp_path, fake, remote, capsys, monkeypatch, name, broken, do
    ) -> None:
        """R29: each on its own, with what to do, and exit 1."""
        root = _repo(tmp_path, READY)
        broken(root, fake, monkeypatch)
        code, out, by_name = _pr_check(root, capsys)
        assert code == 1 and by_name[name]["state"] == "unmet", out
        assert do in by_name[name]["do"], by_name[name]''', '''@pytest.mark.parametrize(
        "names, broken, do",
        [
            (("tracker", "numbers"), lambda r, f, m: _set_config(r, '[archive]\\ntarget = "none"\\n'),
             "github"),
            (("remote",), lambda r, f, m: _git(r, "remote", "rename", "origin", "up"),
             "release.remote"),
            (("gh signed in",), lambda r, f, m: m.setenv("FAKE_GH_SIGNED_OUT", "1"), "gh auth login"),
            (("rebase merging",), lambda r, f, m: f.set(allows={"rebaseMergeAllowed": False}),
             "GitHub"),
            (("git",), lambda r, f, m: m.setattr(sdlc.land_change, "GIT_NEEDED", (99, 0)),
             "99.0 or later"),
            (("closes",), lambda r, f, m: _half_closed(r), "/sdlc:close 001"),
            (("deploys",), lambda r, f, m: _open_deploy(r), "sdlc.py deployed 000"),
            (("register",), lambda r, f, m: _set_config(r, GITHUB), "/sdlc:setup register"),
            (("numbers above history",), lambda r, f, m: _last_id(r, 7, m, 5), "open and close 2 "),
        ],
    )  # fmt: skip
    def test_pr_check_names_each_prerequisite_unmet(
        tmp_path, fake, remote, capsys, monkeypatch, names, broken, do
    ) -> None:
        """R29: each on its own, with what to do, and exit 1; a tracker that opens no pull requests
        leaves both it and the numbers unmet. A bad base branch: `test_only_a_base_that_is_behind_is_
        marked_behind`."""
        root = _repo(tmp_path, READY)
        broken(root, fake, monkeypatch)
        code, out, by_name = _pr_check(root, capsys)
        for name in names:
            assert code == 1 and by_name[name]["state"] == "unmet", out
            assert do in by_name[name]["do"], by_name[name]''')
    rep('''@pytest.mark.parametrize(
        "broken, behind",
        [
            (_behind_theirs, True),
            (lambda r: _git(r, "commit", "-q", "--allow-empty", "-m", "mine"), False),
            (_no_base_on_the_remote, False),
            (_unreadable_remote, False),
            (lambda r: None, False),
        ],
        ids=["behind", "ahead", "no branch there", "unreadable", "met"],
    )
    def test_only_a_base_that_is_behind_is_marked_behind(
        tmp_path, fake, remote, capsys, broken, behind
    ) -> None:
        """683 R9: a local base only behind the remote's carries `"behind": true`, its `do` naming
        `sdlc.py pull-base` first and `git pull --ff-only` as the plain-git way; no other base line
        carries the key."""
        root = _repo(tmp_path, READY)
        broken(root)
        line = _pr_check(root, capsys)[2]["base branch"]
        assert ("behind" in line) is behind, line''', '''@pytest.mark.parametrize(
        "broken, behind, do",
        [
            (_behind_theirs, True, "git pull --ff-only"),
            (lambda r: _git(r, "commit", "-q", "--allow-empty", "-m", "mine"), False, "/sdlc:publish"),
            (_no_base_on_the_remote, False, None),
            (_unreadable_remote, False, None),
            (lambda r: None, False, None),
        ],
        ids=["behind", "ahead", "no branch there", "unreadable", "met"],
    )
    def test_only_a_base_that_is_behind_is_marked_behind(
        tmp_path, fake, remote, capsys, broken, behind, do
    ) -> None:
        """683 R9: a local base only behind the remote's carries `"behind": true`, its `do` naming
        `sdlc.py pull-base` first and `git pull --ff-only` as the plain-git way; no other base line
        carries the key. R29: a base behind or ahead is unmet, exit 1, with its way on."""
        root = _repo(tmp_path, READY)
        broken(root)
        code, _, lines = _pr_check(root, capsys)
        line = lines["base branch"]
        assert ("behind" in line) is behind, line
        if do is not None:
            assert code == 1 and line["state"] == "unmet" and do in line["do"], line''')

    # R23
    rep('''@pytest.mark.parametrize("repo", ["a/b/c", "../x", "x", "", "x/..", "x/y z"])
    def test_allow_auto_merge_refuses_a_name_not_owner_slash_repo(
        tmp_path, fake, remote, capsys, repo
    ) -> None:
        """794 R4: a `--repo` not shaped `owner/name` is refused, exit 1 with `why`, before any call
        to GitHub."""
        root = _repo(tmp_path, READY)
        fake.set(allows={"autoMergeAllowed": False}, role="ADMIN")
        before = len(fake()["calls"])
        code, out = _allow(root, capsys, repo)
        assert code == 1 and out["changed"] is False and "owner/name" in out["why"], out
        assert len(fake()["calls"]) == before, fake()["calls"][before:]''', '''def test_allow_auto_merge_refuses_a_name_not_owner_slash_repo(tmp_path, fake, remote, capsys):
        """794 R4: a `--repo` not shaped `owner/name` is refused, exit 1 with `why`, before any call
        to GitHub."""
        root = _repo(tmp_path, READY)
        fake.set(allows={"autoMergeAllowed": False}, role="ADMIN")
        before = len(fake()["calls"])
        for repo in ("a/b/c", "../x", "x", "", "x/..", "x/y z"):
            code, out = _allow(root, capsys, repo)
            assert code == 1 and out["changed"] is False and "owner/name" in out["why"], (repo, out)
            assert len(fake()["calls"]) == before, (repo, fake()["calls"][before:])''')
    p.write_text(s)
    PYEOF
    python3 /tmp/820_pr_edit2.py && uv run --group dev ruff check tests/test_pull_request.py; uv run --group dev ruff format --check tests/test_pull_request.py
Exit: 0
Output:
    E501 Line too long (103 > 100)
        --> tests/test_pull_request.py:3393:101
         |
    3391 |     check nor an approving review, saying each pull request is then merged by hand, the ruleset
    3392 |     check that fixes it and that such a check can refuse an admin's direct landing. Advice: exit
    3393 |     0. The other readings of GitHub's rules: `test_merge_requirements_read_into_each_pr_check_line`."""
         |                                                                                                     ^^^
    3394 |     root = _repo(tmp_path, READY)
    3395 |     fake.set(land={"rules": [{"type": "pull_request",
         |

    Found 1 error.
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_pull_request.py. Call Read before editing.]

### Call 57

Command:
    grep -n "^def gh\b\|^def gh(" -B3 -A25 tests/test_pull_request.py | head -50; grep -n "portable" tests/test_pull_request.py | head; grep -n "portable" -A3 tests/conftest.py pyproject.toml | head -20
Exit: 0
Stages: 0 0
Output:
    534:@pytest.mark.portable
    554:@pytest.mark.portable
    602:@pytest.mark.portable
    1191:@pytest.mark.portable
    1201:@pytest.mark.portable
    2884:@pytest.mark.portable
    2953:@pytest.mark.portable
    3429:@pytest.mark.portable
    3653:@pytest.mark.portable
    3664:@pytest.mark.portable
    pyproject.toml:39:  "portable: must pass on Windows too; the Windows CI job runs only these",
    pyproject.toml-40-  "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed, fails then under SDLC_BROWSER=required",
    pyproject.toml-41-  "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
    pyproject.toml-42-  "real_sessions: runs sweep's `claude agents --json` reading, which every other test stands in for (conftest.py)",

### Call 58

Command:
    grep -n "def gh\b\|def gh(" -A25 tests/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/conftest.py-485-    monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
    tests/conftest.py-486-    monkeypatch.delenv("FAKE_GH_LAG", raising=False)
    tests/conftest.py-487-    monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
    tests/conftest.py-488-    monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
    tests/conftest.py-489-    if not request.node.get_closest_marker("real_gh"):
    tests/conftest.py-490-        # Imported here, not at the top: a child process loads this file by path
    tests/remote_gate.py:954:    def gh(self, *args: str) -> subprocess.CompletedProcess:
    tests/remote_gate.py-955-        return self._call(["gh", *args])
    tests/remote_gate.py-956-
    tests/remote_gate.py-957-    def tail(self, done: subprocess.CompletedProcess) -> str:
    tests/remote_gate.py-958-        """The last lines a failed call printed, for the reason a fallback gives."""
    tests/remote_gate.py-959-        text = (done.stderr or done.stdout or "").strip().splitlines()[-3:]
    tests/remote_gate.py-960-        return ("\n" + "\n".join(text)) if text else ""
    tests/remote_gate.py-961-
    tests/remote_gate.py-962-    def attempt(self) -> int:
    tests/remote_gate.py-963-        """The remote attempt, to its verdict: 0 or 1, or `Fallback` raised."""
    tests/remote_gate.py-964-        if self.mode == "failed":
    tests/remote_gate.py-965-            # The red record is another worktree's file on this machine, never a runner's: its
    tests/remote_gate.py-966-            # ids are read here and travel in the scratch commit's message alone (572 R11).
    tests/remote_gate.py-967-            ids, why = failed_gate.named(

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:120]
        s = s.replace(old, new)
    rep('''    check that fixes it and that such a check can refuse an admin's direct landing. Advice: exit
        0. The other readings of GitHub's rules: `test_merge_requirements_read_into_each_pr_check_line`."""''',
    '''    check that fixes it and that such a check can refuse an admin's direct landing. Advice: exit
        0. The other readings of GitHub's rules:
        `test_merge_requirements_read_into_each_pr_check_line`."""''')
    rep('''    leaves both it and the numbers unmet. A bad base branch: `test_only_a_base_that_is_behind_is_
        marked_behind`."""''', '''    leaves both it and the numbers unmet. A bad base branch:
        `test_only_a_base_that_is_behind_is_marked_behind`."""''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests/ -q && uv run --group dev ruff format --check tests/ | tail -1; time uv run --group dev pytest -q -p no:randomly tests/test_pull_request.py -k "test_prose_with_no_pair or test_close_check_reads_each_named or test_a_rerun_resumes_from_any_stop or test_a_fold_resumes_from_any_stop or test_a_finish_stopped_at_any_step or test_a_changed_command_is_asked_again or test_a_diverged_branch_is_refused or test_overlaps_holds or test_a_fixup_under_the_work_folder or test_one_line_quotes or test_a_path_can_t_hide or test_a_change_landed_after_review or test_pr_check_says_whether or test_pr_check_says_what_auto or test_merge_requirements_read or test_pr_check_names_each or test_only_a_base_that or test_allow_auto_merge_refuses_a_name" 2>&1 | tail -30
Exit: 0
Stages: 0
Output:
    245 files already formatted
    ...................................................                      [100%]
    51 passed, 476 deselected in 46.42s
    uv run --group dev pytest -q -p no:randomly tests/test_pull_request.py -k  2>  22.57s user 19.61s system 90% cpu 46.567 total
    tail -30  0.00s user 0.00s system 0% cpu 46.566 total
    [This command modified 1 file you've previously read: tests/test_pull_request.py. Call Read before editing.]

### Call 60

Command:
    git merge-base HEAD main && git grep -c "def test_a_commit_close_didn_t_push_is_never_overwritten(\|def test_train_run_starts_a_rounds_reviewers_together(\|def test_train_run_stops_at_a_kept_change_and_resumes(" -- tests/
Exit: 0
Output:
    29c46cf3ffe9c1925ed0d0e441f947f257e7f86f
    tests/test_pull_request.py:1
    tests/test_train_loop.py:2

### Call 61

Command:
    mkdir -p /tmp/820 && cat > /tmp/820/gen.py <<'PYEOF'
    import subprocess, sys
    from pathlib import Path
    BASE = "29c46cf3ffe9c1925ed0d0e441f947f257e7f86f"
    M, G, P = "tests/test_train_marshal.py", "tests/test_train_gate.py", "tests/test_pull_request.py"
    absent = [
     (M, "def test_with_land_auto_off_nothing_joins("),
     (M, "def test_an_addition_whose_dependency_is_still_open_is_refused("),
     (M, "def test_an_addition_past_the_batch_limit_is_refused("),
     (M, "def test_autopilots_train_takes_no_addition("),
     (M, "def test_a_fault_naming_three_changes_falls_back("),
     (M, "def test_a_plan_that_breaks_a_dependency_is_refused("),
     (M, "test_the_loop_runs_a_pairs_steps_in_one_group"),
     ("tests/in_process.py", "test_the_loop_runs_a_pairs_steps_in_one_group"),
     (M, "before-604"),
     (M, '("none", "before")'),
     (M, '"no call on a kept line"'),
     (M, '("shared", "own")'),
     (M, '"self": (['),
     (G, "test_a_kept_landing_change_ejects_only_its_change"),
     (G, "def test_no_reuse_without_a_valid_build_when("),
     (G, "def test_an_earlier_build_the_reuse_cant_take_runs_it_in_full("),
     (G, "def test_bisect_check_is_read_from_the_base_branch_alone("),
     (G, "def test_bisect_remote_is_read_from_the_base_branch_alone("),
     (G, "def test_a_check_on_merge_base_fails_as_stacked("),
     (G, "def test_a_remote_round_pass_is_reusable("),
     (G, "def test_a_remote_tip_gate_covers_the_train_and_lands_gate_full("),
     (G, "def test_a_train_of_one_runs_the_build_before_it_lands("),
     (G, "def test_no_build_runs_unless_a_change_calls_for_it("),
     (G, '("docs/bb.md", ["docs/"], "same")'),
     (G, '("docs/bb.md", None, "batch")'),
     (G, '"leave it out"'),
     (G, '"other-digest"'),
     (G, '"code-move", "build-due", "unvouched"'),
     (G, 'ids=["still", "rebased"]'),
     (P, "def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal("),
     (P, "def test_a_change_s_paths_leave_out_the_base_it_landed_on("),
     (P, "def test_the_retrospective_counts_the_review_wait("),
     (P, '@pytest.mark.parametrize("reverted", [False, True])'),
     (P, '@pytest.mark.parametrize("fetched", [False, True])'),
     (P, '@pytest.mark.parametrize("sep", ['),
     (P, '["amended", "rebased", "reset", "merged"]'),
     (P, '@pytest.mark.parametrize("before", [True, False])'),
     (P, '("_step_shape", True)'),
     (P, '("_step_archive", True)'),
     (P, '("_step_record_landing", True)'),
     (P, '("_note_deploying", True)'),
     (P, '("_push_change", True)'),
     (P, '("numbers", lambda r'),
     (P, '("base branch", lambda'),
     (P, '@pytest.mark.parametrize("repo", ['),
     (P, "def test_prose_with_no_pair_is_sent_as_it_is(text)"),
     (P, 'in (None, "waiting")'),
    ]
    present_defs = [
     (M, n) for n in """test_addition_refusal_answers_each_kind_of_addition
    test_an_addition_with_a_signal_is_proposed_for_the_next_landing
    test_the_marshal_adds_a_change_that_became_ready
    test_a_plan_past_the_batch_limit_is_refused
    test_autopilots_train_meets_the_marshals_checks
    test_a_train_from_before_the_marshal_lands_as_before
    test_a_pairs_build_group_starts_both_builders_together
    test_independent_faults_are_patched_together_and_gated_once
    test_with_no_marshal_reply_the_train_lands_as_today
    test_marshal_check_refuses_a_fault_past_the_pair
    test_a_fault_quoting_a_line_not_in_the_red_still_bisects
    test_fault_evidence_is_a_whole_line_of_its_length
    test_a_fault_on_a_path_another_live_change_edits_still_bisects
    test_a_plan_that_adds_or_drops_a_change_is_refused
    test_a_repeated_patcher_and_broken_pair_calls_the_marshal""".split()] + [
     ("tests/test_train_loop.py", "test_train_run_starts_a_rounds_reviewers_together"),
     ("tests/test_train_loop.py", "test_train_run_stops_at_a_kept_change_and_resumes"),
     ("tests/test_train_patch.py", "test_autopilot_s_train_never_opens_a_round"),
     ("tests/test_factory_gate.py", "test_land_remote_is_read_from_the_base_branch_alone"),
    ] + [(G, n) for n in """test_reusable_build_answers_each_earlier_build
    test_a_docs_only_fix_reuses_the_green_build
    test_a_fix_the_green_build_cant_cover_runs_it_in_full
    test_bisect_for_reads_bisect_check_from_the_base_branch_alone
    test_failing_acceptance_checks_as_stacked_eject_only_that_change
    test_a_stacked_check_out_of_time_pauses_the_train
    test_a_remote_round_gate_taken_before_the_report_runs_land_rest
    test_a_red_remote_tip_is_bisected_remotely
    test_land_rest_for_runs_only_on_the_rounds_own_digest
    test_a_round_scope_gate_runs_check_without_its_remainder
    test_reusable_gate_refuses
    test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict
    test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh
    test_train_build_names_the_build_only_when_due
    test_a_red_build_stops_the_train
    test_gate_build_runs_the_bases_build_and_records_it
    test_a_train_of_one_is_gated_at_its_tip
    test_a_green_train_of_one_records_its_tip_gate
    test_a_leak_under_the_tip_ejects_the_change_that_holds_it""".split()] + [(P, n) for n in """test_a_fixup_under_the_work_folder_is_refused
    test_overlaps_holds_every_spelling_of_the_work_folder
    test_a_changed_command_is_asked_again
    test_a_run_that_waits_approves_nothing_new
    test_a_path_can_t_hide_another_in_the_preview
    test_one_line_quotes_each_line_break
    test_a_diverged_branch_is_refused
    test_a_commit_close_didn_t_push_is_never_overwritten
    test_a_finish_stopped_at_any_step_runs_the_deploy_once
    test_a_rerun_resumes_from_any_stop
    test_a_fold_resumes_from_any_stop
    test_pr_check_says_whether_github_requires_the_named_checks
    test_pr_check_says_what_auto_merge_would_wait_on
    test_merge_requirements_read_into_each_pr_check_line
    test_pr_check_names_each_prerequisite_unmet
    test_only_a_base_that_is_behind_is_marked_behind
    test_allow_auto_merge_refuses_a_name_not_owner_slash_repo
    test_a_change_landed_after_review_is_dated_measured_and_counted
    test_prose_with_no_pair_is_sent_as_it_is
    test_close_check_reads_each_named_check_on_the_pushed_head""".split()]
    present = [(f, f"def {n}(") for f, n in present_defs] + [
     ("tests/in_process.py", "test_a_pairs_build_group_starts_both_builders_together"),
     ("tests/test_train_patch.py", '"no call on a kept line"'),
     (G, "test_train_run_stops_at_a_kept_change_and_resumes"),
    ]
    bad = []
    for f, t in absent:
        assert "'" not in t, t
        old = subprocess.run(["git", "show", f"{BASE}:{f}"], capture_output=True, text=True).stdout
        n_old = old.count(t)
        now = Path(f).read_text().count(t)
        # elsewhere in tests at base
        other = subprocess.run(["git", "grep", "-lF", t, BASE, "--", "tests/"], capture_output=True, text=True).stdout.split()
        other = [o.split(":", 1)[1] for o in other if o.split(":", 1)[1] != f]
        if n_old < 1 or now != 0:
            bad.append(("absent", f, t, n_old, now, other))
        elif n_old != 1 or other:
            print("note: not unique at base", f, t, n_old, other, file=sys.stderr)
    for f, t in present:
        assert "'" not in t, t
        if Path(f).read_text().count(t) < 1:
            bad.append(("present", f, t))
    print("BAD", bad, file=sys.stderr)
    lines = [f"grep -cF '{t}' {f} | grep -qx 0" for f, t in absent] + [f"grep -qF '{t}' {f}" for f, t in present]
    print(" &&\n".join(lines))
    PYEOF
    cd <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly && python3 /tmp/820/gen.py > /tmp/820/block.sh; wc -l /tmp/820/block.sh
Exit: 0
Output:
    note: not unique at base tests/test_train_marshal.py test_the_loop_runs_a_pairs_steps_in_one_group 1 ['tests/in_process.py']
    note: not unique at base tests/in_process.py test_the_loop_runs_a_pairs_steps_in_one_group 1 ['tests/test_train_marshal.py']
    note: not unique at base tests/test_train_gate.py test_a_kept_landing_change_ejects_only_its_change 3 []
    note: not unique at base tests/test_train_gate.py "other-digest" 2 []
    note: not unique at base tests/test_pull_request.py @pytest.mark.parametrize("before", [True, False]) 3 ['tests/test_record_pull_request.py', 'tests/test_release_pull_request.py']
    note: not unique at base tests/test_pull_request.py ("base branch", lambda 2 []
    BAD [('absent', 'tests/test_pull_request.py', '("_step_shape", True)', 0, 0, []), ('absent', 'tests/test_pull_request.py', '("_step_archive", True)', 0, 0, []), ('absent', 'tests/test_pull_request.py', '("_step_record_landing", True)', 0, 0
         108 /tmp/820/block.sh

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    block = Path("/tmp/820/block.sh").read_text().rstrip("\n")
    head = '''# Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
    > limit and leaves the working tree as it found it, so any command failing outside an `if` or
    > `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The cut tests are gone and their cover stays

    Only a revert brings a removed test or case back, or takes away a test that covers one (R28): each
    removed text is absent from its file, each covering test's `def` is present.

    ```sh
    '''
    tail = '''
    ```

    ## Only tests changed

    No production code changes (R29): only a revert of the rule would put a file outside `tests/` and
    this change's folder into the diff from the change's base, the working tree included.

    ```sh
    git diff --quiet "$SDLC_BASE" -- . ':(exclude)tests' ':(exclude).sdlc/work/820-landing-tests-check-one-answer-directly'
    ```
    '''
    Path(".sdlc/work/820-landing-tests-check-one-answer-directly/checks.md").write_text(head + block + tail)
    EOF
    cd <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly && sh -ec "$(sed -n '/^## The cut tests/,/^## Only/p' .sdlc/work/820-*/checks.md | sed -n '/^```sh$/,/^```$/p' | sed '1d;$d')" && echo R28-PASS; SDLC_BASE=$(git merge-base HEAD main) sh -ec 'git diff --quiet "$SDLC_BASE" -- . '"':(exclude)tests' ':(exclude).sdlc/work/820-landing-tests-check-one-answer-directly'" && echo R29-PASS
Exit: 0
Output:
    R28-PASS
    R29-PASS

### Call 63

Command:
    grep -n "def read_only_command" -A12 plugins/factory/scripts/landing.py | head -20; grep -n "read_only_command(" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    2789-    one of `READ_ONLY_PROGRAMS`, named bare, with no `VAR=value` before it; `git` takes one of
    2790-    `READ_ONLY_GIT` as its very next word and none of `READ_ONLY_GIT_REFUSED`; each of `GREPS`
    2791-    none of the flags that follow symlinks as it recurses (`GREP_FOLLOWS`, but for `ugrep`'s
    2792-    `UGREP_EXTENSION`, any prefix of one of `GREP_FOLLOWS_LONG` grep would take for it, and
    2793-    `GREP_FOLLOWS_ACTION`) and none of ugrep's
    2794-    `GREP_REFUSED_LONG`, nor `---FILE`; and no word, nor an option's value (after `=`, or
    2795-    glued to a short option, or, for each of `GREPS`, to an `f` anywhere among joined short
    2796-    options, 764), is absolute, starts `~`, has a `..` component, or names an existing
    2797-    path that resolves outside `checkout`. That last rule sees only the paths the words name: a
    2798-    symlink out met by a program walking the tree itself is refused only by the grep flags above,
    plugins/factory/scripts/autopilot.py:1120:    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
    plugins/factory/scripts/autopilot.py:1158:        if refused := factory.landing.read_only_command(check["command"], tree):
    plugins/factory/scripts/factory.py:5964:    """Each of change `folder`'s acceptance checks `landing.read_only_command()` refuses, as the
    plugins/factory/scripts/factory.py:5978:        if why := landing.read_only_command(command, root):
    plugins/factory/scripts/factory.py:11619:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
    plugins/factory/scripts/factory.py:11656:            elif landing.read_only_command(shlex.join(words), here):
    plugins/factory/scripts/landing.py:40:`read_only_command()` passes and the approver judged harmless, never the approver alone) and
    plugins/factory/scripts/landing.py:2786:def read_only_command(text: str, checkout: Path) -> str | None:
    plugins/factory/scripts/landing.py:2922:    `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
    plugins/factory/scripts/landing.py:2950:        if why := read_only_command(c["command"], tree):

### Call 64

Command:
    cat > /tmp/820/ro.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.path.insert(0, "tests")
    import train_helpers  # loads factory by path, as the tests do
    factory = train_helpers.factory
    root = Path(".")
    folder = root / ".sdlc/work/820-landing-tests-check-one-answer-directly"
    for c in factory.sdlc_checks(folder) if hasattr(factory, "sdlc_checks") else []:
        print(c)
    text = (folder / "checks.md").read_text()
    import re
    blocks = re.findall(r"```sh\n(.*?)\n```", text, re.S)
    for b in blocks:
        print(repr(factory.landing.read_only_command(b, root.resolve())))
    EOF
    uv run --group dev python -I /tmp/820/ro.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    'an empty command between separators'
    '`$` outside single quotes'

### Call 65

Command:
    cat > /tmp/820/ro2.py <<'EOF'
    import sys
    from pathlib import Path
    sys.path.insert(0, "tests")
    import train_helpers
    ro = train_helpers.factory.landing.read_only_command
    root = Path(".").resolve()
    a = "grep -qF 'x' README.md"
    b = "grep -cF 'y' README.md | grep -qx 0"
    for name, text in {
        "and-newline": f"{a} &&\n{b}",
        "backslash": f"{a} && \\\n{b}",
        "lines": f"{a}\n{b}",
        "one-line": f"{a} && {b}",
    }.items():
        print(name, repr(ro(text, root)))
    EOF
    uv run --group dev python /tmp/820/ro2.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    and-newline 'an empty command between separators'
    backslash '`\\` outside single quotes'
    lines None
    one-line None

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/820-landing-tests-check-one-answer-directly/checks.md")
    s = p.read_text()
    n = s.count(" &&\n")
    s = s.replace(" &&\n", "\n")
    p.write_text(s)
    print(n)
    EOF
    uv run --group dev python /tmp/820/ro.py 2>&1 | tail -3; sh -ec "$(sed -n '/^## The cut tests/,/^## Only/p' .sdlc/work/820-*/checks.md | sed -n '/^```sh$/,/^```$/p' | sed '1d;$d')" && echo R28-PASS; git status --short
Exit: 0
Output:
    107
    None
    '`$` outside single quotes'
    R28-PASS
     M tests/in_process.py
     M tests/test_factory_gate.py
     M tests/test_pull_request.py
     M tests/test_train_gate.py
     M tests/test_train_marshal.py
     M tests/test_train_patch.py
    ?? .sdlc/work/

### Call 67

Command:
    rm -rf /tmp/820/base && mkdir -p /tmp/820/base && git archive 29c46cf3 tests | tar -x -C /tmp/820/base && sed -n '/^## The cut tests/,/^## Only/p' .sdlc/work/820-*/checks.md | sed -n '/^```sh$/,/^```$/p' | sed '1d;$d' > /tmp/820/r28.sh && (cd /tmp/820/base && sh -e /tmp/820/r28.sh; echo "exit on base: $?")
Exit: 0
Output:
    exit on base: 1

### Call 68

Command:
    cat > /tmp/820/mut.sh <<'EOF'
    #!/bin/sh
    # usage: mut.sh <file-under-break> <test node ids...>
    f="$1"; shift
    git diff -U0 -- "$f" | grep -E '^[-+][^-+]' 
    uv run --quiet --group dev pytest -q --tb=line -p no:cacheprovider "$@" 2>&1 | grep -E "Error|assert|passed|failed|error" | head -8
    EOF
    chmod +x /tmp/820/mut.sh && /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_addition_refusal_answers_each_kind_of_addition
Exit: 0
Output:
    -        return NO_ADDITION_AUTOPILOT
    +        pass
    E   assert (('003-cc', ['001']), None) == (None, ('refu...no addition"))
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:1149: assert (('003-cc', ['001']), None) == (None, ('refu...no addition"))
    1 failed in 1.74s

### Call 69

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_addition_refusal_answers_each_kind_of_addition
Exit: 0
Output:
    -        return NO_ADDITION_BEFORE
    +        pass
    E   AssertionError: assert (('003-cc', ['001']), None) == (None, ('refu...no addition'))
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:1151: AssertionError: assert (('003-cc', ['001']), None) == (None, ('refu...no addition'))
    1 failed in 1.70s

### Call 70

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_addition_refusal_answers_each_kind_of_addition
Exit: 0
Output:
    -            return r, ("refused", why)
    E   AssertionError: assert (('003-cc', ['004']), None) == (('003-cc', [...sed on main'))
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:1153: AssertionError: assert (('003-cc', ['004']), None) == (('003-cc', [...sed on main'))
    1 failed in 1.77s

### Call 71

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_addition_refusal_answers_each_kind_of_addition
Exit: 0
Output:
    -    if len(kept) >= limit:
    -        return r, ("refused", f"past [land] batch = {limit}")
    E   AssertionError: assert (('003-cc', ['001']), None) == (('003-cc', [...] batch = 2'))
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:1155: AssertionError: assert (('003-cc', ['001']), None) == (('003-cc', [...] batch = 2'))
    1 failed in 1.79s

### Call 72

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_addition_refusal_answers_each_kind_of_addition
Exit: 0
Output:
    -    if said := [*entry["excluded"], *entry["signals"]]:
    -        return r, ("next", "; ".join(said))
    E   AssertionError: assert (('003-cc', ['001']), None) == (('003-cc', [...base branch'))
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:1157: AssertionError: assert (('003-cc', ['001']), None) == (('003-cc', [...base branch'))
    1 failed in 2.80s

### Call 73

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_marshal_check_refuses_a_fault_past_the_pair
Exit: 0
Output:
    -    if kind == "FAULT" and len(ruling["changes"]) > PAIRED_FAULTS:
    -        return (f"FAULT names {len(ruling['changes'])} changes, past the {PAIRED_FAULTS} one "
    -                "ruling may lay a red on")  # fmt: skip
    E   AssertionError: assert None == 'FAULT names 3 changes, past the 2 one ruling may lay a red on'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:1392: AssertionError: assert None == 'FAULT names 3 changes, past the 2 one ruling may lay a red on'
    1 failed in 0.10s

### Call 74

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_marshal_check_refuses_a_fault_past_the_pair
Exit: 0
Output:
    -            if found in named:
    -                return f"{kind} names {found} twice"
    E   AssertionError: assert None == 'FAULT names 001-aa twice'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:1395: AssertionError: assert None == 'FAULT names 001-aa twice'
    1 failed in 0.10s

### Call 75

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_fault_evidence_is_a_whole_line_of_its_length
Exit: 0
Output:
    -        return (f"EVIDENCE {line!r} is in no red gate of {name}'s own and names no path only "
    -                f"{name} edits")  # fmt: skip
    E   AssertionError: a path another live change edits too
        assert None == "EVIDENCE 'FAIL tests/test_bad.py::test_it - assert 1 == 2' is in no red gate of 002-bb's own and names no path only 002-bb edits"
         +  where None = <function test_fault_evidence_is_a_whole_line_of_its_length.<locals>.refused at 0x108615d00>('FAIL tests/test_bad.py::test_it - assert 1 == 2')
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:833: AssertionError: a path another live change edits too
    1 failed in 0.09s

### Call 76

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_a_plan_that_adds_or_drops_a_change_is_refused
Exit: 0
Output:
    -    for i, name in enumerate(names):
    -        for dep in state["changes"][name].get("depends_on") or []:
    -            if later := next((n for n in names[i + 1 :] if factory.names_change(n, dep)), None):
    -                return f"ORDER puts {name} before {later}, which it depends on"
    E   AssertionError: assert None == 'ORDER puts 002-bb before 001-aa, which it depends on'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:262: AssertionError: assert None == 'ORDER puts 002-bb before 001-aa, which it depends on'
    1 failed in 0.75s

### Call 77

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_a_repeated_patcher_and_broken_pair_calls_the_marshal
Exit: 0
Output:
    -    if not row or not row["after"] or row["after"] == row["hit"]:
    +    if not row or not row["after"]:
    E   AssertionError: a pair of one change
        assert True is False
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:646: AssertionError: a pair of one change
    1 failed in 2.64s

### Call 78

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_marshal.py::test_a_repeated_patcher_and_broken_pair_calls_the_marshal
Exit: 0
Output:
    -    return any((r["after"], r["hit"]) == (row["after"], row["hit"]) for r in before)
    +    return True
    E   AssertionError: no pair earlier
        assert True is False
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_marshal.py:643: AssertionError: no pair earlier
    1 failed in 2.60s

### Call 79

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build
Exit: 0
Output:
    -            if any(pattern.search(p) for p in paths) or factory.risk_paths(paths, sensitive):
    +            if any(pattern.search(p) for p in paths):
    E   AssertionError: the fix's path is sensitive
        assert {'round': 1, 'attempt': 1, 'commit': 'b0bb82b0b85da356dcf9d77127b573c0e93dcea8', 'command': 'true'} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:981: AssertionError: the fix's path is sensitive
    1 failed in 2.55s

### Call 80

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build "tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]"
Exit: 0
Output:
    -            if not commit or not _stack_matches(tree, commit, base_tip, live):
    +            if not commit:
    E   AssertionError: the batch changed
        assert {'round': 1, 'attempt': 1, 'commit': 'b34545895810447594577dc465f8cc64349f53cc', 'command': 'true'} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1005: AssertionError: the batch changed
    E   AssertionError: [('commit', '002-bb'), ('stack', '002-bb'), ('gate', '002-bb'), ('review', '002-bb'), ('close', '002-bb'), ('done', None)]
        assert ('build', '002-bb') in [('commit', '002-bb'), ('stack', '002-bb'), ('gate', '002-bb'), ('review', '002-bb'), ('close', '002-bb'), ('done', None)]
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:926: AssertionError: [('commit', '002-bb'), ('stack', '002-bb'), ('gate', '002-bb'), ('review', '002-bb'), ('clos
    2 failed in 7.26s

### Call 81

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build
Exit: 0
Output:
    -    if not (when and command and stacked and base_tip):
    +    if not (command and stacked and base_tip):
    E   AssertionError: build_when unset
        assert TypeError('first argument must be string or compiled pattern') is None
         +  where TypeError('first argument must be string or compiled pattern') = <function test_reusable_build_answers_each_earlier_build.<locals>.answer at 0x10a65c860>({'base': 'main', 'by': 'person', 'order': ['002-bb'], 'changes': {'002-b
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:978: AssertionError: build_when unset
    1 failed in 2.52s

### Call 82

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build
Exit: 0
Output:
    -        return None
    +        pattern = re.compile("(?!)")
    E   AssertionError: build_when no regex
        assert {'round': 1, 'attempt': 1, 'commit': '3291948da9af5f5788921940d94c4a4442e5c1bc', 'command': 'true'} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:978: AssertionError: build_when no regex
    1 failed in 2.59s

### Call 83

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build
Exit: 0
Output:
    -        if not path.is_file() or not factory.vouched(tree, folder, path):
    +        if not path.is_file():
    E   AssertionError: unvouched
        assert {'round': 1, 'attempt': 1, 'commit': '4d8abcc2134bbf522cdcaedf8bc4e735d9f209e5', 'command': 'true'} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:991: AssertionError: unvouched
    1 failed in 2.62s

### Call 84

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build
Exit: 0
Output:
    -            if attempt["verdict"] != "PASS" or i in reused or attempt["command"] != command:
    +            if i in reused or attempt["command"] != command:
    E   AssertionError: failed
        assert {'round': 1, 'attempt': 1, 'commit': '0513bb062615d839bd3381b66480972863555e45', 'command': 'true'} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:991: AssertionError: failed
    1 failed in 2.65s

### Call 85

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build
Exit: 0
Output:
    -            if attempt["verdict"] != "PASS" or i in reused or attempt["command"] != command:
    +            if attempt["verdict"] != "PASS" or i in reused:
    E   AssertionError: other command
        assert {'round': 1, 'attempt': 1, 'commit': '606cd9faf6666aa41de842b8a23b32faf11c5c10', 'command': 'true'} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:991: AssertionError: other command
    1 failed in 2.73s

### Call 86

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_build_answers_each_earlier_build
Exit: 0
Output:
    -            if attempt["verdict"] != "PASS" or i in reused or attempt["command"] != command:
    +            if attempt["verdict"] != "PASS" or attempt["command"] != command:
    E   AssertionError: itself reused
        assert {'round': 1, 'attempt': 1, 'commit': '82dea52162fd3da4a3e8f98fa2bc1123977581c3', 'command': 'true'} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:991: AssertionError: itself reused
    1 failed in 2.82s

### Call 87

Command:
    git diff --quiet -- plugins/factory/scripts/train.py; echo "train.py diff exit $?"; grep -n "def bisect_for\|def land_rest_for\|def _train_build\|def reusable_gate\|def _matching_attempt" plugins/factory/scripts/*.py
Exit: 0
Output:
    train.py diff exit 0
    plugins/factory/scripts/train.py:2222:def _train_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    plugins/factory/scripts/train.py:2402:def reusable_gate(state: dict, name: str) -> dict | None:
    plugins/factory/scripts/train.py:2443:def _matching_attempt(tree: Path, folder: Path, name: str, stacked: str) -> dict | None:
    plugins/factory/scripts/train.py:2465:def land_rest_for(tree: Path, base: str, found: dict | None) -> tuple[str, dict] | None:
    plugins/factory/scripts/train.py:2533:def bisect_for(tree: Path, state: dict, name: str) -> tuple[str, dict, str] | None:

### Call 88

Command:
    grep -n "def test_bisect_for_reads" -A40 tests/test_train_gate.py
Exit: 0
Output:
    1817-    _commands["bisect_remote"] = "remote"
    1818-    assert factory.train.bisect_for(tmp_path, state, "a") is None
    1819-    _commands["bisect_check"] = "narrow"
    1820-    assert factory.train.bisect_for(tmp_path, state, "a")[0] == "narrow", "the local command"
    1821-
    1822-
    1823-@pytest.mark.portable
    1824-def test_without_bisect_check_every_prefix_runs_check(tmp_path, _commands) -> None:
    1825-    """564 R4: with the base branch naming no `bisect_check`, a bisected prefix's step names no
    1826-    `bisect`, and a bisect entry left in the state is no verdict at the tip."""
    1827-    tip = _tip_record(tmp_path)
    1828-    state = _bisect_state(["a", "b", "c"], [_gate_entry("c", "FAIL")], c={"worktree": str(tip)})
    1829-    trees = {"a": tmp_path, "b": tmp_path, "c": tip}
    1830-    step = factory.train._train_gate(tmp_path, {}, state, trees)
    1831-    assert step == {"next": "gate", "change": "a", "prefix": 1, "of": 3, "green": 0, "red": 3}
    1832-    state["gates"] = [_gate_entry("c", "PASS", **_bisected("c"))]
    1833-    step = factory.train._named_gate(tmp_path, {}, state, trees)
    1834-    assert (step["next"], step["prefix"]) == ("gate", 3), "a bisect pass never settles a tip"
    1835-
    1836-

### Call 89

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_bisect_for_reads_bisect_check_from_the_base_branch_alone
Exit: 0
Output:
    -    command = factory._base_command(tree, state["base"], "bisect_check")
    +    command = factory._base_command(tree, "HEAD", "bisect_check")
    E   TypeError: 'NoneType' object is not subscriptable
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1808: TypeError: 'NoneType' object is not subscriptable
    1 failed in 0.23s

### Call 90

Command:
    grep -n "def _base_command" -A25 plugins/factory/scripts/factory.py; grep -n "def _ready" -A20 tests/test_train_gate.py | head -30
Exit: 0
Stages: 1 0
Output:
    1749-    except tomllib.TOMLDecodeError:
    1750-        return None
    1751-    commands = data.get("commands")
    1752-    value = commands.get(key) if isinstance(commands, dict) else None
    1753-    return value if isinstance(value, str) and value.strip() else None
    1754-
    1755-
    1756-def _base_check(root: Path, base: str) -> str | None:
    1757-    """`[commands] check` as the base branch holds it (`_base_command()`)."""
    1758-    return _base_command(root, base, "check")
    1759-
    1760-
    1761-def _round_remote(root: Path) -> bool:
    1762-    """Whether the base branch names `round_check` and `round_remote`, so a builder's `check` runs
    1763-    the round gate off this machine first (`cmd_check()`, 571): what `command_kind()` is told for
    1764-    a `factory.py check` (577), and what opens the wide room to an agent's `small` command
    1765-    (`machine_pool._machine()`, 598), which every `load_config()` reads: so the base's config is
    1766-    read once a commit a process (`_base_file()`), as `_base_command()` would read each key, a
    1767-    blank value or a file that won't parse naming none. False with no base branch."""
    1768-    try:

### Call 91

Command:
    grep -rn "def _ready" -A25 tests/train_helpers.py | head -40; grep -n "^NARROW" tests/test_train_gate.py tests/*.py
Exit: 0
Output:
    tests/train_helpers.py-108-    factory run leaves one. Returns its worktree. With `reported` false the round is built but
    tests/train_helpers.py-109-    holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""
    tests/train_helpers.py-110-    assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    tests/train_helpers.py-111-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    tests/train_helpers.py-112-    folder = tree / ".sdlc" / "work" / tree.name
    tests/train_helpers.py-113-    intent = intents.write(folder / "intent.md")
    tests/train_helpers.py-114-    text = intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test")
    tests/train_helpers.py-115-    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8", newline="\n")
    tests/train_helpers.py-116-    if tier == 2:
    tests/train_helpers.py-117-        (folder / "spec.md").write_text(
    tests/train_helpers.py-118-            f"# {tree.name} — spec\n\n## Requirements\n\n1. R1. It does what {slug} says.\n",
    tests/train_helpers.py-119-            encoding="utf-8",
    tests/train_helpers.py-120-            newline="\n",
    tests/train_helpers.py-121-        )
    tests/train_helpers.py-122-        (folder / "plan.md").write_text(
    tests/test_train_gate.py:1526:NARROW = (
    tests/test_train_gate.py:1585:NARROW_REMOTE = NARROW.replace(SEEN, REMOTE_SEEN)
    tests/test_machine.py:2901:NARROW = {"allow", "allow-narrow"}
    tests/test_train_gate.py:1526:NARROW = (
    tests/test_train_gate.py:1585:NARROW_REMOTE = NARROW.replace(SEEN, REMOTE_SEEN)

### Call 92

Command:
    grep -n "^import\|^from" plugins/factory/scripts/train.py | head; grep -n "^import tomllib" plugins/factory/scripts/factory.py
Exit: 0
Output:
    67:from __future__ import annotations
    69:import hashlib
    70:import json
    71:import os
    72:import re
    73:import shlex
    74:import subprocess
    75:import sys
    76:import tempfile
    77:import time
    145:import tomllib

### Call 93

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_bisect_for_reads_bisect_check_from_the_base_branch_alone
Exit: 0
Output:
    -    command = factory._base_command(tree, state["base"], "bisect_check")
    +    command = factory.tomllib.loads((tree / factory.SDLC_CONFIG).read_text())["commands"].get("bisect_check")
    E   AssertionError: the change's own bisect_check
        assert ('printf "%s|%s|%s\\n" "$PWD" "${SDLC_RED_GATE-unset}" "${SDLC_RED_ATTEMPT-unset}" >> "$(git rev-parse --git-common-di...r_reads_bisect_c0/tip/.sdlc/work/c/build/land-1.gate.md', 'SDLC_RED_ATTEMPT': '1'}, 'c/build/land-1.gate.md
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1805: AssertionError: the change's own bisect_check
    1 failed in 0.22s

### Call 94

Command:
    git diff --quiet -- plugins/factory/scripts/train.py; echo "train.py diff exit $?"; grep -n "remote_key" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    train.py diff exit 0
    8436:def _keep_remote_warning(root: Path, remote_key: str, text: str | None, timed_out: bool) -> None:
    8446:            note = {"text": text, "remote": remote_key, "at": _utc_now()}
    8512:def remote_pays(rows: list, at: str, remote_key: str) -> tuple[bool | None, float, float]:
    8514:    remote `remote_key` (575 R1-R4, R6): True when its local figure is under `REMOTE_PAYS` times
    8518:    over = measured_overhead(rows, remote_key)
    8524:def weighed_text(local_key: str, local: float, remote_key: str, over: float, here: bool) -> str:
    8527:    return f"{local_key} {local:.1f}s here, {remote_key} {over:.1f}s overhead, so {way}"
    8699:    remote_key, local_key = pair or (None, None)
    8700:    remote = _base_command(root, base, remote_key) if remote_key else None
    8708:        here, local_s, over = remote_pays(rows, at, remote_key)

### Call 95

Command:
    /tmp/820/mut.sh plugins/factory/scripts/factory.py 'tests/test_factory_gate.py::test_land_remote_is_read_from_the_base_branch_alone'
Exit: 0
Output:
    -    remote = _base_command(root, base, remote_key) if remote_key else None
    +    remote = tomllib.loads((root / SDLC_CONFIG).read_text())["commands"].get(remote_key) if remote_key else None
    E   AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
        assert (0 == 0 and 'PASS' == 'PASS'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_factory_gate.py:872: AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E   AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
        assert (0 == 0 and 'PASS' == 'PASS'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_factory_gate.py:872: AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    2 failed in 0.48s

### Call 96

Command:
    git diff --quiet -- plugins/factory/scripts/factory.py; echo "factory.py diff exit $?"; /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_land_rest_for_runs_only_on_the_rounds_own_digest
Exit: 0
Output:
    factory.py diff exit 0
    -    if fork is None or factory.changed_digest(joined) != found["changed"]:
    +    if fork is None:
    E   AssertionError: assert ('echo rest-ran', {'SDLC_CHANGED': '.sdlc/last-id\naa.txt', 'SDLC_FORK': 'c021ff452f5c7eed05e45d0d15bdeece3e2c9b01'}) is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1363: AssertionError: assert ('echo rest-ran', {'SDLC_CHANGED': '.sdlc/last-id\naa.txt', 'SDLC_FORK': 'c021ff452f
    1 failed in 0.56s

### Call 97

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict
Exit: 0
Output:
    -        if not there or build_due(Path(there), base):
    +        if not there:
    E   AssertionError: a build is due
        assert {'from': 'round-1', 'attempt': 1, 'tree': '4d3ec0402a8a12e391beec880b3bcb2b1e5774bb', 'scope': 'full', ...} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1138: AssertionError: a build is due
    1 failed in 1.07s

### Call 98

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict
Exit: 0
Output:
    -        if not any(a["worktree"] for a in attempts) or not factory.vouched(tree, folder, path):
    +        if not any(a["worktree"] for a in attempts):
    E   AssertionError: unvouched
        assert {'from': 'round-1', 'attempt': 1, 'tree': '4d3ec0402a8a12e391beec880b3bcb2b1e5774bb', 'scope': 'full', ...} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1150: AssertionError: unvouched
    1 failed in 1.08s

### Call 99

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict
Exit: 0
Output:
    -    if found is None or found["verdict"] != "PASS" or found["exit"] == "reused":
    +    if found is None or found["exit"] == "reused":
    E   AssertionError: newest fails
        assert {'from': 'round-1', 'attempt': 1, 'tree': '4d3ec0402a8a12e391beec880b3bcb2b1e5774bb', 'scope': 'full', ...} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1150: AssertionError: newest fails
    1 failed in 1.11s

### Call 100

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict
Exit: 0
Output:
    -    if found["command"] is None or found["command"] not in commands:
    +    if found["command"] is None:
    E   AssertionError: other command
        assert {'from': 'round-1', 'attempt': 1, 'tree': '4d3ec0402a8a12e391beec880b3bcb2b1e5774bb', 'scope': 'full', ...} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1150: AssertionError: other command
    1 failed in 1.15s

### Call 101

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict
Exit: 0
Output:
    -            if paths is None or any(p != register and not p.startswith(own) for p in paths):
    +            if paths is not None and any(p != register and not p.startswith(own) for p in paths):
    E   AssertionError: pruned
        assert {'from': 'round-1', 'attempt': 1, 'tree': 'abababababababababababababababababababab', 'scope': 'full', ...} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1150: AssertionError: pruned
    1 failed in 1.14s

### Call 102

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict
Exit: 0
Output:
    -        if not any(a["worktree"] for a in attempts) or not factory.vouched(tree, folder, path):
    +        if not factory.vouched(tree, folder, path):
    -            if not attempt["worktree"]:
    -                continue
    E   AssertionError: no worktree
        assert TypeError('expected str, bytes or os.PathLike object, not NoneType') is None
         +  where TypeError('expected str, bytes or os.PathLike object, not NoneType') = <function test_reusable_gate_finds_a_register_only_move_and_no_resolved_conflict.<locals>.answer at 0x10c814540>()
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:1150: AssertionError: no worktree
    1 failed in 1.30s

### Call 103

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_train_build_names_the_build_only_when_due
Exit: 0
Output:
    -    if factory._base_command(main, base, "build") is None:
    -        return None
    E   AssertionError: no [commands] build
        assert {'next': 'build', 'change': '001-bb'} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:665: AssertionError: no [commands] build
    1 failed in 0.35s

### Call 104

Command:
    /tmp/820/mut.sh plugins/factory/scripts/train.py tests/test_train_gate.py::test_train_build_names_the_build_only_when_due
Exit: 0
Output:
    -    if not any(build_due(trees[name], base) for name in live):
    -        return None
    E   AssertionError: no change calls for it
        assert {'next': 'build', 'change': '001-bb'} is None
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_train_gate.py:668: AssertionError: no change calls for it
    1 failed in 0.33s

### Call 105

Command:
    git diff --quiet -- plugins/factory/scripts/train.py; echo "train.py diff exit $?"; grep -n "def _overlaps\|def _one_line\|def _required_line\|def _waits_line\|def _read_proposal" scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
    train.py diff exit 0
    scripts/indicators.py:623:def _one_line(value: object, most: int) -> bool:
    scripts/land_change.py:216:def _read_proposal(c: sdlc.closing._Close) -> str | None:
    scripts/land_change.py:396:def _overlaps(path: str, folder: str) -> bool:
    scripts/land_change.py:425:def _one_line(path: str) -> str:
    scripts/land_change.py:1815:def _required_line(read: dict, trunk: str, named: list[str]) -> dict:
    scripts/land_change.py:1834:def _waits_line(read: dict, trunk: str) -> dict:
    scripts/retro.py:8207:def _overlaps(home: Path, newest: dict, probed: dict | None) -> tuple[list, list, list[str]]:
    plugins/factory/scripts/holding.py:99:def _overlaps(ws: list[dict], closed: bool) -> str:

### Call 106

Command:
    sed -n 216,245p scripts/land_change.py; echo ----; sed -n 396,440p scripts/land_change.py; echo ----; sed -n 1815,1855p scripts/land_change.py
Exit: 0
Output:
        approving review, which auto-merge waits on; unmet where its rulesets and protection were both
        read and require neither, so GitHub has nothing to wait on and each pull request is merged by
        hand; else unknown, with why. From `_merge_requirements()`'s `read`; it adds no rule."""
        name = "auto-merge waits on"
        if read["checks"] or read["reviews"] > 0:
            return _found(name, True, "")
        if not read["whole"]:
            return _found(name, None, f"GitHub couldn't say what {trunk} requires: {read['why']}")
        return _found(name, False, (
            f"{trunk} requires no check and no review, so auto-merge has nothing to wait on: GitHub "
            f"refuses it, and each pull request is merged by hand. Require a check, such as CI's job, "
            f"in a ruleset on {trunk}; a required check can also refuse an admin's direct landing "
            "unless the ruleset lets admins bypass it"
        ))  # fmt: skip


    def _part_closed(main: Path, trunk: str) -> list[str]:
        """The changes a stopped close left part way: landed on the base branch with their folder still
        in its tree, or closed there with their worktree still here."""
        work = f"{trunk}:{sdlc.work_rel(main)}"

### Call 107

Command:
    /tmp/820/mut.sh scripts/land_change.py tests/test_pull_request.py::test_overlaps_holds_every_spelling_of_the_work_folder
Exit: 0
Output:
    -    one, other = f"{path.casefold()}/", f"{folder.casefold()}/"
    +    one, other = f"{path}/", f"{folder}/"
    E   AssertionError: .SDLC/work/001-thing/intent.md
        assert False is True
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:2891: AssertionError: .SDLC/work/001-thing/intent.md
    1 failed in 0.10s

### Call 108

Command:
    /tmp/820/mut.sh scripts/land_change.py tests/test_pull_request.py::test_overlaps_holds_every_spelling_of_the_work_folder
Exit: 0
Output:
    -    return one.startswith(other) or other.startswith(one)
    +    return one.startswith(other)
    E   AssertionError: .SDLC
        assert False is True
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:2891: AssertionError: .SDLC
    1 failed in 0.07s

### Call 109

Command:
    /tmp/820/mut.sh scripts/land_change.py tests/test_pull_request.py::test_overlaps_holds_every_spelling_of_the_work_folder
Exit: 0
Output:
    -    one, other = f"{path.casefold()}/", f"{folder.casefold()}/"
    +    one, other = path.casefold(), folder.casefold()
    E   AssertionError: .sdlc/workshop/x
        assert True is False
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:2893: AssertionError: .sdlc/workshop/x
    1 failed in 0.07s

### Call 110

Command:
    /tmp/820/mut.sh scripts/land_change.py tests/test_pull_request.py::test_one_line_quotes_each_line_break
Exit: 0
Output:
    -    return path if path.isprintable() else json.dumps(path)
    +    return path if "\n" not in path else json.dumps(path)
    E   AssertionError: '\r'
        assert 'old\r.txt' == '"old\\r.txt"'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:2959: AssertionError: '\r'
    1 failed in 0.06s

### Call 111

Command:
    /tmp/820/mut.sh scripts/land_change.py tests/test_pull_request.py::test_merge_requirements_read_into_each_pr_check_line
Exit: 0
Output:
    -    if not read["whole"]:
    +    if False:
    E   AssertionError: ({'rules': 'fail'}, {'name': 'required checks', 'state': 'unmet', 'do': "main doesn't require check, lint, so GitHub would merge without waiting for them: require each in a ruleset on main, or unset git.pr_checks"})
        assert 'unmet' == 'unknown'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:3445: AssertionError: ({'rules': 'fail'}, {'name': 'required checks', 'state': 'unmet', 'do': "main doesn't req
    1 failed in 0.10s

### Call 112

Command:
    /tmp/820/mut.sh scripts/land_change.py tests/test_pull_request.py::test_merge_requirements_read_into_each_pr_check_line
Exit: 0
Output:
    -    if read["checks"] or read["reviews"] > 0:
    +    if read["checks"]:
    E   AssertionError: ({'rules': [{'type': 'pull_request', 'parameters': {'required_approving_review_count': 1}}]}, {'name': 'auto-merge wai...ruleset on main; a required check can also refuse an admin's direct landing unless the ruleset lets
        assert 'unmet' == 'met'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:3445: AssertionError: ({'rules': [{'type': 'pull_request', 'parameters': {'required_approving_review_count': 1}
    1 failed in 0.09s

### Call 113

Command:
    grep -n "def test_close_check_reads_each_named_check_on_the_pushed_head" tests/test_pull_request.py; /tmp/820/mut.sh scripts/land_change.py tests/test_pull_request.py::test_close_check_reads_each_named_check_on_the_pushed_head
Exit: 0
Output:
    1378:def test_close_check_reads_each_named_check_on_the_pushed_head(
    -    if answer["state"] == "unknown" and opened:
    +    if False:
    E   AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...est-8525/test_close_check_reads_each_na0/repo', 'archive': {'target': 'github', 'location': None},
        assert (0 == 1)
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:1412: AssertionError: {'change': '001-thing', 'main_checkout': '/private/var/folders/77/7hp7dyv131s3j_278136t8c
    1 failed in 1.05s

### Call 114

Command:
    git diff --quiet -- scripts plugins; echo "scripts+plugins diff exit $?"; git status --short
Exit: 0
Output:
    scripts+plugins diff exit 0
     M tests/in_process.py
     M tests/test_factory_gate.py
     M tests/test_pull_request.py
     M tests/test_train_gate.py
     M tests/test_train_marshal.py
     M tests/test_train_patch.py
    ?? .sdlc/work/

### Call 115

Command:
    git status --short -uall .sdlc/work; git ls-files .sdlc/work | head; git log --oneline -3
Exit: 0
Output:
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/build/base-shots.md
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/checks.md
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/decisions.md
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/intent.md
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/plan.md
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/runs/builder.sessions
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/runs/costs.jsonl
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/runs/machine-use.jsonl
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/runs/machine-waits.jsonl
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/runs/session-start.jsonl
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/runs/spec-draft.md
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/runs/spec-questions.md
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/runs/spec-writer.sessions
    ?? .sdlc/work/820-landing-tests-check-one-answer-directly/spec.md
    29c46cf3 Retrospective 2027-01-01
    ce538709 Close 811-query-change-records
    c7471277 Query a repo's change records, and see when a test last failed

### Call 116

Command:
    cat .sdlc/work/820-landing-tests-check-one-answer-directly/plan.md | head -40; ls .sdlc/work/820-landing-tests-check-one-answer-directly/build
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    base-shots.md

### Call 117

Command:
    cat > /tmp/820/changed.py <<'EOF'
    import re, subprocess, sys
    files = ["tests/test_train_marshal.py","tests/test_train_patch.py","tests/test_train_gate.py","tests/test_factory_gate.py","tests/test_pull_request.py"]
    ids = []
    for f in files:
        diff = subprocess.run(["git","diff","-U0","--",f],capture_output=True,text=True).stdout
        lines = open(f).read().splitlines()
        touched = set()
        for m in re.finditer(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", diff, re.M):
            start, n = int(m.group(1)), int(m.group(2) or 1)
            for ln in range(start, start + max(n,1)):
                touched.add(ln)
        # map each touched line to the enclosing top-level def
        owner = {}
        cur = None
        for i, l in enumerate(lines, 1):
            mm = re.match(r"def (test_\w+)\(", l)
            if mm: cur = mm.group(1)
            elif re.match(r"(def |class |[A-Z_]+ = |@)", l) and not l.startswith("@"): cur = None
            owner[i] = cur
        names = sorted({owner.get(i) for i in touched if owner.get(i)})
        # a decorator line just above a def: include the def
        for i in touched:
            if i <= len(lines) and lines[i-1].startswith("@"):
                for j in range(i, min(i+10, len(lines))):
                    mm = re.match(r"def (test_\w+)\(", lines[j])
                    if mm: names.append(mm.group(1)); break
        for n in sorted(set(names)): ids.append(f"{f}::{n}")
    print("\n".join(ids))
    EOF
    python3 /tmp/820/changed.py
Exit: 0
Output:
    tests/test_pull_request.py::test_a_change_landed_after_review_is_dated_measured_and_counted
    tests/test_pull_request.py::test_a_change_shipped_again_and_fixups_take_one_run
    tests/test_pull_request.py::test_a_changed_command_is_asked_again
    tests/test_pull_request.py::test_a_diverged_branch_is_refused
    tests/test_pull_request.py::test_a_finish_stopped_at_any_step_runs_the_deploy_once
    tests/test_pull_request.py::test_a_fixup_under_the_work_folder_is_refused
    tests/test_pull_request.py::test_a_path_can_t_hide_another_in_the_preview
    tests/test_pull_request.py::test_a_rerun_resumes_from_any_stop
    tests/test_pull_request.py::test_allow_auto_merge_refuses_a_name_not_owner_slash_repo
    tests/test_pull_request.py::test_close_check_reads_each_named_check_on_the_pushed_head
    tests/test_pull_request.py::test_merge_requirements_read_into_each_pr_check_line
    tests/test_pull_request.py::test_one_line_quotes_each_line_break
    tests/test_pull_request.py::test_only_a_base_that_is_behind_is_marked_behind
    tests/test_pull_request.py::test_overlaps_holds_every_spelling_of_the_work_folder
    tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet
    tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on
    tests/test_pull_request.py::test_pr_check_says_whether_github_requires_the_named_checks
    tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is
    tests/test_pull_request.py::test_the_deploy_and_the_cleanup_run_once_after_the_merge
    tests/test_pull_request.py::test_the_preview_names_what_a_fixup_deletes

### Call 118

Command:
    grep -rln "REAL_PROCESS_TESTS" tests/ | head; grep -rn "def test.*real_process\|REAL_PROCESS_TESTS" tests/*.py | grep -v "^tests/in_process.py" | head
Exit: 0
Stages: 0 0 0
Output:
    tests/test_factory_spike.py
    tests/in_process.py
    tests/test_land.py
    tests/test_factory_seed.py
    tests/test_factory_spike.py:7:(`REAL_PROCESS_TESTS`). The person's session is never started here: its work is a file written
    tests/test_factory_seed.py:8:the test's process (`tests/in_process.py`), but the boundary set (`REAL_PROCESS_TESTS`); a
    tests/test_land.py:31:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    tests/test_land.py:405:    exactly `REAL_PROCESS_TESTS`, and each one named exists."""
    tests/test_land.py:413:    assert marked == REAL_PROCESS_TESTS, marked ^ REAL_PROCESS_TESTS
    tests/test_land.py:429:    more than `REAL_PROCESS_TESTS`: the spike's check, whose `sh -c` child runs `sdlc.py`, by the

### Call 119

Command:
    sed -n 400,440p tests/test_land.py
Exit: 0
Output:
            item.own_markers[:] = [m for m in item.own_markers if m.name != "real_processes"]
    """


    @needs_uv
    def test_the_seed_and_spike_boundary_tests_fail_unmarked(tmp_path) -> None:
        """673: each of the two boundary tests whose real child the guard couldn't see before fails
        under the in-process mode with its `real_processes` mark taken off, so its mark is held by
        more than `REAL_PROCESS_TESTS`: the spike's check, whose `sh -c` child runs `sdlc.py`, by the
        guard; open-seed's, by its own count of the `new` it starts as `sdlc.py`'s child."""
        (tmp_path / "unmark673.py").write_text(UNMARK, encoding="utf-8", newline="\n")
        failing = {
            "test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record": (
                "InProcessRefused: a script process outside the boundary set"
            ),
            "test_factory_seed.py::test_open_seed_writes_the_approved_intent": (
                "ran in this process, not as sdlc.py's child"
            ),
        }
        env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}

### Call 120

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider $(python3 /tmp/820/changed.py) tests/test_land.py::test_the_boundary_set_is_named 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 74%]
    .........................                                                [100%]
    97 passed in 145.20s (0:02:25)

### Call 121

Command:
    uv run --quiet --group dev ruff check tests/ && uv run --quiet --group dev ruff format --check tests/ && echo RUFF-CLEAN; cd .sdlc/work/820-landing-tests-check-one-answer-directly/.. && cd ../.. && SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 820 2>&1 | tail -15
Exit: 0
Output:
    All checks passed!
    245 files already formatted
    RUFF-CLEAN
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "29c46cf3ffe9c1925ed0d0e441f947f257e7f86f",
      "problems": [],
      "warnings": []
    }

### Call 122

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 820 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); [print(c.get('name'), c['passed']) for c in d['checks']]"; grep -n "static" check.sh tests/conftest.py | head
Exit: 0
Output:
    The cut tests are gone and their cover stays True
    Only tests changed True
    check.sh:39:# unless a remote can't run. Every form but `--rest` and `--failed` with ids runs the static tests
    check.sh:40:# `tests/static_gate.py` names first (646), after ruff here and before any pytest run or remote;
    check.sh:91:# The static tests `tests/static_gate.py` names (646), in about 2 s, before any pytest run or
    check.sh:95:# factory runs the local command, whose own static step then decides the attempt.
    check.sh:97:  if ! uv run --quiet --group dev pytest -q -p no:cacheprovider --static; then
    check.sh:101:    echo "The remote gate couldn't run: the static tests are red here, so the remote wasn't" \
    check.sh:106:  uv run --quiet --group dev pytest -q -p no:cacheprovider --static
    tests/conftest.py:93:    the tests the red tip's gate record names (564); and `--static`, which `./check.sh` passes
    tests/conftest.py:94:    first, only the static tests `static_gate.STATIC` names (646)."""
    tests/conftest.py:96:        "--static",

### Call 123

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider --static 2>&1 | tail -3; git grep -n -e test_a_kept_landing_change_ejects_only_its_change -e test_the_loop_runs_a_pairs_steps_in_one_group -e test_a_check_on_merge_base_fails_as_stacked -e test_a_train_of_one_runs_the_build_before_it_lands -e test_no_build_runs_unless_a_change_calls_for_it -e test_no_reuse_without_a_valid_build_when -e test_an_earlier_build_the_reuse_cant_take_runs_it_in_full -e test_a_remote_round_pass_is_reusable -e test_a_remote_tip_gate_covers_the_train_and_lands_gate_full -e test_bisect_check_is_read_from_the_base_branch_alone -e test_bisect_remote_is_read_from_the_base_branch_alone -e test_a_plan_that_breaks_a_dependency_is_refused -e test_with_land_auto_off_nothing_joins -e test_an_addition_whose_dependency_is_still_open_is_refused -e test_an_addition_past_the_batch_limit_is_refused -e test_autopilots_train_takes_no_addition -e test_a_fault_naming_three_changes_falls_back -- README.md docs plugins scripts .sdlc ':!.sdlc/work/820-landing-tests-check-one-answer-directly' AGENTS.md
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 785 deselected in 2.82s
    .sdlc/retros/2027-01-01.md:682:| tests.test_train_marshal::test_the_loop_runs_a_pairs_steps_in_one_group |  | 0 | — | — | — |

### Call 124

Command:
    git grep -n -i -e "REAL_PROCESS_TESTS" -e "boundary set" -- README.md docs plugins/factory/README.md AGENTS.md | head; git diff --stat
Exit: 0
Output:
    docs/CONTRIBUTING.md:140:carries `@pytest.mark.real_processes` and joins `REAL_PROCESS_TESTS`, the one list of them,
     tests/in_process.py         |   2 +-
     tests/test_factory_gate.py  |  21 +-
     tests/test_pull_request.py  | 416 +++++++++++++++++++++++-----------------
     tests/test_train_gate.py    | 453 +++++++++++++++++++-------------------------
     tests/test_train_marshal.py | 400 ++++++++++++++++----------------------
     tests/test_train_patch.py   |  15 +-
     6 files changed, 627 insertions(+), 680 deletions(-)

### Call 125

Command:
    grep -n "^[0-9]*\. R[0-9]*\.\|^| M[0-9]" .sdlc/work/820-landing-tests-check-one-answer-directly/spec.md | cut -c1-230
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 126

Command:
    grep -n "R[0-9]\+\b" .sdlc/work/820-landing-tests-check-one-answer-directly/spec.md | grep -n "^\|" | cut -c1-200 | head -80
Exit: 0
Stages: 0 0 0 0
Output:
    61:356:| `test_with_land_auto_off_nothing_joins` | R1's table; `test_an_addition_with_a_signal_is_proposed_for_the_next_landing` (a `next` outcome through the loop) | — |
    62:357:| `test_an_addition_whose_dependency_is_still_open_is_refused` | R1's table (refused and joined rows); `test_the_marshal_adds_a_change_that_became_ready` | — |
    63:358:| `test_an_addition_past_the_batch_limit_is_refused` | R1's table; `test_a_plan_past_the_batch_limit_is_refused` (R2) | — |
    64:359:| `test_autopilots_train_takes_no_addition` | R1's table; `test_autopilots_train_meets_the_marshals_checks` (autopilot's train through the loop) | — |
    65:360:| 2nd half of `test_a_train_from_before_the_marshal_lands_as_before` | R1's table | — |
    66:361:| `test_the_loop_runs_a_pairs_steps_in_one_group` | renamed per R3; `test_independent_faults_are_patched_together_and_gated_once` lands a pair in process; `tests/test_train_loop.py::test_train_
    67:362:| 2nd half of `test_autopilots_train_meets_the_marshals_checks` | `tests/test_train_patch.py::test_autopilot_s_train_never_opens_a_round` (R4) | — |
    68:366:| `test_a_plan_that_breaks_a_dependency_is_refused` | `test_a_plan_that_adds_or_drops_a_change_is_refused` (R6); the checked-record outcome by R5; the loop's `marshal` field by `test_with_no_ma
    69:371:| `test_a_check_on_merge_base_fails_as_stacked` | `test_failing_acceptance_checks_as_stacked_eject_only_that_change` (R10) | a check on `test ! -f`, which R10's check replaces |
    70:377:| `test_a_kept_landing_change_ejects_only_its_change` | `test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh` (R13); `tests/test_train_loop.py::test_train_run_stops_at_a_kept_chan
    71:384:| four "before" cases of `test_a_finish_stopped_at_any_step_runs_the_deploy_once`; `("_push_change", True)` of `test_a_rerun_resumes_from_any_stop` and of `test_a_fold_resumes_from_any_stop` |
    72:386:| the `numbers` row and two `base branch` rows of `test_pr_check_names_each_prerequisite_unmet` | the merged `tracker` row; `test_only_a_base_that_is_behind_is_marked_behind` (R22) | — |
    73:387:| `test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal`, `test_a_change_s_paths_leave_out_the_base_it_landed_on`, `test_the_retrospective_counts_the_review_wait` | `test_a_change
    74:389:**What R28 searches.** Every search is fixed-string (`-F`), so a `(` or a `[` in the text is
    75:396:  two docstrings included (R13).
    76:398:  `tests/in_process.py` (R3).
    77:400:  - `before-604` (R1's 2nd half of the pre-marshal test);
    78:401:  - `("none", "before")` (R4);
    79:402:  - `"no call on a kept line"` (R4; present in `tests/test_train_patch.py` instead);
    80:403:  - `("shared", "own")` (R5);

### Call 127

Command:
    grep -n "M[0-9]\+" .sdlc/work/820-landing-tests-check-one-answer-directly/spec.md | cut -c1-260 | sed -n 1,80p; sed -n 286,312p .sdlc/work/820-landing-tests-check-one-answer-directly/spec.md
Exit: 0
Output:
      assertion that failed.

    It never uses a stash, and never commits a break. Nothing reruns these at the landing. Check: the
    builder's report, one line per M number. This is a record, not a run: the person chose it (see
    the questions).

    R28. The change's `checks.md` has a section, `## The cut tests are gone and their cover stays`:
    one `sh` block of plain searches, each joined to the next by `&&`, every command passing the
    factory's read-only list (`read_only_command()` in `plugins/factory/scripts/landing.py`):
    - A removed test, or a removed case whose text only its own row holds, is searched for as a fixed
      string and must be absent: `grep -cF '<text>' <file> | grep -qx 0`.
    - A test that covers one is searched for by its `def` and must be present:
      `grep -qF 'def <name>(' <file>`.

    The texts searched for are those in the Design's *What R28 searches*. A removed case whose text
    comes back in a new table is left to the gate, and the Design says which. Check: that section,
    through `/sdlc:ship`'s `accept`, and the factory's `precheck` and landing `accept`.

    R29. No production code changes: the diff touches `tests/` alone, and the change's own folder.
    The change's `checks.md` has a section, `## Only tests changed`, running

### Call 128

Command:
    grep -n -i "mutation\|^| [0-9]" .sdlc/work/820-landing-tests-check-one-answer-directly/spec.md | cut -c1-220 | head -60
Exit: 0
Stages: 0 0 0
Output:
    469:| 18 | `_reusable_build()` | `command != command` | R8's table |
    470:| 19 | `_reusable_build()` | `i in reused` | R8's table |
    471:| 20 | `bisect_for()` | `bisect_check` read from the change's checkout, not the base branch | R9's new test |
    472:| 21 | the landing gate's `bisect_remote` read | from the change's checkout | R9's parametrised case |
    473:| 22 | `land_rest_for()` | the digest comparison | R11's new test |
    474:| 23–28 | `reusable_gate()` / `_matching_attempt()` | `build_due()`; `vouched()`; `verdict != "PASS"`; `command not in commands`; a tree git no longer holds; no `worktree` | R12's rows |
    475:| 29 | `_train_build()` | the no-build return | R14's new test |
    476:| 30 | `_train_build()` | the `build_due()` return | R14's new test |
    477:| 31 | `_overlaps()` | `casefold()` | R16's new test |
    478:| 32 | `_overlaps()` | `other.startswith(one)` | R16's new test (`.SDLC`) |
    479:| 33 | `_overlaps()` | the trailing `/` | R16's new test (`.sdlc/workshop/x`) |
    480:| 34 | `_one_line()` | `isprintable()` | R18's new test |
    481:| 35 | `_required_line()` | `not read["whole"]` | R21's new test |
    482:| 36 | `_waits_line()` | `read["reviews"] > 0` | R21's new test |
    483:| 37 | `_read_proposal()` | its refusal when the pull request can't be read | `test_close_check_reads_each_named_check_on_the_pushed_head` |
    508:  - no mutation committed, and no stash;
    558:- **A `checks.md` section that reruns the mutations.** This was the first draft's R27, and it
    563:  - A landing that reran 37 mutations would pay, at every move, for a claim only a deliberate
    567:- **A mutation tool (`mutmut` and the like).** It needs a new dev dependency, it runs over whole
    568:  modules for far longer, and it names no rule. The 37 hand-picked mutations are each one rule a

### Call 129

Command:
    for n in 262 643 646 833 1149 1151 1153 1155 1157 1392 1395; do printf '%s: ' $n; sed -n "${n}p" tests/test_train_marshal.py | cut -c1-150; done; for n in 926 978 981 991 1005 1138 1150 665 668 1363; do printf 'gate %s: ' $n; sed -n "${n}p" tests/test_train_gate.py | cut -c1-150; done
Exit: 0
Output:
    643:     assert loops({"failures": [fresh]}, fresh) is False, "no pair earlier"
    646:     assert loops({"failures": [earlier, mine]}, mine) is False, "a pair of one change"
    833:         assert refused(whole) == (
    1149:     assert answer("001", autopilot) == (None, ("refused", factory.train.NO_ADDITION_AUTOPILOT))
    1151:     assert answer("001", before) == (None, ("refused", factory.train.NO_ADDITION_BEFORE))
    1153:     assert answer("004") == ((names[2], ["004"]), ("refused", why))
    1155:     assert answer("001", cfg=two) == (joins, ("refused", "past [land] batch = 2"))
    1157:     assert answer("001", cfg=off) == (joins, ("next", "land.auto is off on the base branch"))
    1392:     assert check("001", "002", "003") == (
    1395:     assert check("001", "001-aa") == "FAULT names 001-aa twice"
    gate 926:     assert ("build", bb.name) in steps, steps
    gate 978:             assert answer(state) is None, why
    gate 981:         assert answer(state) is None, "the fix's path is sensitive"
    gate 991:         assert answer(state) is None, why
    gate 1005:     assert answer(state) is None, "the batch changed"
    gate 1138:         assert answer() is None, "a build is due"
    gate 1150:         assert answer() is None, why
    gate 665:         assert build(root, state, trees) is None, "no [commands] build"
    gate 668:         assert build(root, state, trees) is None, "no change calls for it"
    gate 1363:     assert factory.train.land_rest_for(tree, "main", other) is None

### Call 130

Command:
    python3 - <<'EOF'
    import json
    p="<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-820-landing-tests-check-one-answer-directly/55707008-ba6f-4102-9b5c-b2824adb2b2c.jsonl"
    for line in open(p):
        try: d=json.loads(line)
        except: continue
        m=d.get("message",{})
        c=m.get("content") if isinstance(m,dict) else None
        if not isinstance(c,list): continue
        for part in c:
            if part.get("type")=="tool_result":
                t=part.get("content")
                if isinstance(t,list): t="".join(x.get("text","") for x in t if isinstance(x,dict))
                if isinstance(t,str) and ("1 failed" in t or "2 failed" in t) and t.lstrip().startswith(("-","+")):
                    out=[l for l in t.splitlines() if l.startswith(("-","+","E   ","/Users")) ][:8]
                    print("\n".join(x[:200] for x in out)); print("=====")
    EOF
Exit: 0
Output:
    -    one, other = f"{path.casefold()}/", f"{folder.casefold()}/"
    +    one, other = path.casefold(), folder.casefold()
    E   AssertionError: .sdlc/workshop/x
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:2893: AssertionError: .sdlc/workshop/x
    =====
    -    return path if path.isprintable() else json.dumps(path)
    +    return path if "\n" not in path else json.dumps(path)
    E   AssertionError: '\r'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:2959: AssertionError: '\r'
    =====
    -    if not read["whole"]:
    +    if False:
    E   AssertionError: ({'rules': 'fail'}, {'name': 'required checks', 'state': 'unmet', 'do': "main doesn't require check, lint, so GitHub would merge without waiting for them: require each in a ruleset
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:3445: AssertionError: ({'rules': 'fail'}, {'name': 'required checks', '
    =====
    -    if read["checks"] or read["reviews"] > 0:
    +    if read["checks"]:
    E   AssertionError: ({'rules': [{'type': 'pull_request', 'parameters': {'required_approving_review_count': 1}}]}, {'name': 'auto-merge wai...ruleset on main; a required check can also refuse an admin'
    <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/tests/test_pull_request.py:3445: AssertionError: ({'rules': [{'type': 'pull_request', 'parameters'
    =====

### Call 131

Command:
    cat .sdlc/work/820-landing-tests-check-one-answer-directly/decisions.md; grep -n "R20\|_step_shape\|_push_change\", True" .sdlc/work/820-landing-tests-check-one-answer-directly/checks.md | head
Exit: 0
Stages: 0 0
Output:
    # Decisions

    - [x] R1 (person, revise): yes, send it back. (1) R27: drop the `checks.md` section. The mutations M1–M37 stay listed in the Design, and proving them becomes the builder's job: it makes each break in its worktree, sees the named test fail o
    56:grep -cF '("_step_shape", True)' tests/test_pull_request.py | grep -qx 0
    60:grep -cF '("_push_change", True)' tests/test_pull_request.py | grep -qx 0

## Run 2

Session: 55707008-ba6f-4102-9b5c-b2824adb2b2c
Task: fix

### Call 1

Command:
    cat .sdlc/work/820-landing-tests-check-one-answer-directly/build/round-1.gate.md | head -120
Exit: 0
Stages: 0 0
Output:
        remote-gate-time 24.683 tests/test_hand_gate.py
        remote-gate-time 0.860 tests/test_intake.py
        remote-gate-time 38.368 tests/test_land_checks.py
        remote-gate-time 116.050 tests/test_land_pr.py
        remote-gate-time 29.826 tests/test_modules.py
        remote-gate-time 8.230 tests/test_patch_lifecycle.py
        remote-gate-time 6.580 tests/test_prompt_paths.py
        remote-gate-time 72.070 tests/test_record_pull_request.py
        remote-gate-time 0.792 tests/test_records_ledger.py
        remote-gate-time 89.092 tests/test_register_github.py
        remote-gate-time 0.360 tests/test_spawn_git.py
        remote-gate-time 6.071 tests/test_supervisor.py
        remote-gate-time 119.786 tests/test_train_patch.py
        remote-gate-time 21.884 tests/test_windows.py
        remote-gate-time 2.607 tests/test_worktree_lock.py
        ##[error]Process completed with exit code 1.
        The remote gate's failures:
        FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
        FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_pull_request.py] - AssertionError: test_pull_request.py: a portable test's helper names no encoding at ['_git:46', '_repo:56', '_repo:57', '_repo:
        Remote gate red (red at gate (1): pytest, gate (4): pytest): run 53099903561

### Call 2

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider --tb=short tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 'tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding' 2>&1 | grep -v "^\s*$" | head -40; sed -n 40,60p tests/test_pull_request.py; sed -n 325,340p tests/test_pull_request.py; sed -n 237,248p .sdlc/work/820-landing-tests-check-one-answer-directly/spec.md
Exit: 0
Output:
            def set(self, **more) -> None:
                state = {**self(), **more}
                (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")

            def pr(self, number: int, **more) -> None:
                prs = [{**p, **(more if p["number"] == number else {})} for p in self()["prs"]]
                self.set(prs=prs)

            def ran(self, *start: str) -> list[list[str]]:
    R21. `test_pr_check_says_whether_github_requires_the_named_checks` keeps one whole `pr-check` run,
    its `unmet` row naming `lint`, exit 1. `test_pr_check_says_what_auto_merge_would_wait_on` keeps
    one too, its `unmet` row, exit 0. A new `test_merge_requirements_read_into_each_pr_check_line`
    takes each of the other rows of both tables as follows:
    - sets the fake's `land`;
    - calls the GitHub tracker's `merge_requirements("main", ...)`;
    - feeds the reading to `land_change._required_line()` and `land_change._waits_line()`;
    - asserts each line's state and `do`;
    - asserts that no call the fake recorded writes (`_writes()`).

    Check: the three tests; M35–M36.

### Call 3

Command:
    git show HEAD:tests/test_pull_request.py | grep -n -B3 "def test_pr_check_says_whether_github_requires_the_named_checks\|def test_pr_check_says_what_auto_merge_would_wait_on"; grep -n -B3 "def test_merge_requirements_read_into_each_pr_check_line" tests/test_pull_request.py; grep -n "capsys" tests/test_train_gate.py | grep -n 1796
Exit: 0
Stages: 0 0
Output:
    3141-        ({"rules": [], "branch": "fail"}, "unknown", "boom"),
    3142-    ],
    3143-)  # fmt: skip
    3144:def test_pr_check_says_whether_github_requires_the_named_checks(
    --
    3361-        ({"rules": [], "branch": "protected", "reviews": "denied"}, "unknown"),
    3362-    ],
    3363-)  # fmt: skip
    3364:def test_pr_check_says_what_auto_merge_would_wait_on(
    3428-
    3429-
    3430-@pytest.mark.portable
    3431:def test_merge_requirements_read_into_each_pr_check_line(tmp_path, fake) -> None:
    160:1796:def test_bisect_for_reads_bisect_check_from_the_base_branch_alone(tmp_path, capsys) -> None:

### Call 4

Command:
    git show HEAD:tests/test_pull_request.py | sed -n 3120,3126p; git show HEAD:tests/test_pull_request.py | sed -n 3340,3346p
Exit: 0
Stages: 0 0
Output:
        assert "pr-check" in sdlc.COMMANDS and "pr-check" not in sdlc.READ_ONLY


    RULED = [{"type": "pull_request", "parameters": {}}, {
        "type": "required_status_checks",
        "parameters": {"required_status_checks": [{"context": "check"}, {"context": "lint"}]},
    }]  # fmt: skip
        fake.set(allows={"autoMergeAllowed": False, "squashMergeAllowed": True,
                         "mergeCommitAllowed": True, "deleteBranchOnMerge": False})  # fmt: skip
        code, _, by_name = _pr_check(root, capsys)
        assert code == 0
        assert [by_name[n]["state"] for n in ADVICE] == ["unmet"] * 5 + ["unknown"]
        # 532 R13: the branch it leaves behind, by the setting's own name.
        assert "Automatically delete head branches" in by_name["merged branches deleted"]["do"]

### Call 5

Command:
    git show HEAD:tests/test_pull_request.py | sed -n 3127,3144p | grep -c portable; git show HEAD:tests/test_pull_request.py | sed -n 3346,3364p | grep -c portable
Exit: 0
Output:
    0
    0

### Call 6

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_suite_shape.py tests/test_windows.py tests/test_pull_request.py::test_merge_requirements_read_into_each_pr_check_line tests/test_train_gate.py::test_bisect_for_reads_bisect_check_from_the_base_branch_alone 2>&1 | tail -3; uv run --quiet --group dev ruff check tests/ && uv run --quiet --group dev ruff format --check tests/ | tail -1
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 92%]
    ...................................                                      [100%]
    467 passed in 7.29s
    All checks passed!
    245 files already formatted

### Call 7

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 820 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], [(c['name'], c['passed']) for c in d['checks']])"
Exit: 0
Output:
    True [('The cut tests are gone and their cover stays', True), ('Only tests changed', True)]

### Call 8

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 820 2>&1 | tail -15
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 9

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 820 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/820-landing-tests-check-one-answer-directly/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what i

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 10

Command:
    ls -t .sdlc/work/820-landing-tests-check-one-answer-directly/build/ .sdlc/work/820-landing-tests-check-one-answer-directly/runs/ | head -20; grep -rl "check" .sdlc/work/820-landing-tests-check-one-answer-directly/runs/*.jsonl 2>/dev/null | head
Exit: 0
Stages: 1 0
Output:
    .sdlc/work/820-landing-tests-check-one-answer-directly/build/:
    round-1.gate.md
    round-1.files
    round-1.evidence.md
    round-1.panel.md
    round-1.md
    base-shots.md

    .sdlc/work/820-landing-tests-check-one-answer-directly/runs/:
    owed.md
    machine-use.jsonl
    step.md
    costs.jsonl
    machine-waits.jsonl
    builder.sessions
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 11

Command:
    grep -n "^set -\|set -e" check.sh | head -3; tail -5 machine-use.jsonl 2>/dev/null; tail -2 .sdlc/work/820-landing-tests-check-one-answer-directly/runs/machine-use.jsonl | cut -c1-400
Exit: 0
Stages: 0 0
Output:
    4:set -euo pipefail
    {"step": "remote-gate", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2027-01-01T06:52:42Z", "until": "2027-01-01T07:00:27Z", "wall": 464.951, "cpu": 4.258, "peak_kb": 129
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2027-01-01T07:00:36Z", "until": "2027-01-01T07:00:36Z", "wall": 0.022, "cpu": 0.018, "peak_kb": 14480}

