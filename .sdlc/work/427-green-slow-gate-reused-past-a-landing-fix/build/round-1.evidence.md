# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 030125e0-4ad6-43cd-be4f-5732a141248c
Task: build

### Call 1

Command:
    ls .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix && cat .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Constraints

    - A reuse never covers a commit whose difference from the green one it can't name: when the script
      can't tell what changed (a rewritten history, a missing record), it runs the build.

    ## Open questions

    - None.

    ## Approach

    In `_train_build()`, when no PASS covers the tip, look for a PASS on an earlier stacked commit of
    the same train whose base and change list match, and diff that commit against the tip; if every
    changed path misses `build_when` and the sensitive list, append a reused attempt to the tip's build
    record (pointing at the green one) through the same vouched writer, and return None. Test it with
    the train harness `tests/test_train.py` already uses.
    ?? .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/
    3ad16418 Retire 2026-12-10-6
    3cc8fadf Retire 2026-11-10-2
    2f1c57e7 Retire 2026-10-26-13

### Call 2

Command:
    ls .sdlc/work/427-*/runs; grep -n "def build_due\|def _train_build\|def build_when\|build_when\|_train_build(" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    builder.sessions
    machine-use.jsonl
    plugins/factory/scripts/landing.py:3606:    gate = _train_gate(main, cfg, state, trees) or _train_build(main, state, trees)
    plugins/factory/scripts/landing.py:3717:def build_due(tree: Path, base: str) -> bool:
    plugins/factory/scripts/landing.py:3720:    `build_when` is unset, matches a path the change touches (`_changed_paths()`, by `re.search`),
    plugins/factory/scripts/landing.py:3725:    when = factory._base_command(tree, base, "build_when")
    plugins/factory/scripts/landing.py:3738:def _train_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
    plugins/factory/scripts/factory.py:1497:    """`[commands] <key>` as the base branch holds it (`check`, `build`, `build_when`), never this
    plugins/factory/scripts/factory.py:6924:    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,

### Call 3

Command:
    sed -n 3540,3830p plugins/factory/scripts/landing.py
Exit: 0
Output:
            tree = trees[name]
            folder = tree / factory.work_rel(tree) / name
            path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
            if path.is_file() and not factory.vouched(tree, folder, path):
                forged.append(f"{name}/{path.relative_to(folder).as_posix()}")
                continue
            record = factory.read_gate_file(path)
            if record is None:
                continue
            stacked = state["changes"][name].get("stacked") or ""
            for i, attempt in enumerate(record["attempts"], 1):
                if not attempt["build"] or not stacked.startswith(attempt["build"]):
                    continue
                if (name, stacked, i) in seen:
                    continue
                seen.add((name, stacked, i))
                state["gates"].append({
                    "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
                    "exit": attempt["exit"], "prefix": train_live(state).index(name) + 1,
                    "file": f"{name}/{path.relative_to(folder).as_posix()}",

### Call 4

Command:
    sed -n 6880,7080p plugins/factory/scripts/factory.py
Exit: 0
Output:
    @command(
        "urgent",
        "put a change's gates ahead of the other build rounds' in the gate queue: the person's call",
        arg("id"),
        arg("--clear", action="store_true", help="take the mark away"),
    )
    def cli_urgent(root: Path, args) -> int:
        return cmd_urgent(root, args.id, args.clear)


    # `sdlc.py`'s scaffold rule, copied (never imported) and pinned by `tests/test_factory_agent.py`:
    # a file with this many lines opening a `<…>` prompt is still the template it was scaffolded from.
    PROMPT_RE = re.compile(r"^<[^>]", re.M)
    UNFILLED_THRESHOLD = 2


    def _scaffold(text: str) -> bool:
        """Whether `text` is still a scaffold, as `sdlc.py`'s `is_unfilled()` reads one."""
        return len(PROMPT_RE.findall(text)) >= UNFILLED_THRESHOLD

### Call 5

Command:
    grep -n "def _gate_step\|def read_gate_file\|def land_build_path\|def land_gate_path\|def land_round\|def _vouch\b\|def _vouch(\|def vouched\|def _changed_paths\|def _sensitive\|def risk_paths\|def _base_command" plugins/factory/scripts/factory.py; grep -n '"builds"\|\["builds"\]\|def _is_ancestor\|def _tree_changed\|def _fresh_round\|def train_onto\|def _stacked\|def write_train\|def _fix_of\|state = {' plugins/factory/scripts/landing.py
Exit: 0
Output:
    4588:def land_gate_path(folder: Path, n: int) -> Path:
    4594:def land_build_path(folder: Path, n: int) -> Path:
    4606:def read_gate_file(path: Path) -> dict | None:
    4681:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    4710:def vouched(root: Path, folder: Path, path: Path) -> bool:
    4721:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    6786:def _gate_step(root: Path, ident: str, land: bool, build: bool) -> int:
    10571:def land_round(folder: Path) -> int:
    1913:def _fresh_round(folder: Path, mine: dict) -> None:
    2833:    state = {f".sdlc/{name}" for name in STATE_FILES}
    2902:def _fix_of(state: dict, name: str) -> dict | None:
    2964:def write_train(root: Path, state: dict | None) -> None:
    2990:def train_onto(state: dict, name: str) -> str | None:
    2999:def _stacked(state: dict, name: str) -> bool:
    3078:def _stacked_now(root: Path, folder: Path, state: dict, mine: dict) -> None:
    3085:def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    3092:def _tree_changed(root: Path, a: str, b: str, name: str | None = None) -> bool:
    3334:    state = {
    3755:    builds = state["builds"]
    3779:    builds = state.setdefault("builds", [])

### Call 6

Command:
    sed -n 1480,1570p plugins/factory/scripts/factory.py; sed -n 4580,4730p plugins/factory/scripts/factory.py; sed -n 6786,6880p plugins/factory/scripts/factory.py; sed -n 10571,10590p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def land_round(folder: Path) -> int:
        """The landing review round under way: `reviews/land-<n>/`, the highest, 0 before any."""
        found = [p.name[5:] for p in (folder / "reviews").glob("land-*") if p.is_dir()]
        return max((int(n) for n in found if n.isdigit()), default=0)


    LAND_MOVES = Path("runs") / "land-moves"


    def _record_move(root: Path, folder: Path, cfg: dict) -> str | None:
        """One more move of the base branch, the tip it saw, a line of `runs/land-moves`; or why not:
        the base branch's `[land] moves` already followed."""
        path = folder / LAND_MOVES
        seen = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        base = _base(root) or "the base branch"
        if len(seen) >= cfg["land"]["moves"]:
            num = folder.name.split("-")[0]
            return (
                f"{base} moved {cfg['land']['moves']} times while {folder.name} landed: run "
                f"/sdlc-factory:land again, or /sdlc:close {num} by hand once /sdlc:ship {num} has "

### Call 7

Command:
    grep -n "def landed_build" -A25 plugins/factory/scripts/factory.py; sed -n 2895,3110p plugins/factory/scripts/landing.py; sed -n 3300,3380p plugins/factory/scripts/landing.py; sed -n 1905,1935p plugins/factory/scripts/landing.py
Exit: 0
Output:
        after an ejection would otherwise be judged by that landing's replies. A stack that moves a
        change opens its round itself."""
        if (n := factory.land_round(folder)) and n == mine.get("rounds_before"):
            (folder / "reviews" / f"land-{n + 1}").mkdir(parents=True, exist_ok=True)


    def filed_nit(text: str, change: str, nit: dict) -> bool:
        """Whether the register `text` already holds `nit` for `change`: a `[nit]` entry whose
        `Raised by:` names the change and whose body holds the nit's text. Never by title alone."""
        entry, fenced = None, False
        for line in [*text.splitlines(), "## end"]:
            if factory.FENCE_RE.match(line):
                fenced = not fenced
            if fenced or not line.startswith("## "):
                if entry is not None:
                    entry.append(line)
                continue
            if entry is not None:
                body = "\n".join(entry)
                raised = re.search(rf"^Raised by: {re.escape(change)}\b", body, re.M)

### Call 8

Command:
    grep -n "def land_verdict" -A60 plugins/factory/scripts/landing.py | grep -n '"next"' ; grep -n "_train_build\|builds" tests/*.py | head -40
Exit: 0
Output:
    tests/test_factory_depth.py:415:        f"Run the factory on {NAME}: the builder plans and builds it, with no gate configured, "
    tests/test_factory_depth.py:427:        f"Run the factory on {NAME}: the builder plans and builds it, the base branch's gate "
    tests/test_factory_depth.py:460:        f"Write this spec and run the factory on {NAME}: the builder plans and builds it, with no "
    tests/test_factory_depth.py:471:        f"Send {NAME} back to the factory: decision.md kept as decision-1.md, the builder rebuilds "
    tests/test_factory_depth.py:485:        "rewrites plan.md against it and builds round 2, with no gate configured, code, security, "
    tests/test_factory_depth.py:562:        lines[-1] == "Restart: decision.md kept as decision-1.md; the builder rebuilds from round 4"
    tests/test_factory_docs.py:4:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    tests/test_factory_eval.py:4:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    tests/test_factory_gate.py:4:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    tests/test_factory_loop.py:4:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    tests/test_factory_park.py:5:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo on
    tests/test_factory_seed.py:6:copies of `seed`'s refusals, pinned to its own (284, 306). A test that opens a seed builds a
    tests/test_factory_seed.py:515:        "run already spent), and run the factory on it: the builder plans and builds it, the "
    tests/test_factory_seed.py:525:        .split("plans and builds it", 1)[1]
    tests/test_factory_ui.py:3:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    tests/test_factory_ui.py:304:# A dev server that builds its data inside the fixture copy and refuses a copy that already holds
    tests/test_holding.py:5:Each test builds a scratch host on `main`, the change under test in a worktree of its own, and
    tests/test_holding.py:246:        "008-reopen-drafts: the builder plans and builds it"
    tests/test_land.py:4:Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does, so
    tests/test_land.py:1753:def test_land_commits_the_builds_new_file_and_refuses_a_stray(tmp_path, capsys, monkeypatch):

### Call 9

Command:
    grep -rln "build_when\|--build\|land_build_path" tests/ ; grep -n "build_when\|land_build_path\|\"build\"" tests/test_train*.py | head -40
Exit: 0
Output:
    1210:    assert not (folder / "build" / f"land-{n}.md").exists(), "no resolver's report"
    1327:    assert target == folder / "build" / "land-1.md" and append is False
    2256:    reply = folder / "build" / f"land-{out['round']}.md"
    2310:    assert {"commit", "stack", "gate", "build", "review", "close", "fix", "done"} <= emitted
    2347:    "record, n", [("gate", 2), ("build", 2), ("gate", 1)], ids=["gate", "build", "gate-of-one"]
    2353:    build = '\nbuild = "true"\n' if record == "build" else ""
    2359:        _git(root, "commit", "-qam", "build")
    2363:    want = "build" if build else "gate"
    2368:    path = _folder(tip) / "build" / f"land-1.{record}.md"
    2648:    assert not (_folder(tree) / "build" / "land-accept.md").exists(), "accept never ran"
    3767:    record = (_folder(trees[1]) / "build" / "land-accept.md").read_text(encoding="utf-8")
    3788:    record = (_folder(trees[1]) / "build" / "land-accept.md").read_text(encoding="utf-8")
    4052:    """A scratch host whose base branch names `check`, and `build` and `build_when` when given,
    4059:        lines.append(f"build_when = {json.dumps(when)}\n")
    4084:    path = factory.land_build_path(_folder(tree), 1)
    4104:    assert not list((_folder(tree) / "build").glob("land-*")), "no record on a refusal"
    4121:    """185 R12: a change calls for the build when the base branch sets it and `build_when` is
    4159:    assert not (_folder(trees[0]) / "build" / "land-1.build.md").exists()
    4297:    released = [{"change": "003-held", "approves": "build", "starts": True, "why": []},
    4961:    assert (folder / "build" / "land-1.ask.md").is_file(), "the run records came back"

### Call 10

Command:
    sed -n 4040,4260p tests/test_train.py
Exit: 0
Output:
        assert f"{tree.name}/build/land-1.gate.md" in ejected["reason"], ejected
        assert "exit 1" in ejected["reason"], ejected
        assert _git(root, "rev-parse", "main") == base, "the base branch never moved"
        assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
        assert out["undos"] == [{"change": tree.name, "undo": None}], out["undos"]
        assert _git(tree, "status", "--porcelain") == "", "its records are in its commit"
        assert _git(tree, "rev-parse", "HEAD^") == base, "still its landing commit, on its old base"
        assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
        rel = f".sdlc/work/{tree.name}"
        assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")
        rows = [
            json.loads(x) for x in _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl").splitlines()
        ]
        assert [r["cause"] for r in rows] == ["gate"], rows


    @needs_uv
    def test_a_green_train_of_one_records_its_tip_gate(tmp_path, capsys, monkeypatch) -> None:
        """217 R3: a one-change `train --run` on a base whose check passes ends `done` with one gate,
        `ungated` null, and the change's own commit holds `build/land-1.gate.md` (PASS) and a

### Call 11

Command:
    grep -n "^def test_.*fix\|^def _.*fix\|--fix\|fix=" tests/test_train.py | head -40
Exit: 0
Output:
    3992:        capsys, factory.landing.cmd_train, root, begin=["1"], by="person", fix=["1=R1"]
    4808:def test_a_kept_change_lands_through_a_fix_at_its_next_landing(tmp_path, capsys) -> None:
    4840:        capsys, factory.landing.cmd_train, root, begin=["2"], by="person", fix=["2=R1"]
    4843:    readings = drive_train(factory, root, capsys, fix=fix)
    4926:def _fixing(tree: Path) -> None:
    4932:def _fix_made_then_ejected(tmp_path: Path, capsys) -> tuple[Path, Path]:
    4943:                     fix=["1=R1"])  # fmt: skip
    4946:    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate, fix=_fixing)
    4953:def test_a_put_back_takes_a_landing_fixs_documents_with_its_code(tmp_path, capsys) -> None:
    4965:def _fix_begun(tmp_path: Path, capsys) -> tuple[Path, Path]:
    4976:                     fix=["1=R1"])  # fmt: skip
    4984:def test_a_put_back_carries_its_fix(tmp_path, capsys, how, made) -> None:
    4991:    drive_train(factory, root, capsys, fix=_fixing, until=lambda r: r.get("next") == stop_at)
    5019:def test_train_begin_stores_a_carried_fix_and_a_given_fix_replaces_it(tmp_path, capsys) -> None:
    5021:    asked; a `--fix` naming that change replaces it with the person's new line."""
    5032:                     fix=["1=R2"])  # fmt: skip
    5040:def test_train_begin_refuses_a_carried_fix_not_by_person(tmp_path, capsys, monkeypatch, by):
    5054:def test_an_ejected_fix_is_made_again_at_the_next_landing(tmp_path, capsys, monkeypatch) -> None:
    5056:    at the next landing the person begins with no `--fix`: the builder is asked it again, and the
    5087:def test_a_carried_fix_already_made_is_done_with(tmp_path, capsys, monkeypatch) -> None:

### Call 12

Command:
    grep -n "def land_verdict" plugins/factory/scripts/*.py; grep -n "def drive_train" -A80 tests/factory_helpers.py | head -130
Exit: 0
Output:
    plugins/factory/scripts/landing.py:4820:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:

### Call 13

Command:
    grep -rn "def drive_train" tests/; sed -n 4820,4900p plugins/factory/scripts/landing.py
Exit: 0
Output:
        # An agent's edit of the person's ledger or the spec, in a build or a landing session (276).
        problems += factory.edit_problems(root, folder)
        # A note of unrun replies the script didn't write is a stop, never read as none (419 R9).
        if forged:
            problems.append(forged)
        # The rebased change is gated by the script before any reviewer reads it, as each build was.
        # Red is a stop, never a fix: the landing has no builder round, so the person ships it.
        gate = _land_gate_state(root, folder, n, settled)
        if gate and gate["current"] == "FAIL":
            problems.append(
                f"the gate failed on the change as rebased (exit {gate['exit']}), in "
                f"build/land-{n}.gate.md: ship it by hand"
            )
        # So are its acceptance checks, on its commit as rebased, after the gate and before review.
        has_checks = (folder / "checks.md").is_file()
        accept = _accept_state(root, folder, settled) if has_checks else "PASS"
        if accept == "FAIL":
            problems.append(
                f"its acceptance checks failed on the change as rebased, in "
                f"{factory.accept_path(folder).relative_to(folder).as_posix()}: ship it by hand"

### Call 14

Command:
    sed -n 4900,4990p plugins/factory/scripts/landing.py; sed -n 1,200p tests/train_driver.py
Exit: 0
Output:
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                        _recorded(reply)
                    with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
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
                    with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n} reask\n")
            elif nxt == "fix":
                assert fix is not None, out
                if not out["asked"]:
                    code, done = _run(
                        capsys, factory.landing.cmd_land_fix, tree, num, out["ask"], False

### Call 15

Command:
    grep -n "def _landing_commit" -A25 plugins/factory/scripts/landing.py; grep -n "def _train_stop\|stop:\|if stop" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    3172-
    3173-
    3174-def _put_back(tree: Path, folder: Path, mine: dict) -> tuple[str | None, str | None]:
    3175-    """A change's branch back at its pre-train commit (`_back_to()`: before `train --begin` moved
    3176-    it, 422), `git reset --keep`, its records from the
    3177-    train's attempt (the gate files, its landing round, its steps) checked out into its folder
    3178-    for the caller to record over and amend in: the undo, and why it couldn't. Its own documents
    3179-    (`FIX_DOCS`) go back to that commit's, or away where it has none, so a landing fix's
    3180-    edit to them goes with the fix's code (400 R1): between the two commits nothing else writes
    3181-    them."""
    3182-    if factory._rebasing(tree):
    2444:    landed and the new tip it expects. Outside a train a base that moved is a stop: the train is
    3214:    stop: bool = False,
    3253:    stop: bool = False,
    3274:        if eject or stop:
    3279:    if stop:
    3934:def _train_stop(main: Path, state: dict) -> int:
    4149:    step that is the person's (R4), the stop: `next`, `change`, `cause`, `reason`, `way_on`."""
    4251:    if stopped is None:
    4347:        if stopped is not None:

### Call 16

Command:
    sed -n 3934,3990p plugins/factory/scripts/landing.py; sed -n 3182,3212p plugins/factory/scripts/landing.py
Exit: 0
Output:
        rel = folder.relative_to(tree).as_posix()
        factory._git(tree, "checkout", "-q", kept, "--", rel)
        for doc in FIX_DOCS:
            path = f"{rel}/{doc}"
            if factory._git(tree, "cat-file", "-e", f"{back}:{path}") is not None:
                factory._git(tree, "checkout", "-q", back, "--", path)
            elif (folder / doc).exists():
                factory._git(tree, "rm", "-q", "-f", "--", path)
        marker = folder / "runs" / "land-resolved"
        if marker.is_file():
            first = marker.read_text(encoding="utf-8").splitlines()[:1]
            if first == [f"land-{factory.land_round(folder)}"]:
                marker.unlink()  # the resolution it names went with the stacked commit
        return f"git reset --keep {kept}", None


    def cmd_train(
        root: Path,
        begin: list[str] | None = None,
        by: str | None = None,

### Call 17

Command:
    sed -n 3440,3540p plugins/factory/scripts/landing.py; grep -n 'f"train: \|"train: ' plugins/factory/scripts/landing.py | head
Exit: 0
Output:
            out.update(next=step, change=name, worktree=str(tree) if tree else None, **more)
            out["changes"] = {
                n: {k: c.get(k) for k in ("pre", "on", "stacked", "landed", "ejected", "failed")}
                for n, c in state["changes"].items()
            }
            write_train(main, None if step == "done" else state)
            return factory.emit(out)

        def stopping(why: str) -> int:
            state["stop_reason"] = why
            out["problems"].append(why)
            return done("stop", reason=why)

        def ejecting(name: str, why: str, cause: str) -> int:
            """The change at fault, and why (R16): `gate`, the first red prefix's last change;
            `review`, a landing round that stops; `refusal`, a landing command's own."""
    4259:    print(f"train: stopped at {stopped['next']}: {stopped['reason']}", file=sys.stderr, flush=True)
    4281:            print(f"train: {' '.join(argv)} met git's lock: trying again", file=sys.stderr,
    4345:        print(f"train: {nxt} {name or ''}".rstrip(), file=sys.stderr, flush=True)
    4383:                    print(f"train: ejected {name} ({reading.get('cause')}): undo with "

### Call 18

Command:
    sed -n 4320,4350p plugins/factory/scripts/landing.py; grep -n "land_build_path\|\.build\.md" plugins/factory/scripts/*.py scripts/*.py | grep -v "^.*#" | head -30; grep -n "Seconds: \|SECONDS_RE\|\"Seconds\"" plugins/factory/scripts/*.py scripts/*.py | head
Exit: 0
Output:
                })  # fmt: skip
            last = key
            print(f"train: {nxt} {name or ''}".rstrip(), file=sys.stderr, flush=True)
            groups, stopped = _run_plan(main, reading)
            if stopped is not None:
                return end(stopped)
            for group in groups:
                for result in _run_retried(main, group):
    plugins/factory/scripts/factory.py:4594:def land_build_path(folder: Path, n: int) -> Path:
    plugins/factory/scripts/factory.py:4597:    return folder / "build" / f"land-{n}.build.md"
    plugins/factory/scripts/factory.py:4654:    "build/land-*.build.md",
    plugins/factory/scripts/factory.py:6815:        path = (land_build_path if build else land_gate_path)(folder, n)
    plugins/factory/scripts/factory.py:6924:    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
    plugins/factory/scripts/landing.py:3785:        path = factory.land_build_path(folder, factory.land_round(folder) or 1)
    plugins/factory/scripts/factory.py:432:SECONDS_RE = re.compile(r"^Seconds: (\d+(?:\.\d+)?)\s*$")
    plugins/factory/scripts/factory.py:6889:        f"Build: {built}\nExit: {exit_text}\nPython: {python}\nSeconds: {seconds}\n"
    scripts/factory_records.py:1385:    return [float(m.group(1)) for m in map(SECONDS_RE.match, text.splitlines()) if m]
    scripts/factory_records.py:1686:SECONDS_RE = re.compile(r"^Seconds: (\d+(?:\.\d+)?)\s*$")
    scripts/factory_records.py:1792:        elif attempts and (m := SECONDS_RE.match(line)):
    scripts/sdlc.py:4285:        f"Build: {build}\nExit: {exit_text}\nPython: {python}\nSeconds: {seconds}\n"

### Call 19

Command:
    grep -n "^BUILD_RE\|^ATTEMPT_VERDICT_RE\|^TAIL_RE\|^SCOPE_RE\|^GATE_TAIL" plugins/factory/scripts/factory.py; sed -n 1375,1390p scripts/factory_records.py; grep -n "\.build\.md\|land-\*\.build\|build\.md" plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Output:
    437:TAIL_RE = re.compile(r"^Last \d+ lines of its output:\s*$")
    def gate_kind(name: str) -> str | None:
        """Which gate a file in `build/` records: `round` for a round's script gate
        (`round-<N>.gate.md`), `land` for a landing's (`land-<N>.gate.md`), else None."""
        if not name.endswith(".gate.md"):
            return None
        return next((k for k in ("round", "land") if name.startswith(f"{k}-")), None)


    def gate_seconds(text: str) -> list[float]:
        """Every attempt's `Seconds:` in a gate record's text."""
        return [float(m.group(1)) for m in map(SECONDS_RE.match, text.splitlines()) if m]


    # The factory's run files' times (`factory.py`'s `_utc_now()`), read with this copy of its format.
    RUN_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

    plugins/factory/README.md:311:  (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,
    plugins/factory/README.md:792:(`build.md`, `review.md`, `land-review.md` …) and `common.md` for what several share. Each file's
    plugins/factory/README.md:1228:`build/land-<n>.build.md`), and an agent's full run of the check that records nothing (`check`),

### Call 20

Command:
    grep -n "build_when" plugins/factory/README.md docs/REFERENCE.md docs/*.md README.md | head -20
Exit: 0
Output:
    plugins/factory/README.md:185:  calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
    docs/REFERENCE.md:33:build_when = "^src/"                        #   a regex over `git diff --name-only`
    docs/REFERENCE.md:186:`build_when` says, has the plugin's `sdlc:reviewer` agent review the diff in a fresh context (its
    docs/REFERENCE.md:451:gate, run when a changed path matches `build_when`. `commands.scan` looks for drift across the
    docs/FEATURES.md:51:- **`slow gate`**: `[commands] build`, the second gate, for what needs real services, data or time: run when a changed path matches `commands.build_when`, on a deep review whatever it says, and once at a factory train's
    docs/REFERENCE.md:33:build_when = "^src/"                        #   a regex over `git diff --name-only`
    docs/REFERENCE.md:186:`build_when` says, has the plugin's `sdlc:reviewer` agent review the diff in a fresh context (its
    docs/REFERENCE.md:451:gate, run when a changed path matches `build_when`. `commands.scan` looks for drift across the

### Call 21

Command:
    sed -n 178,195p plugins/factory/README.md; sed -n 444,456p docs/REFERENCE.md
Exit: 0
Output:
      both cleared, a refused push, a command or agent that fails), naming why and the way on. A
      step that fails on git's lock (another git process holding `index.lock`) is tried again after a
      short wait, a few times, before it stops, and that stop names the lock and never ejects; rerun
      `/sdlc-factory:land` to go on past it. `train --cancel` stops the loop after the step
      in flight, and one loop runs at a time, under a run lock in the git common dir. Answer
      `yes, with a change` and name the change and a fix, and the fix goes to its own builder, is gated,
      and every reviewer at its depth reads it before it lands; a builder that finds it already made
      edits nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate
    **Three commands, three questions.** `commands.check` is the gate `/sdlc:ship` runs on this diff:
    is it correct, pass or fail. `commands.round_check`, when you set it beside `check`, is the factory
    build round's gate in `check`'s place: a narrower check of what the round changed, run with the
    round's changed paths in `SDLC_CHANGED` (one a line) and the merge base in `SDLC_FORK`, falling
    back to `check` when a path holds a newline, the list passes 16 KB, or there is no merge base. It
    is read from the base branch alone, and the landing's gate, ship, the hand gate and
    `factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow
    gate, run when a changed path matches `build_when`. `commands.scan` looks for drift across the
    whole repo: `/sdlc:health` runs it,
    and it produces findings rather than a pass or fail. A task of your own named `doctor` or `health`
    is usually your scan; setup proposes it for `commands.scan`. It is unrelated to the plugin's
    `sdlc.py readiness`, which only says whether the repo is set up for the plugin.

### Call 22

Command:
    sed -n 4790,4935p tests/test_train.py
Exit: 0
Output:
        assert "stray.txt" not in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert "stray.txt" not in _git(root, "ls-tree", "-r", "--name-only", "main").splitlines()


    # ------------------------------------------------- a fix kept through a put-back (400 R1–R5)

    # The section a landing fix adds to the change's `checks.md`, proving the code file it adds.
    FIX_CHECK = "# Checks\n\n## The fix's file is there\n\nWhy.\n\n```sh\ntest -f fixed.txt\n```\n"


    def _fixing(tree: Path) -> None:
        """The builder's edit for the stored fix: a code file and a `checks.md` section for it."""
        (tree / "fixed.txt").write_text("fixed\n", encoding="utf-8", newline="\n")
        (_folder(tree) / "checks.md").write_text(FIX_CHECK, encoding="utf-8", newline="\n")


    def _fix_made_then_ejected(tmp_path: Path, capsys) -> tuple[Path, Path]:
        """One change, aa, landed by the person with a stored fix `R1` that `_fixing()` makes, whose
        landing review then keeps a change, so the train ejects it. Returns the host and its tree."""
        root = _repo(tmp_path, check="true")

### Call 23

Command:
    sed -n 1760,1810p scripts/factory_records.py; grep -n "\.build\.md\|land_build\|build\.md" scripts/*.py | head
Exit: 0
Output:
                attempts[-1]["exit"] = line[len("Exit: ") :].strip()
            elif attempts and (m := SECONDS_RE.match(line)):
                attempts[-1]["seconds"] = float(m.group(1))
            elif attempts and (m := WAITED_RE.match(line)):
                attempts[-1]["waited"] = float(m.group(1))
        return attempts


    def _login() -> str | None:
        """The login name, as pytest names its temp folder by it; None when the platform can't say.
        A copy of `factory.py`'s `_login()`."""
        try:
            return getpass.getuser() or None
        except (OSError, KeyError, ImportError):
            return None


    def placeholders(text: str, root: Path, main: Path) -> str:
        """`text` with the main checkout's root (`main`, which the caller reads from git), then
        `root` when it lies elsewhere, written as `CLONE_MARK`, then the home directory as `HOME_MARK`

### Call 24

Command:
    grep -n "^def _keeping\|^def _begin\|^def _move\|^def _ready\|^def _repo\|^def _three\|^REVIEWED" tests/test_train.py tests/factory_helpers.py
Exit: 0
Output:
    tests/test_train.py:48:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    tests/test_train.py:344:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    tests/test_train.py:362:def _ready(
    tests/test_train.py:413:def _move(root: Path, n: int) -> None:
    tests/test_train.py:484:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    tests/test_train.py:492:def _keeping(name: str):
    tests/test_train.py:509:def _three(tmp_path: Path, check: str | None = None, n: int = 3) -> tuple[Path, list[Path]]:
    tests/factory_helpers.py:229:def _report(root: Path, n: int, text: str) -> None:

### Call 25

Command:
    sed -n 344,520p tests/test_train.py
Exit: 0
Output:
            text = text or verdict(factory, role)
            (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
            _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

        def arbitrate(folder: Path, found: dict) -> None:
            verified(factory, folder, found["round"], kept=asked(found))

        return review, arbitrate


    def _three(tmp_path: Path, check: str | None = None, n: int = 3) -> tuple[Path, list[Path]]:
        """A host with three ready changes (or the first `n`), each editing a file of its own."""
        root = _repo(tmp_path, check)
        slugs = ("aa", "bb", "cc")[:n]
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
        return root, trees


    def _first_parent(root: Path) -> list[str]:
        return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()

### Call 26

Command:
    grep -n "^# -------.*a train of one is gated (217)" tests/test_train.py; grep -n "^from\|^import" tests/test_train.py | head -30
Exit: 0
Output:
    13:import contextlib
    14:import importlib.util
    15:import inspect
    16:import json
    17:import os
    18:import re
    19:import shutil
    20:import signal
    21:import subprocess
    22:import sys
    23:import threading
    24:import time
    25:from datetime import UTC, datetime
    26:from pathlib import Path
    28:import in_process
    29:import pytest
    30:from factory_helpers import _recorded, git_calls, said_calls
    31:from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified
    32:from uv_run import uv_script
    3350:import pathlib, sys, time

### Call 27

Command:
    uv run --group dev pytest -q -x tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover" -p no:randomly 2>&1 | tail -30
Exit: 0
Output:
    capsys = <_pytest.capture.CaptureFixture object at 0x10915fa40>

        @needs_uv
        def test_a_docs_only_fix_reuses_the_green_build(tmp_path, capsys) -> None:
            """427: a landing fix touching no `build_when` or sensitive path, on the same base, the same
            changes in the same order: the train names no `build`, appends a reused PASS to the tip's
            build record naming the attempt it came from, vouched, and its reading says so."""
            bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md")
            last = readings[-1]
            assert last["next"] == "done" and last["landed"] == [bb.name], last
            steps = [(r["next"], r.get("change")) for r in readings]
    >       assert ("build", bb.name) not in steps, steps
    E       AssertionError: [('stack', '002-bb'), ('fix', '002-bb'), ('gate', '002-bb'), ('build', '002-bb'), ('review', '002-bb'), ('close', '002-bb'), ...]
    E       assert ('build', '002-bb') not in [('stack', '002-bb'), ('fix', '002-bb'), ('gate', '002-bb'), ('build', '002-bb'), ('review', '002-bb'), ('close', '002-bb'), ...]

    tests/test_train.py:4239: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_docs_only_fix_reuses_the_green_build - Ass...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 275 deselected in 6.22s

### Call 28

Command:
    grep -n "def _git_z\|def _git_call\|def _git(" plugins/factory/scripts/factory.py; git status --short
Exit: 75
Output:
    427-green-slow-gate-reused-past-a-landing-fix: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 29

Command:
    grep -n "def _git_z\|def _git_call\|def _git(" plugins/factory/scripts/factory.py && git status --short
Exit: 0
Output:
    663:def _git_call(root: Path, args: tuple[str, ...] | list[str], kind: str) -> tuple[int, str]:
    692:def _git(root: Path, *args: str) -> str | None:
    698:def _git_z(root: Path, *args: str) -> list[str] | None:
     M tests/test_train.py
    ?? .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    reps = [
    ("""            return {"round": k, "attempt": i, "commit": commit}""",
     """            return {"round": k, "attempt": i, "commit": commit, "command": command}"""),
    ("""    errs. `{round, attempt, commit}`.\"\"\"""",
     """    errs. `{round, attempt, commit, command}`.\"\"\""""),
    ("""            spec = f"{attempt['build'] or ''}^{{commit}}"
                commit = factory._git(tree, "rev-parse", "--verify", "--quiet", spec)""",
     """            if not attempt["build"]:
                    continue
                spec = f"{attempt['build']}^{{commit}}"
                commit = factory._git(tree, "rev-parse", "--verify", "--quiet", spec)"""),
    ("""    command = factory._base_command(tree, factory._base(tree) or "", "build") or ""
        section = (
            f"## Attempt {attempt}\\n\\nVerdict: PASS\\nCommand: {command}\\nBuild: {stacked[:16]}\\n\"""",
     """    section = (
            f"## Attempt {attempt}\\n\\nVerdict: PASS\\nCommand: {found['command']}\\n"
            f"Build: {stacked[:16]}\\n\""""),
    ("""    gate = _train_gate(main, cfg, state, trees) or _train_build(main, state, trees)
        write_train(main, state)""",
     """    gate = _train_gate(main, cfg, state, trees) or _train_build(main, state, trees)
        if reused := state.pop("reused", None):
            out["reused"] = reused  # said once, in the reading that reused it (427)
        write_train(main, state)"""),
    ("""        print(f"train: {nxt} {name or ''}".rstrip(), file=sys.stderr, flush=True)
            groups, stopped""",
     """        if reused := reading.get("reused"):
                print(f"train: build reused from {reused['from']} on {reused['change']}",
                      file=sys.stderr, flush=True)  # fmt: skip
            print(f"train: {nxt} {name or ''}".rstrip(), file=sys.stderr, flush=True)
            groups, stopped"""),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "def _train_reading" plugins/factory/scripts/landing.py
Exit: 0
Output:
    3507:def _train_reading(main: Path, cfg: dict, state: dict) -> int:

### Call 31

Command:
    uv run --group dev pytest -q tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover" -n 4 2>&1 | tail -30
Exit: 0
Output:
        def open(self, mode='r', buffering=-1, encoding=None,
                 errors=None, newline=None):
            """
            Open the file pointed to by this path and return a file object, as
            the built-in open() function does.
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1697/popen-gw0/test_a_fix_the_green_build_can0/host/.claude/worktrees/002-bb/.sdlc/work/<002>

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_docs_only_fix_reuses_the_green_build - Ass...
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    5 failed in 48.61s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_train.py -k "docs_only_fix_reuses" 2>&1 | grep -E "^E " | head -20; grep -n "^def _closes" -A12 tests/test_train.py
Exit: 0
Output:
    E       AssertionError: the fix opened a round of its own
    E       assert 0 > 1
    804:def _closes(root: Path) -> dict[str, str]:
    805-    """Each landed change's own commit, by name, from its `Close` on the first-parent line."""
    806-    log = _git(root, "log", "--first-parent", "--format=%H %s", "main").splitlines()
    807-    return {
    808-        line.split(" ", 1)[1][len("Close ") :]: _git(root, "rev-parse", f"{line.split()[0]}^")
    809-        for line in log
    810-        if line.split(" ", 1)[1].startswith("Close ")
    811-    }
    812-
    813-
    814-@needs_uv
    815-def test_a_green_train_of_three_gates_once(tmp_path, capsys, monkeypatch) -> None:
    816-    """R5: a train of three with no red gate, no fix and no move runs the base branch's check

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    reps = [
    ("""    del aa
        return bb, drive_train(factory, root, capsys, fix=fix)
    """,
    """    del aa
        return bb, drive_train(factory, root, capsys, fix=fix)


    def _newest_build_record(tree: Path) -> tuple[str, str]:
        \"\"\"The newest `build/land-<n>.build.md` in change `tree`'s landed commit: its path from the
        change's folder, and its text.\"\"\"
        root = tree.parents[2]
        own, rel = _closes(root)[tree.name], f".sdlc/work/{tree.name}"
        listed = _git(root, "ls-tree", "--name-only", f"{own}:{rel}/build").splitlines()
        newest = max((n for n in listed if re.fullmatch(r"land-\\d+\\.build\\.md", n)),
                     key=lambda n: int(n[5:].split(".")[0]))  # fmt: skip
        return f"build/{newest}", _git(root, "show", f"{own}:{rel}/build/{newest}")
    """),
    ("""    folder = _folder(bb)
        n = factory.land_round(folder)
        assert n > 1, "the fix opened a round of its own"
        record = factory.land_build_path(folder, n)
        assert factory.vouched(bb, folder, record), "vouched like any record"
        text = record.read_text(encoding="utf-8")
        assert text.startswith""",
    """    record, text = _newest_build_record(bb)
        assert record != "build/land-1.build.md", "the fix's round has a record of its own"
        root = bb.parents[2]
        assert factory.vouched_text(root, _folder(bb), record, text + "\\n"), "vouched like any record"
        assert text.startswith"""),
    ("""    folder = _folder(bb)
        text = factory.land_build_path(folder, factory.land_round(folder)).read_text(encoding="utf-8")
        assert "Reused:" not in text, text""",
    """    record, text = _newest_build_record(bb)
        assert record != "build/land-1.build.md" and "Reused:" not in text, text"""),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "def _git(" -A8 tests/test_train.py | head -12
Exit: 0
Output:
    80:def _git(root: Path, *args: str) -> str:
    81-    out = subprocess.run(
    82-        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    83-    )
    84-    return out.stdout.strip()
    85-
    86-
    87-def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    88-    capsys.readouterr()

### Call 34

Command:
    uv run --group dev pytest -q tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover" -n 4 2>&1 | grep -E "^E |passed|failed" | head -30
Exit: 0
Output:
    5 passed in 15.57s

### Call 35

Command:
    cp plugins/factory/scripts/landing.py /tmp/landing427.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    s = s.replace("if any(pattern.search(p) for p in paths) or factory.risk_paths(paths, sensitive):", "if False:")
    s = s.replace("    if not _stack_matches(tree, stacked, base_tip, live):\n        return None\n", "")
    s = s.replace("if not commit or not _stack_matches(tree, commit, base_tip, live):", "if not commit:")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "green_build_cant_cover" -n 4 2>&1 | grep -E "passed|failed|^FAILED"; cp /tmp/landing427.bak plugins/factory/scripts/landing.py && git diff --stat
Exit: 0
Output:
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    4 failed in 9.49s
     plugins/factory/scripts/landing.py | 139 +++++++++++++++++++++++++++++++++++--
     tests/test_train.py                |  96 +++++++++++++++++++++++++
     2 files changed, 231 insertions(+), 4 deletions(-)

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    a = """  calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
      does by hand), and stops"""
    b = """  calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
      does by hand), reusing an earlier landing's green build instead when the tip differs from it
      only by a landing fix whose paths `build_when` and `[review] sensitive` both miss, on the same
      base commit with the same changes in the same order (its build record says `build: reused from
      land-<n>`, and the loop's output says so), and stops"""
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    a = """`factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow
    gate, run when a changed path matches `build_when`. `commands.scan`"""
    b = """`factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow
    gate, run when a changed path matches `build_when`. A factory landing reuses its own earlier green
    build when a landing fix is all that changed since and touches no `build_when` or `[review]
    sensitive` path, on the same base with the same changes; `check` always runs. `commands.scan`"""
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    git diff --stat
Exit: 0
Output:
     docs/REFERENCE.md                  |   4 +-
     plugins/factory/README.md          |   5 +-
     plugins/factory/scripts/landing.py | 139 +++++++++++++++++++++++++++++++++++--
     tests/test_train.py                |  96 +++++++++++++++++++++++++
     4 files changed, 238 insertions(+), 6 deletions(-)

### Call 37

Command:
    echo "cpus=$SDLC_CPUS" && uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py
Exit: 0
Output:
    cpus=1
    2 files left unchanged
    All checks passed!

### Call 38

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "build or reuse or kept" 2>&1 | tail -3
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed in 70.35s (0:01:10)

### Call 39

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 85%]
    ........................                                                 [100%]
    168 passed in 22.67s

### Call 40

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 427
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/427-green-slow-gate-reused-past-a-landing-fix/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/plan.md")
    s = p.read_text()
    a = """- `test_a_fix_the_build_reads_runs_it_in_full` parametrized `build_when`, `sensitive`, `moved`,
      `batch`: outcome 2's full runs."""
    b = """- `test_a_fix_the_green_build_cant_cover_runs_it_in_full` parametrized `build-when`,
      `sensitive`, `moved-base`, `changed-batch`: outcome 2's full runs. Each case was checked to fail
      with its rule taken out of `_reusable_build()`. Both tests read the record from the change's
      landed commit (`_newest_build_record()`), since close removes the worktree."""
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    Path(".sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/notes.md").write_text(
    """# Notes

    - [ ] The loop's `train: build reused from land-<n> on <change>` line (`_run_loop()`) has no
      `train --run` test of its own: the tests read the reading's `reused`, which the line prints.
    - [ ] A reused attempt carries no `Seconds:` line, so a gate-time reader never counts it as a run;
      if a reader of `.build.md` records ever counts attempts, it should skip `Reused:` ones.
    """, encoding="utf-8", newline="\n")
    EOF
    git status --short
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 12, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M tests/test_train.py
    ?? .sdlc/work/427-green-slow-gate-reused-past-a-landing-fix/

### Call 42

Command:
    grep -n "cant_cover" .sdlc/work/427-*/plan.md
Exit: 0
Output:
    66:- `test_a_fix_the_green_build_cant_cover_runs_it_in_full` parametrized `build-when`,

### Call 43

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover or which_changes_call_for_the_build or red_build_stops or train_of_one_runs_the_build or no_build_runs_unless"
Exit: 75
Output:
    427-green-slow-gate-reused-past-a-landing-fix: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 44

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "docs_only_fix_reuses or green_build_cant_cover or which_changes_call_for_the_build or red_build_stops or train_of_one_runs_the_build or no_build_runs_unless"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 74.87s (0:01:14)

### Call 45

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py
Exit: 0
Output:
    All checks passed!

