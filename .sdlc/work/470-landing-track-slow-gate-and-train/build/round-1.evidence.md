# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 77164921-3981-4b5e-a5ea-29a184c5bd10
Task: build

### Call 1

Command:
    ls .sdlc/work/470-landing-track-slow-gate-and-train && cat .sdlc/work/470-landing-track-slow-gate-and-train/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    stack at the tip, the bisect prefix otherwise). The tip's own record is written as today. The
    landing tests in `tests/test_train.py` and the board's in `tests/test_board.py` get the cases the
    Outcome lists. `land-times.jsonl` needs no change: a new step writes its own row when replaced.

    ## Constraints

    - `factory.py` never imports `sdlc.py`; the board reads only the records, through its pinned copies.
    - A record the script writes is still vouched where it was vouched before; `land-step.md` is not a
      verdict and isn't vouched.
    - No step is added to what the loop runs (`RUN_STEPS`): only what is recorded.
    - Nothing names the repo the report came from.

    ## Open questions

    - Does a change below the tip also record `recheck` and `review` from the tip, or only `gate` and
      `build`? This change takes only the two that run on the tip alone.
    ?? .sdlc/work/470-landing-track-slow-gate-and-train/
    b70b1896 File 2026-12-19-29
    a92a7020 File 2026-12-19-28
    b737bd66 Close 464-machine-strip-reads-cpu-and-memory-alike

### Call 2

Command:
    ls .sdlc/work/470-landing-track-slow-gate-and-train/runs; grep -n "LAND_STEPS\|_record_land\|def cmd_gate\|train_names\|LAND_TIMES\|land-step" plugins/factory/scripts/*.py scripts/*.py | head -80
Exit: 0
Output:
    scripts/board.py:1033:    """A landing's track, from the step its last command recorded (`runs/land-step.md`): the
    scripts/board.py:1162:        times = sdlc._git(home, "show", f"{at}/{sdlc.factory_records.LAND_TIMES.as_posix()}") or ""
    scripts/board.py:1183:    an integer `duration_ms` is skipped. The landing's other steps (`LAND_TIMES_STEPS`) come from
    scripts/board.py:1186:    out.update({f"land-{s}": [] for s in (*LAND_TIMED, *LAND_TIMES_STEPS)})
    scripts/board.py:1188:        if row["step"] in LAND_TIMES_STEPS:
    scripts/closing.py:370:        times = sdlc._git(main, "show", f"{branch}:{folder}/{records.LAND_TIMES.as_posix()}")
    scripts/factory_records.py:204:# `_record_land()`): a `stop`, and a train's `eject`, name the step it stopped after and why.
    scripts/factory_records.py:205:# `LAND_STOPS` are the steps the board and `status` read as a stop, and `LAND_STEPS` the steps the
    scripts/factory_records.py:207:LAND_STEP = Path("runs") / "land-step.md"
    scripts/factory_records.py:209:LAND_STEPS = (
    scripts/factory_records.py:237:LAND_TIMES = Path("runs") / "land-times.jsonl"
    scripts/factory_records.py:532:    """The stop a factory landing recorded in `folder`'s `runs/land-step.md`, a `stop` or a train's
    scripts/factory_records.py:555:    `test` or `shipped`, a `runs/land-step.md` opening with a `STEP:` line that names a step of
    scripts/factory_records.py:556:    the landing's track (`LAND_STEPS`) other than a stop (`LAND_STOPS`). A record that doesn't open
    scripts/factory_records.py:571:    return name in LAND_STEPS and name not in LAND_STOPS, None
    scripts/factory_records.py:1315:        sinces = land_sinces(_text_or_empty(folder / LAND_TIMES))
    scripts/factory_records.py:1413:    """`runs/land-step.md`'s fields, as `factory.py`'s `read_land_step()` reads them (a test pins
    scripts/factory_records.py:1819:    `resolve` rows of `LAND_TIMES`; `conflicts`, the files `CONFLICTS` names; and `depth`,
    scripts/factory_records.py:1859:            1 for r in read_land_times(show(LAND_TIMES.as_posix()) or "") if r["step"] == "resolve"
    scripts/factory_records.py:2118:    """When each landing step in `runs/land-times.jsonl` began (`_record_land()`'s `since`)."""

### Call 3

Command:
    sed -n 4650,4780p plugins/factory/scripts/factory.py && sed -n 7840,8200p plugins/factory/scripts/factory.py && sed -n 9430,9500p plugins/factory/scripts/factory.py
Exit: 0
Output:
    }  # fmt: skip
    # The steps that pause a run for the person, each recorded with `AFTER:`, the step it paused at: a
    # decision to answer, a move or an amendment of the spec, and an upgrade with the spec it owes. The
    # board keeps a copy, pinned.
    PAUSES = ("decide", "move", "amend", "upgrade", "spec")
    # What moves a stopped run on, by its way: the record's `NEXT:` line, the command and a few words,
    # so it reads in two lines of a card at phone width (the board's `next:`, `status`'s `→` line).
    WAYS = {
        "ship": "read the commit, then /sdlc:ship {id}",
        "mend": "rerun /sdlc-factory:build {id}, or /sdlc:ship {id}",
        "rerun": "fix its cause, then /sdlc-factory:build {id}, or /sdlc:ship {id}",
        "parked": "free {resource} (held by {holder}), then /sdlc-factory:build {id}",
        "reask": "rerun /sdlc-factory:build {id} to ask afresh, once, or /sdlc:ship {id}",
        "hand": "ship it by hand: /sdlc:ship {id}",
    }
    # The longer sentence under it, in the record's body, which the board's drawer shows. No reader
    # parses it: it matches none of `STOPPED_RE`, `NEXT_RE` or `PROBLEM_RE`.
    WAYS_WHY = {
        "ship": "An agent committed, which no agent may: read the commit, then ship it by hand with"
        " /sdlc:ship {id}.",

### Call 4

Command:
    sed -n 195,240p scripts/factory_records.py && sed -n 95,140p scripts/board.py && sed -n 1025,1200p scripts/board.py
Exit: 0
Output:
        and arbitrations as `land-review` and `land-arbitrate`, its gates (`land_gates`) as
        `land-gate`, and its builder and resolver rows (a resolve or a fix) not at all. A row without
        an integer `duration_ms` is skipped. The landing's other steps (`LAND_TIMES_STEPS`) come from
        `land_times`, its `runs/land-times.jsonl`; an open-ended one is never timed."""
        out: dict[str, list[float]] = {s: [] for s in TRACK}
        out.update({f"land-{s}": [] for s in (*LAND_TIMED, *LAND_TIMES_STEPS)})
        for row in sdlc.factory_records.read_land_times(land_times):
            if row["step"] in LAND_TIMES_STEPS:
                out[f"land-{row['step']}"].append(row["seconds"])
        out["gate"] = list(gates)
        out["land-gate"] = list(land_gates)
        together: list[float] = []
        built = approved = False
        pre = ""
        for line in costs.splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            ms = row.get("duration_ms") if isinstance(row, dict) else None

### Call 5

Command:
    grep -n "def gate_kind" -A15 scripts/factory_records.py; grep -n "LAND_STEPS\|LAND_AT\|LAND_LABEL\|LAND_TIMES_STEPS" tests/*.py | head -30; grep -n "_train_build\|def _bisect\|\"gate\", \"--land\"\|--land\", \"--build\"\|\"--build\"" plugins/factory/scripts/landing.py | head -30
Exit: 0
Output:
    1936-
    tests/test_board.py:2647:    assert set(LANDS) == set(factory.LAND_STEPS), "every step the factory records"
    tests/test_board.py:2715:    assert set(board.LAND_AT) == set(factory.LAND_STEPS)
    tests/test_board.py:3380:    history = {f"land-{step}/1": {"seconds": 60, "samples": 3} for step in factory.LAND_STEPS}
    tests/test_board.py:3382:    for step in factory.LAND_STEPS:
    tests/test_board.py:3406:    assert "fix" not in factory.LAND_STEPS and "fix" not in sdlc.factory_records.LAND_STEPS
    tests/test_board.py:3468:    assert set(board.LAND_AT) == set(factory.LAND_STEPS)
    tests/test_board.py:3533:    assert set(sdlc.factory_records.LAND_STEPS) == set(board.LAND_AT)
    tests/test_board.py:3534:    assert set(sdlc.factory_records.LAND_STOPS) <= set(sdlc.factory_records.LAND_STEPS) | {"stop"}
    tests/test_board.py:3561:    assert written - set(factory.LAND_STEPS) <= stops, written
    tests/test_board.py:3784:    assert board.LAND_LABEL["checks"] == board.LAND_LABEL["recheck"] == "acceptance"
    tests/test_board.py:3785:    assert "arbitrate" in board.LAND_TIMED and "verify" not in board.LAND_AT
    tests/test_land.py:2956:    assert "checks" in factory.LAND_STEPS and "cases" in factory.LAND_STEPS
    tests/test_land.py:2968:    assert "recheck" in factory.LAND_STEPS
    tests/test_modules.py:1397:    "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",
    tests/test_modules.py:1467:        "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS", "LAND_STEPS", "AGENT_TIMEOUT",
    tests/test_modules.py:1880:    assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",
    3625:    gate = _train_gate(main, cfg, state, trees) or _train_build(main, state, trees)
    3759:def _train_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    4166:    "build": (("gate", "{change}", "--land", "--build"),),

### Call 6

Command:
    sed -n 3060,3160p plugins/factory/scripts/landing.py; sed -n 3600,3800p plugins/factory/scripts/landing.py
Exit: 0
Output:
        mine = [b for b in builds if b["commit"] == stacked]
        if not mine:
            found = _reusable_build(main, state, trees)
            if found is None:
                return {"next": "build", "change": tip}
            if why := _reuse_build(trees[tip], tip, stacked, found):
                return {"next": "stop", "reason": why}
            _read_builds(main, state, trees)
            state["reused"] = {"change": tip, "from": f"land-{found['round']}",
                               "attempt": found["attempt"], "build": found["commit"][:16]}  # fmt: skip
            return None
        last = mine[-1]
        return {"next": "stop", "reason": (
            f"the build failed on the train's tip, {tip} (exit {last['exit']}), in {last['file']}: "
            "it isn't bisected; read it, then rerun /sdlc-factory:land"
        )}  # fmt: skip


    # A reused build's attempt says where it came from on this line (427).
    REUSED_RE = re.compile(r"^Reused: ")

### Call 7

Command:
    grep -n "trees = \|def _train_trees\|def train_trees\|def _trees" plugins/factory/scripts/landing.py | head; grep -n "_train_waits(" plugins/factory/scripts/landing.py
Exit: 0
Output:
    3323:    trees = factory.worktrees(root)
    3524:    trees = _change_checkouts(main)
    3539:            _train_waits(state, trees, name)
    3659:def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:

### Call 8

Command:
    grep -n "def _change_checkouts" -A25 plugins/factory/scripts/landing.py; sed -n 3505,3545p plugins/factory/scripts/landing.py; grep -n "def main_root\|def _main\b\|def main_checkout" plugins/factory/scripts/factory.py
Exit: 0
Output:
            "base": base, "order": state["order"], "live": train_live(state),
            "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
            "ejected": [{"change": e["change"], "reason": e["reason"],
                         "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
            "moves": state["moves"], "register_moves": state.get("register_moves", 0),
            "limit": cfg["land"]["moves"], "gates": len(state["gates"]),
            "ungated": _ungated(main, base), "problems": [],
        }  # fmt: skip

        def done(step: str, name: str | None = None, **more) -> int:
            tree = trees.get(name) if name else None
            if name and step not in ("eject", "stop"):
                _train_waits(state, trees, name)
            out.update(next=step, change=name, worktree=str(tree) if tree else None, **more)
            out["changes"] = {
                n: {k: c.get(k) for k in ("pre", "on", "stacked", "landed", "ejected", "failed")}
                for n, c in state["changes"].items()
            }
            write_train(main, None if step == "done" else state)
    13068:def main_checkout(root: Path) -> Path:

### Call 9

Command:
    sed -n 13068,13080p plugins/factory/scripts/factory.py; grep -n "\"wait\"\|land-step\|LAND_STEP\|def test_.*wait\|def test_.*build" tests/test_train.py | head -40
Exit: 75
Output:
    470-landing-track-slow-gate-and-train: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 10

Command:
    sed -n 13068,13080p plugins/factory/scripts/factory.py; grep -n "\"wait\"\|land-step\|LAND_STEP\|def test_.*wait\|def test_.*build" tests/test_train.py | head -40
Exit: 0
Output:
    3139:        (_folder(trees[0]) / factory.LAND_STEP).read_text(encoding="utf-8")
    3220:    `runs/land-step.md` included, and a stray changes it."""
    3371:    committed `runs/land-step.md` says `eject` and names its gate file, and the exit JSON lists it
    3388:    step = factory.read_land_step(_git(tree, "show", f"HEAD:{rel}/{factory.LAND_STEP.as_posix()}"))
    4228:def test_gate_build_runs_the_bases_build_and_records_it(tmp_path, capsys) -> None:
    4254:def test_gate_build_refuses_without_a_build(tmp_path, capsys) -> None:
    4280:def test_which_changes_call_for_the_build(tmp_path, build, when, sensitive, edited, due) -> None:
    4290:def test_a_train_of_one_runs_the_build_before_it_lands(tmp_path, capsys, monkeypatch) -> None:
    4306:def test_a_red_build_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    4326:def test_no_build_runs_unless_a_change_calls_for_it(tmp_path, capsys, monkeypatch, build, when):
    4341:def test_a_build_rounds_gate_never_runs_the_build(tmp_path, capsys) -> None:
    4504:def test_a_docs_only_fix_reuses_the_green_build(tmp_path, capsys) -> None:
    4534:def test_a_fix_the_green_build_cant_cover_runs_it_in_full(
    4557:def test_no_reuse_without_a_valid_build_when(tmp_path, capsys, when) -> None:
    4592:def test_an_earlier_build_the_reuse_cant_take_runs_it_in_full(tmp_path, capsys, before) -> None:
    4622:def test_train_run_says_a_build_was_reused(tmp_path, capsys, monkeypatch) -> None:
    4797:    memo off and again with it on, the state file and every `runs/land-step.md` put back between
    4803:    steps = [_folder(t) / factory.LAND_STEP for t in trees]
    5127:def test_a_landing_gate_keeps_nothing_across_its_slot_wait(tmp_path, capsys, monkeypatch) -> None:
    5156:def test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait(tmp_path, capsys, monkeypatch):

### Call 11

Command:
    sed -n 2660,2705p tests/test_train.py; sed -n 4200,4345p tests/test_train.py; grep -n "^def _train\b\|^def _setup\|^def _begin\|^def _stack\|^def _waits\|^def _folder\|^def _read\b\|^def _gate_cfg\|^def _three\|^def _changes" tests/test_train.py
Exit: 0
Output:
        fake_claude(tmp_path, monkeypatch)
        _begin(root, capsys)
        code, out, err = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert "train: build" not in err, err
        listed = _git(root, "ls-tree", "-r", "--name-only", _closes(root)[tree.name])
        assert ".build.md" not in listed, listed


    @needs_uv
    def test_a_build_rounds_gate_never_runs_the_build(tmp_path, capsys) -> None:
        """185 R16: a build round's gate runs `[commands] check` alone; a red build changes nothing."""
        root = _build_repo(tmp_path, build="false", when=".")
        tree = _ready(root, "bb", {"bb.txt": "bb\n"})
        code, out = _run(capsys, factory.cmd_gate, tree, "001")
    283:def _waits_on(marker: Path, go: Path) -> str:
    870:def _folder(tree: Path) -> Path:
    945:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    970:def _three(tmp_path: Path, check: str | None = None, n: int = 3) -> tuple[Path, list[Path]]:
    2676:def _waits(tree: Path) -> tuple[str, str | None]:

### Call 12

Command:
    sed -n 860,1010p tests/test_train.py; grep -n "def drive_train" -A40 tests/*.py | head -60; grep -n "bisect" tests/test_train.py | head -20
Exit: 0
Output:
    tests/train_driver.py-96-        code, out = _run(
    tests/train_driver.py-97-            capsys, factory.landing.cmd_train, root, begin=[t.name for t in begin], by=by
    tests/train_driver.py-98-        )
    tests/train_driver.py-99-        assert code == 0 and out["state"] == "begun", out
    tests/train_driver.py-100-    readings: list[dict] = []
    tests/train_driver.py-101-    for _ in range(limit):
    tests/train_driver.py-102-        code, out = _run(capsys, factory.landing.cmd_train, root)
    tests/train_driver.py-103-        readings.append(out)
    tests/train_driver.py-104-        nxt = out.get("next")
    2:before; gated once at the tip; a red tip bisected and the change at fault ejected; conflicts
    915:    tip, a red tip bisected and the change at fault left out, conflicts resolved by one landing
    921:        "committed, stacked in this order on main, gated once at the tip (a red tip bisected, "
    1242:# -------------------------------------------------- the gate, once; a red tip bisected (R5–R8, R17)
    1343:    bisected (at most 1 + ⌈log₂ 3⌉ gates before the re-stack), change 2 is ejected back to its
    1605:    fault in the second change alone, which bisection finds."""
    4308:    never bisected, and the loop ejects nothing."""
    4318:    assert err.count("train: build") == 1, "run once, at the tip, never bisected"
    4796:    """310 R3: through a train that stacks, gates, bisects and ejects, each reading taken with the
    4830:    assert compared.count("gate") >= 3, f"a tip gate, then a bisected prefix or two: {compared}"
    5204:    """326 R5: a train that stacks, gates, bisects and ejects, driven to `done` once with

### Call 13

Command:
    sed -n 1242,1300p tests/test_train.py; sed -n 104,140p tests/train_driver.py
Exit: 0
Output:
                assert code == 0, done
            elif nxt == "stack":
                code, done = _run(
                    capsys, factory.landing.cmd_resolve, tree, num, False, onto=out["onto"]
                )
                states = ("current", "stacked") if strict else ("current", "stacked", "conflict")
                assert code == 0 and done["state"] in states, done
            elif nxt == "resolve":
                # A replayed resolution (289 R6) is already written: only `--continue` runs.
                if not out.get("replayed"):
                    assert resolve is not None, out
                    resolve(tree, out["files"])
                code, done = _run(capsys, factory.landing.cmd_resolve, tree, num, True)
                assert code == 0, done
            elif nxt == "gate":
                code, done = _run(capsys, factory.cmd_gate, tree, num, True)
                assert not strict or done["verdict"] == "PASS", done
            elif nxt == "eject":
                code, done = _run(capsys, factory.landing.cmd_train, root, eject=out["change"])
                assert code == 0, done

### Call 14

Command:
    sed -n 2635,2720p tests/test_board.py; sed -n 3370,3410p tests/test_board.py; sed -n 3525,3565p tests/test_board.py; sed -n 3775,3790p tests/test_board.py
Exit: 0
Output:
        assert stops <= written, written


    @pytest.mark.portable


    @pytest.mark.portable
    def test_the_tracks_and_chip_say_arbitrate_and_acceptance() -> None:
        """187 R17: the step tracks' positions and labels, and the round chip, say the new words."""
        assert board.TRACK == ("build", "gate", "review", "arbitrate", "rework", "approve")
        assert board.LAND_TRACK == (
            "ship", "rebase", "gate", "acceptance", "review", "arbitrate", "close"
        )  # fmt: skip
        assert board.LAND_LABEL["checks"] == board.LAND_LABEL["recheck"] == "acceptance"
        assert "arbitrate" in board.LAND_TIMED and "verify" not in board.LAND_AT
        _, script = _page_parts()
        row = re.search(r"function pastRow\(r, label, reworked, live\) \{(.*?)\n\}", script, re.S)
        assert row and '"arbitrate"' in row.group(1)
        assert re.search(r"`the arbiter kept \$\{r\.verified\.kept\} · dropped", row.group(1))
        assert "verifier" not in script and "check(s)" not in script

### Call 15

Command:
    sed -n 2600,2636p tests/test_board.py; grep -n "LAND_TIMES_STEPS\|land-build\|\"build\"" scripts/board.py | head -20; grep -n "LAND_STEP\b\|land-step\|LAND_STEPS" docs/*.md plugins/factory/README.md | head
Exit: 0
Output:
    903:        rec = {**blank, "step": "build", "round": 1, "at": mtime}
    953:        "kind": "build", "steps": steps, "round": rnd, "limit": rec["limit"], "step": step,
    1014:        name = "build" if (mend["round"] or 1) <= 1 else "rework"
    1023:        "kind": "build", "steps": steps, "round": mend["round"], "limit": None, "step": "mend",
    1183:    an integer `duration_ms` is skipped. The landing's other steps (`LAND_TIMES_STEPS`) come from
    1186:    out.update({f"land-{s}": [] for s in (*LAND_TIMED, *LAND_TIMES_STEPS)})
    1188:        if row["step"] in LAND_TIMES_STEPS:
    1212:            out["rework" if built else "build"].append(seconds)
    1267:        if stage == "build"
    1322:    if ids and stage == "build":
    1348:    if entry["mode"] == "factory" and stage in ("design", "build") and entry.get("built"):
    1377:    if stage == "build":
    docs/REFERENCE.md:1024:(`runs/land-step.md`), at `test` before its commit or on a shipped change, whose Landing card says
    docs/REFERENCE.md:1028:named for it at `test` (below, *A factory run's words mid-run*). `status` reads the board's reading of a landing (`runs/land-step.md`,
    docs/REFERENCE.md:1155:`runs/land-step.md` each landing command writes as it starts its step: the landing round, how
    docs/REFERENCE.md:1170:`runs/land-step.md`. The landing never edits code: a change whose landing review kept changes, or
    docs/REFERENCE.md:1177:and never creating it, and `runs/land-step.md` alone never claims a live loop: a train card
    docs/REFERENCE.md:2079:`build/land-<n>.gate.md`, `runs/step.md`, `runs/land-step.md`, `runs/land-train.md`,
    docs/REFERENCE.md:2108:(with a `runs/land-step.md`), its `coverage` and `missing_because` under `built by hand` or `no
    plugins/factory/README.md:1439:`patch`, `patch-fix`, `patch-review` and `patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's

### Call 16

Command:
    sed -n 1150,1180p docs/REFERENCE.md; sed -n 1432,1445p plugins/factory/README.md; grep -n "slow gate\|waiting\b.*rebase\|stacking" docs/REFERENCE.md plugins/factory/README.md | head
Exit: 0
Output:
    While
    (`sweep`, read-only, from `runs/owed.md` and the busy locks, which the build skill reads after a
    context summary); the landing's batch, its
    signals and its question (`land-check`, whose `sdlc.py preflight` runs a host's `[cases] scope`, offline
    and free by the host's contract, inside `sdlc.py`, never `factory.py`), the train and its next step (`train`, with `--begin`, its
    `--eject` and `--stop`; `train --run`, the loop that takes each step,
    under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`,
    `land-verdicts`), a patch round (`patch`, `gate --patch`, `patch-verdicts`, and `agent`'s
    `patch`, `patch-fix`, `patch-review` and `patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    landing track (`land-verdicts --record` adds a stop and why, a plain line over the tool's words),
    its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    each recording its step before the commit; the loop runs `accept` itself only as stacked and
    cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    checks cleared before a change leaves its build (`precheck`, run only when every command is on the
    read-only list, else held, an attempt recorded either way and never a landing step, so the
    docs/REFERENCE.md:32:build = "make integration"                  # the slow gate, run when a changed path matches:
    docs/REFERENCE.md:979:lists each shipped or dropped change waiting on close, a stopped rebase's included, on a `→
    docs/REFERENCE.md:1153:resolving, stacking or waiting, gate, acceptance run again after the commit, review, arbitrate,
    plugins/factory/README.md:606:  `- UNTESTABLE:`, in any round, `none` or `n/a` naming none. One the slow gate (`[commands]
    plugins/factory/README.md:609:  `Before the slow gate: <step>`, its options `done` and `not needed`, so the build stops at

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    t = t.replace('''    "gate": ["done", "done", "current", "todo", "todo", "todo", "todo"],
        # 145 R26''', '''    "gate": ["done", "done", "current", "todo", "todo", "todo", "todo"],
        # 470: the slow gate (`gate --land --build`), at the gate's position, labelled its own.
        "build": ["done", "done", "current", "todo", "todo", "todo", "todo"],
        # 145 R26''', 1)
    t = t.replace('''          "wait": ("rebase", "waiting"), "recheck": ("acceptance", "acceptance")}  # fmt: skip''', '''          "wait": ("rebase", "waiting"), "recheck": ("acceptance", "acceptance"),
              "build": ("gate", "slow gate")}  # fmt: skip''', 1)
    p.write_text(t)
    EOF
    git diff --stat
Exit: 75
Output:
    470-landing-track-slow-gate-and-train: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 18

Command:
    grep -n "^def _ready\|^def _run\b\|^def _repo" -A12 tests/test_train.py | head -60
Exit: 0
Output:
    812-    (root / INBOX).write_text(REGISTER, encoding="utf-8", newline="\n")
    813-    if check is not None:
    814-        (root / ".sdlc" / "config.toml").write_text(
    815-            f"[commands]\ncheck = {json.dumps(check)}\n", encoding="utf-8", newline="\n"
    816-        )
    817-    _git(root, "init", "-q", "-b", "main")
    --
    823:def _ready(
    824-    root: Path, slug: str, edit: dict[str, str], tier: int = 1, gone: tuple[str, ...] = ()
    825-) -> Path:
    826-    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
    827-    `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
    828-    test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
    829-    factory run leaves one. Returns its worktree."""
    830-    assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    831-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    832-    folder = tree / ".sdlc" / "work" / tree.name
    833-    intent = intents.write(folder / "intent.md")
    834-    text = intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test")
    835-    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8", newline="\n")

### Call 19

Command:
    grep -n "^import\|^from" tests/test_train.py
Exit: 75
Output:
    470-landing-track-slow-gate-and-train: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 20

Command:
    uv run --group dev pytest -q tests/test_train.py -k "own_landing_step or lower_changes_show or bisected_gate_marks" tests/test_board.py::test_a_landing_card_shows_its_landing_track
Exit: 1
Output:
            )
            assert readings[-1]["change"] == names[1], readings[-1]
            # Change 1 was gated alone as prefix 1: set aside, so only prefix 2's gate can mark it.
            factory._record_land(trees[0], _folder(trees[0]), "wait", waits="nothing")
            assert _waits(trees[2])[0] == "wait", "the tip waits while the prefix is gated"
            assert _run(capsys, factory.cmd_gate, trees[1], names[1].split("-")[0], True)[0] == 0
            first = factory.read_land_step((_folder(trees[0]) / factory.LAND_STEP).read_text("utf-8"))
    >       assert (first["step"], first["train"]) == ("gate", {"k": 1, "n": 3}), first
    E       AssertionError: {'step': 'wait', 'round': None, 'moves': 0, 'limit': 3, ...}
    E       assert ('wait', {'k': 1, 'n': 3}) == ('gate', {'k': 1, 'n': 3})
    E
    E         At index 0 diff: 'wait' != 'gate'
    E         Use -v to get more diff

    tests/test_train.py:4313: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_gate_build_records_its_own_landing_step - As...
    FAILED tests/test_train.py::test_a_trains_lower_changes_show_its_gate_and_build
    FAILED tests/test_train.py::test_a_bisected_gate_marks_only_its_prefix - Asse...
    3 failed, 301 deselected in 45.13s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_train.py::test_gate_build_records_its_own_landing_step tests/test_train.py::test_a_trains_lower_changes_show_its_gate_and_build tests/test_train.py::test_a_bisected_gate_marks_only_its_prefix tests/test_board.py::test_a_landing_card_shows_its_landing_track
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed in 46.26s

### Call 22

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_modules.py tests/test_train.py -k "land or train or gate or build or pin or copy or stop or LAND or open_ended or typical"
Exit: 1
Output:
                monkeypatch.setattr(owner, name, step)

            wrap(factory.landing, "cmd_land")
            wrap(factory.landing, "cmd_land_close")
            wrap(factory, "cmd_gate")
            readings = drive_train(factory, root, capsys, strict=True)
            assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
            read = sum(end - start for start, end in spans)
            assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
    >       assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    E       AssertionError: 162 git calls in 7 steps
    E       assert 162 <= 156
    E        +  where 162 = sum([27, 27, 27, 21, 16, 22, ...])

    tests/test_train.py:1312: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_train.py::test_a_green_train_of_three_gates_once - Assertio...
    2 failed, 598 passed, 32 skipped in 483.37s (0:08:03)

### Call 23

Command:
    grep -n "PAIRS\b\|PAIRS =" tests/test_modules.py | head -5; grep -n "STEP_GIT_BOUND =" -B6 tests/test_train.py; grep -n "def _rebasing\|def worktrees\|def _all_checkouts" -A12 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    956-        if path is not None and not path.is_absolute():
    957-            path = root / path
    958-        if path is not None and path.is_dir():
    959-            return True
    960-    return False
    961-
    --
    963:def _all_checkouts(root: Path) -> list[Path]:
    964-    """Every checkout of this repo, a detached one (a rebase under way) included."""
    965-    out = _git(root, "worktree", "list", "--porcelain") or ""
    966-    return [
    967-        Path(line[len("worktree ") :]) for line in out.splitlines() if line.startswith("worktree ")
    968-    ]
    969-
    970-
    971-def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    972-    """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
    973-    never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
    974-    that is the file's text, read in place of this checkout's (`_run_fields()`). The base
    975-    branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""

### Call 24

Command:
    grep -n "^LANDING_NAMES" -A40 tests/test_modules.py | grep -n "train_names\|}\|_train_waits\|#" | head
Exit: 0
Output:
    12:143-    "_train_waits",
    21:152-    "train_names",

### Call 25

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_green_train_of_three_gates_once tests/test_train.py::test_a_trains_lower_changes_show_its_gate_and_build tests/test_train.py::test_a_bisected_gate_marks_only_its_prefix "tests/test_modules.py::test_the_line_between_script_and_module_holds"
Exit: 1
Output:
                        counted.append(len(calls) - start)

                monkeypatch.setattr(owner, name, step)

            wrap(factory.landing, "cmd_land")
            wrap(factory.landing, "cmd_land_close")
            wrap(factory, "cmd_gate")
            readings = drive_train(factory, root, capsys, strict=True)
            assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
            read = sum(end - start for start, end in spans)
            assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
    >       assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    E       AssertionError: 159 git calls in 7 steps
    E       assert 159 <= 156
    E        +  where 159 = sum([27, 27, 27, 18, 16, 22, ...])

    tests/test_train.py:1312: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_green_train_of_three_gates_once - Assertio...
    1 failed, 12 passed in 27.06s

### Call 26

Command:
    grep -n "def _train_begin" -A80 plugins/factory/scripts/landing.py | grep -n "\"tree\"\|worktree\|changes\[" | head; grep -n "def read_train" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    38:3385-        tree = Path(r["worktree"])
    50:3397-            r["change"]: {"worktree": r["worktree"], "pre": None, "on": None, "stacked": None,
    53:3400-                          "relanded": _landing_commit(Path(r["worktree"]), r["change"]) is not None,
    12741:def read_train(root: Path) -> dict | None:
    12742-    """The train under way, or None: no file, or one that won't read."""
    12743-    path = landing.train_path(root)
    12744-    if path is None or not path.is_file():
    12745-        return None
    12746-    try:
    12747-        data = json.loads(path.read_text(encoding="utf-8"))
    12748-    except (OSError, ValueError):
    12749-        return None
    12750-    ok = isinstance(data, dict) and isinstance(data.get("order"), list)
    12751-    return data if ok and isinstance(data.get("changes"), dict) else None
    12752-
    12753-

### Call 27

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_green_train_of_three_gates_once tests/test_train.py::test_a_trains_lower_changes_show_its_gate_and_build tests/test_train.py::test_a_bisected_gate_marks_only_its_prefix
Exit: 1
Output:
                        counted.append(len(calls) - start)

                monkeypatch.setattr(owner, name, step)

            wrap(factory.landing, "cmd_land")
            wrap(factory.landing, "cmd_land_close")
            wrap(factory, "cmd_gate")
            readings = drive_train(factory, root, capsys, strict=True)
            assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
            read = sum(end - start for start, end in spans)
            assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
    >       assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    E       AssertionError: 159 git calls in 7 steps
    E       assert 159 <= 156
    E        +  where 159 = sum([27, 27, 27, 18, 16, 22, ...])

    tests/test_train.py:1312: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_green_train_of_three_gates_once - Assertio...
    1 failed, 2 passed in 14.54s

### Call 28

Command:
    grep -n "def train_path" -A12 plugins/factory/scripts/landing.py; grep -n "def land_round" -A10 plugins/factory/scripts/factory.py; grep -n "def _placeholders" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    12708:def land_round(folder: Path) -> int:
    12709-    """The landing review round under way: `reviews/land-<n>/`, the highest, 0 before any."""
    12710-    found = [p.name[5:] for p in (folder / "reviews").glob("land-*") if p.is_dir()]
    12711-    return max((int(n) for n in found if n.isdigit()), default=0)
    12712-
    12713-
    12714-LAND_MOVES = Path("runs") / "land-moves"
    12715-
    12716-
    12717-def _record_move(root: Path, folder: Path, cfg: dict) -> str | None:
    12718-    """One more move of the base branch, the tip it saw, a line of `runs/land-moves`; or why not:
    5942:def _placeholders(text: str, root: Path) -> str:
    5943-    """`text` with the main checkout's root, then `root` when it lies elsewhere, written as
    5944-    `CLONE_MARK`, then the home directory as `HOME_MARK` and the temp directory as `TMP_MARK`: in
    5945-    that order, so a checkout under the home directory reads `<path-to-clone>/…`, never
    5946-    `<home>/…`, and a home under the temp directory `<home>/…`. Each path is matched as given and
    5947-    resolved (macOS prints `/private/var` for `/var`), and in its POSIX form too, only as a whole
    5948-    path: never inside a longer one, so `/tmp` leaves `/var/tmp` and `/tmpfoo` as they are. Then
    5949-    the login name, where no letter or digit borders it inside a path a mark begins, is
    5950-    `USER_MARK`, and never in prose, where a short name can be an ordinary word. Last, each shape

### Call 29

Command:
    grep -n "^def _land(" -A14 plugins/factory/scripts/factory.py; grep -n "^def _slot_dir" -A10 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1163-    a non-blank string. A change can't turn any of them for itself."""
    1164-    table = _base_factory(root).get("land", {})
    1165-    out, warnings = dict(DEFAULTS["land"]), []
    1166-    if not isinstance(table, dict):
    1167-        return out, ["land must be a table of auto, batch, moves, behind and probe"]
    1168-    for key, value in table.items():
    1169-        if key == "auto" and isinstance(value, bool):
    1170-            out["auto"] = value
    1171-        elif (
    6163:def _slot_dir(root: Path) -> Path | None:
    6164-    """`root`'s git common dir, where the slot locks, the queue and the ledgers live; None outside
    6165-    git. Kept in `_COMMON_DIRS` once read."""
    6166-    key = root.resolve()
    6167-    if key in _COMMON_DIRS:
    6168-        return _COMMON_DIRS[key]
    6169-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    6170-    if not common:
    6171-        return None
    6172-    _COMMON_DIRS[key] = Path(common)
    6173-    return _COMMON_DIRS[key]

### Call 30

Command:
    grep -n "^def work_rel" -A10 plugins/factory/scripts/factory.py
Exit: 75
Output:
    470-landing-track-slow-gate-and-train: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 31

Command:
    grep -n "^def work_rel" -A10 plugins/factory/scripts/factory.py
Exit: 75
Output:
    470-landing-track-slow-gate-and-train: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 32

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_green_train_of_three_gates_once tests/test_train.py::test_a_trains_lower_changes_show_its_gate_and_build tests/test_train.py::test_a_bisected_gate_marks_only_its_prefix tests/test_train.py::test_gate_build_records_its_own_landing_step
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 14.83s

### Call 33

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py scripts/board.py scripts/factory_records.py tests/test_train.py tests/test_board.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py scripts/board.py scripts/factory_records.py tests/test_train.py tests/test_board.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    7 files already formatted

### Call 34

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 470
Exit: 0
Output:
    470-landing-track-slow-gate-and-train: waiting for 5 gate slots (1 of 10 in use)
    470-landing-track-slow-gate-and-train: place 3 in line for 5 gate slots (normal; 0 open changes wait on it; waited 0s)
    470-landing-track-slow-gate-and-train: place 2 in line for 5 gate slots (normal; 0 open changes wait on it; waited 299s)
    Command did not complete within its 900s timeout and was moved to the background (ID: b3xndcrdw). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-470-landing-track-slow-gate-and-

### Call 35

Command:
    for i in $(seq 160); do grep -qE "passed|failed|error|exit" /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-470-landing-track-slow-gate-and-train/77164921-3981-4b5e-a5ea-29a184c5bd10/tasks/b3xndcrdw.output && break; sleep 5; done; tail -5 /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-470-landing-track-slow-gate-and-train/77164921-3981-4b5e-a5ea-29a184c5bd10/tasks/b3xndcrdw.output
Exit: 75
Output:
    470-landing-track-slow-gate-and-train: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 36

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_board.py -k "line_between or pinned or land_steps or landing or open_ended or stops_status"
Exit: 0
Output:
    ...............................sss.........ss....................ss..... [ 45%]
    ....ss.....s.........ss..............ss................................. [ 90%]
    ...............                                                          [100%]
    145 passed, 14 skipped, 629 deselected in 23.04s

