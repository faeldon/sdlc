# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 32cfebf5-2241-4886-a4f3-f23038705cc0
Task: build

### Call 1

Command:
    ls .sdlc/work/316-accept-stops-counted-right && cat .sdlc/work/316-accept-stops-counted-right/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      wrote it); if none tells them apart, the writer adds a line, never the reader a guess.
    - The landing's question and its yes are unchanged.

    ## Open questions

    - Does `build/land-accept.md` already say who ran each attempt, or does the train loop need to
      write a `By: train` line?

    ## Approach

    Read how `accept`, `precheck` and the train loop's `accept` step write `build/land-accept.md`. If
    the record can't tell a train's run from a person's, have the train loop's write mark it (as
    `precheck`'s `By: precheck` does), then have `factory_records.py`'s `accept_stops` count only a
    person's, and say so in REFERENCE.md. In `_land_readiness()`, ask for `accept` on a shipped change
    whose last commit was refused (`_commit_failed()`) as at `stage: test`. Add a test for each, then
    run the gate.
    ?? .sdlc/work/316-accept-stops-counted-right/
    ae1d52d6 Close 313-host-skill-cases
    c97a9847 A host declares its own skills' cases, and ship and the landing run them
    9557a43a Close 310-gate-faster

### Call 2

Command:
    grep -n "accept_stops\|land-accept\|LAND_ACCEPT\|By: precheck\|By:" scripts/factory_records.py | head -50; echo ---; grep -n "LAND_ACCEPT\|land-accept\|By: \|_commit_failed\|def _land_readiness\|def cmd_accept\|def cmd_precheck\|RUN_STEPS" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1722:    landing_ = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    plugins/factory/scripts/landing.py:1769:    elif factory._commit_failed(root, folder):
    plugins/factory/scripts/landing.py:3218:RUN_STEPS = {
    plugins/factory/scripts/landing.py:3249:# `RUN_STEPS`; a `reask` never.
    plugins/factory/scripts/landing.py:3400:    if nxt not in RUN_STEPS or not name or not reading.get("worktree"):
    plugins/factory/scripts/landing.py:3402:    templates = list(RUN_STEPS[nxt])
    plugins/factory/scripts/factory.py:4381:    lines.append(f"By: {item['role']}")
    plugins/factory/scripts/factory.py:4407:    agents = {f"By: {r}" for r in REVIEWERS}
    plugins/factory/scripts/factory.py:4537:    "build/land-accept.md",
    plugins/factory/scripts/factory.py:6421:LAND_ACCEPT = Path("build") / "land-accept.md"
    plugins/factory/scripts/factory.py:6468:# The line a `precheck` attempt carries in `build/land-accept.md` under its `Build:`, so the
    plugins/factory/scripts/factory.py:6470:PRECHECK_BY = "By: precheck"
    plugins/factory/scripts/factory.py:8470:    return folder / LAND_ACCEPT
    plugins/factory/scripts/factory.py:8473:def _commit_failed(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/factory.py:8488:    whose commit failed (`_commit_failed()`) keeps the digest: ship writes only in its
    plugins/factory/scripts/factory.py:8492:    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    plugins/factory/scripts/factory.py:8504:def cmd_accept(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:8506:    the attempt to `build/land-accept.md`, in the gate file's shape: never reading or running
    plugins/factory/scripts/factory.py:8540:    `build` to `build/land-accept.md`, vouched: what `cmd_accept()` and `cmd_precheck()` both run.
    plugins/factory/scripts/factory.py:8575:    """Add an attempt to `build/land-accept.md`, vouched before it is written: `ACCEPT: <head>`

### Call 3

Command:
    grep -n "accept_stops\|precheck" docs/REFERENCE.md | head; grep -rn "accept_stops" tests scripts plugins --include=*.py | head -30
Exit: 0
Output:
    844:(its build's `precheck` or its landing), how its last run went (`acceptance: 2, passed`); a held
    845:`precheck`, which ran nothing, has no verdict, so the card shows the count alone.
    1004:`precheck` runs a change's acceptance checks under the build's yes, only when every command is on the
    1668:`per_change` and the changes with any; `accept_stops`, the landing's attempts in
    1670:attempt the build's `precheck` ran or held, marked `By: precheck`, asked no one and isn't counted);
    1999:checks, run by the build's `precheck` before it was handed back, from its `runs/ready-waits.jsonl`),
    (eval):1: no matches found: --include=*.py

### Call 4

Command:
    sed -n 190,215p scripts/factory_records.py; sed -n 1310,1340p scripts/factory_records.py; sed -n 1660,1675p docs/REFERENCE.md; grep -rn "accept_stops\|landing_accepts\|PRECHECK_BY" scripts plugins tests | grep -v "^Binary"
Exit: 0
Output:
    scripts/retro.py:1318:            "accept_stops": {
    scripts/retro.py:2266:        f"- Accept stops: {land['accept_stops']['total']} "
    scripts/retro.py:2267:        f"({_num(land['accept_stops']['per_change'])} per change), in "
    scripts/retro.py:2268:        f"{land['accept_stops']['changes']} of {n}.",
    scripts/factory_records.py:197:PRECHECK_BY = "By: precheck"
    scripts/factory_records.py:1130:    attempts in `LAND_ACCEPT` (`landing_accepts()`, never `precheck`'s); `resolves`, the
    scripts/factory_records.py:1164:        "accepts": landing_accepts(show(LAND_ACCEPT.as_posix()) or ""),
    scripts/factory_records.py:1315:def landing_accepts(text: str) -> int:
    scripts/factory_records.py:1317:    every `## Attempt` section but those carrying `PRECHECK_BY` (308), which the build's `precheck`
    scripts/factory_records.py:1321:    return sum(1 for s in sections if PRECHECK_BY not in s.splitlines())
    plugins/factory/scripts/factory.py:6470:PRECHECK_BY = "By: precheck"
    plugins/factory/scripts/factory.py:8578:    takes for a verdict), its `Build:`, `by` (`PRECHECK_BY` for `precheck`'s) when given, and
    plugins/factory/scripts/landing.py:1441:            root, folder, "HELD", f"Held: {held}", build, lines, factory.PRECHECK_BY
    plugins/factory/scripts/landing.py:1449:    found, why = factory._accept_attempt(root, folder, build, factory.PRECHECK_BY)
    tests/test_retro.py:4646:    assert landing["accept_stops"] == {"total": 2, "changes": 1, "per_change": 1.0}
    tests/test_retro.py:4885:def test_bisections_and_accept_stops_carry_per_change_null_over_none(tmp_path: Path) -> None:
    tests/test_retro.py:4891:    assert landing["accept_stops"] == {"total": 0, "changes": 0, "per_change": None}
    tests/test_land.py:2094:    assert factory.PRECHECK_BY in record.read_text(encoding="utf-8").splitlines()
    tests/test_modules.py:950:    "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
    tests/test_modules.py:1285:    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY"):

### Call 5

Command:
    sed -n 6460,6475p plugins/factory/scripts/factory.py; sed -n 8465,8620p plugins/factory/scripts/factory.py; sed -n 3210,3260p plugins/factory/scripts/landing.py
Exit: 0
Output:
    # out ("the change at fault left out with why and the rest landed"). Every other cause pauses.
    RUN_EJECTS = ("gate",)


    # The steps that are the person's: a train that stops, `accept` when the reading doesn't clear
    # its checks (`checks_clearance()`): a `checks.md` changed since the yes that the read-only list and
    # the approver haven't both cleared; and `reask` (264), a fresh paid session of an agent whose
    # landing reply won't read after its mend. A cleared `accept` the loop runs itself, from
    # `RUN_STEPS`; a `reask` never.
    RUN_STOPS = ("accept", "stop", "reask")


    RERUN = "rerun /sdlc-factory:land"


    PUT_BACK = "train --stop to put every change not landed back"


    @contextmanager
    def run_lock(root: Path) -> Iterator[bool]:

### Call 6

Command:
    grep -n "def take_markers\|def loop_env\|TRAIN_RUN_ENV\|_MARKERS\|def train_running\|def autopilot_running" plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3193:# frees it however the loop ends; its children are told by `TRAIN_RUN_ENV`, as `sdlc.py`'s
    plugins/factory/scripts/landing.py:3203:TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"
    plugins/factory/scripts/landing.py:3279:def train_running(root: Path) -> bool:
    plugins/factory/scripts/landing.py:3309:    return {**factory.loop_env(), TRAIN_RUN_ENV: lock}
    plugins/factory/scripts/factory.py:148:    name, since this module reads its words while it loads (`MEND_MARKERS`); it reads nothing of
    plugins/factory/scripts/factory.py:5311:# The loops' markers this process was started with (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`),
    plugins/factory/scripts/factory.py:5316:LOOP_MARKERS: dict[str, str] = {}
    plugins/factory/scripts/factory.py:5319:def take_markers() -> None:
    plugins/factory/scripts/factory.py:5320:    """Move the loops' markers from `os.environ` into `LOOP_MARKERS`: `main()`'s first step."""
    plugins/factory/scripts/factory.py:5321:    for name in (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV):
    plugins/factory/scripts/factory.py:5323:            LOOP_MARKERS[name] = os.environ.pop(name)
    plugins/factory/scripts/factory.py:5328:    return LOOP_MARKERS.get(name) or os.environ.get(name)
    plugins/factory/scripts/factory.py:5331:def loop_env() -> dict[str, str]:
    plugins/factory/scripts/factory.py:5334:    return {**os.environ, **LOOP_MARKERS}
    plugins/factory/scripts/factory.py:5337:def autopilot_running(root: Path) -> bool:
    plugins/factory/scripts/factory.py:5604:    This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
    plugins/factory/scripts/factory.py:5609:    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV)
    plugins/factory/scripts/factory.py:7502:MEND_MARKERS = (
    plugins/factory/scripts/factory.py:7514:    `MEND_MARKERS` cause, every arbiter problem `arbiter-answers`, one of no known shape `other`,
    plugins/factory/scripts/factory.py:7520:        else next((cause for marker, cause in MEND_MARKERS if marker in p), "other")

### Call 7

Command:
    sed -n 5305,5345p plugins/factory/scripts/factory.py; sed -n 2595,2635p plugins/factory/scripts/landing.py; sed -n 3275,3312p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def _train_run(main: Path) -> int:
        if factory.read_train(main) is None:
            return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
        with run_lock(main) as held:
            if not held:
                return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
            return _run_loop(main)


    def _run_env(main: Path) -> dict[str, str]:
        where = factory._slot_dir(main)
        # `factory.loop_env()`, so a train autopilot started passes its marker on to `land --by
        # autopilot`; the host's commands those children run never see either (216 R2).
        lock = str(where / TRAIN_RUN_LOCK) if where else "held"
        return {**factory.loop_env(), TRAIN_RUN_ENV: lock}


    def _run_one(main: Path, argv: list[str], cwd: Path) -> tuple[int, dict | None, str]:

### Call 8

Command:
    sed -n 1640,1800p plugins/factory/scripts/landing.py
Exit: 0
Output:
            # The nits it takes in, retired as the first run would have, whether or not it got that far.
            nits = factory.named_nits(root, folder)
            if nits:
                retire_nits(folder, nits)
                factory._git(root, "add", "--", (folder / ENTRIES).relative_to(root).as_posix())
            if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
                plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
                return _land_refused(root, folder, out, why, plain)
        # Else landed before, its commit made: it stands, and the train stacks it.
        if landing_:
            _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
        out.update(head=factory._git(root, "rev-parse", "--short", "HEAD"), retired_nits=nits)
        out.update(state="committed", round=factory.land_round(folder) or None)
        return factory.emit(out)


    def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
        """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside
        change `folder` and `STATE_FILES` (246 R7, R8): `--add` for each the newest build round's
        snapshot names, which the reviewers and the gate saw. Any other, a stray, is why the landing

### Call 9

Command:
    grep -n "def _accept_state" -A25 plugins/factory/scripts/landing.py; grep -n "_commit_failed\|commit_failed\|def test_.*refused.*commit\|def test_.*commit.*fail" tests/test_land.py | head -30
Exit: 0
Output:
    1403-def cmd_precheck(root: Path, ident: str) -> int:
    1404-    """Clear change `ident`'s acceptance checks before it reaches `stage: test` (308 R7): at
    1405-    `stage: build`, its decision in, with a `checks.md` and its accept record vouched. When every
    1406-    check passes `read_only_command()`, run them through `sdlc.py accept`, as `factory.py
    1407-    accept` does (`factory._accept_attempt()`), and record the `PASS` or `FAIL` attempt on
    1408-    `factory.accept_build()`, adding the run's `since` and `until` to `runs/ready-waits.jsonl`
    1409-    (`factory.READY_WAITS`, the `checks` cause close splits `ready_wait` by). Otherwise run
    1410-    nothing, and record a held attempt on the build as it stands, with why. The landing's checks
    1411-    cleared early, so it lives here, beside `_accept_state()`, which reads what it records. Never
    1412-    a landing step: no `runs/land-step.md`, no landing time. Exit 0 for any attempt recorded, 1
    1413-    for a refusal, nothing written."""
    1414-    folder, refusal = factory.find_change(root, ident)
    1415-    if refusal:
    1416-        return factory.emit({"refusals": [refusal]}, 1)
    1417-    out: dict = {"change": folder.name}
    1418-    meta = factory.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    1278:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    1315:    """275 R4, R5: the rerun after a failed commit (`_commit_failed()`) writes the trailer the
    2181:def test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
    2201:def test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:

### Call 10

Command:
    sed -n 1240,1340p tests/test_land.py; sed -n 2060,2230p tests/test_land.py
Exit: 0
Output:
        _hook(root, None)
        (folder / "checks.md").write_text(CHECKS.replace("true", "false"), encoding="utf-8")
        pre, _ = factory.landing._preflight(folder, tree)
        parts = factory.landing.land_parts(folder, pre, tree)
        assert parts["checks"] and not any(c["passed"] for c in parts["checks"]), parts["checks"]
        _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert batch["clear"] is False, batch
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "acceptance checks to run: 1" in out["refusals"][0], out
        assert "Sdlc-Landed" not in _git(tree, "log", "-1", "--format=%B")


    @needs_uv
    def test_an_unvouched_pass_is_not_passed(tmp_path, capsys) -> None:
        """308 D3, round 3: a `PASS` in a `build/land-accept.md` the script didn't write marks no
        check `passed`, so the batch keeps its checks signal and isn't `clear`."""
        root = _repo(tmp_path)
        tree, folder = _at_build(root, "forged")
        assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
        _staged(folder, "test")

### Call 11

Command:
    grep -n '"accept"' plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py | head; grep -n "^CHECKS\b\|^CHECKS =" -A10 tests/test_land.py | head -14; grep -n "def run_lock" -A22 plugins/factory/scripts/landing.py | grep -n "flock\|lockf\|msvcrt"
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:694:    if result["argv"][0] in ("gate", "accept") and not out.get("refusals"):
    plugins/factory/scripts/autopilot.py:1274:            result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)
    plugins/factory/scripts/landing.py:1358:    out = {"clear": False, "step": "accept", "why": "", "sha": sha, "approved": approved,
    plugins/factory/scripts/landing.py:1693:            out["before"].append("accept")
    plugins/factory/scripts/landing.py:1731:        if "accept" in ready_["before"]:
    plugins/factory/scripts/landing.py:2893:        if verdict["next"] == "accept":
    plugins/factory/scripts/landing.py:3211:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    plugins/factory/scripts/landing.py:3227:    "accept": (("accept", "{change}"),),
    plugins/factory/scripts/landing.py:3250:RUN_STOPS = ("accept", "stop", "reask")
    446:CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"
    447-
    448-
    449-def _folder(tree: Path) -> Path:
    450-    return tree / ".sdlc" / "work" / tree.name
    451-
    452-
    453-def _resnap(tree: Path) -> None:
    454-    """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
    455-    the ones the landing adds (246)."""
    456-    hashes = factory._tree_hashes(tree, "main")

### Call 12

Command:
    sed -n 95,112p plugins/factory/scripts/autopilot.py; sed -n 1255,1290p plugins/factory/scripts/autopilot.py; grep -n "def run_step" -A20 plugins/factory/scripts/autopilot.py | grep -n "env"
Exit: 0
Output:
            ):
                result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)
                results.append(result)
                if _failed(result) or (result["out"] or {}).get("verdict") not in (None, "PASS"):
                    held[name] = "its acceptance checks didn't pass"
        left = [n for n in names if n not in held]
        if not left:
            return {"held": held, "landed": [], "results": results, "kinds": kinds}
        ids = [n.split("-")[0] for n in left]
        check = run_step(main, ["land-check", *ids], main)
        results.append(check)
        out = check["out"] or {}
        for entry in out.get("excluded") or []:
            held[entry["change"]] = "land-check excludes it: " + "; ".join(entry.get("excluded") or [])
        batch = []
        for entry in out.get("batch") or []:
            pairs = list(zip(entry.get("signal_kinds") or [], entry.get("signals") or [], strict=False))
            kinds[entry["change"]] = pairs
    2:665-    """One command of `factory.py`, as a subprocess under the run's env: its `argv`, exit
    5:668-        [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd, env=_env(main),

### Call 13

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept 2>&1 | tail -15
Exit: 0
Output:
            before = _git(tree, "rev-parse", "HEAD")
            _hook(root, "hook says no")
            assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 1
            _hook(root, None)
            (folder / "checks.md").write_text(CHECKS.replace("true", "true || false"), encoding="utf-8")
    >       assert factory.landing._land_readiness(tree, folder, "person")["before"] == ["accept"]
    E       AssertionError: assert [] == ['accept']
    E
    E         Right contains one more item: 'accept'
    E         Use -v to get more diff

    tests/test_land.py:2237: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept
    1 failed in 3.27s

### Call 14

Command:
    grep -n "its acceptance checks haven't passed" -B3 -A2 plugins/factory/scripts/landing.py; grep -n "^SHIP_REFUSED" -B3 -A3 plugins/factory/scripts/landing.py; grep -rn "haven't passed on the change as it stands" plugins skills docs tests scripts | grep -v landing.py
Exit: 0
Output:
    1733-        # on the change as it stands.
    1734-        num = folder.name.split("-")[0]
    1735-        if "accept" in ready_["before"]:
    1736:            why = (f"its acceptance checks haven't passed on the change as it stands: run "
    1737-                   f"factory.py accept {num}")  # fmt: skip
    1738-            return factory.emit({**out, "refusals": [why]}, 1)
    --
    1776-        # checks must have passed on it as it stands, an edit since included (316).
    1777-        if "accept" in ready_["before"]:
    1778-            num = folder.name.split("-")[0]
    1779:            why = (f"its acceptance checks haven't passed on the change as it stands: run "
    1780-                   f"factory.py accept {num}")  # fmt: skip
    1781-            return factory.emit({**out, "refusals": [why]}, 1)
    54-
    55-
    56-# What the board shows for a stop `sdlc.py ship` caused, whose own words are its stderr.
    57:SHIP_REFUSED = "sdlc.py ship refused to ship it: run /sdlc:ship {id} by hand to see why"
    58-# What `sdlc.py new` writes under `.sdlc/` beside a change's folder: `sdlc.py`'s `STATE_FILES`,
    59-# pinned by a test. A change's own, never an untracked file the landing has to place (246).
    60-STATE_FILES = ("last-id",)

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    old1 = '''        if "accept" in ready_["before"]:
                why = (f"its acceptance checks haven't passed on the change as it stands: run "
                       f"factory.py accept {num}")  # fmt: skip
                return factory.emit({**out, "refusals": [why]}, 1)'''
    new1 = '''        if "accept" in ready_["before"]:
                return factory.emit({**out, "refusals": [ACCEPT_FIRST.format(id=num)]}, 1)'''
    old2 = '''        if "accept" in ready_["before"]:
                num = folder.name.split("-")[0]
                why = (f"its acceptance checks haven't passed on the change as it stands: run "
                       f"factory.py accept {num}")  # fmt: skip
                return factory.emit({**out, "refusals": [why]}, 1)'''
    new2 = '''        if "accept" in ready_["before"]:
                refusal = ACCEPT_FIRST.format(id=folder.name.split("-")[0])
                return factory.emit({**out, "refusals": [refusal]}, 1)'''
    old3 = '''SHIP_REFUSED = "sdlc.py ship refused to ship it: run /sdlc:ship {id} by hand to see why"
    '''
    new3 = old3 + '''# Why `land` refuses a change whose acceptance checks haven't passed on it as it stands: at
    # `stage: test`, and on the rerun after a refused commit (316).
    ACCEPT_FIRST = (
        "its acceptance checks haven't passed on the change as it stands: run factory.py accept {id}"
    )
    '''
    for o, n in ((old1, new1), (old2, new2), (old3, new3)):
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 4.14s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_land.py::test_only_a_persons_accept_is_a_stop 2>&1 | grep -E "Error|passed|failed" | tail -5
Exit: 0
Output:
    E       AttributeError: module 'factory_landing' has no attribute 'TRAIN_BY'
    tests/test_land.py:2120: AttributeError
    1 failed in 18.75s

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old1 = '''PRECHECK_BY = "By: precheck"
    '''
    new1 = '''PRECHECK_BY = "By: precheck"
    # The lines an attempt `accept` ran unasked carries there, for the same count (316): the train
    # loop's, on a change as stacked (`landing.RUN_STEPS`), and autopilot's, before its train
    # (`autopilot.land_batch()`). A person's run, at the landing or behind a train's `accept` stop,
    # carries no `By:` line, and is the only stop counted.
    TRAIN_BY = "By: train"
    AUTOPILOT_BY = "By: autopilot"
    '''
    old2 = '''    build = accept_build(root, folder)
        _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
        out, why = _accept_attempt(root, folder, build)
    '''
    new2 = '''    build = accept_build(root, folder)
        _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
        out, why = _accept_attempt(root, folder, build, _accept_by())
    '''
    old3 = '''@command(
        "accept",
        "run a change's acceptance checks through sdlc.py accept; never pre-approved",
    '''
    new3 = '''def _accept_by() -> str | None:
        """The `By:` line for an attempt `cmd_accept()` records: `TRAIN_BY` for a `train --run`
        child, `AUTOPILOT_BY` for an `autopilot --run` child (each told by its loop's marker,
        `loop_marker()`), else None, a person's run."""
        if loop_marker(landing.TRAIN_RUN_ENV):
            return TRAIN_BY
        if loop_marker(AUTOPILOT_RUN_ENV):
            return AUTOPILOT_BY
        return None


    ''' + old3
    for o, n in ((old1, new1), (old2, new2), (old3, new3)):
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)
    EOF
    grep -n "attempt the landing ran\|Before$" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
    8516:    changed ones both the read-only list and the approver cleared. Before

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old1 = '''    changed ones both the read-only list and the approver cleared. Before
        the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
        after, `recheck`, its own step after the gate."""'''
    new1 = '''    changed ones both the read-only list and the approver cleared; and autopilot before its
        train. A loop's attempt carries its `By:` line (`_accept_by()`), so only a person's is counted
        as a stop. Before
        the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
        after, `recheck`, its own step after the gate."""'''
    old2 = "its `Build:`, `by` (`PRECHECK_BY` for `precheck`'s) when given, and"
    new2 = "its `Build:`, `by` (`PRECHECK_BY`, `TRAIN_BY` or `AUTOPILOT_BY`) when given, and"
    for o, n in ((old1, new1), (old2, new2)):
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)

    p = Path("scripts/factory_records.py")
    t = p.read_text()
    old1 = '''PRECHECK_BY = "By: precheck"
    '''
    new1 = '''PRECHECK_BY = "By: precheck"
    # The lines of an attempt a loop's `accept` ran unasked (316): the train loop's and autopilot's.
    TRAIN_BY = "By: train"
    AUTOPILOT_BY = "By: autopilot"
    '''
    old2 = '''    """How many attempts in `LAND_ACCEPT`'s `text` the landing ran, each a stop for the person:
        every `## Attempt` section but those carrying `PRECHECK_BY` (308), which the build's `precheck`
        ran, or held, with no one asked. The output under an attempt is indented, so a line of it never
        reads as the marker."""
        sections = re.split(r"(?m)^## Attempt ", text)[1:]
        return sum(1 for s in sections if PRECHECK_BY not in s.splitlines())'''
    new2 = '''    """How many attempts in `LAND_ACCEPT`'s `text` a person ran, each a stop for the person:
        every `## Attempt` section but those carrying `PRECHECK_BY` (308), which the build's `precheck`
        ran, or held, with no one asked, and `TRAIN_BY` or `AUTOPILOT_BY` (316), which a loop ran
        unasked. The output under an attempt is indented, so a line of it never reads as a marker."""
        unasked = {PRECHECK_BY, TRAIN_BY, AUTOPILOT_BY}
        sections = re.split(r"(?m)^## Attempt ", text)[1:]
        return sum(1 for s in sections if not unasked & set(s.splitlines()))'''
    for o, n in ((old1, new1), (old2, new2)):
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)
    EOF
    sed -n 1125,1135p scripts/factory_records.py; sed -n 945,955p tests/test_modules.py; sed -n 1278,1292p tests/test_modules.py
Exit: 0
Output:
    }  # fmt: skip

    # R3: the names the copies had before, in `sdlc.py`, `closing.py` and `board.py`.
    OLD_NAMES = {
        *(f"FACTORY_{n}" for n in (

    def test_the_ready_wait_records_names_stay_pinned() -> None:
        """308 R4: the train log's and `precheck`'s rows' names are among those
        `test_every_shared_name_is_the_factorys` compares, so core reads them under the factory's
        names and values."""
        records = _load("factory_records_wait_pins", RECORDS_PY)
        factory = _load("factory_wait_pins_theirs", FACTORY_PY)
        for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY"):
            assert _shape(getattr(records, name)) == _shape(getattr(factory, name)), name


    # Decisions as an approver writes them: one with the section, one without, and one where the
    # section is followed by another `## ` heading.
    DECISIONS = [
        "DECISION: ESCALATE\n\n- ESCALATED: gate: R7 is untestable\n\n## Reconsider the approach\n\n"

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    t = p.read_text()
    old1 = '''    "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
    }  # fmt: skip'''
    new1 = '''    "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
        # 316: the lines of an accept attempt a loop ran unasked, which no stop counts.
        "TRAIN_BY", "AUTOPILOT_BY",
    }  # fmt: skip'''
    old2 = '''    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY"):'''
    new2 = '''    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY", "TRAIN_BY", "AUTOPILOT_BY"):'''
    for o, n in ((old1, new1), (old2, new2)):
        assert t.count(o) == 1, o
        t = t.replace(o, n)
    p.write_text(t)
    p = Path("scripts/factory_records.py")
    t = p.read_text()
    o = "attempts in `LAND_ACCEPT` (`landing_accepts()`, never `precheck`'s); `resolves`, the"
    n = "attempts in `LAND_ACCEPT` a person ran (`landing_accepts()`); `resolves`, the"
    assert t.count(o) == 1; p.write_text(t.replace(o, n))
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    o = """`per_change` and the changes with any; `accept_stops`, the landing's attempts in
    `build/land-accept.md`, each a stop for the person, with `per_change` and the changes with any (an
    attempt the build's `precheck` ran or held, marked `By: precheck`, asked no one and isn't counted);
    and
    `conflicts`"""
    n = """`per_change` and the changes with any; `accept_stops`, the attempts in `build/land-accept.md` a
    person ran (at the landing's Step 3, or behind a train's `accept` stop), each a stop for the
    person, with `per_change` and the changes with any (an attempt run unasked isn't counted: the
    build's `precheck`'s, run or held, marked `By: precheck`; the train loop's, on a change as stacked,
    `By: train`; autopilot's, before its train, `By: autopilot`); and `conflicts`"""
    assert t.count(o) == 1; p.write_text(t.replace(o, n))
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop tests/test_modules.py::test_the_ready_wait_records_names_stay_pinned tests/test_modules.py::test_every_shared_name_is_the_factorys 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .....                                                                    [100%]
    5 passed in 3.39s

### Call 20

Command:
    ls tests | grep -iE "train|autopilot|land|retro|modules|records"
Exit: 0
Output:
    test_autopilot.py
    test_land.py
    test_modules.py
    test_records_ledger.py
    test_register_lands.py
    test_retro_hosts.py
    test_retro.py
    test_train.py
    train_driver.py

### Call 21

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_modules.py tests/test_retro.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 22%]
    ......................s................................................. [ 30%]
    ........................................................................ [ 38%]
    ........................................................................ [ 45%]
    ........................................................................ [ 53%]
    ........................................................................ [ 61%]
    ........................................................................ [ 68%]
    ........................................................................ [ 76%]
    ........................................................................ [ 83%]
    ........................................................................ [ 91%]
    ........................................................................ [ 99%]
    ........                                                                 [100%]
    943 passed, 1 skipped in 457.50s (0:07:37)

### Call 22

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py tests/test_land.py tests/test_modules.py
Exit: 1
Output:
    1701 |               out["before"].append("accept")
    1702 |       if meta.get("stage") == "test":
         |
    help: Combine `if` statements using `and`

    SIM102 Use a single `if` statement instead of nested `if` statements
        --> plugins/factory/scripts/landing.py:1702:5
         |
    1700 |           if (pre.get("checks") or {}).get("checks") and _accept_state(root, folder) != "PASS":
    1701 |               out["before"].append("accept")
    1702 | /     if meta.get("stage") == "test":
    1703 | |         if _cases_due(pre) and not _note_says(folder, factory.CASES_RE):
         | |________________________________________________________________________^
    1704 |               out["before"].append("cases")
    1705 |       return out
         |
    help: Combine `if` statements using `and`

    Found 4 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    o = '''    if meta.get("stage") == "test":
            if impact is None:
                return {**out, "refusal": "no impact to set: decision.md has no - IMPACT:"}
        # A change shipped whose commit was refused is still uncommitted: its checks must have passed
        # on it as it stands before the rerun commits, as at `stage: test` (316).
        if meta.get("stage") == "test" or factory._commit_failed(root, folder):
            if (pre.get("checks") or {}).get("checks") and _accept_state(root, folder) != "PASS":
                out["before"].append("accept")
        if meta.get("stage") == "test":
            if _cases_due(pre) and not _note_says(folder, factory.CASES_RE):
                out["before"].append("cases")
        return out'''
    n = '''    at_test = meta.get("stage") == "test"
        if at_test and impact is None:
            return {**out, "refusal": "no impact to set: decision.md has no - IMPACT:"}
        # A change shipped whose commit was refused is still uncommitted: its checks must have passed
        # on it as it stands before the rerun commits, as at `stage: test` (316).
        uncommitted = at_test or factory._commit_failed(root, folder)
        checks = (pre.get("checks") or {}).get("checks")
        if uncommitted and checks and _accept_state(root, folder) != "PASS":
            out["before"].append("accept")
        if at_test and _cases_due(pre) and not _note_says(folder, factory.CASES_RE):
            out["before"].append("cases")
        return out'''
    assert t.count(o) == 1; p.write_text(t.replace(o, n))
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    o = '''    takes for a verdict), its `Build:`, `by` (`PRECHECK_BY`, `TRAIN_BY` or `AUTOPILOT_BY`) when given, and
        `lines`.'''
    n = '''    takes for a verdict), its `Build:`, `by` (`PRECHECK_BY`, `TRAIN_BY` or `AUTOPILOT_BY`) when
        given, and `lines`.'''
    assert t.count(o) == 1; p.write_text(t.replace(o, n))
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py tests/test_land.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    5 files already formatted
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 24

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 48%]
    ........................................................................ [ 73%]
    ........................................................................ [ 97%]
    .......                                                                  [100%]
    295 passed in 275.86s (0:04:35)

### Call 25

Command:
    grep -rn "By: precheck\|accept stop" --include=*.md . | grep -v "^./.sdlc/work/\|worktrees" | head
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 26

Command:
    git grep -n "By: precheck\|accept stop" -- '*.md' ':!.sdlc/work'
Exit: 0
Output:
    .sdlc/retros/2026-11-20.md:70:- Evidence: The median factory lead time is 166 min (n 33): 51 min for tier 1 (n 14) and 173 min for tier 2 (n 19). Of that lead time, queued is 0.25, ready_wait 0.22, agents 0.21, landing 0.18 and idle 0.14 (n
    .sdlc/retros/2026-11-22.md:67:### Speed: Most of a change's time is spent waiting, not working: queued, ready-wait and idle together are 81% of lead time, and agents only 12%. The biggest lever you can act on is the ready-wait, which looks
    .sdlc/retros/2026-11-22.md:72:- Recommendation: Queued is the largest share (0.34), but with a median WIP of 5 it mostly shows that intents are opened in batches ahead of their build. So the lever to work on is ready_wait (0.26). Find out w
    .sdlc/retros/2026-12-07.md:71:- Evidence: Before reading any trend, note that Claude Code moved (2.1.311 on 34 changes last window, to 2.1.323–2.1.332 on 51 this window) and the plugin moved (1.10.0/1.11.0 to 1.12.0, n 51), so the trend can
    docs/REFERENCE.md:1671:build's `precheck`'s, run or held, marked `By: precheck`; the train loop's, on a change as stacked,
    docs/RETRO-SCORECARD.md:157:  landing's events: `pipeline.landing`'s gates, ejections, bisections, base moves, accept stops

## Run 2

Session: 32cfebf5-2241-4886-a4f3-f23038705cc0
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop tests/test_modules.py::test_the_ready_wait_records_names_stay_pinned tests/test_modules.py::test_every_shared_name_is_the_factorys
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed in 31.71s

### Call 2

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py tests/test_land.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    5 files already formatted

## Run 3

Session: 32cfebf5-2241-4886-a4f3-f23038705cc0
Task: fix

### Call 1

Command:
    cat .sdlc/work/316-accept-stops-counted-right/build/round-1.gate.md
Exit: 0
Output:
                    called = {
                        node.func.id
                        for node in ast.walk(adapter)
                        if isinstance(node, ast.Call)
                        and isinstance(node.func, ast.Name)
                        and node.func.id.startswith("cmd_")
                        and node.func.id in defined
                    }
                    if len(called) == 1:
                        (handler,) = called
                        if after.get(handler) != adapter.name:
                            misplaced.append((name, handler, after.get(handler)))
        >       assert not misplaced, f"{path.name}: adapters not beside their handler: {misplaced}"
        E       AssertionError: factory.py: adapters not beside their handler: [('accept', 'cmd_accept', '_accept_by')]
        E       assert not [('accept', 'cmd_accept', '_accept_by')]

        tests/test_registry.py:112: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[factory]
        1 failed, 5191 passed, 30 skipped in 362.26s (0:06:02)

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    fn = '''def _accept_by() -> str | None:
        """The `By:` line for an attempt `cmd_accept()` records: `TRAIN_BY` for a `train --run`
        child, `AUTOPILOT_BY` for an `autopilot --run` child (each told by its loop's marker,
        `loop_marker()`), else None, a person's run."""
        if loop_marker(landing.TRAIN_RUN_ENV):
            return TRAIN_BY
        if loop_marker(AUTOPILOT_RUN_ENV):
            return AUTOPILOT_BY
        return None


    '''
    assert t.count(fn) == 1
    t = t.replace(fn, "")
    anchor = "def cmd_accept(root: Path, ident: str) -> int:\n"
    assert t.count(anchor) == 1
    t = t.replace(anchor, fn + anchor)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    uv run --group dev pytest -q tests/test_registry.py tests/test_land.py::test_only_a_persons_accept_is_a_stop
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..................                                                       [100%]
    18 passed in 58.32s

### Call 4

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

