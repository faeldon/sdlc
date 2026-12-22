# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d5409e2b-cf3c-4160-960d-b03154e76acd
Task: build

### Call 1

Command:
    cd .sdlc/work/523-lifecycle-tables && ls -la . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; git log --oneline -3; git status --short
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
    0557a75b Close 522-handover-is-a-close-key
    0ed6a1c2 A change that sets `land_deploy_handover` is a `commands` signal at its landing
    438ee483 Close 521-board-page-tests-under-node
    ?? ./

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables && wc -l tests/test_patch_lifecycle.py scripts/*.py plugins/factory/scripts/*.py && cat tests/test_patch_lifecycle.py
Exit: 0
Output:
        """R13: `land-check` gives a change a patch-round signal in exactly the states the declaration
        doesn't let land, a state it has no words for named; and the declaration is what it reads."""
        monkeypatch.setattr(factory.landing, "_preflight", lambda folder, tree: ({}, ""))

        def signals(root: Path) -> list[str]:
            out = _run(capsys, factory.landing.cmd_land_check, root, [])[1]
            [entry] = out["batch"]
            found = [s for s in entry["signals"] if s.startswith("patch round")]
            kinds = dict(zip(entry["signals"], entry["signal_kinds"], strict=True))
            assert all(kinds[s] == "unbuilt" for s in found) and not (found and out["clear"]), out
            return found

        for state in STATES:
            root, _ = _at(tmp_path / str(state), state)
            assert bool(signals(root)) == (state not in LIFECYCLE["lands"]), state
        held = {"round": 2, "state": "sampled", "why": None}
        monkeypatch.setattr(factory, "patch_state", lambda root, folder: held)
        assert signals(root) == ["patch round 2 is sampled: /sdlc-factory:build 008"]
        monkeypatch.setitem(LIFECYCLE, "lands", (*LIFECYCLE["lands"], "sampled"))
        assert signals(root) == []

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables && grep -n "LIFECYCLE" -r scripts plugins docs AGENTS.md tests --include=* | grep -v "^tests/test_patch_lifecycle" ; ls .sdlc/work/523-lifecycle-tables/runs; echo "cpus $SDLC_CPUS"
Exit: 0
Output:
    (eval):1: no matches found: --include=*
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    cpus 1

### Call 4

Command:
    grep -rn "LIFECYCLE\|patch_lifecycle\|patch round's states" scripts plugins docs AGENTS.md README.md .sdlc/*.md tests | grep -v "^tests/test_patch_lifecycle"; cat .sdlc/work/523-lifecycle-tables/runs/{held,spec-questions}.md | head -120; git status --short --ignored | head; ls tests
Exit: 0
Output:
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_short_questions.py
    test_skills.py
    test_spawn_git.py
    test_stalled.py
    test_status.py
    test_suite_shape.py
    test_supervisor.py
    test_surface.py
    test_train.py
    test_unrun.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py

### Call 5

Command:
    grep -n "PATCH_LIFECYCLE" -B30 -A75 scripts/run_records.py | sed -n 1,190p; sed -n 1,140p scripts/run_records.py
Exit: 0
Output:
    # before the bullet is read, so a quoted example in prose is never a reason.
    WRAPPED_RE = re.compile(r"^(\s*)(?:`(- .*)`|(- )`(.*)`)\s*$")
    REASON_KINDS = ("gate", "look")
    LOOK_SOURCE_RE = re.compile(r"^approver round (\d+)$")
    # A look's risk (465 R5): the line indented under its `- ESCALATED: look:` line, `- RISK: <word>:
    # <what breaks if it is wrong>`, the word one of `RISK_WORDS` in any case; filed under the look's
    # ledger line as `  - RISK: <word>: <breaks>`, which no reader of the ledger's lines matches.
    RISK_RE = re.compile(r"^\s*- RISK:\s*([A-Za-z]+)\s*:\s*(.+?)\s*$")
    RISK_WORDS = ("critical", "high", "medium", "low")
    # What the approver shows the person at the landing, on either decision (465 R1): `- SHOWN: <what>
    # — <why>`, read from the current `decision.md` alone (`landing.decision_shown()`), never a reason,
    # never a ledger line; the landing's yes records it as seen.
    SHOWN_RE = re.compile(r"^\s*- SHOWN:\s*(.+?)\s*$")
    # A look's answers, as `/sdlc-factory:decide` writes them (465 R6): accepted as built, filed in the
    # register (held in `entries.md` at the landing, R7), or sent back for a fix a patch round builds
    # (R8). Any other answer, `seen` or the person's own words from before, reads as accepted.
    LOOK_ACCEPTED = "accepted as built"
    LOOK_FILE_RE = re.compile(r"^file as (seed|bug):\s*(.+?)\s*$")
    LOOK_FIX_RE = re.compile(r"^fix:\s*(.+?)\s*$")
    RECONSIDER_KEEP = "keep as built"

### Call 6

Command:
    grep -n "STARTS\b\|HOLDS\b\|UPGRADE_FROM\|\bSTAGES\b\|SPEC_REQUIRED_FROM\|PLAN_REQUIRED_FROM" -r scripts plugins tests docs AGENTS.md skills | grep -v "\.sdlc/work"
Exit: 0
Output:
    tests/test_factory_agent.py:324:    path = folder / factory.run_records.SESSION_STARTS
    tests/test_holding.py:1053:STARTS = ("all closed", "new edits wait", "new same-code wait")
    tests/test_holding.py:1111:    if case in STARTS:
    tests/test_holding.py:1125:    elif case in STARTS:
    tests/test_board.py:6439:    assert sdlc.run_records.SESSION_STARTS.as_posix() == "runs/session-start.jsonl"
    tests/test_short_questions.py:29:WAIT_HOLDS = {"change": "288-open-one", "why": "depends_on"}
    tests/test_short_questions.py:118:    "held, hold first": lambda: _build(_start(), waits=[WAIT_HOLDS, WAIT_SAME]),
    tests/test_short_questions.py:119:    "held, spec draft": lambda: _build(_start(2, spec=True), waits=[WAIT_HOLDS]),
    tests/test_short_questions.py:126:    "seed, Tier 2 held": lambda: _seed(_start(2, spec=True), waits=[WAIT_HOLDS]),
    tests/test_short_questions.py:127:    "seed, hold_only": lambda: _seed(_start(2, spec=True, hold_only=True), waits=[WAIT_HOLDS]),
    tests/test_sdlc.py:249:    assert sdlc.STAGES.index("plan") < sdlc.STAGES.index("spike") < sdlc.STAGES.index("design")
    tests/test_sdlc.py:3516:@pytest.mark.parametrize("stage", sdlc.STAGES)
    tests/test_autopilot.py:2087:HOLDS = {
    tests/test_autopilot.py:2101:@pytest.mark.parametrize("cause", sorted(HOLDS))
    tests/test_autopilot.py:2105:    toml, why = HOLDS[cause]
    tests/test_autopilot.py:2492:    assert started == [] and not (folder / factory.run_records.SESSION_STARTS).exists(), (
    tests/test_modules.py:1007:    rules = ("runs/held.md", "depends_on:", "HOLDS", "APPROVES:", "RUN:", "SEEN:", "RELEASED:",
    tests/test_feature_map.py:67:    terms = {f"stage: {s}" for s in sdlc.STAGES}
    tests/test_feature_map.py:141:    assert [s for s in sdlc.STAGES if f"stage: {s}" not in text] == []
    AGENTS.md:94:and `plan.md`. `STAGES`, `TIER_ARTIFACTS`, `SPEC_REQUIRED_FROM` and `PLAN_REQUIRED_FROM` define

### Call 7

Command:
    grep -n "DEPLOY_RECORD\|deploy_record\|deploy_line\|deploy_running\|_open_deploys\|_step_deploy\|cmd_deployed\|DEPLOY_LOCK\|_write_deploy\|\"deploying\"\|\"waiting\"\|deploy_rows\|\.get(\"deploy\|deploys" -r scripts plugins/factory/scripts | cut -c1-190
Exit: 0
Output:
    scripts/sdlc.py:4978:        found = [k for k in deploy_record(main) if names_change(k, ident)]
    scripts/sdlc.py:4984:        if deploy_running(main, found[0]):
    scripts/sdlc.py:4988:        entry = deploy_record(main)[found[0]]
    scripts/sdlc.py:4989:        if err := _write_deploy_record(main, found[0], None):
    scripts/sdlc.py:5003:    return cmd_deployed(root, args.id)
    scripts/sdlc.py:10556:        return "waiting"
    scripts/sdlc.py:10766:    pending = [e for e in ideas if states[e["title"]] == "waiting"]
    scripts/sdlc.py:10789:    waiting = {e["title"]: e["after"] for e in ideas if states[e["title"]] == "waiting"}
    scripts/sdlc.py:10794:        1 for e in ideas if states[e["title"]] in ("ready", "waiting") and not entry_theme(e)
    scripts/sdlc.py:10804:            "waiting": len(waiting), "building": being_built, "themeless": themeless,
    scripts/sdlc.py:10906:        grouped.append({"theme": t["theme"], "items": rows, "command": group, "waiting": held})
    scripts/sdlc.py:14106:    running = [d for d in a.get("deploys") or [] if d.get("running")]
    scripts/sdlc.py:14256:        if nxt["waiting"]:
    scripts/sdlc.py:14326:    deploys = [d for d in a.get("deploys") or [] if not d.get("running")]
    scripts/sdlc.py:14327:    print(f"\n■ Needs you: {len(recs) + len(closing) + len(deploys)}")
    scripts/sdlc.py:14328:    if not recs and not closing and not deploys:
    scripts/sdlc.py:14330:    for d in deploys:
    scripts/sdlc.py:14411:                          "deploys": deploys_of(home)}))  # fmt: skip
    scripts/sdlc.py:14414:    a["deploys"] = deploys_of(home)
    plugins/factory/scripts/factory.py:11825:    if seed.get("state") == "waiting":

### Call 8

Command:
    sed -n 4815,5010p scripts/sdlc.py; sed -n 1105,1215p scripts/closing.py; sed -n 1395,1475p scripts/closing.py
Exit: 0
Output:
        found = [
            f"{folder.name}/{g['file']}: {g['detail']}. {g['step']} supplies it"
            for g in sdlc.artifact_gaps(folder, c.main, "ship")
        ]
        held = folder / sdlc.ENTRIES
        text = held.read_text(encoding="utf-8") if held.is_file() else ""
        entries = sdlc.parse_entries(text)
        words = sdlc.severities(c.main, c.cfg) if any(sdlc.is_bug(e) for e in entries) else []
        for problems in sdlc.entry_problems(entries, words, entries).values():
            found += [f"{sdlc.ENTRIES}: {p}" for p in problems]
        return found


    def _close_preview(c: _Close) -> None:
        """What close will do, worked out before any step runs, into `c` and its report: the start
        ref (written unless `--check`), the cleanup's plan, what the fast-forward deletes, whom the
        change reaches, and the push's plan with what it sends."""
        main, tree, branch, kind, trunk, landed = c.main, c.tree, c.branch, c.kind, c.trunk, c.landed
        report, cfg = c.report, c.cfg
        c.start = start = sdlc.BASE_REF + branch

### Call 9

Command:
    sed -n 1540,1980p scripts/closing.py
Exit: 0
Output:
        )  # fmt: skip
        if made.returncode == 0:
            return None
        return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"


    def _push_plan(home: Path, cfg: dict, point: str) -> dict:
        """Whether `point` (close or release) pushes, and what: `on`, the remote and branch, and the
        commits and issues `_unpushed()` reads, or `off_because` when `git.push` doesn't name it or
        there's no remote. A missing tracking ref leaves `unpushed` None: the push still goes."""
        remote = cfg["release"]["remote"]
        plan: dict = {"on": False, "remote": remote, "branch": cfg["git"]["base"]}
        if point not in cfg["git"]["push"]:
            plan["off_because"] = f"git.push doesn't name {point}"
        elif sdlc._git(home, "remote", "get-url", remote) is None:
            plan["off_because"] = f"no remote {remote!r}: set release.remote"
        else:
            plan["on"] = True
            plan["unpushed"] = sdlc._unpushed(home, cfg)
        return plan

### Call 10

Command:
    sed -n 1,330p tests/test_deploy.py; grep -n "^def \|^@" tests/test_deploy.py | sed -n 1,200p; cat tests/in_process.py
Exit: 0
Output:
        return out.stdout.strip()


    def _repo(tmp_path: Path, config: str) -> Path:
        root = tmp_path / "repo"
        root.mkdir()
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _opened(root: Path, slug: str) -> tuple[Path, str]:
        assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
        branch = next(b for _, b in sdlc.worktrees(root) if b.endswith(f"-{slug}"))
    ...
    </persisted-output>

### Call 11

Command:
    sed -n 45,330p tests/test_deploy.py
Exit: 0
Output:
        assert out["deploy"] == want and "deploy" not in out["done"], out
        entry = _record(root)[branch]
        assert {k: v for k, v in entry.items() if k not in ("at", "started")} == want, entry
        assert entry["at"] and "steps" not in entry


    def _handover(tmp_path: Path) -> tuple[str, Path]:
        """A deploy that hands over: it prints the person's command, one that would make `made` if
        anything ran it, then exits 77; and the config that names 77 a handover."""
        made = tmp_path / "made"
        said = json.dumps({"command": f'touch "{made}"', "run": "./other"})
        body = f"echo set up\necho '{said}'\necho 'make: *** [deploy] Error 77' >&2\nexit 77\n"
        return _script(tmp_path, body) + "land_deploy_handover = [77]\n", made


    def test_a_waiting_deploy_lands_and_holds_the_next_close(tmp_path, capsys, monkeypatch) -> None:
        """516 R4, R6: an exit the base branch lists as a handover leaves the change landed, close
        exiting 0, the deploy out of `done` and its entry `waiting` with its command, when, exit, line,
        tail and the person's command; it refuses the next change's close with its line, as a stopped
        one does, until `deployed` removes it. The person's command is never run: not by the close, a

### Call 12

Command:
    grep -n "^def \|^@" tests/test_deploy.py; cat tests/in_process.py; cat tests/conftest.py | head -250
Exit: 0
Output:
        """A test that runs `tell` as the person, never an agent (426): a factory agent's session sets
        `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
        running the suite would see the person's write refused. Named, never autouse: a test of that
        refusal sets the variable itself and still sees it."""
        monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)


    def _factory_scripts() -> list[ModuleType]:
        """Every copy of `factory.py` the test modules loaded by path: those with a
        `COMMAND_SLOTS_FROM`, found as `_scripts_that_read_memory()` finds them."""
        return [s for s in _scripts_that_read_memory() if hasattr(s, "COMMAND_SLOTS_FROM")]


    @pytest.fixture(autouse=True)
    def no_command_slots(monkeypatch) -> None:
        """A test never takes per-command holds unasked, nor runs `claude --version` (374 R3): per
        command is the default (363), so each loaded `factory.py`'s `_claude_version()` gives no
        version, and every session falls back to its whole-session hold; nor does a session's
        `CLAUDE_CODE_SHELL_PREFIX` reach a test. A test of per-command holds stands in its own
        version (`slots_on`)."""

### Call 13

Command:
    sed -n 1,420p plugins/factory/scripts/train.py
Exit: 0
Output:
        cancel: bool = False,
        impacts: list[str] | None = None,
    ) -> int:
        """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
        changes in `ready`'s order, refused while one is under way (R19), with the person's own
        impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3). The plain
        reading names the step the skill takes next and the change it is for, writing the state file
        alone: `commit` (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve
        <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
        train-resolve`, then `resolve --continue`, the agent skipped when `replayed` or `retried`),
        `gate` (`gate <NNN> --land`, at the tip or a bisected prefix), `eject` (`train --eject <NNN>`,
        with its `reason` and `cause`: `gate`, `review` or `refusal`, a refusal read again at its step
        once its worktree's print has changed, 400 R8), `accept`, `review`, `arbitrate` and
        `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `stop`
        (`train --stop`, with its `reason`) or `done`.
        `--eject` puts the change at fault back at its pre-train commit, its records and the reason
        amended in (its kept resolution with them on a gate's fault, removed on any other, and an
        unmade fix a state from before 456 stored carried, `runs/land-fix-carried`, 400 R2, 456 R21),
        and the rest re-stack; `--stop` puts every change not landed back, each such fix carried the
        same way, and ends the train (R11).

### Call 14

Command:
    sed -n 420,1010p plugins/factory/scripts/train.py
Exit: 0
Output:
            return _train_begin(main, cfg, begin, by, impacts)
        state = factory.read_train(main)
        if state is None:
            if eject or stop:
                return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
            return factory.emit({"under_way": False, "next": None})
        if eject:
            return _train_eject(main, state, eject)
        if stop:
            return _train_stop(main, state)
        return _train_reading(main, cfg, state)


    def _train_begin(
        main: Path,
        cfg: dict,
        idents: list[str],
        by: str | None,
    ...
    </persisted-output>

### Call 15

Command:
    sed -n 1010,1290p plugins/factory/scripts/train.py; grep -n "^def \|^class " plugins/factory/scripts/train.py | awk -F: '$1>1290'
Exit: 0
Output:
    1558:def _train_cancel(main: Path) -> int:
    1568:def _train_run(main: Path) -> int:
    1577:def _run_env(main: Path) -> dict[str, str]:
    1585:def _run_one(main: Path, argv: list[str], cwd: Path) -> tuple[int, dict | None, str]:
    1600:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    1633:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    1702:def _clearance_now(main: Path, reading: dict) -> dict:
    1714:def deploy_said(deploy: dict) -> str:
    1735:def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
    1763:def _run_end(
    1804:def _met_lock(result: dict) -> bool:
    1814:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    1836:def _run_loop(main: Path) -> int:
    1844:def _run_steps(main: Path) -> int:
    1938:def _settle_counter(root: Path) -> None:
    1952:def _rebase_settling(
    1988:def _conflict_stages(root: Path) -> dict[str, list[str]]:
    2002:def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    2022:def _replay(root: Path, folder: Path, mine: dict) -> bool:
    2064:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:

### Call 16

Command:
    grep -n "read_train\|train_live\|train_names\|train_run_held\|TRAIN_STATE\|train_order\|_train_order\|write_train\|TRAIN_RUN_LOCK\|train_running\|\"ejected\"\|\"landed\"\|_ticket_alive" -r scripts plugins/factory/scripts | cut -c1-180
Exit: 0
Output:
    plugins/factory/scripts/train.py:2159:            write_train(root, state)
    plugins/factory/scripts/train.py:2170:            write_train(root, state)
    plugins/factory/scripts/train.py:2323:            write_train(root, named[0])
    plugins/factory/scripts/train.py:2333:        write_train(root, named[0])
    plugins/factory/scripts/factory.py:4783:    state = read_train(root)
    plugins/factory/scripts/factory.py:6170:    lock go at once, reading nothing under it (`landing.train_running()`)."""
    plugins/factory/scripts/factory.py:6248:def _ticket_alive(lock: Path) -> bool:
    plugins/factory/scripts/factory.py:6284:            if time.time() - path.stat().st_mtime > BUSY_STALE and not _ticket_alive(path):
    plugins/factory/scripts/factory.py:6735:        if n == 0 and train.train_names(root, folder) is not None:
    plugins/factory/scripts/factory.py:6739:        named = None if build else train.train_names(root, folder)
    plugins/factory/scripts/factory.py:9925:        named = train.train_names(root, folder)
    plugins/factory/scripts/factory.py:9932:            if each.get("ejected") or not each.get("pre"):
    plugins/factory/scripts/factory.py:9972:        named = train.train_names(root, folder)
    plugins/factory/scripts/factory.py:10084:    named = read_train(root)
    plugins/factory/scripts/factory.py:10086:    if named and stacked_on and current_branch(root) in train.train_live(named):
    plugins/factory/scripts/factory.py:10662:    read-only, never created or removed (`_ticket_alive()`); None outside git, where none can be
    plugins/factory/scripts/factory.py:10667:    return any(_ticket_alive(p) for p in where.glob(run_records.BUSY_GLOB.format(change)))
    plugins/factory/scripts/factory.py:11178:    (511 R4): the train's `on` for change `folder` while it is live in one (`train.train_names()`)
    plugins/factory/scripts/factory.py:11182:    named = train.train_names(root, folder)
    plugins/factory/scripts/factory.py:11373:def read_train(root: Path) -> dict | None:

### Call 17

Command:
    sed -n 462,800p plugins/factory/scripts/train.py
Exit: 0
Output:
    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
        """As the train turns to change `name`, each committed live change after it records the step
        `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't
        stacked, `close after` it once it is. A change mid-rebase, or whose record is a stop, is left
        as it is. For the board alone: the train never reads the record."""
        live = train_live(state)
        if name not in live:
            return
        for i in range(live.index(name) + 1, len(live)):
            other, tree = live[i], trees.get(live[i])
            if tree is None or not state["changes"][other].get("pre") or factory._rebasing(tree):
                continue
            folder = tree / factory.work_rel(tree) / other
            try:
                old = factory.run_records.read_land_step(
                    (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
                )
            except OSError:

### Call 18

Command:
    sed -n 800,850p plugins/factory/scripts/train.py; sed -n 1385,1640p plugins/factory/scripts/train.py; sed -n 1763,1802p plugins/factory/scripts/train.py; sed -n 1836,1937p plugins/factory/scripts/train.py
Exit: 0
Output:
                        why = why or result["said"].strip()[-300:] or f"exit {result['code']}"
                        if _met_lock(result):
                            return end({
                                "next": nxt, "change": name, "cause": None,
                                "reason": f"another git process held git's lock (index.lock) through "
                                          f"{LOCK_TRIES} tries: {why}",
                                "way_on": f"{RERUN} once the other git process is done",
                            })  # fmt: skip
                        return end({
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

### Call 19

Command:
    sed -n 11365,11400p plugins/factory/scripts/factory.py; sed -n 725,760p scripts/run_records.py; sed -n 280,292p scripts/run_records.py; sed -n 4355,4425p scripts/sdlc.py; sed -n 4925,4940p scripts/sdlc.py; sed -n 180,345p scripts/board.py
Exit: 0
Output:
    def _autopilot_read(home: Path) -> tuple[dict | None, str | None]:
        """Autopilot's state, read-only: `(None, None)` with no state file, `(None, why)` for one
        that won't read, else `(state, None)` (`run_records.autopilot_state()`)."""
        records = sdlc.run_records
        common = _common_dir(home)
        if common is None:
            return None, None
        try:
            text = (common / records.AUTOPILOT_STATE).read_text(encoding="utf-8")
        except FileNotFoundError:
            return None, None
        except (OSError, UnicodeDecodeError) as e:
            return None, f"autopilot's state couldn't be read: {e}"
        return records.autopilot_state(text)


    def autopilot_band(home: Path, now: float) -> dict | None:
        """What the band at the top of the page shows of an autopilot run (245 R11–R15): None with no
        state, or an ended run past `AUTOPILOT_ENDED_SHOWN`; `{"problem"}` for a state that won't

### Call 20

Command:
    cd plugins/factory/scripts; sed -n 4765,4800p factory.py; sed -n 6725,6750p factory.py; sed -n 9915,9985p factory.py; sed -n 10070,10095p factory.py; sed -n 11170,11195p factory.py; sed -n 165,200p landing.py; sed -n 2625,2650p landing.py; sed -n 3120,3275p landing.py; sed -n 3335,3400p landing.py; sed -n 3470,3560p landing.py
Exit: 0
Output:
        }  # fmt: skip
        state = read_train(root)
        if state and folder.name in state["order"]:
            out["moves"] = state["moves"]
            out["train"] = {"k": state["order"].index(folder.name) + 1, "n": len(state["order"])}
        if waits:
            out["waits"] = waits
        same = old and old["step"] == step and old["round"] == out["round"]
        now = _utc_now()
        since = old["since"] if same and old["since"] else now
        after = None
        if step in ("stop", "eject") and old:
            after = old["after"] if old["step"] in ("stop", "eject") else old["step"]
        path.parent.mkdir(parents=True, exist_ok=True)
        if old and not same and old["since"] and old["step"] not in ("stop", "eject"):
            fmt = "%Y-%m-%dT%H:%M:%SZ"
            took = datetime.strptime(now, fmt) - datetime.strptime(old["since"], fmt)
            row = {"step": old["step"], "round": old["round"],
    ...
    </persisted-output>

### Call 21

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables; F=plugins/factory/scripts; sed -n 9915,9985p $F/factory.py; sed -n 10070,10095p $F/factory.py; sed -n 11170,11195p $F/factory.py; sed -n 165,200p $F/landing.py; sed -n 2625,2650p $F/landing.py; sed -n 3120,3150p $F/landing.py
Exit: 0
Output:
        state["expected"] = tip
        state["register_moves"] = state.get("register_moves", 0) + 1
        factory.train.write_train(root, state)


    def _train_moved(root: Path, folder: Path, state: dict, tip: str) -> int:
        """The base moved under the train: every change not landed re-stacks onto its new tip, is
        gated again at the new tip, and the move counts once for the train (`state: moved`). Never a
        move of the register alone, which `_train_followed()` takes."""
        state["moves"] += 1
        state["base_tip"] = state["expected"] = tip
        for name in factory.train.train_live(state):
            state["changes"][name]["stacked"] = None
        factory.train.write_train(
            root, state
        )  # before the record, which reads the train's moves from it
        factory._record_land(root, folder, "stack")
        if why := _amend_record(root, folder):
            return _close_stopped(root, folder, why, _amend_plain(why, folder.name.split("-")[0]))
        return factory.emit({"change": folder.name, "state": "moved", "moves": state["moves"]})

### Call 22

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables; F=plugins/factory/scripts; sed -n 3150,3275p $F/landing.py; sed -n 3335,3400p $F/landing.py; sed -n 3470,3560p $F/landing.py
Exit: 0
Output:
        …}`, its words from the person's ticked line in `decisions.md` (`read_fix_words()`), never from
        the file. None with no file, one the records ledger doesn't vouch for, or one naming no ticked
        `(person, fix)` line."""
        path = folder / factory.train.LAND_FIX_CARRIED
        if not path.is_file() or not factory.vouched(root, folder, path):
            return None
        ask = path.read_text(encoding="utf-8").strip()
        words = read_fix_words(folder, ask) if ask else None
        return {"ask": ask, "words": words} if words is not None else None


    def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
        """The landing review of round `land-<n>`, and the step it takes next: `gate` (the script's
        gate on the change as rebased, before any reviewer, while the base branch names one),
        `accept` (a change with acceptance checks runs them again on its commit as rebased, through
        `factory.py accept`, after the gate; a train's reading adds whether they're cleared to run
        unattended, `checks_clearance()`),
        `review` for the `missing` reviewers (behaviour alone after a clean rebase, every reviewer at
        the run's depth after a resolved conflict or a fix the person asked for, `fixed`), `arbitrate`
        when one asks for changes, `pass` when none is kept, `mend` when every problem is one the

### Call 23

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables; F=plugins/factory/scripts; sed -n 385,425p $F/factory.py; sed -n 2455,2470p $F/factory.py; sed -n 2540,2725p $F/factory.py
Exit: 0
Output:
    @command(
        "start",
        "whether a factory step may start on the change",
        arg("id"),
        arg("--for", dest="purpose", choices=sorted(STARTS), required=True),
        arg("--model", choices=[FABLE], help="show the run with its builder on Fable (454)"),
    )
    def cli_start(root: Path, args) -> int:
        if ENTRY_ID_RE.match(args.id):
            # A register id: the seed form, which opens no change before the yes (261 R4).
            return cmd_seed_start(root, args.id, args.purpose, args.model)
        return cmd_start(root, args.id, args.purpose, args.model)


    def read_rounds(
        folder: Path, reviewers: list[str], kind: str = "round", unrun: dict[str, str] | None = None
    ) -> tuple[list[dict], list[str]]:
        """Every `reviews/round-<N>/`, in order (the landing's `reviews/land-<n>/` with `kind`

### Call 24

Command:
    cd <path-to-clone>/.claude/worktrees/523-lifecycle-tables; F=plugins/factory/scripts; sed -n 6940,7030p $F/factory.py; sed -n 10890,10990p $F/factory.py; grep -n "stage" $F/patch_round.py $F/parking.py $F/holding.py $F/evidence.py $F/run_state.py $F/machine_pool.py | grep -v '"""' | cut -c1-170
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:116:under which every stage is read as the last, but for a `! ` citation's earlier stage a non-zero
    plugins/factory/scripts/evidence.py:117:exit, which a later stage may have given (300). A citation is judged by its latest run, whole or
    plugins/factory/scripts/evidence.py:909:    its pipeline stages and chained commands, split at an unquoted `|`, `&&`, `||`, `;` or
    plugins/factory/scripts/evidence.py:1056:    stage of the last command, that command after a `;` or first, has the call's exit; the last
    plugins/factory/scripts/evidence.py:1057:    stage of any command in the `&&` run after the last `;` or `||` exited 0 when the call did.
    plugins/factory/scripts/evidence.py:1058:    Under `set -o pipefail` (`_pipefail()`, 263), every stage of a pipeline is read as its last,
    plugins/factory/scripts/evidence.py:1059:    but for a `negated` citation's earlier stage a non-zero exit, which a later stage may have
    plugins/factory/scripts/evidence.py:1060:    given (300). None for any other part: a pipeline's earlier stage, or a command whose exit was
    plugins/factory/scripts/evidence.py:1087:    the part is a pipeline's earlier stage with no pipefail (`_piped()`). None when no call has
    plugins/factory/scripts/evidence.py:1358:    `inside` (`inside`, a call kept whole held it), `pipe` (it holds a `|` stage and its text
    plugins/factory/scripts/evidence.py:1463:                return (f"{CITED_PART_RUN} `{whole}`, whose exit is its pipe's last stage's: run "
    plugins/factory/scripts/run_state.py:172:    the change left the base branch, committed on its branch, staged, unstaged or untracked (412,
    plugins/factory/scripts/run_state.py:239:    tier, stage = factory.change_tier(folder), meta.get("stage") or None
    plugins/factory/scripts/run_state.py:249:    # The reconsider line (465 R9) is the person's at `stage: test`, in decide, never a question
    plugins/factory/scripts/run_state.py:414:    elif upgrade and upgrade["round"] > built and stage != "build" and not decision:
    plugins/factory/scripts/run_state.py:418:    elif decision and stage == "build" and not prechecked(root, folder):
    plugins/factory/scripts/run_state.py:422:    elif decision and stage == "build":
    plugins/factory/scripts/run_state.py:423:        # The move to `stage: test` is a step the loop names (272), never one to remember; only
    plugins/factory/scripts/run_state.py:424:        # `stage` writes it, so a change still at `build` reads `handback` until it has run.
    plugins/factory/scripts/machine_pool.py:122:        if factory.run_records.frontmatter(text).get("stage") == "dropped":

### Call 25

Command:
    cat > /tmp/scan523.py <<'E'
    import ast,sys
    from pathlib import Path
    STAGES=("plan","spike","design","build","test","ship","shipped","dropped")
    ps=[*Path("scripts").rglob("*.py"),*Path("plugins/factory/scripts").glob("*.py")]
    for p in ps:
        for fn in ast.parse(p.read_text()).body:
            if not isinstance(fn,ast.FunctionDef):continue
            names=set();reads=False
            for n in ast.walk(fn):
                if isinstance(n,ast.Constant) and n.value=="stage": reads=True
                if isinstance(n,ast.Name) and n.id in("stage",): reads=True
                if isinstance(n,ast.arg) and n.arg=="stage": reads=True
                if isinstance(n,ast.Compare):
                    for c in [n.left,*n.comparators]:
                        for k in ast.walk(c):
                            if isinstance(k,ast.Constant) and k.value in STAGES: names.add(k.value)
            if reads: print(p.stem, fn.name, fn.lineno, sorted(names))
    E
    python3 /tmp/scan523.py | sort | tee /tmp/scan.txt | awk '{print $1}' | uniq -c; cat /tmp/scan.txt
Exit: 0
Output:
    sdlc cmd_groups 3663 ['dropped', 'shipped']
    sdlc cmd_intake 11433 ['dropped', 'ship', 'shipped']
    sdlc cmd_mark_spec 3244 ['dropped', 'shipped']
    sdlc cmd_preflight 11676 []
    sdlc cmd_upgrade 3119 []
    sdlc column 8003 ['dropped', 'plan', 'shipped', 'test']
    sdlc decide_step 7957 ['test']
    sdlc held_step 7940 ['design', 'plan']
    sdlc load_change 1461 ['dropped', 'shipped']
    sdlc needs_of 7799 ['build', 'dropped', 'plan', 'shipped', 'test']
    sdlc next_up 10624 ['dropped', 'shipped']
    sdlc patching_step 7969 ['shipped', 'test']
    sdlc print_status 14100 []
    sdlc recorded_issues 11352 ['dropped']
    sdlc render_issue 8400 []
    sdlc seen_stage 8037 ['build']
    sdlc shipping_of 7559 ['dropped', 'shipped']
    sdlc stalled_of 7899 ['build']
    sdlc stamp_dropped 3349 []
    sdlc stamp_shipped 3334 []

### Call 26

Command:
    sed -n 140,170p scripts/sdlc.py; grep -n "run_records" scripts/sdlc.py | head -12; sed -n 1490,1530p scripts/sdlc.py; sed -n 1700,1790p scripts/sdlc.py; sed -n 2600,2680p scripts/sdlc.py; sed -n 3100,3260p scripts/sdlc.py
Exit: 0
Output:
        return counts if hand is None else {**(counts or {}), **hand}


    def cmd_mark_spec(root: Path, ident: str) -> int:
        """Record the spec a person just approved (307 R5, R6): `spec.md`'s content written into the
        object store by `git hash-object -w`, and the blob id git gives written as `spec_hash:` in
        `intent.md`'s frontmatter, in place by `stamp_shipped`'s rule (an earlier line replaced, else
        one added before the closing `---`), every other byte kept. Refused, writing nothing, on the
        base branch, for an id this checkout's branch doesn't name, a change that isn't Tier 2, one
        at `stage: shipped` or `dropped`, and a `spec.md` missing or still the scaffold. The blob is
        unreferenced, as ship's deep-diff rounds' are: `git gc` may prune it, which close reads as
        no drift known, never as none."""
        home = main_root(root)
        report: dict = {"change": None, "spec_hash": None, "refusals": []}

        def emit(code: int) -> int:
            print(json.dumps(report, indent=2, ensure_ascii=False))
            return code

        git_cfg = load_config(home)[0]["git"]

### Call 27

Command:
    grep -n "^def cmd_ship\b\|^def cmd_drop\b\|^def cmd_new\b" scripts/sdlc.py; F=plugins/factory/scripts; grep -n "^def cmd_restart\|^def restart_state\|^def cmd_write_spec\|^def cmd_precheck\|^def _precheck\|^def cmd_patch\b\|^def _unlanded_shipped\|^def ready\b\|^def _land_readiness" $F/*.py; sed -n 1330,1394p scripts/closing.py
Exit: 0
Output:
            return c
        c.tree, c.branch = found[0]
        c.folder = sdlc.work_dir(c.tree) / c.branch
        c.kind = sdlc._stage(c.folder)
        report.update(change=c.branch, worktree=str(c.tree), branch=c.branch, kind=c.kind)
        return c


    def _close_refusals(c: _Close) -> bool:
        """Whether close refuses the change, each reason added to the report's refusals: not shipped
        or dropped with its reason, a worktree or main checkout not clean, a base branch close
        can't use, a branch that can't fast-forward or carries another change, or a register its
        `Close` commit couldn't write. Checked before anything is written; merged already is a
        rerun's state, not a refusal."""
        main, tree, branch, folder, kind = c.main, c.tree, c.branch, c.folder, c.kind
        report = c.report
        if kind not in ("shipped", "dropped"):
            report["refusals"].append(
                f"{branch} isn't shipped: {folder}/intent.md with stage: shipped is missing. Run "
                "/sdlc:ship first, or /sdlc:drop to drop it."

### Call 28

Command:
    F=plugins/factory; grep -n '"stage",' $F/scripts/autopilot.py $F/scripts/factory.py | head; grep -rn 'factory.py stage\|scripts/factory.py stage\|stage <\|` stage' $F/skills $F/prompts $F/README.md docs/*.md | cut -c1-200; sed -n 7816,7925p $F/scripts/factory.py; sed -n 7116,7215p $F/scripts/factory.py
Exit: 0
Output:
        arg("id"),
    )
    def cli_move(root: Path, args) -> int:
        return cmd_move(root, args.id)


    @memo_call
    def cmd_amend(root: Path, ident: str) -> int:
        """Add a requirement to a Tier 2 spec, once the person's answer to a blocking decision said
        so (378 R11, R12): refused unless `verdicts` names `amend`, and for a line autopilot decided
        or a Tier 1 change. One fixed edit of `spec.md` (`amend_spec()`), no model in it; a rerun finds
        the `(added by D<n>)` item, and `verdicts` names `amend` no more. Commits nothing, and writes
        nothing else."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        out = {"change": folder.name}
        if change_tier(folder) != 2:
            return emit({**out, "refusals": ["amend takes a Tier 2 change: a Tier 1 has no "
                                             "numbered requirements to add to"]}, 1)  # fmt: skip

### Call 29

Command:
    sed -n 6225,6420p scripts/sdlc.py; sed -n 6690,6860p scripts/sdlc.py
Exit: 0
Output:
        out = _git(root, "worktree", "list", "--porcelain") or ""
        found: list[tuple[Path, str]] = []
        path: Path | None = None
        for line in out.splitlines():
            if line.startswith("worktree "):
                path = Path(line[len("worktree ") :])
            elif line.startswith("branch refs/heads/") and path is not None:
                found.append((path, line[len("branch refs/heads/") :]))
        return found


    def _stage(folder: Path) -> str | None:
        """The stage the folder's intent.md says; None when it has none that parses."""
        intent = folder / "intent.md"
        if not intent.is_file():
            return None
        try:
            return frontmatter.load(intent).get("stage")
        except Exception:
            return None

### Call 30

Command:
    F=plugins/factory/scripts; sed -n 180,262p $F/patch_round.py; sed -n 300,370p $F/patch_round.py; sed -n 2290,2345p $F/landing.py; sed -n 2654,2790p $F/landing.py; sed -n 385,416p $F/parking.py; sed -n 3505,3560p $F/factory.py
Exit: 0
Output:
        record = restart_path(folder, rnd).relative_to(folder).as_posix()
        return {
            "archive": archive, "round": rnd,
            "reconsider": run_records.reconsider_section(text) is not None,
            "reasons": text, "record": record, "under_way": under_way,
        }, None  # fmt: skip


    def answer_version(answer: str) -> tuple[str, str | None]:
        """An answer's words and the version it approved (`VERSION_RE`), or the whole answer and
        None: the one place the ` @ <version>` form is parsed (274)."""
        m = run_records.VERSION_RE.match(answer)
        return (m.group(1), m.group(2)) if m else (answer, None)


    def read_ledger(folder: Path) -> list[dict]:
        """`decisions.md` as records: id, who raised it and when, blocking or default, the question,
        the person's answer once the line is ticked, and `superseded_by`, the default that replaced
        it. `decided` is a ticked line the person answered, `open` an unticked one: a superseded line
        is neither, so no reader counts it as assumed or as the person's word, and nor is a line the

### Call 31

Command:
    cat tests/train_driver.py | head -150; grep -n "copytree\|template\|worktree repair\|scope=\"" tests/test_train.py tests/test_land.py tests/factory_helpers.py tests/test_board.py tests/test_status.py tests/test_close*.py | head -40; wc -l tests/factory_helpers.py; grep -n "^def \|^[A-Z_]* = " tests/factory_helpers.py
Exit: 0
Output:
    296:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    308:def _gate(root, capsys) -> tuple[int, dict]:
    312:def _fixed(root: Path, n: int = 1) -> None:
    322:def _step(root: Path) -> Path:
    326:def _fields(root: Path) -> dict:
    333:RECONSIDERED = (
    340:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    350:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    360:def _commit_on_main(root: Path, name: str, text: str) -> None:
    366:def _files(folder: Path) -> dict[str, bytes]:
    374:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    380:UPGRADE_Q = (
    383:UPGRADE_LINE = (
    389:def _tier1_run(
    404:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    419:PSI = "some avg10={} avg60=0.00 avg300=0.00 total=1\nfull avg10=0.00 avg60=0.00 total=0\n"
    420:MEMINFO = "MemTotal:       {} kB\nMemFree:          1000 kB\nMemAvailable:   {} kB\n"
    421:PRESSURE_SAMPLES = [
    456:ANSWER_LEDGER = (
    461:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 32

Command:
    sed -n 540,960p tests/test_deploy.py
Exit: 0
Output:
    def test_deployed_refuses_a_running_deploy(tmp_path, capsys, monkeypatch) -> None:
        """488 R12: while a close holds the change's deploy lock, `deployed` refuses, saying its
        deploy is running, and writes nothing; once it is free, it removes the entry."""
        root = _repo(tmp_path, "")
        _owe(root, "009-other", DEPLOYING)
        before = (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes()
        monkeypatch.chdir(root)
        capsys.readouterr()
        fd = _held(root, "009-other")
        try:
            assert sdlc.cmd_deployed(root, "009") == 1
        finally:
            os.close(fd)
        [why] = json.loads(capsys.readouterr().out)["refusals"]
        assert "009-other" in why and "running" in why, why
        assert (sdlc.git_common_dir(root) / sdlc.DEPLOY_RECORD).read_bytes() == before
        assert sdlc.cmd_deployed(root, "009") == 0
        assert _record(root) == {}

### Call 33

Command:
    grep -n "^def \|^class \|^@pytest.fixture\|^[A-Z_]* = " tests/test_train.py | head -150
Exit: 0
Output:
    2915:def _committed_step(root: Path, name: str) -> dict:
    2927:def test_train_run_stops_on_a_hand_written_record(tmp_path, capsys, monkeypatch, record, n) -> None:
    2966:def test_train_run_records_each_step(tmp_path, capsys, monkeypatch) -> None:
    3001:def test_the_loop_runs_only_its_named_commands() -> None:
    3026:def _stubbed_loop(
    3047:def _step(nxt: str, **parts) -> dict:
    3052:def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:
    3071:def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None:
    3081:LOCKED = (
    3087:def _answers(monkeypatch, results: list[dict]) -> list:
    3103:def test_train_run_retries_a_step_that_met_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    3118:def test_train_run_stops_naming_the_lock_once_its_tries_are_spent(
    3138:def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    3161:def test_train_run_never_retries_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    3175:def test_train_run_stops_at_an_agents_problem(tmp_path, capsys, monkeypatch) -> None:
    3185:def test_train_run_stops_at_a_resolve_with_no_conflict(tmp_path, capsys, monkeypatch) -> None:
    3196:def test_train_run_stops_at_the_trains_stop(tmp_path, capsys, monkeypatch) -> None:
    3207:def test_train_run_never_runs_a_prompted_command(tmp_path, capsys, monkeypatch) -> None:
    3226:def test_train_run_stops_at_a_kept_change_and_resumes(tmp_path, capsys, monkeypatch) -> None:
    3269:def test_a_refusal_whose_cause_is_removed_resumes_at_its_step(tmp_path, capsys, monkeypatch):

### Call 34

Command:
    sed -n 36,70p tests/test_train.py; sed -n 805,870p tests/test_train.py; sed -n 947,990p tests/test_train.py; sed -n 3026,3050p tests/test_train.py; sed -n 100,135p tests/factory_helpers.py; sed -n 180,195p tests/factory_helpers.py; sed -n 268,300p tests/factory_helpers.py; sed -n 340,360p tests/factory_helpers.py
Exit: 0
Output:
        """A run whose rounds ran out with a change kept every round, escalated by the approver."""
        for n in range(1, rounds + 1):
            _round(root, n, code="CHANGES")
            _verified(root, n, kept=[f"code: code fix {n}"])
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text(decision, encoding="utf-8")
        return folder


    def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_restart, root, "008", words)


    # ---------------------------------------------------------------- a build starts current (101)


    needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")


    def _commit_on_main(root: Path, name: str, text: str) -> None:

### Call 35

Command:
    sed -n 205,240p docs/CONTRIBUTING.md; grep -n "^#\|flowchart\|mermaid" docs/PROCESS.md; grep -n "flowchart\|mermaid" -B4 -A12 tests/test_feature_map.py | head -60; sed -n 1690,1712p plugins/factory/README.md; sed -n 990,1020p tests/test_modules.py; grep -n "^def test" tests/test_modules.py
Exit: 0
Output:
    2613:def test_landed_tip_reads_a_put_back_tip() -> None:
    2630:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    2644:def test_the_evidence_clone_mark_is_the_factorys() -> None:
    2651:def test_the_bands_figures_are_autopilots(tmp_path) -> None:
    2676:def test_autopilot_note_line_copy_matches(tmp_path) -> None:
    2695:def test_agents_md_names_every_state_write() -> None:
    2711:def test_the_readme_names_cores_reads_of_the_factory() -> None:
    2745:def test_the_held_record_is_one_name(tmp_path, text) -> None:
    2759:def test_held_since_reads_as_the_hold_does(tmp_path, text) -> None:
    2772:def test_held_step_names_an_approved_run() -> None:
    2826:def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:
    2845:def test_a_stray_byte_in_the_ledger_reads_past_it(tmp_path) -> None:
    2865:def test_run_records_reads_file_or_empty_through_one_helper() -> None:
    2913:def test_decide_waits_are_the_gaps_before_an_answered_run() -> None:
    2938:def test_round_gates_count_only_rounds_up_to_ready() -> None:
    2973:def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:
    2989:def test_core_reads_a_slow_gate_step_as_the_factory_does(tmp_path, capsys) -> None:
    3019:def test_core_reads_an_ask_record_as_the_factory_does(tmp_path) -> None:
    3052:def test_answer_tasks_are_the_factorys() -> None:
    3060:def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:

### Call 36

Command:
    grep -n "_beside\|_load_beside\|spec_from_file_location\|^run_records\|^metrics = \|^updates = " scripts/sdlc.py | head -20; sed -n 60,140p scripts/sdlc.py | head -75; grep -n "run_records = \|^COMMANDS\|class Command\|specs" scripts/sdlc.py plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        for name in [*HELP_ORDER, *(n for n in COMMANDS if n not in HELP_ORDER)]:
            entry = COMMANDS[name]
            p = sub.add_parser(name, help=entry.about)
            for spec in entry.specs:
                if spec[0] == "group":
                    group = p.add_mutually_exclusive_group(required=spec[1])
                    for _, names, kwargs in spec[2]:
                        group.add_argument(*names, **kwargs)
                else:
                    p.add_argument(*spec[1], **spec[2])
    scripts/sdlc.py:87:class Command:
    scripts/sdlc.py:90:    def __init__(self, run, about: str, specs: tuple) -> None:
    scripts/sdlc.py:91:        self.run, self.about, self.specs = run, about, specs
    scripts/sdlc.py:94:COMMANDS: dict[str, Command] = {}
    scripts/sdlc.py:107:def command(name: str, about: str, *specs: tuple):
    scripts/sdlc.py:114:        COMMANDS[name] = Command(run, about, specs)
    scripts/sdlc.py:128:        for spec in entry.specs:
    scripts/sdlc.py:9977:run_records = _load_run_records()
    scripts/sdlc.py:12932:            ["git", "-C", str(home), "--literal-pathspecs", *args],
    scripts/sdlc.py:12937:            _git(home, "--literal-pathspecs", "reset", "-q", "--", *paths)

### Call 37

Command:
    cat > .sdlc/work/523-lifecycle-tables/plan.md <<'E'
    ---
    id: 523
    slug: lifecycle-tables
    kind: plan
    created: 2026-12-22
    updated: 2026-12-22
    ---

    # 523 — The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests · plan

    > Written after reading the code, before any of it changed. Kept true to what was built.

    ## Files to change

    - `scripts/run_records.py`: `DEPLOY_LIFECYCLE`, `TRAIN_LIFECYCLE`, `MEMBER_LIFECYCLE` and
      `STAGE_LIFECYCLE` beside `PATCH_LIFECYCLE`, with `deploy_state()`, `train_state()`,
      `member_state()` and `may_run()` (the states a command may start from: its transitions' and the
      table's `stays`). Pure: each takes what the caller read.
    - `scripts/sdlc.py`: `run_records` loads above `STAGES`, which is read from the table, with
      `PLAN_REQUIRED_FROM`, `SPEC_REQUIRED_FROM` and `UPGRADE_FROM`; `deploys_of()` asks
      `deploy_state()`; `cmd_ship()` refuses a dropped change (R16).
    - `scripts/closing.py`: `_open_deploys()` reads `closes` from the deploy table, `_close_refusals()`
      from the stage table.
    - `plugins/factory/scripts/factory.py`: `STAGES`, `STARTS` and `HOLDS` read from the table;
      `cmd_stage()` refuses an undeclared move (R15); `train_refusal()`, asked by `_start_out()` and
      `cmd_restart()` (R11); `cmd_upgrade()`, `cmd_fresh()` and `cmd_restart()` read where they start.
    - `plugins/factory/scripts/patch_round.py`: `patch_offer()` reads `patches`; `cmd_patch()` asks
      `train_refusal()`.
    - `plugins/factory/scripts/landing.py`, `parking.py`: `cmd_precheck()`, `_land_readiness()` and
      `ready()` read `prechecks` and `lands`.
    - `plugins/factory/scripts/train.py`: `train_live()` asks `member_state()`; `_train_begin()` reads
      `begins`.
    - `tests/lifecycles.py` (new): the shared harness: a table is well formed, commands make their
      declared moves alone, cells, the source scan, the diagram.
    - `tests/test_lifecycles.py` (new): the harness's own tests on a sample table (R1), the rule over
      every `_LIFECYCLE` table (R2), and the diagrams (R19).
    - `tests/test_patch_lifecycle.py`: moved onto the harness, its cells unchanged.
    - `tests/test_deploy_lifecycle.py`, `tests/test_train_lifecycle.py`,
      `tests/test_stage_lifecycle.py` (new): each lifecycle's fixtures and cells.
    - `docs/PROCESS.md` (*Lifecycles*), `docs/CONTRIBUTING.md` (one section on all the tables),
      `AGENTS.md`, `plugins/factory/README.md`.
    - `.sdlc/work/523-lifecycle-tables/checks.md` (new): `the docs name each table` (R20).

    Reused, not re-derived: `factory_helpers` (a change at a stage, `_gate_config`, `_escalated`),
    `train_driver` and `in_process` (a train's steps in process), `test_deploy.py`'s way of holding a
    lock (another descriptor in the same process, which `flock` treats as another holder),
    `deploy_running()`, `train_running()`, `patch_offer()`, `restart_state()`.

    ## Work order

    Each step ends with its own tests green.

    1. **The harness.** `tests/lifecycles.py` out of `test_patch_lifecycle.py`; `test_lifecycles.py`
       shows each check failing on a sample. R1, R2.
    2. **The deploy.** Table and `deploy_state()`, readers' cells, `_open_deploys()` on `closes`. R3-R6.
    3. **The train.** Both tables and their state functions, `begins`, then the build's guard. R7-R11.
    4. **The stages.** Load order in `sdlc.py`; `STAGES` and the guards from the table; then the two
       guard fixes, `stage` and `ship`. R12-R18.
    5. **The docs.** Diagrams, CONTRIBUTING, AGENTS.md, the README, `checks.md`. R19-R21.

    ## Tests

    - R1: `test_lifecycles.py`, one test for each way the sample table is broken.
    - R2: `test_lifecycles.py`, over every `_LIFECYCLE` name in `run_records.py`.
    - R3-R6: `test_deploy_lifecycle.py`: the state from a real record and lock, the trail of `close` and
      `deployed`, the cells and the scan, `closes`.
    - R7-R11: `test_train_lifecycle.py`: the same for the train and its members, `begins`, `builds`.
    - R12-R18: `test_stage_lifecycle.py`: names and order, no literal list, each guard followed, the
      moves, `stage`'s and `ship`'s refusals, the three kinds of reader, each guard in every stage.
    - R19: `test_lifecycles.py`: each diagram drawn from its table, compared with the doc.
    - R20: `checks.md`, *the docs name each table*.
    - R21: `tests/test_modules.py`, unchanged.

    ## Rollback

    `git revert` undoes all of it. Nothing is stored in a new shape: no record, state file or
    frontmatter value changes, so a train, a deploy or a change in flight reads the same before and
    after. The three refusals (R11, R15, R16) go with the revert.
    E
    sed -n 9940,9980p scripts/sdlc.py; grep -n "^PLUGIN_DIR" scripts/sdlc.py; grep -n "run_records = \|_load_records\|^STAGES" plugins/factory/scripts/factory.py; sed -n 1954,2012p tests/test_modules.py
Exit: 0
Output:
            if not isinstance(node, kinds)
            and not (isinstance(node, ast.Expr) and id(node.value) in docs)
        ]
        assert not acts, f"the module does more than define names at load: lines {acts}"
        imported = {
            (alias.asname or alias.name).split(".")[0]
            for node in tree.body
            if isinstance(node, ast.Import | ast.ImportFrom)
            for alias in node.names
        }
        own = _defined(tree) | imported
        sdlc = _load("sdlc_records_test", SDLC_PY)
        factory = _load("factory_run_records_test", FACTORY_PY)
        for script, mod in (("sdlc", sdlc.run_records), ("factory", factory.run_records)):
            bound = {k for k in vars(mod) if not k.startswith("__")} - own
            assert not bound, f"{script} binds {sorted(bound)} into the module"
        assert sdlc.run_records is not factory.run_records, "each script loads its own"
        mine = Path(sdlc.run_records.__file__).resolve()
        assert mine == Path(factory.run_records.__file__).resolve() == RECORDS_PY.resolve()
        assert mine == factory.sdlc_path()[0].parent.resolve() / "run_records.py"

### Call 38

Command:
    cat > tests/test_lifecycles.py <<'E'
    """The harness every lifecycle's tests share (523), `tests/lifecycles.py`, shown to fail on each way
    a sample table can be wrong; and the rule every `_LIFECYCLE` table in `run_records.py` keeps."""

    from __future__ import annotations

    import ast

    import lifecycles
    import pytest
    from factory_helpers import factory, sdlc

    pytestmark = pytest.mark.portable
    TABLES = lifecycles.tables(factory.run_records)
    # A lamp: `press` lights it and puts it out, `break` ends it.
    LAMP = {
        "states": ("lit", "broken"),
        "transitions": ((None, "lit", "press"), ("lit", None, "press"), ("lit", "broken", "break --now")),
        "reads": (None, "lit"),
    }  # fmt: skip
    SCRIPT = {"press": set(), "break": {"--now"}}


    def _lamp(state: str | None, command: str, way) -> list[str | None]:
        """What each command does to a lamp, as its trail."""
        after = {(None, "press"): "lit", ("lit", "press"): None, ("lit", "break --now"): "broken"}
        return [state, after.get((state, command), state)]


    def test_a_table_well_formed_has_no_problem() -> None:
        """R1: the sample as it stands passes each check, so each failure below is its own fault's."""
        assert lifecycles.malformed(LAMP, [SCRIPT]) == []
        assert lifecycles.wrong_moves(LAMP, _lamp) == []


    @pytest.mark.parametrize(
        ("change", "said"),
        [
            ({"transitions": ((None, "dim", "press"),)}, "None to dim by press: no state dim"),
            ({"transitions": (("dim", "lit", "press"),)}, "dim to lit by press: no state dim"),
            ({"transitions": ((None, "lit", "shout"),)}, "None to lit by shout: no such command"),
            ({"transitions": ((None, "lit", "press --hard"),)},
             "None to lit by press --hard: no such command"),
            ({"reads": ("dim",)}, "reads: no state dim"),
            ({"reads": ((1, "lit"), (2, "dim"))}, "reads: no state dim"),
            ({"stays": (("dim", "press"),)}, "stays: no state dim"),
            ({"states": ("lit", None, "broken")}, "None is no record, never a state"),
        ],
    )  # fmt: skip
    def test_a_malformed_table_is_named(change, said) -> None:
        """R1, R2: a transition or a guard naming a state the table doesn't declare, and a command
        no script registers with the flags it names, are each a problem."""
        assert said in lifecycles.malformed({**LAMP, **change}, [SCRIPT])


    def test_by_hand_is_no_command() -> None:
        """R2: a `by hand` row names no command, so none is asked for, and no run is owed for it."""
        table = {**LAMP, "transitions": (*LAMP["transitions"], ("broken", None, lifecycles.BY_HAND))}
        assert lifecycles.malformed(table, [SCRIPT]) == []
        assert lifecycles.wrong_moves(table, _lamp) == []


    def test_a_move_not_declared_or_never_seen_is_named() -> None:
        """R1: a command that makes a move the table doesn't declare, a declared move no run reaches,
        and a run that didn't start in its state, are each a problem."""
        less = {**LAMP, "transitions": LAMP["transitions"][:2] + (("broken", "lit", "break --now"),)}
        assert lifecycles.wrong_moves(less, _lamp) == [
            "break --now moves lit to broken, which the table doesn't declare",
            "never seen: broken to lit by break --now",
        ]
        stuck = lifecycles.wrong_moves(LAMP, lambda state, command, way: [state, state])
        assert stuck == [f"never seen: {a} to {b} by {by}" for a, b, by in LAMP["transitions"]]
        astray = lifecycles.wrong_moves(LAMP, lambda s, c, w: ["lit", *_lamp(s, c, w)[1:]])
        assert "the run of press in None starts in lit" in astray


    def test_a_step_on_the_way_is_checked_too() -> None:
        """R4: a command that makes several moves in one run is checked at each, not at its end."""
        through = lifecycles.wrong_moves(LAMP, lambda s, c, w: [*_lamp(s, c, w), "broken", s])
        assert "press moves lit to broken, which the table doesn't declare" in through


    def test_a_missing_or_wrong_cell_is_named() -> None:
        """R1: a reader with no cell for a declared state, and one whose answer isn't its cell."""
        readers = {
            "one": (lambda state: "on" if state == "lit" else "off",
                    {None: "off", "lit": "on", "broken": "gone"}),
            "two": (lambda state: "", {None: "", "lit": ""}),
        }  # fmt: skip
        assert lifecycles.missing_cells(LAMP, readers) == ["broken in two"]
        said = lifecycles.wrong_cells(readers, "broken", lambda ask: ask("broken"))
        assert said == ["one in broken says 'off', its cell 'gone'",
                        "two in broken says '', its cell 'no cell'"]  # fmt: skip
        assert lifecycles.wrong_cells(readers, "lit", lambda ask: ask("lit")) == []


    def test_an_unlisted_reader_is_named() -> None:
        """R1: a function the scan finds and no list names, and one listed that reads no more."""
        source = "def one():\n    return lamp()\n\n\ndef two():\n    return 1\n\n\ndef lamp():\n    pass\n"

        def reads(module: str, fn: ast.AST) -> bool:
            return "lamp" in lifecycles.called(fn)

        assert lifecycles.found_in("room", source, reads) == {"room.one"}
        assert lifecycles.unlisted({"room.one"}, {"room.two"}) == [
            "room.one reads the state: list it", "room.two is listed and reads it no more"
        ]  # fmt: skip
        assert lifecycles.unlisted({"room.one"}, {"room.one"}, set()) == []


    def test_the_diagram_draws_every_transition() -> None:
        """R19: a state is a node, no record the start and end, each move an arrow, two commands
        between the same two on one; one command's moves to one state from three or more states one
        arrow from a node naming them."""
        table = {
            "states": ("lit", "dim", "under way", "broken"),
            "transitions": (
                (None, "lit", "press"), ("lit", "under way", "press"), ("lit", "under way", "turn"),
                ("lit", "broken", "drop"), ("dim", "broken", "drop"), ("under way", "broken", "drop"),
                ("broken", None, "bin"),
            ),
        }  # fmt: skip
        assert lifecycles.diagram(table) == (
            "stateDiagram-v2\n"
            "    lit\n"
            "    dim\n"
            '    state "under way" as under_way\n'
            "    broken\n"
            '    state "lit, dim or under way" as any_1\n'
            "    [*] --> lit: press\n"
            "    lit --> under_way: press, turn\n"
            "    any_1 --> broken: drop\n"
            "    broken --> [*]: bin\n"
        )


    @pytest.mark.parametrize("name", sorted(TABLES))
    def test_every_table_is_well_formed(name) -> None:
        """R2: every table in `run_records.py`, found by its `_LIFECYCLE` suffix, names only states it
        declares, and only commands `sdlc.py` or `factory.py` registers with the flags it names."""
        scripts = [lifecycles.registered(sdlc), lifecycles.registered(factory)]
        assert lifecycles.malformed(TABLES[name], scripts) == []
    E
    uv run --group dev pytest -q tests/test_lifecycles.py 2>&1 | tail -5
Exit: 0
Output:
    E   ModuleNotFoundError: No module named 'lifecycles'
    =========================== short test summary info ============================
    ERROR tests/test_lifecycles.py
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.08s

### Call 39

Command:
    cat > tests/lifecycles.py <<'E'
    """What the tests of every lifecycle table share (523): `run_records.py` declares each lifecycle
    once, as a dict of its `states`, its `transitions` (from, to, the command that makes it) and its
    guards, and each `tests/test_<name>_lifecycle.py` holds the code to one with the checks here.

    A guard is a key naming a step, holding the states that step may go ahead in, each a state or a
    `(tier, state)` pair. `stays`, the one key that is no guard, holds each `(state, command)` a command
    may run in without moving it. `None` is no record: where a transition may start or end, never one of
    the `states`.

    Each check returns what is wrong, one line a problem, so a test asserts there is none and says what
    to do when there is; `tests/test_lifecycles.py` shows each one failing on a sample. The state itself
    is never stored: a test builds a real record and asks the reader. Not a test module, and it loads no
    script: a caller passes in what it loaded.
    """

    from __future__ import annotations

    import ast
    import re
    from collections.abc import Callable, Iterable
    from itertools import pairwise
    from pathlib import Path

    ROOT = Path(__file__).resolve().parents[1]
    # A move a person makes by editing the record: no command makes it, so none is asked for.
    BY_HAND = "by hand"
    # A table's keys that are no guard.
    SHAPE = ("states", "transitions", "stays")


    def tables(records) -> dict[str, dict]:
        """Every lifecycle table module `records` declares, by name, found by its suffix."""
        return {name: value for name, value in vars(records).items() if name.endswith("_LIFECYCLE")}


    def states(table: dict) -> tuple[str | None, ...]:
        """Every state a fixture is built in: no record, then each the table declares."""
        return (None, *table["states"])


    def commands(table: dict) -> list[str]:
        """The commands the table's transitions name, `by hand` aside, in the table's order."""
        named = (by for _, _, by in table["transitions"] if by != BY_HAND)
        return list(dict.fromkeys(named))


    def guards(table: dict) -> dict[str, tuple]:
        return {key: value for key, value in table.items() if key not in SHAPE}


    # ---------------------------------------------------------------- the declaration


    def registered(script) -> dict[str, set[str]]:
        """Each command `script` registers, with every flag and argument its parser takes."""
        found = {}
        for name, command in script.COMMANDS.items():
            taken = set()
            for spec in command.specs:
                for each in spec[2] if spec[0] == "group" else (spec,):
                    taken |= set(each[1])
            found[name] = taken
        return found


    def malformed(table: dict, scripts: list[dict[str, set[str]]]) -> list[str]:
        """Each transition, guard or `stays` pair that names a state the table doesn't declare, and
        each command no one of `scripts` (`registered()`) has with the flags it names."""
        known, problems = states(table), []
        if None in table["states"]:
            problems.append("None is no record, never a state")

        def real(command: str) -> bool:
            name, *flags = command.split()
            return command == BY_HAND or any(set(flags) <= s[name] for s in scripts if name in s)

        for source, to, command in table["transitions"]:
            said = f"{source} to {to} by {command}"
            problems += [f"{said}: no state {s}" for s in (source, to) if s not in known]
            problems += [] if real(command) else [f"{said}: no such command"]
        for state, command in table.get("stays", ()):
            problems += [f"stays: no state {state}"] if state not in known else []
            problems += [] if real(command) else [f"stays: {command}: no such command"]
        for guard, allowed in guards(table).items():
            named = [each[1] if isinstance(each, tuple) else each for each in allowed]
            problems += [f"{guard}: no state {s}" for s in named if s not in known]
        return problems


    # ---------------------------------------------------------------- the moves


    def wrong_moves(
        table: dict,
        run: Callable[[str | None, str, object], Iterable[str | None]],
        ways: dict[tuple[str | None, str], tuple] | None = None,
    ) -> list[str]:
        """Run each command in each state and say what the table has wrong. `run(state, command, way)`
        builds a record in `state`, runs `command` on it and returns the trail of states it saw, the
        first the one it built; `ways` gives the pairs that can end more than one way each of theirs
        (one run, `way` None, for any other). Every step of a trail must be a declared move, so a pair
        with none leaves the state as it was, and every declared move must be seen."""
        declared, seen, problems = set(table["transitions"]), set(), []
        for state in states(table):
            for command in commands(table):
                for way in (ways or {}).get((state, command), (None,)):
                    trail = list(run(state, command, way))
                    if trail[0] != state:
                        problems.append(f"the run of {command} in {state} starts in {trail[0]}")
                    for source, to in pairwise(trail):
                        if source == to:
                            continue
                        seen.add((source, to, command))
                        if (source, to, command) not in declared:
                            problems.append(
                                f"{command} moves {source} to {to}, which the table doesn't declare"
                            )
        owed = [row for row in table["transitions"] if row[2] != BY_HAND and row not in seen]
        return problems + [f"never seen: {a} to {b} by {by}" for a, b, by in owed]


    # ---------------------------------------------------------------- the readers


    def missing_cells(table: dict, readers: dict[str, tuple]) -> list[str]:
        """Each declared state, no record included, a reader has no cell for. `readers` is
        `{"<module>.<function>": (ask, {state: answer})}`."""
        return [
            f"{state} in {name}"
            for name, (_, cells) in readers.items() for state in states(table) if state not in cells
        ]  # fmt: skip


    def wrong_cells(readers: dict[str, tuple], state: str | None, answer: Callable) -> list[str]:
        """Each reader whose answer in `state` isn't its cell; `answer(ask)` asks one."""
        problems = []
        for name, (ask, cells) in readers.items():
            said, cell = answer(ask), cells.get(state, "no cell")
            if said != cell:
                problems.append(f"{name} in {state} says {said!r}, its cell {cell!r}")
        return problems


    def called(fn: ast.AST) -> set[str]:
        """The name of every function `fn` calls, whatever it is reached through."""
        calls = (n.func for n in ast.walk(fn) if isinstance(n, ast.Call))
        return {getattr(f, "attr", getattr(f, "id", None)) for f in calls} - {None}


    def keys_read(fn: ast.AST) -> set[str]:
        """Every key `fn` reads by name, `x["key"]` or `x.get("key")`; one it only writes is none."""
        found = set()
        for node in ast.walk(fn):
            if isinstance(node, ast.Subscript) and isinstance(node.ctx, ast.Load):
                key = node.slice
            elif isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "get" and node.args:
                key = node.args[0]
            else:
                continue
            if isinstance(key, ast.Constant) and isinstance(key.value, str):
                found.add(key.value)
        return found


    def functions(module: str, source: str) -> dict[str, ast.AST]:
        """Each top-level function of script `module`, as `<module>.<name>`, its nested ones in it."""
        kinds = (ast.FunctionDef, ast.AsyncFunctionDef)
        return {f"{module}.{fn.name}": fn for fn in ast.parse(source).body if isinstance(fn, kinds)}


    def found_in(module: str, source: str, reads: Callable[[str, ast.AST], bool]) -> set[str]:
        return {name for name, fn in functions(module, source).items() if reads(module, fn)}


    def all_functions() -> dict[str, ast.AST]:
        """Every top-level function of both plugins' scripts."""
        found: dict[str, ast.AST] = {}
        for folder in (ROOT / "scripts", ROOT / "plugins" / "factory" / "scripts"):
            for path in sorted(folder.rglob("*.py")):
                found |= functions(path.stem, path.read_text(encoding="utf-8"))
        return found


    def found_in_scripts(reads: Callable[[str, ast.AST], bool]) -> set[str]:
        """Every function in both plugins' scripts that `reads(module, function)` says reads a state."""
        return {name for name, fn in all_functions().items() if reads(name.split(".")[0], fn)}


    def unlisted(found: set[str], *lists: Iterable[str]) -> list[str]:
        """Each reader the scan found that no list names, and each listed that it no longer finds."""
        listed = set().union(*lists)
        return [f"{name} reads the state: list it" for name in sorted(found - listed)] + [
            f"{name} is listed and reads it no more" for name in sorted(listed - found)
        ]


    # ---------------------------------------------------------------- the diagram


    def _node(state: str | None) -> str:
        return "[*]" if state is None else re.sub(r"\W+", "_", state)


    def diagram(table: dict) -> str:
        """The table as Mermaid's `stateDiagram-v2`, no record its start and end: an arrow for each
        move, two commands between the same two states on one, and one command's moves to one state
        from three or more states one arrow, from a node naming them."""
        sources: dict[tuple, list] = {}
        for source, to, command in table["transitions"]:
            sources.setdefault((to, command), []).append(source)
        groups: dict[tuple, str] = {}
        arrows: dict[tuple[str, str], list[str]] = {}
        for (to, command), froms in sources.items():
            named = tuple(s for s in froms if s is not None)
            many = named if len(named) >= 3 else ()
            nodes = [_node(s) for s in froms if s not in many]
            if many:
                nodes.append(groups.setdefault(many, f"any_{len(groups) + 1}"))
            for node in nodes:
                arrows.setdefault((node, _node(to)), []).append(command)
        lines = [
            _node(s) if _node(s) == s else f'state "{s}" as {_node(s)}' for s in table["states"]
        ]
        lines += [f'state "{", ".join(g[:-1])} or {g[-1]}" as {node}' for g, node in groups.items()]
        lines += [f"{a} --> {b}: {', '.join(by)}" for (a, b), by in arrows.items()]
        return "stateDiagram-v2\n" + "".join(f"    {line}\n" for line in lines)
    E
    uv run --group dev pytest -q tests/test_lifecycles.py 2>&1 | tail -30
Exit: 0
Output:
    ................                                                         [100%]
    16 passed in 22.92s

### Call 40

Command:
    cat > /tmp/edit523.py <<'E'
    from pathlib import Path
    p=Path("tests/test_patch_lifecycle.py"); t=p.read_text()
    def cut(a,b,new):
        global t
        i=t.index(a); j=t.index(b,i); t=t[:i]+new+t[j:]
    t=t.replace("""import ast
    from pathlib import Path

    import pytest
    ""","""import ast
    from pathlib import Path

    import lifecycles
    import pytest
    """)
    t=t.replace('it from one to the next and which of them a landing may take, and these hold the code to it. A state\nadded','it from one to the next and which of them a landing may take, and these hold the code to it with the\nchecks every lifecycle shares (`tests/lifecycles.py`, 523). A state added')
    t=t.replace("""STATES = (None, *LIFECYCLE["states"])
    COMMANDS = sorted({command for _, _, command in LIFECYCLE["transitions"]})
    ""","""STATES = lifecycles.states(LIFECYCLE)
    """)
    cut("@pytest.mark.portable\ndef test_every_transition_names","def _green(","")
    cut("def test_each_command_makes_its_declared","# ------------------------------------------",'''def test_each_command_makes_its_declared_transitions_and_no_other(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R10: each declared command, run on a change in each state, ends in a state declared for that
        pair, and leaves the state as it was where none is; every declared transition is reached."""
        monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])

        def trail(state: str | None, command: str, way) -> list[str | None]:
            name, *flags = command.split()
            root, folder = _at(tmp_path / f"{state}-{name}-{way and way.__name__}", state)
            seen = [_state(root, folder)]
            if way:
                way(root, folder, capsys)
            args = factory._parser("", True).parse_args([name, "008", *flags])
            _run(capsys, factory.COMMANDS[name].run, root, args)
            return [*seen, _state(root, folder)]

        assert lifecycles.wrong_moves(LIFECYCLE, trail, WAYS) == []


    ''')
    cut("def _missing(lifecycle","@pytest.mark.parametrize(\"state\", STATES)\ndef test_every_reader_says",'''@pytest.mark.portable
    def test_every_reader_has_a_cell_for_every_state() -> None:
        """R11: a state declared and left out of a reader is named."""
        gone = lifecycles.missing_cells(LIFECYCLE, READERS)
        assert not gone, "no cell for " + ", ".join(gone)


    ''')
    cut("    said = {name: ask(root","def _reads_the_state",'''    wrong = lifecycles.wrong_cells(
            READERS, state, lambda ask: ask(root, folder, lambda fn, *args: _run(capsys, fn, *args))
        )
        assert not wrong, wrong


    ''')
    cut("def _reads_the_state","# ---------------------------------------------------------------- the landing's guard",'''def _reads(module: str, fn: ast.AST) -> bool:
        """Whether function `fn` of script `module` reads a patch round's state: it calls
        `patch_state()` or `patch_reading()`, or, in `sdlc.py` and `board.py`, which are handed the
        reading, takes a `patch` or `patch_rounds` key."""
        handed = {"patch", "patch_rounds"} if module in ("sdlc", "board") else set()
        asked = lifecycles.called(fn) & {"patch_state", "patch_reading"}
        return bool(asked or lifecycles.keys_read(fn) & handed)


    @pytest.mark.portable
    def test_no_reader_of_the_state_is_left_out_of_the_table() -> None:
        """R12: every function in the scripts that reads a patch round's state is in the table or passes
        it on, and neither names one that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def called(r, f):\\n    return factory.patch_state(r, f)\\n"
            "def got(rec):\\n    return (rec.get('patch') or {}).get('state')\\n"
            "def taken(rec):\\n    return [r['state'] for r in rec['patch_rounds']]\\n"
            "def written(rec):\\n    rec['patch'] = None\\n"
            "def other(rec):\\n    return rec['stage']\\n"
        )
        found = lifecycles.found_in("board", sample, _reads)
        assert found == {"board.called", "board.got", "board.taken"}
        assert lifecycles.found_in("landing", sample, _reads) == {"landing.called"}, (
            "a config's `patch` is none"
        )
        left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
        assert not left, left


    ''')
    p.write_text(t)
    E
    python3 /tmp/edit523.py; uv run --group dev ruff check tests/lifecycles.py tests/test_*lifecycle*.py; uv run --group dev ruff format --check tests/lifecycles.py tests/test_*lifecycle*.py; uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_lifecycles.py --durations=6 2>&1 | tail -20
Exit: 0
Output:
       --> tests/test_lifecycles.py:98:14
        |
    97  |     """R1: a function the scan finds and no list names, and one listed that reads no more."""
        -     source = "def one():\n    return lamp()\n\n\ndef two():\n    return 1\n\n\ndef lamp():\n    pass\n"
    98  +     source = (
    99  +         "def one():\n    return lamp()\n\n\ndef two():\n    return 1\n\n\ndef lamp():\n    pass\n"
    100 +     )
    101 |
        |

    2 files would be reformatted, 2 files already formatted
    ............................                                             [100%]
    ============================= slowest 6 durations ==============================
    1.51s call     tests/test_patch_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    1.18s call     tests/test_patch_lifecycle.py::test_the_landing_takes_only_the_states_the_declaration_lets_land
    0.88s call     tests/test_patch_lifecycle.py::test_no_reader_of_the_state_is_left_out_of_the_table
    0.36s call     tests/test_patch_lifecycle.py::test_every_reader_says_what_its_cell_does[running]
    0.27s call     tests/test_patch_lifecycle.py::test_every_reader_says_what_its_cell_does[stopped]
    0.23s call     tests/test_patch_lifecycle.py::test_every_reader_says_what_its_cell_does[done]
    28 passed in 36.56s

### Call 41

Command:
    grep -rn "R9\b" tests/test_patch_lifecycle.py; sed -n 1,30p tests/test_patch_lifecycle.py; uptime
Exit: 0
Output:
    import pytest
    from factory_helpers import NAME, ROOT, _change, _gate_config, _run, factory, sdlc

    # A patch round is the person's: this suite may run inside a builder's own session.
    pytestmark = pytest.mark.usefixtures("as_the_person")
    board = sdlc._load_board()
    LIFECYCLE = factory.run_records.PATCH_LIFECYCLE
    STATES = lifecycles.states(LIFECYCLE)

    # The records that put patch round 1 in each state, each one the ledger vouches for.
    RECORDS = {
        None: {},
        "running": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n"},
        "done": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "done": "DONE\nREVIEWED: no\n"},
        "stopped": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "stop": "STOP\nWHY: red\n"},
    }


    def _at(where: Path, state: str | None) -> tuple[Path, Path]:
    13:20  up 12 days,  7:18, 2 users, load averages: 5.40 4.41 4.87

### Call 42

Command:
    python3 - <<'E'
    from pathlib import Path
    p=Path("tests/test_patch_lifecycle.py"); t=p.read_text()
    a=t.index('"""'); b=t.index('"""',3)
    t='''"""The patch round's lifecycle (519): `run_records.PATCH_LIFECYCLE` declares its states, what moves
    it from one to the next and which of them a landing may take, and these hold the code to it with
    the checks every lifecycle shares (`tests/lifecycles.py`, 523). A state added there and left out of
    a reader fails here: give it its records in `RECORDS`, and each reader its cell in `READERS`.'''+t[b:]
    t=t.replace("import NAME, ROOT, _change","import NAME, _change")
    t=t.replace("the declaration (R9, R10)","the declaration, as 519 numbers it (R9, R10)")
    p.write_text(t)
    p=Path("tests/test_lifecycles.py"); t=p.read_text()
    t=t.replace('''    "transitions": ((None, "lit", "press"), ("lit", None, "press"), ("lit", "broken", "break --now")),
    ''','''    "transitions": (
            (None, "lit", "press"), ("lit", None, "press"), ("lit", "broken", "break --now"),
        ),
    ''')
    t=t.replace('''"def one():\\n    return lamp()\\n\\n\\ndef two():\\n    return 1\\n\\n\\ndef lamp():\\n    pass\\n"''','''"def one():\\n    return lamp()\\ndef two():\\n    return 1\\ndef lamp():\\n    pass\\n"''')
    p.write_text(t)
    E
    uv run --group dev ruff format tests/lifecycles.py tests/test_lifecycles.py tests/test_patch_lifecycle.py; uv run --group dev ruff check tests/lifecycles.py tests/test_lifecycles.py tests/test_patch_lifecycle.py
    time uv run --group dev pytest -q tests/test_lifecycles.py --collect-only 2>&1 | tail -2; time uv run --group dev python -c "
    import sys; sys.path.insert(0,'tests')
    import time;t=time.time();import factory_helpers;print(time.time()-t)"
Exit: 0
Output:
    1 file reformatted, 2 files left unchanged
    E501 Line too long (111 > 100)
      --> tests/test_patch_lifecycle.py:64:101
       |
    64 | # ---------------------------------------------------------------- the declaration, as 519 numbers it (R9, R10)
       |                                                                                                     ^^^^^^^^^^^

    Found 1 error.

    16 tests collected in 0.06s
    uv run --group dev pytest -q tests/test_lifecycles.py --collect-only 2>&1  0.20s user 0.04s system 97% cpu 0.246 total
    tail -2  0.00s user 0.00s system 0% cpu 0.246 total
    0.12350893020629883
    uv run --group dev python -c   0.14s user 0.03s system 96% cpu 0.174 total

### Call 43

Command:
    python3 - <<'E'
    from pathlib import Path
    p=Path("tests/test_patch_lifecycle.py"); t=p.read_text()
    t=t.replace("# ---------------------------------------------------------------- the declaration, as 519 numbers it (R9, R10)","# ------------------------------------------------ the declaration (519's R9, R10)")
    p.write_text(t)
    E
    uv run --group dev ruff check tests; time uv run --group dev pytest -q tests/test_lifecycles.py tests/test_patch_lifecycle.py 2>&1 | tail -4
Exit: 0
Output:
    All checks passed!
    ............................                                             [100%]
    28 passed in 5.21s
    uv run --group dev pytest -q tests/test_lifecycles.py  2>&1  3.08s user 2.05s system 94% cpu 5.409 total
    tail -4  0.00s user 0.00s system 0% cpu 5.408 total

### Call 44

Command:
    cat > /tmp/mutate.py <<'E'
    """mutate.py FILE TEST... reads OLD and NEW from env; breaks, runs, restores."""
    import os,subprocess,sys
    from pathlib import Path
    p=Path(sys.argv[1]); t=p.read_text(); old,new=os.environ["OLD"],os.environ["NEW"]
    assert t.count(old)==1,(t.count(old),old)
    try:
        p.write_text(t.replace(old,new))
        r=subprocess.run(["uv","run","--group","dev","pytest","-q","--no-header",*sys.argv[2:]],capture_output=True,text=True)
        out=[l for l in r.stdout.splitlines() if l.startswith(("E  ","FAILED"))or " passed" in l or " failed" in l or "error" in l.lower()]
        print("RED" if r.returncode==1 else f"!! exit {r.returncode}"); print("\n".join(l[:230] for l in out[:int(os.environ.get('N','5'))]+out[-3:]))
    finally: p.write_text(t)
    E
    m(){ python3 /tmp/mutate.py "$@"; }
    OLD='                    if (source, to, command) not in declared:' NEW='                    if False:' m tests/lifecycles.py tests/test_lifecycles.py
    OLD='        problems += [] if real(command) else [f"{said}: no such command"]' NEW='' m tests/lifecycles.py tests/test_lifecycles.py
    OLD='"lands": (None, "done"),' NEW='"lands": (None, "dne"),' m scripts/run_records.py tests/test_lifecycles.py
    OLD='("stopped", "running", "patch"),' NEW='("stopped", "running", "ptch"),' m scripts/run_records.py tests/test_lifecycles.py; git status --short
Exit: 0
Output:
    E
    E         Left contains one more item: 'lands: no state dne'
    E         Use -v to get more diff
    tests/test_lifecycles.py:143: AssertionError
    tests/test_lifecycles.py:143: AssertionError
    FAILED tests/test_lifecycles.py::test_every_table_is_well_formed[PATCH_LIFECYCLE]
    1 failed, 15 passed in 0.24s
    RED
    E       AssertionError: assert ['stopped to ...such command'] == []
    E
    E         Left contains one more item: 'stopped to running by ptch: no such command'
    E         Use -v to get more diff
    tests/test_lifecycles.py:143: AssertionError
    tests/test_lifecycles.py:143: AssertionError
    FAILED tests/test_lifecycles.py::test_every_table_is_well_formed[PATCH_LIFECYCLE]
    1 failed, 15 passed in 0.13s
     M tests/test_patch_lifecycle.py
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_lifecycles.py

### Call 45

Command:
    cat > /tmp/dscan.py <<'E'
    import sys; sys.path.insert(0,"tests")
    import lifecycles as L, ast
    W={"deploying","waiting","stopped"}
    def r(m,fn):
        c=L.called(fn)&{"deploy_record","deploy_running","deploy_state","deploys_of","deploy_line","_open_deploys","_running"}
        k=L.keys_read(fn)&{"deploys","deploy"}
        w=set()
        for n in ast.walk(fn):
            if isinstance(n,ast.Compare):
                for x in ast.walk(n):
                    if isinstance(x,ast.Constant) and x.value in W: w.add(x.value)
        return c,k,w
    for n,f in L.all_functions().items():
        c,k,w=r(n.split(".")[0],f)
        if c or k or w: print(n,sorted(c),sorted(k),sorted(w))
    E
    uv run --group dev python /tmp/dscan.py; sed -n 14100,14112p scripts/sdlc.py; sed -n 14322,14345p scripts/sdlc.py; sed -n 14400,14420p scripts/sdlc.py; sed -n 1580,1600p plugins/factory/scripts/autopilot.py; sed -n 1714,1762p plugins/factory/scripts/train.py
Exit: 0
Output:
        deploy, push = out.get("deploy") or {}, out.get("push_failed")
        stopped = deploy.get("state") not in (None, "done")
        if not stopped and not push:
            return None
        number = name.split("-")[0]
        reasons, ways = [], []
        if push:
            reasons.append("its push was refused")
            ways.append(push)
        if stopped:
            reasons.append(f"its deploy {deploy_said(deploy)}")
            ways += [
                "do what its output says (sdlc.py status shows its last lines)",
                f"then sdlc.py deployed {number}",
                f"then {RERUN}",
            ]
        return {
            "next": nxt, "change": name, "cause": None,
            "reason": f"{name} landed, but {' and '.join(reasons)}", "way_on": "; ".join(ways),
        }  # fmt: skip

### Call 46

Command:
    cat >> tests/lifecycles.py <<'E'


    # ---------------------------------------------------------------- a repo built once


    def copy_repo(made: Path, where: Path) -> Path:
        """A copy at `where` of the repo at `made`, its linked worktrees inside it, each worktree's two
        pointers (its `.git` file, and its `gitdir` in the git dir) set to the copy: a lifecycle's repo
        is built once for its file, and each case takes a copy."""
        shutil.copytree(made, where, symlinks=True)
        links = [*(where / ".git" / "worktrees").glob("*/gitdir")]
        links += (where / ".claude" / "worktrees").glob("*/.git")
        for link in links:
            text = link.read_text(encoding="utf-8")
            for old in {str(made), str(made.resolve())}:
                text = text.replace(old + "/", f"{where.resolve()}/")
            link.write_text(text, encoding="utf-8", newline="\n")
        return where
    E
    python3 - <<'E'
    from pathlib import Path
    p=Path("tests/lifecycles.py"); t=p.read_text()
    t=t.replace("import ast\nimport re\n","import ast\nimport re\nimport shutil\n",1)
    p.write_text(t)
    E
    cat > tests/test_deploy_lifecycle.py <<'E'
    """A landed change's deploy (523): `run_records.DEPLOY_LIFECYCLE` declares its states, what moves it
    from one to the next and which of them let another change close, and these hold the code to it with
    the checks every lifecycle shares (`tests/lifecycles.py`). A state added there fails here until it
    has its entry in `ENTRIES` and each reader in `READERS` its cell. `test_deploy.py` holds what each
    command says and writes; this holds which state it leaves, and what each reader makes of one."""

    from __future__ import annotations

    import ast
    import json
    import os
    import subprocess
    from contextlib import contextmanager
    from pathlib import Path

    import intents
    import lifecycles
    import pytest
    from factory_helpers import _git, factory, sdlc

    LIFECYCLE = sdlc.run_records.DEPLOY_LIFECYCLE
    STATES = lifecycles.states(LIFECYCLE)
    AT = "2026-12-20T04:41:00+00:00"
    MINE, OTHER, GONE = "001-mine", "009-other", "002-gone"
    ENDED = {"command": "make deploy", "exit": 3, "line": "it broke", "at": AT, "started": AT}
    # What the record holds in each state; `running` is a `deploying` entry whose lock is held.
    ENTRIES = {
        None: None,
        "running": {"state": "deploying", "command": "make deploy", "at": AT},
        "deploying": {"state": "deploying", "command": "make deploy", "at": AT},
        "stopped": {"state": "stopped", **ENDED},
        "waiting": {"state": "waiting", **ENDED, "person_command": "./admin.sh"},
    }
    # Entries this plugin never writes: an earlier one's, and one with no state at all.
    OLD = {"owed": {"state": "owed", "command": "./a"}, "unknown": {"command": "./a"}}
    # The host's deploy, exiting as the test says in a file git never lists; 77 is a handover.
    CONFIG = """\
    [commands]
    land_deploy = 'exit $(cat "$(git rev-parse --git-common-dir)/deploy-exit")'
    land_deploy_handover = [77]
    """


    @pytest.fixture(scope="module")
    def made(tmp_path_factory) -> dict[str, Path]:
        """The repos every case copies: `shipped`, change 001 shipped and 002 dropped in their
        worktrees; and `landed`, the same with 001's close stopped before its deploy, its worktree
        still there, which a rerun finishes."""
        where = tmp_path_factory.mktemp("deploys")
        root = where / "shipped"
        (root / ".sdlc").mkdir(parents=True)
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        (root / ".sdlc" / "config.toml").write_text(CONFIG, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        for slug in ("mine", "gone"):
            assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
        mine, gone = (root / ".claude" / "worktrees" / name for name in (MINE, GONE))
        intent = intents.write(mine / ".sdlc" / "work" / MINE / "intent.md")
        text = intent.read_text(encoding="utf-8").replace("impact:\n", "impact: none\n", 1)
        intent.write_text(text, encoding="utf-8")
        assert sdlc.cmd_ship(root, "001") == 0
        _git(mine, "add", "-A")
        _git(mine, "commit", "-q", "-m", "ship it")
        with (gone / ".sdlc" / "work" / GONE / "intent.md").open("a", encoding="utf-8") as f:
            f.write("\n## Dropped\n\nNo.\n")
        assert sdlc.cmd_drop(gone, "002") == 0
        landed = lifecycles.copy_repo(root, where / "landed")
        with pytest.MonkeyPatch.context() as patched:
            patched.chdir(landed / ".claude" / "worktrees" / MINE)
            assert sdlc.closing.cmd_close(landed, "001", False) == 3
        return {"shipped": root, "landed": landed}


    @contextmanager
    def _lock(root: Path, change: str, held: bool = True):
        """The change's deploy lock, held as another close holds it, by a descriptor of its own."""
        if not held:
            yield
            return
        path = sdlc.git_common_dir(root) / sdlc.DEPLOY_LOCK.format(change)
        fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
        assert sdlc._try_lock(fd)
        try:
            yield
        finally:
            os.close(fd)


    @contextmanager
    def _at(root: Path, change: str, state: str | None):
        """`change`'s deploy in `state` in the repo `root`, by a real record and a real lock."""
        assert state in {**ENTRIES, **OLD}, f"give {state!r} its entry in ENTRIES"
        with sdlc.closing._main_lock(root):
            entry = {**ENTRIES, **OLD}[state]
            assert sdlc._write_deploy_record(root, change, entry) is None
        with _lock(root, change, state == "running"):
            yield


    def _state(root: Path, change: str) -> str | None:
        entry = sdlc.deploy_record(root).get(change)
        return sdlc.run_records.deploy_state(entry, sdlc.deploy_running(root, change))


    def _out(capsys, fn, *args) -> tuple[int, dict]:
        capsys.readouterr()
        code = fn(*args)
        return code, json.loads(capsys.readouterr().out)


    # ---------------------------------------------------------------- the declaration (R3, R4)


    @pytest.mark.parametrize("state", STATES)
    def test_the_state_is_read_from_the_record_and_the_lock(tmp_path, state) -> None:
        """R3: a deploy put in a declared state by its record and its lock reads as that state."""
        subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
        with _at(tmp_path, OTHER, state):
            assert _state(tmp_path, OTHER) == state


    @pytest.mark.portable
    def test_an_entry_in_a_state_never_written_reads_as_its_own_word() -> None:
        """R3: an entry in a state the plugin doesn't write reads as its own word, its lock held or
        not, and one that names none is never no deploy."""
        read = sdlc.run_records.deploy_state
        for state, entry in OLD.items():
            assert state not in LIFECYCLE["states"]
            assert [read(entry, held) for held in (True, False)] == [state, state]


    class Died(BaseException):
        """The close's process ending under its deploy."""


    def test_each_command_makes_its_declared_transitions_and_no_other(
        tmp_path, capsys, monkeypatch, made
    ) -> None:
        """R4: `close` and `deployed`, run on a change in each state, make the declared moves alone,
        each write of the record on the way read as well as the end; every declared move is seen."""
        trail: list = []
        holding: list = []
        write, hold = sdlc._write_deploy_record, sdlc.closing._hold_deploy

        def writing(home: Path, change: str, entry: dict | None) -> str | None:
            trail.append(_state(home, change))
            failed = write(home, change, entry)
            trail.append(_state(home, change))
            return failed

        def took(c) -> bool:
            holding.append(c)
            return hold(c)

        def dies(*args) -> dict:
            raise Died

        # How each close goes: what its deploy exits, or what stops it.
        ways = {
            (None, "close"): ("0", "3", "77", "unlocked", "dies", "landed"),
            ("deploying", "close"): ("0", "3", "77", "started"),
        }

        def run(state: str | None, command: str, way) -> list[str | None]:
            first = state is None and command == "close" and way != "landed"
            name = f"{state}-{command}-{way}"
            root = lifecycles.copy_repo(made["shipped" if first else "landed"], tmp_path / name)
            exits = sdlc.git_common_dir(root) / "deploy-exit"
            exits.write_text(way if way in ("0", "3", "77") else "0", encoding="utf-8")
            trail.clear()
            with _at(root, MINE, state), monkeypatch.context() as patched:
                if way == "started":
                    write(root, MINE, {**ENTRIES["deploying"], "started": AT})
                trail.append(_state(root, MINE))
                patched.setattr(sdlc, "_write_deploy_record", writing)
                patched.setattr(sdlc.closing, "_hold_deploy", took)
                patched.chdir(root)
                if way == "dies":
                    patched.setattr(sdlc.closing, "_run_deploy", dies)
                if command == "deployed":
                    sdlc.cmd_deployed(root, "001")
                else:
                    with _lock(root, MINE, way == "unlocked"):
                        try:
                            sdlc.closing.cmd_close(root, "001", False)
                        except Died:
                            os.close(holding[-1].deploy_fd)  # as the OS does when a process ends
                trail.append(_state(root, MINE))
            capsys.readouterr()
            return list(trail)

        wrong = lifecycles.wrong_moves(LIFECYCLE, run, ways)
        assert not wrong, wrong


    # ---------------------------------------------------------------- the readers (R5)


    def _entry(state: str | None) -> dict:
        return ENTRIES[state] or {}


    def _report(state: str | None) -> dict:
        """What close's report says of a deploy it left in `state`: a state of its own only once it
        ended (`stopped`, `waiting`); one it didn't run, none (`ran`)."""
        return dict(_entry(state)) if state in ("stopped", "waiting") else {"ran": False}


    def _status(root: Path, state, capsys) -> list[str]:
        """`status`'s line on the deploy, under the heading it stands under."""
        capsys.readouterr()
        monkey = {**sdlc.analyze(root), "deploys": sdlc.deploys_of(root), "ready": [], "trunk": "main"}
        monkey["next_up"] = None
        said, under = [], ""
        try:
            sdlc.print_status(monkey)
        except (KeyError, TypeError):
            pass
        for line in capsys.readouterr().out.splitlines():
            under = line.split(":")[0] if line.startswith("■") else under
            said += [under] if OTHER in line else []
        return said


    def _rerun(root: Path, state, capsys) -> str | None:
        """What a rerun of the change's own close makes of it: why it runs nothing, or that it ran."""
        report: dict = {"done": []}
        c = sdlc.closing._Close(root, report, False, sdlc.load_config(root)[0], False, None)
        c.branch, c.deploy = OTHER, {"command": "true"}
        sdlc.closing._step_deploy(c)
        sdlc.closing._let_deploy_go(c)
        return report["deploy"].get("why") or report["deploy"]["state"]


    def _refusals(root: Path, state, capsys) -> list[str]:
        c = sdlc.closing._Close(root, {}, False, {}, False, None)
        c.branch = MINE
        return [why.split("; no other change closes")[0] for why in sdlc.closing._open_deploys(c)]


    def _deployed(root: Path, state, capsys) -> str:
        out = _out(capsys, sdlc.cmd_deployed, root, "009")[1]
        return "removed" if "removed" in out else out["refusals"][0]


    def _loop(root: Path, state, capsys) -> str | None:
        stop = factory.train._deploy_stop(OTHER, "close", {"deploy": _report(state)})
        return stop and stop["reason"]


    NOTHING = "its record holds no deploy to run"
    RUNS = f"{OTHER}'s deploy is running since 04:41 UTC: make deploy"
    CLOSE = f"{OTHER}'s close stopped before its deploy finished: rerun /sdlc:close 009"
    STOP = (f"{OTHER}'s deploy stopped (exit 3): it broke; once you've done what it says, "
            "sdlc.py deployed 009")  # fmt: skip
    HANDED = (f"{OTHER}'s deploy is waiting on you (exit 3): ./admin.sh; once you've done it, "
              "sdlc.py deployed 009")  # fmt: skip
    # What each function that decides by a deploy's state says of it in each: the function, as
    # `<module>.<name>`, how it is asked, and its answer by state.
    READERS = {
        "run_records.deploy_state": (lambda root, state, capsys: _state(root, OTHER), {
            None: None, "running": "running", "deploying": "deploying", "stopped": "stopped",
            "waiting": "waiting",
        }),
        "sdlc.deploys_of": (
            lambda root, state, capsys: [(d["state"], d["running"]) for d in sdlc.deploys_of(root)], {
                None: [], "running": [("deploying", True)], "deploying": [("deploying", False)],
                "stopped": [("stopped", False)], "waiting": [("waiting", False)],
            }),
        "sdlc.deploy_line": (
            lambda root, state, capsys: state and sdlc.deploy_line(
                OTHER, _entry(state), running=state == "running"),
            {None: None, "running": RUNS, "deploying": CLOSE, "stopped": STOP, "waiting": HANDED}),
        "sdlc.print_status": (_status, {
            None: [], "running": ["■ Landing"], "deploying": ["■ Needs you"],
            "stopped": ["■ Needs you"], "waiting": ["■ Needs you"],
        }),
        "sdlc.cmd_deployed": (_deployed, {
            None: "'009' names no recorded deploy(s)",
            "running": f"{OTHER}'s deploy is running: its close holds its lock; run this once it ends",
            "deploying": "removed", "stopped": "removed", "waiting": "removed",
        }),
        "closing._open_deploys": (_refusals, {
            None: [], "running": [RUNS], "deploying": [CLOSE], "stopped": [STOP], "waiting": [HANDED],
        }),
        "closing._running": (
            lambda root, state, capsys: sdlc.closing._running(
                sdlc.closing._Close(root, {}, False, {}, False, None), OTHER, _entry(state)),
            {None: False, "running": True, "deploying": False, "stopped": False, "waiting": False}),
        "closing._step_deploy": (_rerun, {
            None: NOTHING, "running": "its deploy is running in another close", "deploying": "done",
            "stopped": NOTHING, "waiting": NOTHING,
        }),
        "train.deploy_said": (
            lambda root, state, capsys: state in ("stopped", "waiting") and factory.train.deploy_said(
                _report(state)),
            {None: False, "running": False, "deploying": False, "stopped": "stopped (exit 3): it broke",
             "waiting": "is waiting on you (exit 3): ./admin.sh"}),
        "train._deploy_stop": (_loop, {
            None: None, "running": None, "deploying": None,
            "stopped": f"{OTHER} landed, but its deploy stopped (exit 3): it broke",
            "waiting": f"{OTHER} landed, but its deploy is waiting on you (exit 3): ./admin.sh",
        }),
        "autopilot.deploy_stop": (
            lambda root, state, capsys: factory.autopilot.deploy_stop(
                [{"change": OTHER, **_report(state)}], [OTHER]),
            {None: None, "running": None, "deploying": None,
             "stopped": f"{OTHER}'s deploy stopped (exit 3): it broke",
             "waiting": f"{OTHER}'s deploy is waiting on you (exit 3): ./admin.sh"}),
    }  # fmt: skip
    # The functions that hand a deploy's state on, deciding nothing by it, each why.
    PASSES_ON = {
        "sdlc._write_deploy_record": "the one writer: reads the record to keep its other entries",
        "sdlc.cli_status": "puts `deploys_of()` in what `print_status()` and `--json` show",
        "board.state": "puts `deploys_of()` in `/state.json`, for the page",
        "closing._close_refusals": "adds `_open_deploys()`'s refusals to close's",
        "closing._step_merge": "asks `_open_deploys()` again under the lock",
        "landing.land_blocks": "says the base branch's deploy command, never how one stands",
        "train._run_steps": "hands each close's deploy to `_deploy_stop()` and the exit JSON",
        "autopilot.land_batch": "hands a train's `deploys` to `deploy_stop()`",
    }
    ASKED = {
        "deploy_record", "deploy_running", "deploy_state", "deploys_of", "deploy_line", "_open_deploys",
    }  # fmt: skip


    def _reads(module: str, fn: ast.AST) -> bool:
        """Whether a function reads a deploy's state: it calls one of the readers `ASKED` names, takes
        a `deploy` or `deploys` key, or is named for a deploy and takes a `state`."""
        keys = lifecycles.keys_read(fn)
        named = "deploy" in fn.name and "state" in keys
        return bool(lifecycles.called(fn) & ASKED or keys & {"deploy", "deploys"} or named)


    @pytest.mark.portable
    def test_every_reader_has_a_cell_for_every_state() -> None:
        """R5: a state declared and left out of a reader is named."""
        gone = lifecycles.missing_cells(LIFECYCLE, READERS)
        assert not gone, "no cell for " + ", ".join(gone)


    @pytest.mark.parametrize("state", STATES)
    def test_every_reader_says_what_its_cell_does(tmp_path, capsys, state) -> None:
        """R5: each reader, asked of a deploy in `state`, says its cell."""

        def answer(ask):
            root = tmp_path / str(len(list(tmp_path.iterdir())))
            _git(tmp_path, "init", "-q", "-b", "main", str(root))
            with _at(root, OTHER, state):
                return ask(root, state, capsys)

        wrong = lifecycles.wrong_cells(READERS, state, answer)
        assert not wrong, wrong


    @pytest.mark.portable
    def test_no_reader_of_the_state_is_left_out() -> None:
        """R5: every function in the scripts that reads a deploy's state is listed, and none that no
        longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(home):\n    return deploy_record(home)\n"
            "def shown(a):\n    return a['deploys']\n"
            "def deploy_of(d):\n    return d.get('state')\n"
            "def other(d):\n    return d.get('state')\n"
        )
        assert lifecycles.found_in("m", sample, _reads) == {"m.asked", "m.shown", "m.deploy_of"}
        left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
        assert not left, left


    # ---------------------------------------------------------------- the guard on a close (R6)


    def _held(root: Path, ident: str, check: bool, capsys, monkeypatch) -> bool:
        """Whether `close` is refused for 009's deploy; for any other reason is a failure."""
        monkeypatch.chdir(root)
        out = _out(capsys, sdlc.closing.cmd_close, root, ident, check)[1]
        held = [why for why in out["refusals"] if "no other change closes until then" in why]
        assert out["refusals"] == held, out["refusals"]
        return bool(held)


    def test_a_close_goes_ahead_only_in_the_states_the_table_lets_it(
        tmp_path, capsys, monkeypatch, made
    ) -> None:
        """R6: another change's deploy holds `close` and `close --check` in every state but those
        `closes` lists, one no state the table declares included; a dropped change is never held; and
        the table is what close reads, before the merge and again under the lock."""
        assert LIFECYCLE["closes"] == (None,)
        root = lifecycles.copy_repo(made["shipped"], tmp_path / "held")
        (sdlc.git_common_dir(root) / "deploy-exit").write_text("0", encoding="utf-8")
        for state in (*LIFECYCLE["states"], *OLD):
            with _at(root, OTHER, state):
                assert _held(root, "001", True, capsys, monkeypatch), state
                assert _held(root, "001", False, capsys, monkeypatch), state
                assert not _held(root, "002", True, capsys, monkeypatch), state
        with _at(root, OTHER, None):
            assert not _held(root, "001", True, capsys, monkeypatch)
        # A state added to the guard lets the close through, all the way.
        monkeypatch.setitem(LIFECYCLE, "closes", (None, "stopped"))
        with _at(root, OTHER, "stopped"):
            assert not _held(root, "001", True, capsys, monkeypatch)
            assert not _held(root, "001", False, capsys, monkeypatch)
        assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {MINE}"
    E
    uv run --group dev pytest -q tests/test_deploy_lifecycle.py 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    ERROR tests/test_deploy_lifecycle.py - AttributeError: module 'sdlc_run_recor...
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.15s

### Call 47

Command:
    python3 - <<'E'
    from pathlib import Path
    import re
    p=Path("tests/test_deploy_lifecycle.py"); t=p.read_text()
    a=t.index("def _status(root"); b=t.index("def _rerun(root")
    t=t[:a]+'''def _status(root: Path, state, capsys) -> list[str]:
        """The headings `status` shows the deploy's line under."""
        capsys.readouterr()
        assert sdlc.cli_status(root, root, sdlc._parser("", True).parse_args(["status"])) == 0
        said, under = [], ""
        for line in capsys.readouterr().out.splitlines():
            under = line.split(":")[0] if line.startswith("■") else under
            said += [under] if OTHER in line else []
        return said


    '''+t[b:]
    p.write_text(t)
    p=Path("scripts/run_records.py"); t=p.read_text()
    t=t.replace('''    "lands": (None, "done"),
    }


    ''','''    "lands": (None, "done"),
    }
    # A landed change's deploy (523), in the same shape. Its record (`sdlc.py`'s `DEPLOY_RECORD`) holds
    # `deploying` both while a close runs it and once a close ended before it did, told apart by the
    # close's lock, so `running` is a `deploying` entry whose lock is held. `closes` holds the states
    # of one change's deploy in which another change may close. `tests/test_deploy_lifecycle.py`.
    DEPLOY_LIFECYCLE = {
        "states": ("running", "deploying", "stopped", "waiting"),
        "transitions": (
            (None, "running", "close"),
            (None, "stopped", "close"),  # its lock couldn't be taken
            ("running", None, "close"),
            ("running", "stopped", "close"),
            ("running", "waiting", "close"),
            ("running", "deploying", "close"),  # the close ended before the deploy did
            ("deploying", "running", "close"),  # run again
            ("deploying", None, "deployed"),
            ("stopped", None, "deployed"),
            ("waiting", None, "deployed"),
        ),
        "closes": (None,),
    }


    def deploy_state(entry: dict | None, held: bool) -> str | None:
        """A landed change's deploy's state, one of `DEPLOY_LIFECYCLE`'s, from its `entry` in the
        deploy record (None with none) and whether a close holds its lock (`held`), both the caller's
        to read. A state this plugin never writes reads as its own word, and an entry that names none
        as `unknown`: neither is ever no deploy."""
        if entry is None:
            return None
        state = str(entry.get("state") or "unknown")
        return "running" if state == "deploying" and held else state


    ''',1)
    p.write_text(t)
    p=Path("scripts/closing.py"); t=p.read_text()
    old=t[t.index("def _open_deploys("):t.index("def _running(c")]
    new='''def _open_deploys(c: _Close) -> list[str]:
        """Close's refusals for another change's open deploy (448 R9, 488 R11): one for each entry in
        the deploy record that isn't this change's, in every state `DEPLOY_LIFECYCLE`'s `closes`
        leaves out (523), a running one included."""
        records, refusals = sdlc.run_records, []
        for name, entry in sorted(sdlc.deploy_record(c.main).items()):
            running = _running(c, name, entry)
            state = records.deploy_state(entry, running)
            if name != c.branch and state not in records.DEPLOY_LIFECYCLE["closes"]:
                line = sdlc.deploy_line(name, entry, running=running)
                refusals.append(f"{line}; no other change closes until then")
        return refusals


    '''
    t=t.replace(old,new); p.write_text(t)
    E
    uv run --group dev pytest -q tests/test_deploy_lifecycle.py --durations=5 2>&1 | tail -60
Exit: 0
Output:
          "Sdlc-Mode: manual",
          "Sdlc-Coverage: none: no transcripts for this repo",
          "Sdlc-Totals: elapsed=803 required=3 target=4 allowance=1",
          "Sdlc-Rework: final=0",
          "Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0",
          "Sdlc-Lead: lead=1 ready_wait=0 source=git",
          "Sdlc-Runtime: plugin=2.1.0",
          "Sdlc-Machine: cores=10 mem_gb=32 arch=arm64 class=eb898ffd"
        ]
      }
    }
    ============================= slowest 5 durations ==============================
    1.76s call     tests/test_deploy_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    1.48s call     tests/test_deploy_lifecycle.py::test_a_close_goes_ahead_only_in_the_states_the_table_lets_it
    0.89s call     tests/test_deploy_lifecycle.py::test_no_reader_of_the_state_is_left_out
    0.65s setup    tests/test_deploy_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    0.28s call     tests/test_deploy_lifecycle.py::test_every_reader_says_what_its_cell_does[deploying]
    =========================== short test summary info ============================
    FAILED tests/test_deploy_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    1 failed, 14 passed in 6.41s

### Call 48

Command:
    python3 - <<'E'
    from pathlib import Path
    p=Path("scripts/closing.py"); t=p.read_text()
    old=t[t.index("    records, refusals = sdlc.run_records, []"):t.index("def _running(c")]
    new='''    records, refusals = sdlc.run_records, []
        for name, entry in sorted(sdlc.deploy_record(c.main).items()):
            if name == c.branch:
                continue
            running = _running(c, name, entry)
            if records.deploy_state(entry, running) not in records.DEPLOY_LIFECYCLE["closes"]:
                line = sdlc.deploy_line(name, entry, running=running)
                refusals.append(f"{line}; no other change closes until then")
        return refusals


    '''
    t=t.replace(old,new); p.write_text(t)
    E
    uv run --group dev pytest -q tests/test_deploy_lifecycle.py -k each_command 2>&1 | grep -n "^E" | cut -c1-600
Exit: 0
Output:
    46:E       test_deploy_lifecycle.Died
    150:E                       TypeError: 'NoneType' object cannot be interpreted as an integer

### Call 49

Command:
    grep -n "_let_deploy_go" -B12 scripts/closing.py | sed -n 1,45p
Exit: 0
Output:
    1674-    return err
    1675-
    1676-
    1677-def _hold_deploy(c: _Close) -> bool:
    1678-    """Take the change's deploy lock (`sdlc.DEPLOY_LOCK` in the git common dir) without waiting,
    1679:    and keep its descriptor on `c` until `_let_deploy_go()`: True when held, now or already;
    --
    1689-        return False
    1690-    try:
    1691-        taken = sdlc._try_lock(fd)
    1692-    except OSError:
    1693-        taken = False
    1694-    if not taken:
    1695-        os.close(fd)
    1696-        return False
    1697-    c.deploy_fd = fd
    1698-    return True
    1699-
    1700-
    1701:def _let_deploy_go(c: _Close) -> None:

### Call 50

Command:
    python3 - <<'E'
    from pathlib import Path
    p=Path("tests/test_deploy_lifecycle.py"); t=p.read_text()
    def r(a,b):
        global t
        assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
    r("    holding: list = []\n","")
    r("    write, hold = sdlc._write_deploy_record, sdlc.closing._hold_deploy\n","    write = sdlc._write_deploy_record\n")
    r("""    def took(c) -> bool:
            holding.append(c)
            return hold(c)

    ""","")
    r("""            patched.setattr(sdlc.closing, "_hold_deploy", took)
    ""","")
    r("""                with _lock(root, MINE, way == "unlocked"):
                        try:
                            sdlc.closing.cmd_close(root, "001", False)
                        except Died:
                            os.close(holding[-1].deploy_fd)  # as the OS does when a process ends
    ""","""                with _lock(root, MINE, way == "unlocked"), suppress(Died):
                        sdlc.closing.cmd_close(root, "001", False)
    """)
    r("from contextlib import contextmanager\n","from contextlib import contextmanager, suppress\n")
    r('    """The close\'s process ending under its deploy."""','    """The close ending under its deploy: its lock goes with it, as when its process ends."""')
    p.write_text(t)
    E
    uv run --group dev ruff format -q tests scripts plugins; uv run --group dev ruff check tests scripts plugins; git status --short
    uv run --group dev pytest -q tests/test_deploy_lifecycle.py tests/test_deploy.py 2>&1 | tail -3
    cat > /tmp/m.sh <<'E'
    m(){ python3 /tmp/mutate.py "$@"; }
    E
    . /tmp/m.sh; export N=3; T=tests/test_deploy_lifecycle.py
    echo R3; OLD='return "running" if state == "deploying" and held else state' NEW='return state' m scripts/run_records.py $T
    echo R4; OLD='        ("deploying", "running", "close"),  # run again' NEW='' m scripts/run_records.py $T
    echo R4b; OLD='        if deploy_running(main, found[0]):' NEW='        if False:' m scripts/sdlc.py $T
    echo R5; OLD='    if entry.get("state") == "waiting":
            # A handover' NEW='    if entry.get("state") == "owaiting":
            # A handover' m scripts/sdlc.py $T
    echo R6; OLD='not in records.DEPLOY_LIFECYCLE["closes"]' NEW='not in (None, "waiting")' m scripts/closing.py $T; git status --short
Exit: 0
Output:
    tests/test_deploy_lifecycle.py:341: AssertionError
    tests/test_deploy_lifecycle.py:341: AssertionError
    FAILED tests/test_deploy_lifecycle.py::test_every_reader_says_what_its_cell_does[waiting]
    1 failed, 14 passed in 9.14s
    R6
    RED
    E       AssertionError: ['closing._open_deploys in waiting says [], its cell ["009-other\'s deploy is waiting on you (exit 3): ./admin.sh; once you\'ve done it, sdlc.py deployed 009"]']
    E       assert not ['closing._open_deploys in waiting says [], its cell ["009-other\'s deploy is waiting on you (exit 3): ./admin.sh; once you\'ve done it, sdlc.py deployed 009"]']
    tests/test_deploy_lifecycle.py:341: AssertionError
    FAILED tests/test_deploy_lifecycle.py::test_every_reader_says_what_its_cell_does[waiting]
    FAILED tests/test_deploy_lifecycle.py::test_a_close_goes_ahead_only_in_the_states_the_table_lets_it
    2 failed, 13 passed in 7.95s
     M scripts/closing.py
     M scripts/run_records.py
     M tests/test_patch_lifecycle.py
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    [This command modified 3 files you've previously read: scripts/closing.py, scripts/run_records.py, scripts/sdlc.py. Call Read before editing.]

### Call 51

Command:
    cat > /tmp/tscan.py <<'E'
    import sys; sys.path.insert(0,"tests")
    import lifecycles as L, ast
    A={"read_train","train_live","train_names","train_running","train_run_held","_train_order","train_order","in_train","train_state","member_state","run_lock","_loop_reading","_mark_loops"}
    for n,f in L.all_functions().items():
        c=L.called(f)&A; k=L.keys_read(f)&{"landed","ejected","loop_idle","in_train","ejections"}
        if c or (k and n.split(".")[0] in("train","landing","factory","board","sdlc")): print(n,sorted(c),sorted(k))
    E
    uv run --group dev python /tmp/tscan.py; grep -n "loop_idle\|unattended" scripts/*.py | cut -c1-140
Exit: 0
Output:
    train._train_cancel ['train_running'] []
    train._train_run ['read_train', 'run_lock'] []
    train._clearance_now ['read_train', 'train_live'] []
    train._run_end ['read_train', 'train_live'] ['ejections', 'landed']
    train.cmd_resolve ['train_names'] []
    scripts/board.py:24:it runs unattended only while another process holds the train's run lock
    scripts/board.py:273:    is `unattended`. Free (401): it is `loop_idle`, and its needs, next step and column are read
    scripts/board.py:282:                card["progress"]["unattended"] = True
    scripts/board.py:285:        card["loop_idle"] = True
    scripts/board.py:1110:        "running": not stopped and fraction is None, "unattended": False,
    scripts/board.py:1288:    landing, a train landing no loop runs (`loop_idle`, 401), a landing
    scripts/board.py:1357:    if landing.get("kind") == "land" and entry.get("loop_idle"):
    scripts/metrics.py:358:# first_approval, for the factory's build, whose yes comes before an unattended run: a revise of
    scripts/sdlc.py:7804:    record), `spec_filled`, `shipping` (`shipping_of()`) and `loop_idle` (a train landing in
    scripts/sdlc.py:7812:    or else a train landing whose loop isn't running (`loop_idle`), naming the landing to rerun;
    scripts/sdlc.py:7835:    elif stage in ("test", "shipped") and rec.get("loop_idle"):
    scripts/sdlc.py:14436:    loop_idle = _loop_reading(home)
    scripts/sdlc.py:14479:        reading["loop_idle"] = loop_idle(folder, rec["stage"])
    scripts/sdlc.py:14495:        # `shipped`, `needs_of()` reads only `problems`, `land_stop` and `loop_idle` (with `id`): a
    scripts/sdlc.py:14503:            "loop_idle": loop_idle(folder, rec["kind"]),

### Call 52

Command:
    F=plugins/factory/scripts; sed -n 6726,6748p $F/factory.py; sed -n 2100,2175p $F/train.py; sed -n 1702,1712p $F/train.py; sed -n 2205,2222p $F/autopilot.py; sed -n 7828,7845p scripts/sdlc.py; sed -n 1286,1300p scripts/board.py; sed -n 1354,1362p scripts/board.py; sed -n 678,722p scripts/run_records.py; grep -n "^def read_land_step" -A32 scripts/run_records.py; grep -n "^def test_a_train_card\|unattended" tests/test_board.py | head
Exit: 0
Output:
    1853-
    1854-def read_land_times(text: str) -> list[dict]:
    1855-    """`runs/land-times.jsonl`'s rows, as `factory.py`'s `read_land_times()` reads them (a test
    1856-    pins the two over a shared table): each `{"step", "round", "seconds"}`, a row that won't read
    1857-    passed over."""
    1858-    rows = []
    1859-    for line in text.splitlines():
    1860-        try:
    1861-            row = json.loads(line)
    1862-        except ValueError:
    3361:def test_a_held_run_lock_marks_a_train_card_unattended(repo) -> None:
    3363:    `unattended`; an ejected train card and a landing outside a train never do."""
    3372:    assert cards["030-draft-land"]["progress"]["unattended"] is True
    3374:    assert cards["031-draft-eject"]["progress"]["unattended"] is False
    3375:    assert cards["032-draft-plain"]["progress"]["unattended"] is False
    3377:    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is False
    3383:    free, is not unattended: a loop that died mid-step, or steps run by hand."""
    3386:    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is False
    3389:    assert _cards(repo)["030-draft-land"]["progress"]["unattended"] is False
    3419:    assert cards["032-draft-plain"]["progress"]["unattended"] is False

### Call 53

Command:
    grep -rn "^from test_\|^import test_" tests | head; cat tests/round_gate.py | sed -n 1,60p; sed -n 150,330p tests/train_driver.py; grep -n "in_process" tests/*.py | grep -v "^tests/in_process\|test_train\|test_land" | head
Exit: 0
Output:
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
        monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

        def calls() -> list[dict]:
            if not log.exists():
                return []
            return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

        return calls
    tests/conftest.py:22:# every reference taken earlier (`in_process._Guarded`). `SDLC_TESTS_FORK_GIT=1` turns it off.
    tests/factory_helpers.py:15:import in_process
    tests/factory_helpers.py:88:    A call made inside an in-process `sdlc.py` call or loop step (`in_process.inside()`) is left
    tests/factory_helpers.py:95:        mine = children or not in_process.inside()
    tests/round_gate.py:20:    "tests/in_process.py",
    tests/test_git_reads.py:16:import in_process
    tests/test_git_reads.py:38:def _in_process(monkeypatch) -> None:
    tests/test_git_reads.py:40:    in_process.in_process(monkeypatch, factory, sdlc)
    tests/test_git_reads.py:408:def test_an_in_process_step_gets_a_fresh_memo_and_empties_the_parents(tmp_path, monkeypatch):
    tests/test_git_reads.py:438:def test_an_in_process_step_that_raises_still_empties_the_parents_memo(tmp_path, monkeypatch):

### Call 54

Command:
    python3 - <<'E'
    from pathlib import Path
    def edit(path, *pairs):
        p=Path(path); t=p.read_text()
        for a,b in pairs:
            assert t.count(a)==1,(path,t.count(a),a[:80]); t=t.replace(a,b)
        p.write_text(t)
    edit("scripts/run_records.py",('''    return "running" if state == "deploying" and held else state


    ''','''    return "running" if state == "deploying" and held else state


    # The landing train (523), as two tables: a train under way can hold a landed change and a live one,
    # so one state can't say both. `TRAIN_LIFECYCLE` is the train's own, `running` while a `train --run`
    # holds its lock; `begins` holds the states a second one may begin in. `MEMBER_LIFECYCLE` is one
    # change's in it; `builds` holds the states a build may start on the change in. How a train ended,
    # stopped or done, and whether a branch was put back are no states: no record of the train says so.
    # `tests/test_train_lifecycle.py`.
    TRAIN_LIFECYCLE = {
        "states": ("under way", "running"),
        "transitions": (
            (None, "under way", "train --begin"),
            ("under way", "running", "train --run"),
            ("running", "under way", "train --run"),  # it stopped
            ("running", "under way", "train --cancel"),
            ("running", None, "train --run"),  # nothing was left
            ("under way", None, "train --stop"),
            ("under way", None, "train"),  # nothing was left
        ),
        "begins": (None,),
    }
    MEMBER_LIFECYCLE = {
        "states": ("live", "landed", "ejected"),
        "transitions": (
            (None, "live", "train --begin"),
            (None, "ejected", "train --begin"),  # it couldn't be brought up to date
            ("live", "landed", "land --close"),
            ("live", "ejected", "train --eject"),
            ("live", None, "train --stop"),
            ("landed", None, "train --stop"),
            ("ejected", None, "train --stop"),
            ("landed", None, "train"),  # the train ended
            ("ejected", None, "train"),
        ),
        "builds": (None, "landed", "ejected"),
    }


    def train_state(train: dict | None, held: bool) -> str | None:
        """The landing train's state, one of `TRAIN_LIFECYCLE`'s, from its state file as
        `read_train()` gives it (None with none, or one that won't read) and whether a `train --run`
        holds the run lock (`held`), both the caller's to read."""
        if train is None:
            return None
        return "running" if held else "under way"


    def member_state(train: dict | None, name: str) -> str | None:
        """Change `name`'s state in `train`, as `read_train()` gives it, one of `MEMBER_LIFECYCLE`'s:
        None with no train, or one that doesn't name it."""
        mine = (train or {}).get("changes", {}).get(name)
        if mine is None:
            return None
        return "landed" if mine.get("landed") else "ejected" if mine.get("ejected") else "live"


    '''))
    E
    cat > tests/test_train_lifecycle.py <<'E'
    """The landing train's lifecycle and each of its changes' (523): `run_records.TRAIN_LIFECYCLE` and
    `MEMBER_LIFECYCLE` declare their states, what moves them, when a second train may begin and when a
    build may start on a change in one, and these hold the code to them with the checks every lifecycle
    shares (`tests/lifecycles.py`). A state added there fails here until it has its fixture and each
    reader its cell. `test_train.py` holds what a train does; this holds which state each command leaves
    and what each reader makes of one."""

    from __future__ import annotations

    import ast
    import json
    import os
    import subprocess
    from collections.abc import Callable
    from contextlib import contextmanager
    from pathlib import Path

    import in_process
    import lifecycles
    import pytest
    from factory_helpers import NAME, _change, _escalated, _files, _gate_config, _git, factory, sdlc
    from test_train import _three
    from train_driver import _run, drive_train

    records = factory.run_records
    TRAIN, MEMBER = records.TRAIN_LIFECYCLE, records.MEMBER_LIFECYCLE
    MINE, NEXT = "001-aa", "002-bb"
    board = sdlc._load_board()


    @pytest.fixture(autouse=True)
    def _in_process(monkeypatch, as_the_person) -> None:
        in_process.in_process(monkeypatch, factory, sdlc)


    @pytest.fixture(scope="module")
    def made(tmp_path_factory) -> dict[str, Path]:
        """The repos every case copies: `ready`, two changes ready to land and no train; and `begun`,
        a train begun over both."""
        where = tmp_path_factory.mktemp("trains")
        ready = _three(where / "made", n=2)[0] if (where / "made").mkdir() is None else None
        begun = lifecycles.copy_repo(ready, where / "begun")
        assert factory.train.cmd_train(begun, begin=["001", "002"], by="auto") == 0
        return {"ready": ready, "begun": begun}


    @contextmanager
    def _lock(root: Path, held: bool = True):
        """The train's run lock, held as a loop holds it, by a descriptor of its own."""
        if not held:
            yield
            return
        fd = os.open(factory._slot_dir(root) / records.TRAIN_RUN_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
        assert factory._try_lock(fd)
        try:
            yield
        finally:
            os.close(fd)


    def _edit(root: Path, **entries: dict) -> None:
        """The state file of the train under way in `root` with each change's entry updated, by the
        change's slug; `_train` updates the train's own."""
        path = factory.train.train_path(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state.update(entries.pop("_train", {}))
        for name, entry in state["changes"].items():
            entry.update(entries.get(name.split("-")[-1], {}))
        path.write_text(json.dumps(state), encoding="utf-8", newline="\n")


    # What a member's entry holds in each state it is in a train in.
    ENTRY = {"live": {}, "landed": {"landed": "0" * 40}, "ejected": {"ejected": "its gate is red"}}


    def _train_state(root: Path) -> str | None:
        return records.train_state(factory.read_train(root), factory.train.train_running(root))


    def _member_state(root: Path) -> str | None:
        return records.member_state(factory.read_train(root), MINE)


    # ---------------------------------------------------------------- the declaration (R7, R8)


    @pytest.mark.parametrize("state", lifecycles.states(TRAIN))
    def test_the_trains_state_is_read_from_its_file_and_its_lock(tmp_path, made, state) -> None:
        """R7: a train put in a declared state by a real state file and a real lock reads as that
        state; a loop that removed the train and holds its lock still is no train."""
        root = lifecycles.copy_repo(made["begun" if state else "ready"], tmp_path / "host")
        with _lock(root, state == "running"):
            assert _train_state(root) == state
        if state is None:
            with _lock(root):
                assert _train_state(root) is None


    @pytest.mark.parametrize("state", lifecycles.states(MEMBER))
    def test_a_changes_state_is_read_from_the_trains_file(tmp_path, made, state) -> None:
        """R7: a change put in a declared state in a real state file reads as that state."""
        root = lifecycles.copy_repo(made["begun"], tmp_path / "host")
        if state is None:
            assert records.member_state(factory.read_train(root), "009-other") is None
            factory.train.train_path(root).unlink()
        else:
            _edit(root, aa=ENTRY[state])
        assert _member_state(root) == state


    def _went(root: Path, monkeypatch, read: Callable, act: Callable) -> list[str | None]:
        """The trail of states `read(root)` gives as `act()` runs: before it, around each write of the
        train's state, as the loop takes its lock and leaves it, and after."""
        trail = [read(root)]
        write, loop = factory.train.write_train, factory.train._run_loop

        def writing(where: Path, state: dict | None) -> None:
            trail.append(read(root))
            write(where, state)
            trail.append(read(root))

        def looping(main: Path) -> int:
            trail.append(read(root))
            code = loop(main)
            trail.append(read(root))
            return code

        with monkeypatch.context() as patched:
            patched.setattr(factory.train, "write_train", writing)
            patched.setattr(factory.train, "_run_loop", looping)
            act()
        return [*trail, read(root)]


    def _command(root: Path, command: str) -> Callable[[], int]:
        """`command` as typed on change 001, or over both changes for `--begin`."""
        name, *flags = command.split()
        if name == "land":
            tree = root / ".claude" / "worktrees" / MINE
            return lambda: factory.landing.cmd_land_close(tree, "001")
        given = {
            "--begin": {"begin": ["001", "002"], "by": "auto"}, "--eject": {"eject": "001"},
            "--stop": {"stop": True}, "--run": {"run": True}, "--cancel": {"cancel": True},
        }  # fmt: skip
        return lambda: factory.train.cmd_train(root, **(given[flags[0]] if flags else {}))


    GONE = {"aa": ENTRY["ejected"], "bb": ENTRY["ejected"]}


    def test_each_command_makes_the_trains_declared_moves_and_no_other(
        tmp_path, monkeypatch, capsys, made
    ) -> None:
        """R8: each command, run on a train in each state, makes the declared moves alone, read at
        each write and as the loop takes and leaves its lock; `--cancel`'s move is the loop's end."""
        # A train with nothing left is done; one whose base moved too often stops the loop.
        ways = {
            ("under way", "train"): ("next", "nothing left"),
            ("under way", "train --run"): ("stops", "nothing left"),
            ("running", "train --cancel"): ("held", "its loop"),
        }

        def cancelled(root: Path) -> Callable[[], int]:
            """A loop whose first step runs `--cancel`: the trail from there to the loop's end."""
            step = {"next": "stack", "change": MINE, "worktree": str(root), "onto": "x", "by": "auto"}

            def one(main: Path, argv: list[str], cwd: Path) -> tuple:
                trails.append(_train_state(root))
                assert factory.train.cmd_train(root, cancel=True) == 0
                return 0, step, ""

            monkeypatch.setattr(factory.train, "_run_one", one)
            monkeypatch.setattr(factory.train, "_run_group", lambda main, group: [])
            return lambda: factory.train.cmd_train(root, run=True)

        trails: list = []

        def run(state: str | None, command: str, way) -> list[str | None]:
            root = tmp_path / f"{state}-{command}-{way}"
            lifecycles.copy_repo(made["begun" if state else "ready"], root)
            if way == "nothing left":
                _edit(root, **GONE)
            if way == "stops":
                _edit(root, _train={"moves": 99})
            if way == "its loop":
                trails.clear()
                with monkeypatch.context():
                    trail = _went(root, monkeypatch, _train_state, cancelled(root))
                return [*trails, *trail[-2:]]
            with _lock(root, state == "running"):
                return _went(root, monkeypatch, _train_state, _command(root, command))

        wrong = lifecycles.wrong_moves(TRAIN, run, ways)
        capsys.readouterr()
        assert not wrong, wrong


    def test_each_command_makes_a_changes_declared_moves_and_no_other(
        tmp_path, monkeypatch, capsys, made
    ) -> None:
        """R8: each command, run on a train whose change is in each state, makes the change's declared
        moves alone; `land --close` runs on one the train has brought to its close."""
        ways = {
            (None, "train --begin"): ("ready", "conflicts"),
            ("landed", "train"): ("next", "nothing left"),
            ("ejected", "train"): ("next", "nothing left"),
        }

        def run(state: str | None, command: str, way) -> list[str | None]:
            root = tmp_path / f"{state}-{command}-{way}"
            begins = state is None and command == "train --begin"
            lifecycles.copy_repo(made["ready" if begins else "begun"], root)
            with monkeypatch.context() as patched:
                if way == "conflicts":
                    # Both far behind the base, and git can't bring the first up to date.
                    patched.setattr(factory.landing, "_behind_base", lambda tree, base: (99, None))
                    patched.setattr(factory, "fresh_branch", lambda tree, name, base: (
                        ("stacked", None, None) if name == NEXT else (None, None, "a conflict")
                    ))  # fmt: skip
                if state is None and not begins:
                    _only_next(root)
                elif state == "live" and command == "land --close":
                    drive_train(factory, root, capsys, until=lambda out: out["next"] == "close")
                elif state:
                    gone = {"bb": ENTRY["ejected"]} if way == "nothing left" else {}
                    _edit(root, aa={**ENTRY[state], "fault": "its gate is red"}, **gone)
                return _went(root, patched, _member_state, _command(root, command))

        wrong = lifecycles.wrong_moves(MEMBER, run, ways)
        capsys.readouterr()
        assert not wrong, wrong


    def _only_next(root: Path) -> None:
        """The train under way in `root` as one over 002 alone, so 001 is in none."""
        path = factory.train.train_path(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["order"].remove(MINE)
        del state["changes"][MINE]
        path.write_text(json.dumps(state), encoding="utf-8", newline="\n")


    # ---------------------------------------------------------------- when a train may begin (R10)


    def test_a_train_begins_only_in_the_states_the_table_lets_it(
        tmp_path, monkeypatch, capsys, made
    ) -> None:
        """R10: `train --begin` begins with no train and refuses in every state `begins` leaves out;
        a state added to the table begins one, so the table is what it reads."""
        assert TRAIN["begins"] == (None,)

        def begins(state: str | None) -> bool:
            root = tmp_path / f"{state}-{len(list(tmp_path.iterdir()))}"
            lifecycles.copy_repo(made["begun" if state else "ready"], root)
            before = factory.read_train(root)
            with _lock(root, state == "running"):
                code, out = _run(capsys, _command(root, "train --begin"))
            assert (code == 0) == (out.get("state") == "begun"), out
            assert code == 0 or factory.read_train(root) == before, "a refusal writes nothing"
            return code == 0

        assert [s for s in lifecycles.states(TRAIN) if begins(s)] == list(TRAIN["begins"])
        monkeypatch.setitem(TRAIN, "begins", (None, "under way"))
        assert begins("under way")


    # ---------------------------------------------------------------- when a build may start (R11)


    def _member(where: Path, state: str | None, build: Callable[[Path], object]) -> Path:
        """Change 008 at `stage: test`, as `build` leaves it, and a train whose entry for it is in
        `state`; in none, the train is over another change."""
        root = _change(where, 2, "test")
        _gate_config(root, "true")
        build(root)
        changes = {"009-next": {"worktree": str(root)}}
        if state:
            changes = {NAME: {"worktree": str(root), **ENTRY[state]}, **changes}
        factory.train.write_train(root, {
            "base": "main", "by": "person", "order": list(changes), "changes": changes, "gates": [],
            "ejections": [], "moves": 0, "base_tip": "", "expected": "", "began": "x",
        })  # fmt: skip
        return root


    def _passed(root: Path) -> None:
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text("DECISION: READY\n\nIt does.\n", encoding="utf-8")
        (folder / "decisions.md").write_text("- [x] R1 (person, patch): More.\n", encoding="utf-8")


    # Each command that starts a build on a change at `stage: test`, and the run it starts from.
    STARTS = {
        "start --for build": (_passed, lambda root: factory.cmd_start(root, "008", "build")),
        "patch": (_passed, lambda root: factory.patch_round.cmd_patch(root, "008", "R1")),
        "restart": (_escalated, lambda root: factory.cmd_restart(root, "008", None)),
    }


    @pytest.mark.parametrize("command", STARTS)
    def test_no_build_starts_on_a_change_live_in_a_train(tmp_path, monkeypatch, capsys, command):
        """R11: `start --for build`, `patch` and `restart` refuse a change exactly in the states the
        member table's `builds` leaves out, `live` alone, naming the train and the way on and writing
        nothing; a state added to the table goes ahead, so the table is what they read."""
        assert set(lifecycles.states(MEMBER)) - set(MEMBER["builds"]) == {"live"}
        build, start = STARTS[command]

        def held(state: str | None) -> list[str]:
            root = _member(tmp_path / f"{state}-{len(list(tmp_path.iterdir()))}", state, build)
            before = _files(root / ".sdlc")
            code, out = _run(capsys, start, root)
            why = [r for r in out.get("refusals") or [] if "landing train" in r]
            assert bool(why) == bool(code), out
            assert not why or _files(root / ".sdlc") == before, "a refusal writes nothing"
            return why

        for state in lifecycles.states(MEMBER):
            assert bool(held(state)) == (state not in MEMBER["builds"]), state
        [why] = held("live")
        assert f"{NAME}, 009-next" in why and "/sdlc-factory:land" in why and "train --stop" in why
        monkeypatch.setitem(MEMBER, "builds", (*MEMBER["builds"], "live"))
        assert not held("live")
    E
    uv run --group dev pytest -q tests/test_train_lifecycle.py 2>&1 | grep "^E  \|^FAILED\|^ERROR\|passed\|failed" | cut -c1-420
Exit: 0
Output:
    E        +  where False = <function test_a_train_begins_only_in_the_states_the_table_lets_it.<locals>.begins at 0x10ab3cbf0>('under way')
    E           AssertionError: live
    E           assert False == ('live' not in (None, 'landed', 'ejected'))
    E            +  where False = bool([])
    E            +    where [] = <function test_no_build_starts_on_a_change_live_in_a_train.<locals>.held at 0x10ab3dfe0>('live')
    E           AssertionError: live
    E           assert False == ('live' not in (None, 'landed', 'ejected'))
    E            +  where False = bool([])
    E            +    where [] = <function test_no_build_starts_on_a_change_live_in_a_train.<locals>.held at 0x10ab3ec40>('live')
    E           AssertionError: live
    E           assert False == ('live' not in (None, 'landed', 'ejected'))
    E            +  where False = bool([])
    E            +    where [] = <function test_no_build_starts_on_a_change_live_in_a_train.<locals>.held at 0x10ab3f950>('live')
    FAILED tests/test_train_lifecycle.py::test_each_command_makes_the_trains_declared_moves_and_no_other
    FAILED tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    FAILED tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it
    FAILED tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[start --for build]
    FAILED tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[patch]
    FAILED tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[restart]
    6 failed, 7 passed in 9.25s

### Call 55

Command:
    python3 - <<'E'
    from pathlib import Path
    def edit(path, *pairs):
        p=Path(path); t=p.read_text()
        for a,b in pairs:
            assert t.count(a)==1,(path,t.count(a),a[:80]); t=t.replace(a,b)
        p.write_text(t)
    F="plugins/factory/scripts/"
    edit("tests/test_train_lifecycle.py",
    ('''    """The trail of states `read(root)` gives as `act()` runs: before it, around each write of the
        train's state, as the loop takes its lock and leaves it, and after."""
        trail = [read(root)]
        write, loop = factory.train.write_train, factory.train._run_loop

        def writing(where: Path, state: dict | None) -> None:
            trail.append(read(root))
            write(where, state)
            trail.append(read(root))

    ''','''    """The trail of states `read(root)` gives as `act()` runs: before it, as `--run`'s loop takes
        its lock and as it ends, and after. A begin's own writes on the way are no train yet."""
        trail = [read(root)]
        loop = factory.train._run_loop

    '''),
    ('''        patched.setattr(factory.train, "write_train", writing)
    ''',''),
    ('''        monkeypatch.setattr(factory.train, "_run_group", lambda main, group: [])
    ''','''        monkeypatch.setattr(factory.train, "_run_group", lambda main, group: [
                {"argv": argv, "code": 0, "said": "", "out": {}} for argv, _ in group
            ])  # fmt: skip
    '''),
    ('''            trails.clear()
                with monkeypatch.context():
                    trail = _went(root, monkeypatch, _train_state, cancelled(root))
                return [*trails, *trail[-2:]]
    ''','''            trails.clear()
                with monkeypatch.context() as patched:
                    trail = _went(root, patched, _train_state, cancelled(root, patched))
                return [*trails, *trail[-2:]]
    '''),
    ('    def cancelled(root: Path) -> Callable[[], int]:','    def cancelled(root: Path, patched) -> Callable[[], int]:'),
    ('        monkeypatch.setattr(factory.train, "_run_one", one)\n','        patched.setattr(factory.train, "_run_one", one)\n'),
    ('        monkeypatch.setattr(factory.train, "_run_group"','        patched.setattr(factory.train, "_run_group"'),
    ('''    ready = _three(where / "made", n=2)[0] if (where / "made").mkdir() is None else None
    ''','''    ready = _three(where, n=2)[0]
    '''),
    ("makes the declared moves alone, read at\n    each write and as the loop","makes the declared moves alone, read\n    as the loop"),
    )
    edit(F+"train.py",
    ('''    return [
            n for n in state["order"]
            if not state["changes"][n].get("ejected") and not state["changes"][n].get("landed")
        ]  # fmt: skip
    ''','''    member_state = factory.run_records.member_state
        return [n for n in state["order"] if member_state(state, n) == "live"]
    '''),
    ('''    if (state := factory.read_train(main)) is not None:
            live = ", ".join(train_live(state)) or "nothing left"
    ''','''    state, records = factory.read_train(main), factory.run_records
        at = records.train_state(state, train_running(main))
        if at not in records.TRAIN_LIFECYCLE["begins"]:
            live = ", ".join(train_live(state)) or "nothing left"
    '''))
    edit(F+"factory.py",
    ('''def _start_out(
        root: Path, ident: str, purpose: str, fable: bool = False
    ''','''def train_refusal(root: Path, folder: Path) -> str | None:
        """Why no build may start on change `folder` now, or None: a landing train under way holds it
        in a state `run_records.MEMBER_LIFECYCLE`'s `builds` leaves out (523 R11). A build under a
        landing would change what the train stacks, gates and closes. `start`, `patch` and `restart`
        ask it before they write anything; a change the train ejected is asked for as ever."""
        train_ = read_train(root)
        at = run_records.member_state(train_, folder.name)
        if at in run_records.MEMBER_LIFECYCLE["builds"]:
            return None
        return (
            f"{folder.name} is {at} in the landing train under way ({', '.join(train_['order'])}): "
            "finish it with /sdlc-factory:land, or put its changes back with train --stop, first"
        )


    def _start_out(
        root: Path, ident: str, purpose: str, fable: bool = False
    '''),
    ('''    if purpose == "build" and stage in ("test", "shipped") and tier in (1, 2):
    ''','''    if purpose == "build" and (why := train_refusal(root, folder)):
            out["refusals"].append(why)
        elif purpose == "build" and stage in ("test", "shipped") and tier in (1, 2):
    '''),
    ('''        why = f"restart takes a tier 1 or 2 change at stage: test; {folder.name} is tier {tier} "
            return emit({"refusals": [why + f"at stage: {stage}"]}, 1)
    ''','''        why = f"restart takes a tier 1 or 2 change at stage: test; {folder.name} is tier {tier} "
            return emit({"refusals": [why + f"at stage: {stage}"]}, 1)
        if why := train_refusal(root, folder):
            return emit({"refusals": [why]}, 1)
    '''))
    edit(F+"patch_round.py",('''    meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        patch, why = patch_offer(''','''    if why := factory.train_refusal(root, folder):
            return factory.emit({"refusals": [why]}, 1)
        meta = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        patch, why = patch_offer('''))
    E
    uv run --group dev pytest -q tests/test_train_lifecycle.py --durations=5 2>&1 | grep "^E  \|^FAILED\|^ERROR\|passed\|failed\|s call\|s setup" | cut -c1-420
Exit: 0
Output:
    5.01s call     tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    1.31s call     tests/test_train_lifecycle.py::test_each_command_makes_the_trains_declared_moves_and_no_other
    1.12s call     tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[restart]
    0.76s call     tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[patch]
    0.74s call     tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[start --for build]
    13 passed in 10.47s

### Call 56

Command:
    cat >> tests/test_train_lifecycle.py <<'E'


    # ---------------------------------------------------------------- the readers (R9)

    TREE_STATES = {**dict.fromkeys(("under way", "running"), True), None: False}


    @pytest.fixture(scope="module")
    def stood(tmp_path_factory) -> Path:
        """Change 008 landing at `stage: test` on a branch of two commits, the base's gate named, each
        record a reader asked below looks in. `_stands()` puts it in a train; copied for each reader."""
        root = _member(tmp_path_factory.mktemp("stood"), None, _passed)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decisions.md").write_text(
            "- [ ] D1 (code round 1, finding): Slow.\n", encoding="utf-8"
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "below")
        (root / "mine.txt").write_text("mine\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "mine\n\nSdlc-Landed: by=auto")
        below = root / ".sdlc" / "work" / "007-below"
        below.mkdir()
        (below / "intent.md").write_text("---\nid: 007\nstage: test\n---\n", encoding="utf-8")
        return root


    def _stands(root: Path, member: str | None, train: str | None = "under way") -> None:
        """008's entry in `member`'s state in a train over a live change below it, both stacked, the
        train's gate green on them; or no train, with `train` None."""
        if train is None:
            factory.train.write_train(root, None)
            return
        head, on = _git(root, "rev-parse", "HEAD"), _git(root, "rev-parse", "HEAD~1")
        entry = {
            "worktree": str(root), "pre": head, "on": on, "stacked": head, "stacking": None,
            "impact": "major", "findings": ["D1"], "relanded": True, "failed": "it refused",
            "rounds_before": 0, "checks": [], "checks_sha": None,
        }  # fmt: skip
        below = {"worktree": str(root), "pre": on, "on": on, "stacked": on}
        changes = {"007-below": below}
        if member:
            changes[NAME] = {**entry, **ENTRY[member]}
        gate = {"change": "009-tip", "commit": head, "attempt": 1, "verdict": "PASS", "exit": "0",
                "prefix": 3, "file": "x"}  # fmt: skip
        factory.train.write_train(root, {
            "base": "main", "by": "person", "order": list(changes), "changes": changes, "moves": 0,
            "gates": [gate], "ejections": [], "base_tip": "moved", "expected": "moved", "began": "x",
        })  # fmt: skip


    def _folder(root: Path) -> Path:
        return root / ".sdlc" / "work" / NAME


    def _by_live(yes, no) -> dict:
        """The cells of a reader that takes a change as in the train only while it is live."""
        return {None: no, "live": yes, "landed": no, "ejected": no}


    def _failed_now(root: Path, act: Callable[[], object]) -> str | None:
        act()
        entry = factory.read_train(root)["changes"].get(NAME)
        return entry and entry.get("failed")


    def _after(act: object, said: Callable[[], object]) -> object:
        return said()


    def _refused(run, fn, *args, **kwargs) -> str:
        out = run(fn, *args, **kwargs)[1]
        return "; ".join(out.get("refusals") or []) or out.get("state") or out.get("verdict") or ""


    def _closed(root: Path, run) -> str:
        """`land --close` once the base has moved: the train's to follow, or refused outside one."""
        _git(root, "checkout", "-q", "main")
        _git(root, "commit", "-q", "--allow-empty", "-m", "a move")
        _git(root, "checkout", "-q", NAME)
        state = factory.read_train(root)
        state["order"].remove("007-below")
        factory.train.write_train(root, state)
        said = _refused(run, factory.landing.cmd_land_close, root, "008")
        return said if said == "moved" else said.split(":")[0]


    # What each function that decides by a change's state in the train makes of it: the function, as
    # `<module>.<name>`, how it is asked, and its answer by state.
    MEMBER_READERS = {
        "run_records.member_state": (
            lambda root, run: records.member_state(factory.read_train(root), NAME),
            {None: None, "live": "live", "landed": "landed", "ejected": "ejected"}),
        "train.train_live": (
            lambda root, run: factory.train.train_live(factory.read_train(root)),
            _by_live(["007-below", NAME], ["007-below"])),
        "train.train_names": (
            lambda root, run: factory.train.train_names(root, _folder(root)) is not None,
            _by_live(True, False)),
        "train._train_fail": (
            lambda root, run: _failed_now(
                root, lambda: factory.train._train_fail(root, _folder(root), "again")),
            {None: None, "live": "again", "landed": "it refused", "ejected": "it refused"}),
        "landing._train_cleared": (
            lambda root, run: _failed_now(
                root, lambda: factory.landing._train_cleared(root, _folder(root))),
            {None: None, "live": None, "landed": "it refused", "ejected": "it refused"}),
        "train.train_gating": (
            lambda root, run: _after(
                factory.train.train_gating(root, _folder(root), "gate"),
                lambda: (root / ".sdlc/work/007-below/runs/land-step.md").is_file()),
            _by_live(True, False)),
        "train.leak_lines": (
            lambda root, run: factory.train.leak_lines(root, _folder(root)),
            _by_live(["007-below/a leak", f"{NAME}/a leak"], [f"{NAME}/a leak"])),
        "train._clearance_now": (
            lambda root, run: "no train under way" in factory.train._clearance_now(
                root, {"change": NAME, "worktree": str(root)}).get("why", ""),
            _by_live(False, True)),
        "train.cmd_resolve": (
            lambda root, run: _refused(
                run, factory.train.cmd_resolve, root, "008", False, onto=_git(root, "rev-parse", "HEAD~1")
            ).split(",")[0],
            _by_live("current", "outside a train")),
        "landing.persons_impact": (
            lambda root, run: factory.landing.persons_impact(root, _folder(root)),
            _by_live("major", None)),
        "landing._see_findings": (
            lambda root, run: factory.landing._see_findings(root, _folder(root)),
            _by_live(["D1"], [])),
        "landing._relanded_by_person": (
            lambda root, run: _after(
                factory.landing._relanded_by_person(root, _folder(root)),
                lambda: _git(root, "log", "-1", "--format=%B").split("by=")[1]),
            _by_live("person", "auto")),
        "landing.gate_kind": (
            lambda root, run: factory.landing.gate_kind(root, _folder(root)), _by_live("train", None)),
        "landing._land_gate_state": (
            lambda root, run: factory.landing._land_gate_state(root, _folder(root), 1)["current"],
            _by_live("PASS", None)),
        "landing._land_close_step": (
            _closed, _by_live("moved", f"main moved since {NAME} was gated")),
        "factory.accept_base": (
            lambda root, run: factory.accept_base(root, _folder(root)) is not None,
            _by_live(True, False)),
        "factory._land_diff": (
            lambda root, run: _git(root, "rev-parse", "HEAD~1") in factory._land_diff(root, "main"),
            _by_live(True, False)),
        "factory._land_task": (
            lambda root, run: factory._land_task(root, _folder(root), "land-checks", None, "main", 1)[0:20],
            _by_live("the train names no j", "no train under way n")),
        "factory._gate_step": (
            lambda root, run: _refused(run, factory.cmd_gate, root, "008", True),
            _by_live("PASS", "no landing round is under way: run land first")),
        "factory.train_refusal": (
            lambda root, run: factory.train_refusal(root, _folder(root)) is not None,
            _by_live(True, False)),
    }  # fmt: skip


    def _idles(root: Path, run) -> bool:
        """Whether `status` says the landing's loop isn't running, its step recorded in the train."""
        factory._record_land(root, _folder(root), "gate")
        return sdlc._loop_reading(root)(_folder(root), "test")


    def _marked(root: Path, run) -> tuple[bool, bool]:
        """What the board marks a train card as: its loop idle, or running unattended."""
        factory._record_land(root, _folder(root), "gate")
        [card] = [c for c in board.state(root)["changes"] if c["change"] == NAME]
        return bool(card.get("loop_idle")), (card.get("progress") or {}).get("unattended", False)


    def _said(root: Path, run, **asked) -> str:
        out = run(factory.train.cmd_train, root, **asked)[1]
        if out.get("refusals"):
            return out["refusals"][0].split(":")[0]
        return out.get("state") or ("running" if out.get("running") else str(out["under_way"]))


    NONE, WAY = "no train is under way", "a train --run is under way"
    LOOP = f"landing loop not running: rerun /sdlc-factory:land {NAME.split('-')[0]}"
    RERUN = "the landing loop isn't running: /sdlc-factory:land 008 takes it from its last step"


    def _loop_card(root: Path) -> dict:
        """A card as `needs_of()` and `next_action()` are given one, its loop as `status` reads it."""
        idle = _idles(root, None)
        return {"id": "008", "change": NAME, "stage": "test", "tier": 2, "loop_idle": idle,
                "progress": {"kind": "land"}, "mode": "factory"}  # fmt: skip


    # And by the train's own.
    TRAIN_READERS = {
        "run_records.train_state": (lambda root, run: _train_state(root), {
            None: None, "under way": "under way", "running": "running",
        }),
        "factory.read_train": (lambda root, run: factory.read_train(root) is not None, TREE_STATES),
        "run_records.train_order": (
            lambda root, run: bool(records.train_order(_text(root))), TREE_STATES),
        "sdlc._train_order": (lambda root, run: bool(sdlc._train_order(root)), TREE_STATES),
        "sdlc.deploys_of": (lambda root, run: _deploy_named(root), TREE_STATES),
        "sdlc.train_run_held": (lambda root, run: sdlc.train_run_held(root), {
            None: False, "under way": False, "running": True,
        }),
        "board.train_run_held": (lambda root, run: board.train_run_held(root), {
            None: False, "under way": False, "running": True,
        }),
        "train.train_running": (lambda root, run: factory.train.train_running(root), {
            None: False, "under way": False, "running": True,
        }),
        "sdlc._loop_reading": (_idles, {None: False, "under way": True, "running": False}),
        "board._mark_loops": (_marked, {
            None: (False, False), "under way": (True, False), "running": (False, True),
        }),
        "sdlc.needs_of": (lambda root, run: LOOP in sdlc.needs_of(_loop_card(root)), {
            None: False, "under way": True, "running": False,
        }),
        "board.next_action": (lambda root, run: board.next_action(_loop_card(root)) == RERUN, {
            None: False, "under way": True, "running": False,
        }),
        "train._train_command": (_said, {None: "False", "under way": "True", "running": "running"}),
        "train._train_begin": (
            lambda root, run: _said(root, run, begin=["008"], by="person").split(" (")[0],
            {None: "begun", "under way": "a train is under way", "running": WAY}),
        "train._train_run": (
            lambda root, run: _said(root, run, run=True), {None: NONE, "under way": "ran", "running": WAY}),
        "train._train_cancel": (
            lambda root, run: _said(root, run, cancel=True),
            {None: "no train --run is under way", "under way": "no train --run is under way",
             "running": "cancelling"}),
        "autopilot.begin_refusals": (
            lambda root, run: factory.train.RUN_UNDER_WAY in _bounds(root),
            {None: False, "under way": False, "running": True}),
        "factory._record_land": (lambda root, run: _placed(root), TREE_STATES),
    }  # fmt: skip


    def _text(root: Path) -> str:
        path = factory.train.train_path(root)
        return path.read_text(encoding="utf-8") if path.is_file() else ""


    def _deploy_named(root: Path) -> bool:
        with sdlc.closing._main_lock(root):
            assert sdlc._write_deploy_record(root, NAME, {"state": "stopped", "exit": 3}) is None
        return sdlc.deploys_of(root)[0]["train"]


    def _placed(root: Path) -> bool:
        """Whether a landing step recorded now says its change's place in the train."""
        factory._record_land(root, _folder(root), "gate")
        return "TRAIN: " in (_folder(root) / records.LAND_STEP).read_text(encoding="utf-8")


    def _bounds(root: Path) -> list[str]:
        import inspect

        fn = factory.autopilot.begin_refusals
        print(inspect.signature(fn))
        raise NotImplementedError
    E
    sed -n 2150,2204p plugins/factory/scripts/autopilot.py; grep -n "^def _land_task" -A6 plugins/factory/scripts/factory.py; grep -n "^def _record_land" -A4 plugins/factory/scripts/factory.py; grep -n "^def state" -A8 scripts/board.py
Exit: 0
Output:
    9908-    """The landing's prompts: the builder, resumed, resolving the files a rebase left conflicted,
    9909-    or making the fix the person asked for at landing (`build/land-<n>.ask.md`); the resolver in a
    9910-    fresh session of its own (`train-resolve`), told every change in the train, its spec and its
    9911-    diff, for a conflict while stacking; a reviewer
    9912-    reading the change's diff from the commit the round rebased it onto (`_land_diff()`); the
    9913-    arbiter on what they asked for, against that diff. Each reply goes under
    4777:def _record_land(
    4778-    root: Path, folder: Path, step: str, problems: list[str] = (), waits: str | None = None
    4779-) -> None:
    4780-    """Write `runs/land-step.md` for landing step `step`, keeping `SINCE:` while the step and
    4781-    round hold (the reviewers started together share one start); a `stop` or an `eject` records
    156:def state(root: Path) -> dict:
    157-    """Every open change this checkout can see, as `status` finds them, each a card's worth, and
    158-    each shipped or dropped one still waiting on `/sdlc:close`."""
    159-    home = sdlc.main_root(root)
    160-    cfg = sdlc.load_config(home)[0]
    161-    trunk = cfg["git"]["base"]
    162-    issues = _issue_base(home, cfg)
    163-    now = datetime.now(UTC).timestamp()
    164-    history = typical_times(home, trunk)

### Call 57

Command:
    python3 - <<'E'
    from pathlib import Path
    p=Path("tests/test_train_lifecycle.py"); t=p.read_text()
    i=t.index("def _bounds(root"); 
    t=t[:i]+'''def _bounds(root: Path) -> list[str]:
        bounds = {"usd": 1, "hours": 1, "level": 2, "seeds": [], "themes": []}
        return factory.autopilot.begin_refusals(root, bounds, {"enabled": True})


    # The functions that read either state and hand it on, each why.
    PASSES_ON = {
        "run_records.in_train": "whether a landing's own record gives it a place in a train",
        "train.run_lock": "takes the run lock, or tries it for `train_running()`",
        "board._entry": "puts `in_train()` on the card, for `_mark_loops()`",
        "board.state": "calls `_mark_loops()` on the cards it made",
        "sdlc.cli_status": "puts `_loop_reading()`'s answer on each change, for `needs_of()`",
    }
    # The train's own steps, each on a train it was handed: they choose or take its next step, record
    # it, or read the gates under it. A schedule from many inputs, not a lifecycle's state.
    SCHEDULES = {
        "train._train_reading": "names the next step, over the live changes in order",
        "train._train_gate": "whether the tip's gate is reused, or named",
        "train._named_gate": "the prefix of live changes to gate, and the one at fault",
        "train._train_build": "whether the live changes' tip is built",
        "train._reusable_build": "the earlier build the live changes' tip may stand on",
        "train.reusable_gate": "the round gate the tip may stand on, no live change calling a build",
        "train._read_gates": "copies the live changes' gate records into the train",
        "train._read_builds": "copies the live changes' build records into the train",
        "train.train_onto": "the live change before one, which it stacks on",
        "train._train_waits": "records what each live change after this one waits on",
        "train.train_record": "a change's place and what it stacked on, for its commit",
        "train._run_end": "the loop's exit JSON: who landed, who is live, who was ejected",
        "landing._train_moved": "unstacks every live change once the base moved",
    }
    ASKED = {
        "read_train", "train_live", "train_names", "train_running", "train_run_held", "_train_order",
        "train_order", "in_train", "train_state", "member_state", "run_lock", "_loop_reading",
        "_mark_loops",
    }  # fmt: skip


    def _reads(module: str, fn: ast.AST) -> bool:
        """Whether a function reads the train's state or a change's in it: it is one of the readers
        `ASKED` names or calls one, takes a card's `loop_idle`, or, in `train.py`, a change's `landed`
        or `ejected`."""
        keys = lifecycles.keys_read(fn)
        own = module == "train" and keys & {"landed", "ejected"}
        return bool({fn.name, *lifecycles.called(fn)} & ASKED or "loop_idle" in keys or own)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("table", "readers"), [(TRAIN, TRAIN_READERS), (MEMBER, MEMBER_READERS)], ids=["train", "member"]
    )
    def test_every_reader_has_a_cell_for_every_state(table, readers) -> None:
        """R9: a state declared and left out of a reader is named."""
        gone = lifecycles.missing_cells(table, readers)
        assert not gone, "no cell for " + ", ".join(gone)


    def _asking(stood: Path, where: Path, capsys, state: str | None, stand: Callable) -> Callable:
        """How `wrong_cells()` asks one reader: on a copy of its own, put in its state by `stand`."""

        def answer(ask):
            root = shutil.copytree(stood, where / str(len(list(where.iterdir()))), symlinks=True)
            stand(root)
            with _lock(root, state == "running"):
                return ask(root, lambda fn, *args, **kwargs: _run(capsys, fn, *args, **kwargs))

        return answer


    @pytest.mark.parametrize("state", lifecycles.states(MEMBER))
    def test_every_reader_of_a_changes_state_says_what_its_cell_does(
        tmp_path, monkeypatch, capsys, stood, state
    ) -> None:
        """R9: each reader, asked of a change in `state` in a train under way, says its cell."""
        monkeypatch.setattr(factory, "forbidden_lines", lambda folder, root: ["a leak"])
        answer = _asking(stood, tmp_path, capsys, state, lambda root: _stands(root, state))
        wrong = lifecycles.wrong_cells(MEMBER_READERS, state, answer)
        assert not wrong, wrong


    @pytest.mark.parametrize("state", lifecycles.states(TRAIN))
    def test_every_reader_of_the_trains_state_says_what_its_cell_does(
        tmp_path, monkeypatch, capsys, stood, state
    ) -> None:
        """R9: each reader, asked of a train in `state`, its change live in it, says its cell."""
        monkeypatch.setattr(factory.train, "_run_loop", lambda main: factory.emit({"state": "ran"}))
        answer = _asking(stood, tmp_path, capsys, state, lambda root: _stands(root, "live", state))
        wrong = lifecycles.wrong_cells(TRAIN_READERS, state, answer)
        assert not wrong, wrong


    @pytest.mark.portable
    def test_no_reader_of_either_state_is_left_out() -> None:
        """R9: every function in the scripts that reads the train's state or a change's in it is
        listed, and none that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(root):\\n    return factory.read_train(root)\\n"
            "def carded(card):\\n    return card.get('loop_idle')\\n"
            "def taken(state):\\n    return state['ejected']\\n"
            "def other(state):\\n    return state['order']\\n"
        )
        assert lifecycles.found_in("train", sample, _reads) == {
            "train.asked", "train.carded", "train.taken"
        }  # fmt: skip
        assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
        left = lifecycles.unlisted(
            lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
        )
        assert not left, left
    '''
    t=t.replace("import json\nimport os\nimport subprocess\n","import json\nimport os\nimport shutil\n")
    t=t.replace('''    "factory.train_refusal": (
            lambda root, run: factory.train_refusal''','''    "train._train_eject": (
            lambda root, run: _refused(run, factory.train.cmd_train, root, eject="008"),
            _by_live("ejected", "008 isn't a live change of the train")),
        "train._train_stop": (
            lambda root, run: NAME in [
                p["change"] for p in run(factory.train.cmd_train, root, stop=True)[1]["put_back"]],
            _by_live(True, False)),
        "factory.train_refusal": (
            lambda root, run: factory.train_refusal''')
    p.write_text(t)
    E
    uv run --group dev ruff format -q tests; uv run --group dev ruff check tests
    uv run --group dev pytest -q tests/test_train_lifecycle.py -k reader 2>&1 | grep "^E  \|^FAILED\|^ERROR\|passed\|failed\|^tests.*Error\|^plugins.*Error\|^scripts.*Error" | cut -c1-900
Exit: 0
Output:
    E   TypeError: _land_task() takes 4 positional arguments but 6 were given
    tests/test_train_lifecycle.py:469: TypeError
    E   TypeError: _land_task() takes 4 positional arguments but 6 were given
    tests/test_train_lifecycle.py:469: TypeError
    E   TypeError: _land_task() takes 4 positional arguments but 6 were given
    tests/test_train_lifecycle.py:469: TypeError
    E       KeyError: 'problems'
    scripts/board.py:1315: KeyError
    E       KeyError: 'problems'
    scripts/board.py:1315: KeyError
    E       KeyError: 'problems'
    scripts/board.py:1315: KeyError
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[None]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[live]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[landed]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[ejected]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[None]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[under way]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[running]
    7 failed, 3 passed, 13 deselected in 5.85s

### Call 58

Command:
    python3 - <<'E'
    from pathlib import Path
    import re
    p=Path("tests/test_train_lifecycle.py"); t=p.read_text()
    def r(a,b):
        global t
        assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
    a=t.index("def _loop_card("); b=t.index("# And by the train's own.")
    t=t[:a]+t[b:]
    r('''def _marked(root: Path, run) -> tuple[bool, bool]:
        """What the board marks a train card as: its loop idle, or running unattended."""
        factory._record_land(root, _folder(root), "gate")
        [card] = [c for c in board.state(root)["changes"] if c["change"] == NAME]
    ''','''def _card(root: Path) -> dict:
        """008's card on the board, its landing step recorded in the train as it stands."""
        factory._record_land(root, _folder(root), "gate")
        return next(c for c in board.state(root)["changes"] if c["change"] == NAME)


    def _marked(root: Path, run) -> tuple[bool, bool]:
        """What the board marks a train card as: its loop idle, or running unattended."""
        card = _card(root)
    ''')
    r('LOOP in sdlc.needs_of(_loop_card(root))','LOOP in _card(root)["needs"]')
    r('board.next_action(_loop_card(root)) == RERUN','_card(root)["next"] == RERUN')
    r('''"land-checks", None, "main", 1)[0:20],
            _by_live("the train names no j", "no train under way n")),''','''"land-checks", "approver"
            ).split(f" {NAME}")[0].split(" of")[0],
            _by_live("the train names no judgement", "no train under way names")),''')
    r('''        lambda root, run: factory._land_task(root, _folder(root), "land''','''        lambda root, run: factory._land_task(
                root, _folder(root), "land''')
    r('''            run, factory.train.cmd_resolve, root, "008", False, onto=_git(root, "rev-parse", "HEAD~1")
    ''','''            run, factory.train.cmd_resolve, root, "008", False,
                onto=_git(root, "rev-parse", "HEAD~1"),
    ''')
    r('''        lambda root, run: _said(root, run, run=True), {None: NONE, "under way": "ran", "running": WAY}),''','''        lambda root, run: _said(root, run, run=True),
            {None: NONE, "under way": "ran", "running": WAY}),''')
    p.write_text(t)
    E
    uv run --group dev ruff format -q tests; uv run --group dev ruff check tests
    uv run --group dev pytest -q tests/test_train_lifecycle.py -k reader -vv 2>&1 | grep "^E  \|^FAILED\|^ERROR\|passed\|failed\|^tests.*Error\|^plugins.*Error\|^scripts.*Error" | grep -v "^E  *+\|^E *$"| cut -c1-1500
Exit: 0
Output:
    E       AssertionError: ["factory._land_task in landed says 'no landing round is under way: run land first', its cell 'no train under way names'"]
    E       assert not ["factory._land_task in landed says 'no landing round is under way: run land first', its cell 'no train under way names'"]
    tests/test_train_lifecycle.py:662: AssertionError
    E       AssertionError: ["factory._land_task in ejected says 'no landing round is under way: run land first', its cell 'no train under way names'"]
    E       assert not ["factory._land_task in ejected says 'no landing round is under way: run land first', its cell 'no train under way names'"]
    tests/test_train_lifecycle.py:662: AssertionError
    E   TypeError: _said() got multiple values for argument 'run'
    tests/test_train_lifecycle.py:554: TypeError
    E   TypeError: _said() got multiple values for argument 'run'
    tests/test_train_lifecycle.py:554: TypeError
    E   TypeError: _said() got multiple values for argument 'run'
    tests/test_train_lifecycle.py:554: TypeError
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[None]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[live]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[landed]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[ejected]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[None]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[under way]
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[running]
    ================== 7 failed, 3 passed, 13 deselected in 8.20s ==================

### Call 59

Command:
    python3 - <<'E'
    from pathlib import Path
    p=Path("tests/test_train_lifecycle.py"); t=p.read_text()
    def r(a,b):
        global t
        assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
    r('''def _said(root: Path, run, **asked) -> str:
        out = run(factory.train.cmd_train, root, **asked)[1]
    ''','''def _said(root: Path, runs, **asked) -> str:
        out = runs(factory.train.cmd_train, root, **asked)[1]
    ''')
    r('''    below = root / ".sdlc" / "work" / "007-below"
        below.mkdir()
        (below / "intent.md").write_text("---\\nid: 007\\nstage: test\\n---\\n", encoding="utf-8")
        return root
    ''','''    return root
    ''')
    r('''    _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "below")
    ''','''    below = root / ".sdlc" / "work" / "007-below"
        below.mkdir()
        (below / "intent.md").write_text("---\\nid: 007\\nstage: test\\n---\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "below")
    ''')
    r('"base_tip": "moved", "expected"','"base_tip": on, "expected"')
    r('''        lambda root, run: factory.train.leak_lines(root, _folder(root)),
            _by_live(["007-below/a leak", f"{NAME}/a leak"], [f"{NAME}/a leak"])),''','''        _leaks, _by_live([f"007-below/{LEAK}", f"{NAME}/{LEAK}"], [f"{NAME}/{LEAK}"])),''')
    r('''def _closed(root: Path, run) -> str:''','''LEAK = "notes.md:1"


    def _leaks(root: Path, run) -> list[str]:
        """The lines a landing gate refuses, with a home path in 008's folder and in the one below."""
        for name in ("007-below", NAME):
            text = "/".join(("", "Users", "someone", "notes")) + "\\n"
            (root / ".sdlc" / "work" / name / "notes.md").write_text(text, encoding="utf-8")
        return factory.train.leak_lines(root, _folder(root))


    def _judged(root: Path, run) -> str:
        """What `agent --task land-checks` says of 008, a landing round open and its checks as shown."""
        (_folder(root) / "reviews" / "land-1").mkdir(parents=True)
        said = factory._land_task(root, _folder(root), "land-checks", "approver")
        return said.split(f" {NAME}")[0].split(" of")[0]


    def _closed(root: Path, run) -> str:''')
    a=t.index('    "factory._land_task": ('); b=t.index('    "factory._gate_step": (')
    t=t[:a]+'''    "factory._land_task": (
            _judged, _by_live("the train names no judgement", "no train under way names")),
    '''+t[b:]
    r('''    tmp_path, monkeypatch, capsys, stood, state
    ) -> None:
        """R9: each reader, asked of a change in''','''    tmp_path, capsys, stood, state
    ) -> None:
        """R9: each reader, asked of a change in''')
    r('''    monkeypatch.setattr(factory, "forbidden_lines", lambda folder, root: ["a leak"])
    ''','')
    p.write_text(t)
    E
    uv run --group dev ruff format -q tests; uv run --group dev ruff check tests
    uv run --group dev pytest -q tests/test_train_lifecycle.py -k reader -vv 2>&1 | grep "^E  \|^FAILED\|^ERROR\|passed\|failed\|^tests.*Error\|^plugins.*Error\|^scripts.*Error" | grep -v "^E  *+\|^E *$\|assert not"| cut -c1-1500
Exit: 0
Output:
    All checks passed!
    ====================== 10 passed, 13 deselected in 8.49s =======================

### Call 60

Command:
    . /tmp/m.sh; export N=2; T=tests/test_train_lifecycle.py; F=plugins/factory/scripts
    echo R7; OLD='    return "running" if held else "under way"' NEW='    return "under way"' m scripts/run_records.py $T
    echo R8; OLD='        ("ejected", None, "train --stop"),' NEW='' m scripts/run_records.py $T -k makes
    echo R8b; OLD='    if name is None or name not in train_live(state):
            return factory.emit({"refusals": [f"{ident} isn' NEW='    if name is None:
            return factory.emit({"refusals": [f"{ident} isn' m $F/train.py $T
    echo R9; OLD='    named = factory.train.train_names(root, folder)
        return named[1].get("impact") if named else None' NEW='    state = factory.read_train(root)
        return state["changes"].get(folder.name, {}).get("impact") if state else None' m $F/landing.py $T
    echo R10; OLD='    if at not in records.TRAIN_LIFECYCLE["begins"]:' NEW='    if False:' m $F/train.py $T
    echo R11start; OLD='    if purpose == "build" and (why := train_refusal(root, folder)):' NEW='    if purpose == "x" and (why := train_refusal(root, folder)):' m $F/factory.py $T
    echo R11patch; OLD='    if why := factory.train_refusal(root, folder):' NEW='    if why := None:' m $F/patch_round.py $T
    echo R11restart; OLD='    if why := train_refusal(root, folder):' NEW='    if why := None:' m $F/factory.py $T; git status --short
Exit: 0
Output:
    FAILED tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[patch]
    1 failed, 22 passed in 19.38s
    R11restart
    RED
    E           AssertionError: live
    E           assert False == ('live' not in (None, 'landed', 'ejected'))
    tests/test_train_lifecycle.py:315: AssertionError
    FAILED tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[restart]
    1 failed, 22 passed in 19.23s
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M scripts/closing.py
     M scripts/run_records.py
     M tests/test_patch_lifecycle.py
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_train_lifecycle.py

### Call 61

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_patch_round.py tests/test_modules.py tests/test_suite_shape.py tests/test_round_gate.py 2>&1 | tail -12
Exit: 0
Output:
    ........................................................................ [ 12%]
    ......................................................s................. [ 25%]
    ........................................................................ [ 38%]
    ........................................................................ [ 51%]
    ........................................................................ [ 64%]
    ........................................................................ [ 77%]
    ........................................................................ [ 90%]
    .....................................................                    [100%]
    556 passed, 1 skipped in 548.52s (0:09:08)

### Call 62

Command:
    sed -n 226,238p scripts/sdlc.py; grep -n "PLUGIN_DIR" scripts/sdlc.py | head -5; grep -n "^import importlib\|^import" scripts/sdlc.py | head -30; sed -n 9964,9980p scripts/sdlc.py; F=plugins/factory/scripts; grep -n "restart_state\|\.HOLDS\|\bHOLDS\b\|\bSTARTS\b" $F/*.py; grep -n '"stage") == \|stage in (\|stage not in (\|stage == \|stage != ' $F/factory.py $F/run_state.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/holding.py:809:        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(factory.HOLDS))
    plugins/factory/scripts/patch_round.py:208:            return None, None  # `restart_state()` says why
    plugins/factory/scripts/factory.py:2625:    elif purpose == "build" and stage in ("test", "shipped") and tier in (1, 2):
    plugins/factory/scripts/factory.py:2631:        elif stage == "shipped":
    plugins/factory/scripts/factory.py:2668:    building = purpose == "build" and stage == "build" and not out["refusals"]
    plugins/factory/scripts/factory.py:4422:    if stage != "test":
    plugins/factory/scripts/factory.py:5863:    if stage == "build" or start.get("upgraded") or start.get(REASK) or start.get("patch"):
    plugins/factory/scripts/factory.py:6998:    if stage == "test":
    plugins/factory/scripts/factory.py:7148:    if stage not in ("plan", "build"):
    plugins/factory/scripts/factory.py:7375:    if stage != "build":
    plugins/factory/scripts/factory.py:7846:    if stage != "test" or tier not in (1, 2):
    plugins/factory/scripts/factory.py:10935:    if stage == "build":
    plugins/factory/scripts/factory.py:10941:    if stage in ("test", "shipped") and patch_round.patch_offer(root, folder, stage)[0] is not None:
    plugins/factory/scripts/factory.py:10949:    if stage == "test" and tier in (1, 2):
    plugins/factory/scripts/factory.py:11109:    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    plugins/factory/scripts/factory.py:11110:    if stage not in ("build", "test") and not uncommitted:
    plugins/factory/scripts/factory.py:11285:    return meta.get("stage") == "test"
    plugins/factory/scripts/run_state.py:414:    elif upgrade and upgrade["round"] > built and stage != "build" and not decision:
    plugins/factory/scripts/run_state.py:418:    elif decision and stage == "build" and not prechecked(root, folder):
    plugins/factory/scripts/run_state.py:422:    elif decision and stage == "build":

### Call 63

Command:
    sed -n 7940,8075p scripts/sdlc.py; sed -n 7899,7920p scripts/sdlc.py; sed -n 7559,7590p scripts/sdlc.py; sed -n 14013,14030p scripts/sdlc.py; sed -n 14086,14098p scripts/sdlc.py; sed -n 13996,14012p scripts/sdlc.py; F=plugins/factory/scripts; sed -n 795,860p $F/holding.py; sed -n 604,660p $F/holding.py
Exit: 0
Output:
                [f"{w['change']} ({wait_text(w)})" for w in new]))  # fmt: skip
        tier, stage = start.get("tier"), start.get("stage")
        fast = factory._base_command(root, base, "round_check") if base else None
        if base is None or factory.run_digest(
            factory._run_fields(root, tier, folder), factory._base_check(root, base),
            factory._sensitive(root, base), fast,
        ) != record["run"]:  # fmt: skip
            why.append(
                "the run the yes approved is not the run that would start now: the base branch's "
                "factory config or gate changed"
            )
        if (tier, stage) not in factory.HOLDS:
            why.append(f"{folder.name} is tier {tier} at stage: {stage}, past where a hold stands")
        if start.get("restart") or start.get("upgraded") or start.get(factory.REASK):
            why.append(f"{folder.name} has a restart, an upgrade or a reask under way")
        return {"approves": record["approves"], "on": record["on"], "since": record["since"],
                "starts": not why, "why": why}  # fmt: skip


    def _id_key(ident: str) -> int:

### Call 64

Command:
    sed -n 700,775p scripts/board.py; sed -n 1249,1278p scripts/board.py; sed -n 997,1012p scripts/board.py; sed -n 893,935p scripts/board.py; grep -n '"stage"\|stage ==\|stage in\|stage !=' scripts/board.py | sed -n 1,60p; sed -n 60,80p tests/factory_helpers.py; sed -n 28,60p tests/factory_helpers.py; cat tests/intents.py | head -60
Exit: 0
Output:
        wanted = [*SECTIONS, *(["Approach"] if tier and tier.group(1) == "1" else [])]
        for name in wanted:
            heading = f"## {name}"
            lines = body.splitlines()
            if heading not in (ln.rstrip() for ln in lines):
                body = body.rstrip("\n") + f"\n\n{heading}\n\nWritten.\n"
                continue
            at = next(i for i, ln in enumerate(lines) if ln.rstrip() == heading)
            rest = lines[at + 1 :]
            end = next((i for i, ln in enumerate(rest) if ln.startswith("## ")), len(rest))
            if not any(ln.strip() for ln in rest[:end]):
                lines[at + 1 : at + 1] = ["", "Written."]
                body = "\n".join(lines) + ("\n" if body.endswith("\n") else "")
        return head + body


    def write(path: Path, origin: str = "self") -> Path:
        """Rewrite the intent at `path` as `written()` gives it; `path` back."""
        path.write_text(written(path.read_text(encoding="utf-8"), origin), "utf-8", newline="\n")
        return path

### Call 65

Command:
    python3 - <<'E'
    from pathlib import Path
    def edit(path, *pairs):
        p=Path(path); t=p.read_text()
        for a,b in pairs:
            assert t.count(a)==1,(path,t.count(a),a[:90]); t=t.replace(a,b)
        p.write_text(t)
    F="plugins/factory/scripts/"
    edit("scripts/run_records.py",('''    return "landed" if mine.get("landed") else "ejected" if mine.get("ejected") else "live"


    ''','''    return "landed" if mine.get("landed") else "ejected" if mine.get("ejected") else "live"


    # A change's stage (523), its intent's `stage:` line, which is the state: no function gives it. The
    # states are in the order a change goes through them, `spike` aside, which is entered from any open
    # stage and left to any (nothing records which it came from, so the table can't say `back`). `by
    # hand` is a person's, or a skill's, edit of the line. A hand-built change ships from whatever
    # stage its line says, since nothing moves that line between `plan` and `shipped`. `stays` is each
    # stage a command may run in without moving it. The guards, each read where its step is taken:
    # `starts` (a build) and `holds` by tier and stage, `patches` (a patch round), `prechecks`, `lands`
    # and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at. Where a
    # restart or an upgrade may begin is `starts_from()`. `tests/test_stage_lifecycle.py`.
    _OPEN = ("plan", "spike", "design", "build", "test", "ship")
    STAGE_LIFECYCLE = {
        "states": (*_OPEN, "shipped", "dropped"),
        "transitions": (
            (None, "plan", "new"),
            *(
                (source, to, by)
                for source, to in (
                    ("plan", "design"), ("plan", "build"), ("design", "build"), ("build", "test"),
                    ("spike", "plan"), ("spike", "design"), ("spike", "build"), ("spike", "test"),
                )
                for by in ("stage", "by hand")
            ),
            ("test", "ship", "by hand"),
            ("spike", "ship", "by hand"),
            *((source, "spike", "by hand") for source in _OPEN if source != "spike"),
            ("build", "plan", "upgrade"),
            ("test", "build", "restart"),
            *((source, "shipped", "ship") for source in _OPEN),
            *((source, "dropped", "drop") for source in _OPEN),
            ("shipped", None, "close"),
            ("dropped", None, "close"),
        ),
        "stays": (("plan", "upgrade"),),
        "starts": ((1, "plan"), (1, "build"), (2, "plan"), (2, "design"), (2, "build")),
        "holds": ((1, "plan"), (2, "plan"), (2, "design")),
        "patches": ("test", "shipped"),
        "prechecks": ("build",),
        "owes_spec": ("design", "build", "test", "ship", "shipped"),
        "owes_plan": ("build", "test", "ship", "shipped"),
        "lands": ("test", "shipped"),
        "closes": ("shipped", "dropped"),
    }  # fmt: skip


    def starts_from(table: dict, command: str) -> tuple[str | None, ...]:
        """The states `command` may run in by lifecycle `table`, in its order: each it moves from, and
        each its `stays` says it leaves as it is."""
        moves = {source for source, _, by in table["transitions"] if by == command}
        stays = {state for state, by in table.get("stays", ()) if by == command}
        return tuple(s for s in (None, *table["states"]) if s in moves | stays)


    def moves_to(table: dict, source: str | None, command: str) -> tuple[str | None, ...]:
        """The states `command` may move `source` to by lifecycle `table`, in its order."""
        to = {to for at, to, by in table["transitions"] if (at, by) == (source, command)}
        return tuple(s for s in (None, *table["states"]) if s in to)


    '''))
    p=Path("scripts/sdlc.py"); t=p.read_text()
    a=t.index("def _load_run_records():"); b=t.index("run_records = _load_run_records()\n")+len("run_records = _load_run_records()\n")
    loader=t[a:b]; t=t[:a].rstrip("\n")+"\n"+t[b:]
    i=t.index("# The plugin's own files, resolved from this one"); j=t.index('TEMPLATE_DIR = PLUGIN_DIR / "templates"')
    own=t[i:j]; t=t[:i]+t[j:]
    k=t.index('# Stage 6 is "maintain"')
    t=t[:k]+own+"\n\n"+loader+"\n"+t[k:]
    p.write_text(t)
    edit("scripts/sdlc.py",
    ('STAGES = ["plan", "spike", "design", "build", "test", "ship", "shipped", "dropped"]\n','''# The stages, their order, what moves one to the next and each step's guard are declared once, in
    # `run_records.STAGE_LIFECYCLE` (523).
    STAGES = list(run_records.STAGE_LIFECYCLE["states"])
    '''),
    ('PLAN_REQUIRED_FROM = ["build", "test", "ship", "shipped"]\nSPEC_REQUIRED_FROM = ["design", "build", "test", "ship", "shipped"]\n','''PLAN_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_plan"]
    SPEC_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_spec"]
    '''),
    ('UPGRADE_FROM = ("plan", "build")','UPGRADE_FROM = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")'),
    ('''            f"{branch} is at stage: {stage}; upgrade takes a Tier 1 change at stage: plan or build"
    ''','''            f"{branch} is at stage: {stage}; upgrade takes a Tier 1 change at stage: "
                f"{' or '.join(UPGRADE_FROM)}"
    '''),
    ('''        print(f"⚠  {path.name} has no intent.md — nothing to stamp", file=sys.stderr)
            return 1
    ''','''        print(f"⚠  {path.name} has no intent.md — nothing to stamp", file=sys.stderr)
            return 1
        # A dropped change lands nothing (523): stamped shipped, its close would merge its code.
        if _stage(path) == "dropped":
            print(
                f"⚠  {path.name} is dropped: /sdlc:close {path.name.split('-')[0]} records it. "
                "Not stamping.",
                file=sys.stderr,
            )
            return 1
    '''))
    edit("scripts/closing.py",('    if kind not in ("shipped", "dropped"):\n        report["refusals"].append(\n            f"{branch} isn\'t shipped','    if kind not in sdlc.run_records.STAGE_LIFECYCLE["closes"]:\n        report["refusals"].append(\n            f"{branch} isn\'t shipped'))
    edit(F+"factory.py",
    ('# The stages a factory step moves a change between. `shipped` stays `sdlc ship`\'s alone.\nSTAGES = ("plan", "design", "build", "test")\n','''# The stages a factory step moves a change between, those the stage table's `stage` rows move to
    # (523). `shipped` stays `sdlc ship`'s alone.
    STAGES = tuple(
        s for s in run_records.STAGE_LIFECYCLE["states"]
        if any((to, by) == (s, "stage") for _, to, by in run_records.STAGE_LIFECYCLE["transitions"])
    )  # fmt: skip
    '''),
    ('''STARTS = {
        "build": {(2, "plan"), (2, "design"), (2, "build"), (1, "plan"), (1, "build")},
    }
    ''','''STARTS = {"build": run_records.STAGE_LIFECYCLE["starts"]}
    '''),
    ('HOLDS = {(1, "plan"), (2, "plan"), (2, "design")}','HOLDS = run_records.STAGE_LIFECYCLE["holds"]'),
    ('''    elif purpose == "build" and stage in ("test", "shipped") and tier in (1, 2):
    ''','''    elif purpose == "build" and stage in (*stages["patches"], *restarts) and tier in (1, 2):
    '''),
    ('''        elif stage == "shipped":
                out["refusals"].append(why or f"{folder.name} is shipped: there is nothing to build")
    ''','''        elif stage not in restarts:
                out["refusals"].append(why or f"{folder.name} is {stage}: there is nothing to build")
    '''),
    ('''    if purpose == "build" and (why := train_refusal(root, folder)):
    ''','''    stages = run_records.STAGE_LIFECYCLE
        restarts = run_records.starts_from(stages, "restart")
        if purpose == "build" and (why := train_refusal(root, folder)):
    '''),
    ('''    if stage != "test" or tier not in (1, 2):
            why = f"restart takes a tier 1 or 2 change at stage: test; {folder.name} is tier {tier} "
            return emit({"refusals": [why + f"at stage: {stage}"]}, 1)
    ''','''    restarts = run_records.starts_from(run_records.STAGE_LIFECYCLE, "restart")
        if stage not in restarts or tier not in (1, 2):
            why = (f"restart takes a tier 1 or 2 change at stage: {' or '.join(restarts)}; "
                   f"{folder.name} is tier {tier} at stage: {stage}")  # fmt: skip
            return emit({"refusals": [why]}, 1)
    '''),
    ('''    if stage not in ("plan", "build"):
            why = f"upgrade takes a Tier 1 change at stage: plan or build, not stage: {stage}"
    ''','''    upgrades = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
        if stage not in upgrades:
            why = (f"upgrade takes a Tier 1 change at stage: {' or '.join(upgrades)}, not stage: "
                   f"{stage}")  # fmt: skip
    '''),
    ('''    if stage in ("test", "shipped") and patch_round.patch_offer(root, folder, stage)[0] is not None:
    ''','''    stages = run_records.STAGE_LIFECYCLE
        if stage in stages["patches"] and patch_round.patch_offer(root, folder, stage)[0] is not None:
    '''),
    ('''    if stage == "test" and tier in (1, 2):
            restart, why = restart_state(folder)
    ''','''    if stage in run_records.starts_from(stages, "restart") and tier in (1, 2):
            restart, why = restart_state(folder)
    '''),
    )
    edit(F+"patch_round.py",('''    if stage == "shipped":
            if not _unlanded_shipped(root, folder):
                return None, f"{folder.name} is shipped and landed: there is nothing to patch"
        elif stage == "test":
    ''','''    if stage not in factory.run_records.STAGE_LIFECYCLE["patches"]:
            return None, None
        if stage == "shipped":
            if not _unlanded_shipped(root, folder):
                return None, f"{folder.name} is shipped and landed: there is nothing to patch"
        else:
    '''),
    ('''            if opened or reconsider or not factory.unbuilt_answers(root, folder):
                    return None, None
        else:
            return None, None
    ''','''            if opened or reconsider or not factory.unbuilt_answers(root, folder):
                    return None, None
    '''))
    edit(F+"landing.py",('''    if meta.get("stage") != "build":
            why = f"{folder.name} is at stage: {meta.get('stage')}: precheck runs only at stage: build"
    ''','''    prechecks = factory.run_records.STAGE_LIFECYCLE["prechecks"]
        if meta.get("stage") not in prechecks:
            why = (f"{folder.name} is at stage: {meta.get('stage')}: precheck runs only at stage: "
                   f"{' or '.join(prechecks)}")  # fmt: skip
    '''),
    ('''    if meta.get("stage") not in ("test", "shipped") or decision is None:
            return {**out, "refusal": f''','''    lands = factory.run_records.STAGE_LIFECYCLE["lands"]
        if meta.get("stage") not in lands or decision is None:
            return {**out, "refusal": f'''))
    edit(F+"parking.py",('''        if meta.get("stage") not in ("test", "shipped") or decision is None:
    ''','''        lands = factory.run_records.STAGE_LIFECYCLE["lands"]
            if meta.get("stage") not in lands or decision is None:
    '''))
    E
    grep -n "run_records = _load_run_records" plugins/factory/scripts/factory.py; uv run --group dev python scripts/sdlc.py config | head -3; uv run --group dev ruff format scripts plugins tests; uv run --group dev ruff check scripts plugins tests; git diff --stat; python3 -c "
    import sys;sys.path.insert(0,'tests')" ; uv run --group dev pytest -q tests/test_lifecycles.py tests/test_modules.py tests/test_output_checks.py 2>&1 | tail -8
Exit: 0
Output:
      "config_file": ".sdlc/config.toml",
      "work": {
    258 files left unchanged
    All checks passed!
     plugins/factory/scripts/factory.py     |  60 ++++++++++----
     plugins/factory/scripts/landing.py     |   9 ++-
     plugins/factory/scripts/parking.py     |   3 +-
     plugins/factory/scripts/patch_round.py |   8 +-
     plugins/factory/scripts/train.py       |  10 +--
     scripts/closing.py                     |  21 ++---
     scripts/run_records.py                 | 143 +++++++++++++++++++++++++++++++++
     scripts/sdlc.py                        |  64 +++++++++------
     tests/test_patch_lifecycle.py          | 114 +++++++++-----------------
     9 files changed, 293 insertions(+), 139 deletions(-)
    ........................................................................ [ 29%]
    ........................................................................ [ 59%]
    ........................................................................ [ 88%]
    ...........................                                              [100%]
    243 passed in 28.78s
    [This command modified 4 files you've previously read: plugins/factory/scripts/factory.py, scripts/sdlc.py, scripts/closing.py, scripts/run_records.py. Call Read before editing.]

### Call 66

Command:
    cat > /tmp/sscan.py <<'E'
    import sys; sys.path.insert(0,"tests")
    import lifecycles as L, ast
    ST=("plan","spike","design","build","test","ship","shipped","dropped")
    def staged(node, closing):
        for n in ast.walk(node):
            if isinstance(n,ast.Constant) and n.value=="stage": return True
            if isinstance(n,ast.Name) and n.id=="stage": return True
            if isinstance(n,ast.Call) and getattr(n.func,"attr",getattr(n.func,"id",""))=="_stage": return True
            if closing and (isinstance(n,ast.Name) and n.id=="kind" or isinstance(n,ast.Attribute) and n.attr=="kind"): return True
        return False
    def reads(m,fn):
        a=fn.args; ps={x.arg for x in [*a.args,*a.kwonlyargs]}
        return "stage" in L.keys_read(fn) or "stage" in ps or "_stage" in L.called(fn) or (m=="closing" and any(isinstance(n,ast.Attribute) and n.attr=="kind" for n in ast.walk(fn))) or fn.name=="_stage"
    def named(m,fn):
        out=set()
        for n in ast.walk(fn):
            if isinstance(n,ast.Compare) and staged(n,m=="closing"):
                for x in ast.walk(n):
                    if isinstance(x,ast.Constant) and x.value in ST: out.add(x.value)
                    if isinstance(x,ast.Name) and x.id=="CLOSED": out|={"shipped","dropped"}
        return tuple(s for s in ST if s in out)
    by={}
    for n,f in L.all_functions().items():
        m=n.split(".")[0]
        if m in("metrics",) : continue
        if reads(m,f) or named(m,f): by.setdefault(named(m,f),[]).append(n)
    for k,v in by.items(): print(k,len(v)); print("   "," ".join(v))
    E
    uv run --group dev python /tmp/sscan.py; grep -n "^CLOSED" scripts/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
        run_records.run_span
    ('build',) 11
        sdlc.artifact_gaps sdlc._stall_reading sdlc.stalled_of sdlc.seen_stage autopilot.hand_back factory._record_owed factory.fable_refusals factory.cmd_tell factory.cmd_sweep factory.cmd_fresh run_state.loop_state
    ('plan', 'build', 'shipped', 'dropped') 1
        sdlc.analyze
    ('plan', 'build', 'test', 'shipped', 'dropped') 1
        sdlc.needs_of
    ('plan', 'test', 'shipped', 'dropped') 1
        sdlc.column
    ('ship', 'shipped', 'dropped') 1
        sdlc.cmd_intake
    ('plan', 'design', 'build', 'test') 1
        sdlc.cli_status
    ('plan', 'build') 1
        factory._start_out
    ('plan',) 2
        factory.cmd_write_spec holding.cmd_hold
    ('build', 'test', 'shipped') 1
        factory.accept_build
    scripts/board.py:87:CLOSED = ("shipped", "dropped")

### Call 67

Command:
    git status --short; grep -n "R1[2-9]\|R2[01]" .sdlc/work/523-lifecycle-tables/spec.md | cut -c1-120; sed -n '/STAGE_LIFECYCLE = /,/^def moves_to/p' scripts/run_records.py; grep -n "^def moves_to" -A14 scripts/run_records.py; grep -n "^def cmd_stage" -A75 plugins/factory/scripts/factory.py
Exit: 0
Output:
    7046-    next poll. The person's alone (R8): refused, writing nothing, under a live autopilot run and
    7047-    for no such change. A clear of no mark writes nothing and exits 0."""
    7048-    if autopilot_running(root):
    7049-        return emit({"refusals": ["urgent is the person's call: never under autopilot"]}, 1)
    7050-    folder, refusal = find_change(root, ident)
    7051-    if refusal:
    7052-        return emit({"refusals": [refusal]}, 1)
    7053-    where = _slot_dir(root)
    7054-    if where is None:
    7055-        return emit({"refusals": ["no git common dir: the gate queue lives there"]}, 1)
    7056-    path = where / run_records.URGENT_FILE
    7057-    try:
    7058-        data = json.loads(path.read_text(encoding="utf-8"))
    7059-    except (OSError, UnicodeDecodeError, ValueError):
    7060-        data = None
    7061-    marks = data.get("changes") if isinstance(data, dict) else None
    7062-    marks = dict(marks) if isinstance(marks, dict) else {}
    7063-    if clear and folder.name in marks:
    7064-        del marks[folder.name]
    7065-        _write_atomic(path, json.dumps({"changes": marks}, indent=2) + "\n")

### Call 68

Command:
    sed -n '/## Requirements/,/## Verification/p' .sdlc/work/523-lifecycle-tables/spec.md | awk '/R12/,0'
Exit: 0
Output:
      patch round's guard ask about the wrong states.
    - **Each table beside its reader, with pinned copies.** The deploy's readers are in `sdlc.py`, the
      train's in both scripts. One shared module avoids the copies.
    - **The deploy alone, with the train and stages as later changes.** The supervisor advised it, since
      the train is the most complex and all three touch sensitive files. The person chose one change. The
      phases keep each review round to one lifecycle.
    - **One table for the train and its members.** A train under way can hold a landed member and a live
      one, so one state can't say both.
    - **`stopped`, `done` and `put back` as train states.** No record holds the first two, and the third
      is true of a branch, not of a train.
    - **A wildcard for `spike`.** Every reader of the table would need a special case for one row.
    - **A run cell for every function that names a stage.** There are dozens, most asking only whether a
      change is closed. Running each in eight stages would cost minutes for answers its source already
      shows.
    - **Tables for `verdicts`' `next` and the train's next step.** They choose from many inputs, so a
      table would become an engine.
    - **Leaving `factory.py stage` as it is and declaring every pair.** The table would then say a dropped
      change may go back to `build`, which nothing intends.

    ## Verification

### Call 69

Command:
    cat tests/in_process.py | head -120; sed -n 1,140p tests/test_deploy_lifecycle.py; git diff scripts/sdlc.py scripts/closing.py plugins/ | grep '^[+-]' | cut -c1-140; uv run --group dev python -c "
    import sys;sys.path.insert(0,'scripts');import run_records as r;print(r.moves_to(r.STAGE_LIFECYCLE,'plan','stage'))"
Exit: 0
Output:
    +            file=sys.stderr,
    +        )
    +        return 1
    -
    -
    -def _load_run_records():
    -    """`scripts/run_records.py`, the one reader of a factory run's files, by path like
    -    `metrics.py`, and pure like it: nothing is bound into it. The board and close read it through
    -    their binding, as `sdlc.run_records`, so a test's stand-in here reaches them too.
    -    `factory.py` loads the same file for itself, through `sdlc_path()` (495)."""
    -    spec = importlib.util.spec_from_file_location(
    -        "sdlc_run_records", PLUGIN_DIR / "scripts" / "run_records.py"
    -    )
    -    mod = importlib.util.module_from_spec(spec)
    -    spec.loader.exec_module(mod)
    -    return mod
    -
    -
    -run_records = _load_run_records()
    ('design', 'build')

### Call 70

Command:
    sed -n 1,190p tests/test_train_lifecycle.py; ls tests | tr '\n' ' '; git grep -n "cmd_stage\|\"stage\", " -- tests | cut -c1-150 | head -60
Exit: 0
Output:
    tests/test_factory_decisions.py:1975:    _run(capsys, factory.cmd_stage, root, "008", stage)
    tests/test_factory_loop.py:195:    code, out = _run(capsys, factory.cmd_stage, root, "008", "build")
    tests/test_factory_loop.py:200:    assert [a.split(":")[0] for a, _ in changed] == ["stage", "updated"]
    tests/test_factory_loop.py:202:    code, out = _run(capsys, factory.cmd_stage, root, "008", "shipped")
    tests/test_factory_loop.py:219:    code, out = _run(capsys, factory.cmd_stage, root, "008", "build")
    tests/test_factory_loop.py:223:        code, out = _run(capsys, factory.cmd_stage, root, "008", "test")
    tests/test_factory_loop.py:224:        assert code == 0 and set(out) == {"change", "stage", "cost"}, out
    tests/test_factory_loop.py:225:    code, out = _run(capsys, factory.cmd_stage, root, "008", "shipped")
    tests/test_factory_loop.py:303:    _run(capsys, factory.cmd_stage, root, "008", "test")
    tests/test_factory_loop.py:325:@pytest.mark.parametrize("stage", ["build", "test"])
    tests/test_factory_seed.py:970:    _run(capsys, factory.cmd_stage, tree, out["change"][:3], "design")
    tests/test_factory_seed.py:971:    code, staged = _run(capsys, factory.cmd_stage, tree, out["change"][:3], "test")
    tests/test_factory_seed.py:1285:        (factory.cmd_stage, tree, number, "design"),
    tests/test_metrics.py:1004:    return ev(t, "stage", to=to)
    tests/test_output_checks.py:248:    ("stage", "first", "upgraded", "gap"),
    tests/test_sdlc.py:99:    assert keys == ["id", "slug", "tier", "stage", "created", "updated", "shipped", "idea"], (
    tests/test_sdlc.py:2388:    ("serves", "stage", "error"),
    tests/test_sdlc.py:3516:@pytest.mark.parametrize("stage", sdlc.STAGES)
    tests/test_short_questions.py:338:@pytest.mark.parametrize("stage", ["plan", "test"])
    tests/test_stalled.py:53:@pytest.mark.parametrize("stage", ["plan", "design", "test", "shipped"])

### Call 71

Command:
    git grep -n 'factory.py" stage\|factory.py stage\|`stage <\|scripts/factory.py stage' -- plugins docs skills AGENTS.md | cut -c1-260; grep -n '"stage"' plugins/factory/scripts/autopilot.py plugins/factory/scripts/factory.py | head -60; sed -n 795,830p tests/test_factory_agent.py; sed -n 185,235p tests/test_factory_loop.py; sed -n 960,975p tests/test_factory_seed.py; sed -n 1275,1295p tests/test_factory_seed.py; sed -n 1826,1842p tests/test_factory_decisions.py; sed -n 1965,1980p tests/test_factory_decisions.py; sed -n 1440,1456p tests/test_factory_decisions.py; sed -n 1660,1672p tests/test_factory_decisions.py
Exit: 0
Output:
        assert (folder / "decision-1.md").read_bytes() == first
        assert (folder / "decision-2.md").read_text() == "DECISION: ESCALATE\n\nAgain.\n"
        # An archive already there under the next number is never written over.
        (folder / "decision.md").write_text("DECISION: ESCALATE\n\nThird.\n", encoding="utf-8")
        _run(capsys, factory.cmd_stage, root, "008", "test")
        (folder / "decision-9.md").write_text("kept\n", encoding="utf-8")
        code, out = _restart(root, capsys)
        root = _change(tmp_path, 2, "test")
        folder = _escalated(root)
        assert [r["change"] for r in _run(capsys, factory.parking.cmd_ready, root)[1]["ready"]] == [
            NAME
        ]
        _restart(root, capsys)
        assert _run(capsys, factory.parking.cmd_ready, root)[1]["ready"] == []
        assert factory.read_decision(folder) == (None, None)
        _round(root, 4)
        (folder / "decision.md").write_text("DECISION: READY\n\nDone now.\n", encoding="utf-8")
        _run(capsys, factory.cmd_stage, root, "008", "test")
        ready = _run(capsys, factory.parking.cmd_ready, root)[1]["ready"]
        assert [(r["change"], r["decision"]) for r in ready] == [(NAME, "READY")]

### Call 72

Command:
    sed -n 395,440p plugins/factory/skills/build/SKILL.md; sed -n 85,115p plugins/factory/scripts/autopilot.py; git grep -n -i "stage" -- plugins/factory/skills | grep -i "design\|build" | cut -c1-220 | head -40
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:457:It lists each change at `stage: build` with the step its supervisor owes (`next`), whose step
    plugins/factory/skills/build/SKILL.md:499:   `words.md` says how it is recorded. A finding still open at `stage: test` is offered by
    plugins/factory/skills/build/SKILL.md:627:   - **`precheck`**: the decision is in, the change is still at `stage: build`, and it has a
    plugins/factory/skills/build/SKILL.md:640:     for the change, reported; it stays at `stage: build`. Never run `factory.py accept` here: it
    plugins/factory/skills/build/SKILL.md:642:   - **`handback`**: the decision is in and readable, and the change is still at `stage: build`.
    plugins/factory/skills/build/SKILL.md:646:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
    plugins/factory/skills/build/SKILL.md:649:     A refusal is a stop for the change, reported; it stays at `stage: build`.
    plugins/factory/skills/build/SKILL.md:650:   - **`done`**: the change is handed back, at `stage: test`. Go to Step 4.
    plugins/factory/skills/build/SKILL.md:651:   - **`stop`**: report its `problems` for the change, and leave it. It stays at `stage: build`,
    plugins/factory/skills/build/SKILL.md:702:what the run cost: the `cost` that `stage <NNN> test` printed, its `usd` total and the split
    plugins/factory/skills/build/answers.md:98:  own `sdlc.py upgrade`, which sets `tier: 2` and `stage: plan` and scaffolds `spec.md` and
    plugins/factory/skills/build/answers.md:110:  `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the
    plugins/factory/skills/build/hold.md:41:yes without a spec draft: `stage <NNN> build`, then the run. **With `released.starts` false and
    plugins/factory/skills/build/hold.md:54:draft, run `write-spec` and `stage <NNN> design`, as `SKILL.md`'s Step 3 says, and never `stage
    plugins/factory/skills/build/hold.md:56:`write-spec` and no `stage`: the change stays a Tier 2 at `stage: plan`, and its spec is drafted
    plugins/factory/skills/build/patch-round.md:3:Read when `start` gives `patch` (Step 0): a change at `stage: test` whose decision stands. It says
    plugins/factory/skills/build/patch-round.md:8:A change at `stage: test` keeps its decision when an answer changes after its last build round, a
    plugins/factory/skills/build/patch-round.md:11:and the stage left as they are. `patch` names `round` (k), `answers` (each id, its source, question
    plugins/factory/skills/build/patch-round.md:23:> uncommitted with the decision and stage as they stand.`
    plugins/factory/skills/build/patch-round.md:30:> a sensitive path, the decision and the stage stand, all left uncommitted?`

### Call 73

Command:
    sed -n 1,400p tests/factory_helpers.py; cat tests/intents.py
Exit: 0
Output:
        wanted = [*SECTIONS, *(["Approach"] if tier and tier.group(1) == "1" else [])]
        for name in wanted:
            heading = f"## {name}"
            lines = body.splitlines()
            if heading not in (ln.rstrip() for ln in lines):
                body = body.rstrip("\n") + f"\n\n{heading}\n\nWritten.\n"
                continue
            at = next(i for i, ln in enumerate(lines) if ln.rstrip() == heading)
            rest = lines[at + 1 :]
            end = next((i for i, ln in enumerate(rest) if ln.startswith("## ")), len(rest))
            if not any(ln.strip() for ln in rest[:end]):
                lines[at + 1 : at + 1] = ["", "Written."]
                body = "\n".join(lines) + ("\n" if body.endswith("\n") else "")
        return head + body


    def write(path: Path, origin: str = "self") -> Path:
        """Rewrite the intent at `path` as `written()` gives it; `path` back."""
        path.write_text(written(path.read_text(encoding="utf-8"), origin), "utf-8", newline="\n")
        return path

### Call 74

Command:
    grep -n "^def cmd_new\|^def cmd_ship\|^def cmd_drop\|^def cmd_upgrade\|^def _stage\|^def analyze\|^def artifact_gaps\|^def load_change\|^def seen_stage\|^def column\|^def needs_of" scripts/sdlc.py; sed -n '/^def cmd_upgrade/,/^@command/p' scripts/sdlc.py; sed -n '/^def cmd_ship(/,/^@command/p' scripts/sdlc.py; sed -n '/^def cmd_upgrade/,/^@command/p' plugins/factory/scripts/factory.py; sed -n '/^def cmd_restart/,/^@command/p' plugins/factory/scripts/factory.py
Exit: 0
Output:
        today = date.today().isoformat()
        text, unplaced = set_stage(intent.read_text(encoding="utf-8"), "build", today)
        if unplaced:
            return emit({"refusals": [f"intent.md has no {', '.join(unplaced)} line"]}, 1)
        archive = folder / restart["archive"]
        if not restart["under_way"]:
            if archive.exists():
                why = f"{restart['archive']} exists already: an archived decision is never written over"
                return emit({"refusals": [why]}, 1)
            record = folder / restart["record"]
            record.parent.mkdir(parents=True, exist_ok=True)
            body = f"RESTART: {restart['archive']}\n" + (f"WORDS: {words}\n" if words else "")
            record.write_text(body, encoding="utf-8", newline="\n")
            (folder / "decision.md").rename(archive)
        intent.write_text(text, encoding="utf-8", newline="\n")
        out = {"change": folder.name, "archive": restart["archive"], "round": restart["round"]}
        return emit(out | {"record": restart["record"], "words": words, "stage": "build"})


    @command(

### Call 75

Command:
    sed -i.bak 's/^    if reads(m,f) or named/    if m+"."+f.name in W: print("==",m,f.name,named(m,f)); [print("  ",n.lineno, ast.unparse(n)[:170]) for n in ast.walk(f) if isinstance(n,ast.Compare) and any(isinstance(x,ast.Constant) and x.value in ST for x in ast.walk(n))]\n    if reads(m,f) or named/' /tmp/sscan.py; sed -i.bak '1i\
    W="factory._start_out factory.cmd_fresh factory.cmd_restart factory.cmd_upgrade patch_round.patch_offer patch_round.cmd_patch sdlc.cmd_upgrade holding.cmd_hold holding.release_state landing.cmd_precheck landing._land_readiness parking.ready closing._close_refusals sdlc.artifact_gaps sdlc.analyze factory._land_task factory.cmd_stage sdlc.cmd_ship sdlc.cmd_drop".split()
    ' /tmp/sscan.py; uv run --group dev python /tmp/sscan.py | grep -A12 "^==" | grep "^==\|^   [0-9]"; sed -n '/^def _close_refusals/,/^def /p' scripts/closing.py | head -70
Exit: 0
Output:
        if kind == "shipped" and not landed:
            report["refusals"] += _output_refusals(c)
            # Another change's deploy still open holds every merge (448 R9), checked again under the
            # lock before the merge (`_step_merge()`). A drop lands nothing, so it is never held.
            report["refusals"] += _open_deploys(c)
        # What the `Close` commit does to the register, checked before anything is written: against
        # the base's register now, and again under the lock when it is written.
        if kind == "shipped" and not (
            landed and not sdlc._git(main, "ls-files", f"{sdlc.work_rel(main)}/{branch}")
        ):
            reg = f"{sdlc.work_rel(main)}/{sdlc.register_path(sdlc.work_dir(main)).name}"
            planned = _branch_register_plan(
                main, branch, sdlc._git(main, "show", f"{trunk}:{reg}") or ""
            )
            report["register"] = {k: planned[k] for k in ("file", "retire", "gone")}
            report["refusals"] += [f"register: {r}" for r in planned["refusals"]]
        return bool(report["refusals"])


    def _output_refusals(c: _Close) -> list[str]:

### Call 76

Command:
    sed -n '/^def artifact_gaps/,/^def /p' scripts/sdlc.py; sed -n '/^def analyze/,/^def /p' scripts/sdlc.py; sed -n '/^def patch_offer/,/^def /p' plugins/factory/scripts/patch_round.py; sed -n '/^def cmd_fresh/,/^@command/p' plugins/factory/scripts/factory.py; sed -n '/^def _start_out/,/^def /p' plugins/factory/scripts/factory.py
Exit: 0
Output:
        origin = frontmatter_list(text, "origin")
        if not origin:
            gaps.append(_gap("intent.md", "origin", "origin: missing"))
        elif len(origin) > 1 or origin[0] not in ORIGINS:
            detail = f"origin: must be one of {'|'.join(ORIGINS)}, got {', '.join(origin)!r}"
            gaps.append(_gap("intent.md", "origin", detail))
        product = product_doc(checkout, load_config(checkout)[0])
        serves = serves_of(text)
        if product is not None and serves is None:
            gaps.append(_gap("intent.md", "serves", "serves: missing, and the repo has a product doc"))
        for err in serves_errors(serves, product):
            gaps.append(_gap("intent.md", "serves", err))
        tier = (frontmatter_list(text, "tier") or [""])[0]
        stage = (frontmatter_list(text, "stage") or [""])[0]
        sections = [("problem", "## Problem"), ("outcome", "## Outcome")]
        sections += [("approach", "## Approach")] if tier == "1" else []
        for field, heading in sections:
            if not _has_heading(text, heading):
    ...
    </persisted-output>

### Call 77

Command:
    sed -n '/^def cmd_hold/,/^def /p' plugins/factory/scripts/holding.py; sed -n '/^def release_state/,/^def /p' plugins/factory/scripts/holding.py;  sed -n '/^def cmd_precheck/,/^@\|^def [^c]/p' plugins/factory/scripts/landing.py | head -90; sed -n '/^def _land_readiness/,/^def /p' plugins/factory/scripts/landing.py; sed -n '/^def ready/,/^def /p' plugins/factory/scripts/parking.py; sed -n '/^def cmd_patch/,/^def /p' plugins/factory/scripts/patch_round.py; sed -n '/^def cmd_drop/,/^@command/p' scripts/sdlc.py
Exit: 0
Output:
        stamped, unplaced = stamp_dropped(text, date.today().isoformat(), reached)
        if unplaced:
            report["refusals"].append(f"{rel}/intent.md: couldn't find {', '.join(unplaced)}")
            return emit(1)
        if stamped != text:
            (path / "intent.md").write_text(stamped, encoding="utf-8", newline="\n")
            report["done"].append("stamp")
        adds = [rel, *(p for p in owned if (tree / p).exists())]
        for args in (["add", "--", *adds], ["commit", "-q", "-m", f"Record why {name} was dropped"]):
            if args[0] == "commit" and _git(tree, "diff", "--cached", "--quiet") is not None:
                break  # committed by an earlier run
            err = _git_err(tree, *args)
            if err:
                report["refusals"].append(f"git {args[0]} failed: {err}")
                return emit(1)
            report["done"].append(args[0])
        return emit(0)


    @command(

### Call 78

Command:
    rm -f /tmp/sscan.py.bak; sed -n 2607,2830p scripts/sdlc.py; sed -n 1766,1800p scripts/sdlc.py; sed -n 6879,6892p scripts/sdlc.py; grep -n "SPEC_REQUIRED_FROM\|PLAN_REQUIRED_FROM\|UPGRADE_FROM\|\bSTARTS\b\|\bHOLDS\b" scripts/*.py plugins/factory/scripts/*.py tests/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2733:    arg("--for", dest="purpose", choices=sorted(STARTS), required=True),
    plugins/factory/scripts/factory.py:10962:    elif (tier, stage) not in STARTS["build"]:
    plugins/factory/scripts/factory.py:10963:        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(STARTS["build"]))
    plugins/factory/scripts/holding.py:19:approving hold before it is written. A hold stands only where no builder has started (`HOLDS`),
    plugins/factory/scripts/holding.py:652:    if (tier, stage) not in factory.HOLDS:
    plugins/factory/scripts/holding.py:733:    left `HOLDS` (or its intent is gone), or `HOLD_WAIT` seconds have passed; then print
    plugins/factory/scripts/holding.py:752:        if (tier, meta.get("stage")) not in factory.HOLDS:
    plugins/factory/scripts/holding.py:777:    autopilot run, for no such change, outside a fresh start (`HOLDS`), for no id, an id naming
    plugins/factory/scripts/holding.py:808:    if (tier, stage) not in factory.HOLDS:
    plugins/factory/scripts/holding.py:809:        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(factory.HOLDS))
    tests/test_autopilot.py:2087:HOLDS = {
    tests/test_autopilot.py:2101:@pytest.mark.parametrize("cause", sorted(HOLDS))
    tests/test_autopilot.py:2105:    toml, why = HOLDS[cause]
    tests/test_holding.py:1053:STARTS = ("all closed", "new edits wait", "new same-code wait")
    tests/test_holding.py:1111:    if case in STARTS:
    tests/test_holding.py:1125:    elif case in STARTS:
    tests/test_modules.py:1007:    rules = ("runs/held.md", "depends_on:", "HOLDS", "APPROVES:", "RUN:", "SEEN:", "RELEASED:",
    tests/test_train_lifecycle.py:290:STARTS = {
    tests/test_train_lifecycle.py:297:@pytest.mark.parametrize("command", STARTS)
    tests/test_train_lifecycle.py:303:    build, start = STARTS[command]

### Call 79

Command:
    sed -n '/^def patch_offer/,/^def /p' plugins/factory/scripts/patch_round.py; sed -n '/^def cmd_fresh/,/^@command/p' plugins/factory/scripts/factory.py; sed -n '/^def _start_out/,/^def /p' plugins/factory/scripts/factory.py; cat .sdlc/work/523-lifecycle-tables/plan.md
Exit: 0
Output:
    5. **The docs.** Diagrams, CONTRIBUTING, AGENTS.md, the README, `checks.md`. R19-R21.

    ## Tests

    - R1: `test_lifecycles.py`, one test for each way the sample table is broken.
    - R2: `test_lifecycles.py`, over every `_LIFECYCLE` name in `run_records.py`.
    - R3-R6: `test_deploy_lifecycle.py`: the state from a real record and lock, the trail of `close` and
      `deployed`, the cells and the scan, `closes`.
    - R7-R11: `test_train_lifecycle.py`: the same for the train and its members, `begins`, `builds`.
    - R12-R18: `test_stage_lifecycle.py`: names and order, no literal list, each guard followed, the
      moves, `stage`'s and `ship`'s refusals, the three kinds of reader, each guard in every stage.
    - R19: `test_lifecycles.py`: each diagram drawn from its table, compared with the doc.
    - R20: `checks.md`, *the docs name each table*.
    - R21: `tests/test_modules.py`, unchanged.

    ## Rollback

    `git revert` undoes all of it. Nothing is stored in a new shape: no record, state file or
    frontmatter value changes, so a train, a deploy or a change in flight reads the same before and
    after. The three refusals (R11, R15, R16) go with the revert.

### Call 80

Command:
    python3 - <<'E'
    import ast
    def show(p,names):
        s=open(p,encoding='utf-8').read();L=s.splitlines()
        for f in ast.parse(s).body:
            if getattr(f,'name','') in names: print(f"--- {p}:{f.lineno}"); print("\n".join(L[f.lineno-1:f.end_lineno]))
    show("scripts/sdlc.py",{"needs_of","column","seen_stage","held_step","decide_step","patching_step","answered","stalled_of","_stall_reading","cli_status","_by_state","shipping_of","_open_change_names"})
    E
Exit: 0
Output:
        versioned = bool(cfg["release"]["version_files"]) or bool(named_units(cfg))
        a["release"] = unreleased(home, cfg, open_ids, read=versioned)
        rel_cfg = cfg["release"]
        a["release_due_after"] = (rel_cfg["due_after_changes"], rel_cfg["due_after_days"])
        a["retro_due"] = retro_due(home, cfg)
        a["unpushed"] = _nudge(home, cfg)
        a["cases_nudge"] = cases_nudge(_cases_report(home, None))
        # Here, not in `analyze()`: `vet` never reads the registers for what comes next.
        a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
        words = severities(home, cfg)
        fixing = {f for r in a["open"] for f in r.get("fixes") or []}
        bugs = [b for b in bug_entries(home, words)[0] if b["id"] not in fixing]
        a["bugs"] = bugs_summary(bugs, words, date.fromisoformat(a["today"]))
        a["setup"] = setup_nudge(root)
        a["update"] = updates.update_nudge(root)
        a["gate_queue"] = gate_queue(home)
        a["machine"] = machine_use(home, cfg["git"]["base"])
        a["instructions"], a["instruction_problems"] = instructions(home, a["trunk"], alive)
        print_status(a)
        return 0

### Call 81

Command:
    python3 - <<'E'
    import ast
    def show(p,names):
        s=open(p,encoding='utf-8').read();L=s.splitlines()
        for f in ast.parse(s).body:
            if getattr(f,'name','') in names: print(f"--- {p}:{f.lineno}"); print("\n".join(L[f.lineno-1:f.end_lineno]))
    show("scripts/board.py",{"_entry","_progress","_spec_progress","next_action","unbuilt_row","yours","_patching","_mark_waits","_on_board","_open_names"})
    show("plugins/factory/scripts/run_state.py",{"loop_state"})
    show("scripts/closing.py",{"_close_target","_close_preview"})
    E
Exit: 0
Output:
            if card.get("held"):
                card["next"] = next_action(card)
                card["yours"] = yours(card)
            if card["waits_on"] or card.get("held"):
                since, source = _waited_since(card)
                card["waited"] = None if since is None else max(0, round(now - since))
                card["waited_from"] = source if since is not None else None
    --- scripts/board.py:441
    def _on_board(root: Path, rebasing: set[str] | None = None) -> list[Path]:
        """The folders the board shows: every open change's, and a shipped or dropped one's while its
        worktree stands, which is what `status` lists under Landing, or while a rebase is stopped
        in it (a landing's, on a conflict its agent resolves), when `ready_to_close()` can't see
        its branch."""
        closing = {r["branch"] for r in sdlc.ready_to_close(root)}
        closing |= sdlc.rebasing_branches(root) if rebasing is None else rebasing
        return [f for f in sdlc.change_dirs(root) if sdlc._stage(f) not in CLOSED or f.name in closing]
    --- scripts/board.py:464
    def _entry(
    ...
    </persisted-output>

### Call 82

Command:
    sed -n 464,760p scripts/board.py
Exit: 0
Output:
        words and `why` say to wait for the round, never to fix it and land. `path`
        reads a factory run at `test` with a decision and no stopped landing, `detour` off the happy
        path (an ESCALATE, or an answer not built), else `straight`.
        `detail` is every need but the `fix:` ones, each pending decision, each unbuilt answer's line
        and a stall's, which says how long it has sat from the entry's `now` (`sdlc.idle_for()`);
        `problems` the card's own, its stop's and a landing track's; `command` its next
        step, or a stall's own. It reads no file and no clock."""
        column = entry.get("column")
        if column not in WAITING:
            return None
        needs = entry.get("needs") or []
        fixes = [n for n in needs if n.startswith("fix: ")]
        own = [n for n in needs if not n.startswith("fix: ")]
        stall = entry.get("stalled")
        # How long it has sat (501), from the stall's `since` to the entry's own `now`.
        idle = sdlc.idle_for(stall["since"], entry.get("now")) if stall else None
        stop = entry.get("land_stop")
        escalation = [
            n for n in own if n.startswith(ESCALATION_NEEDS) or n in ESCALATION_ONLY
        ] if entry.get("stage") == "test" and entry.get("decision") == "ESCALATE" else []  # fmt: skip

### Call 83

Command:
    grep -n "^def next_action" scripts/board.py; python3 - <<'E'
    import ast
    def show(p,names):
        s=open(p,encoding='utf-8').read();L=s.splitlines()
        for f in ast.parse(s).body:
            if getattr(f,'name','') in names: print(f"--- {p}:{f.lineno}"); print("\n".join(L[f.lineno-1:f.end_lineno]))
    show("scripts/board.py",{"next_action","yours","unbuilt_row","_patching"})
    show("plugins/factory/scripts/run_state.py",{"loop_state"})
    E
Exit: 0
Output:
        """The card's one row of what it waits on (457), from fields `_entry()` has already set, so
        the card and the drawer read one answer: None unless its `column` is Needs you, Stalled or
        Ready; else `{state, icon, words, path, why, detail, problems, command}`. The state is the
        first that holds of a stopped landing, an open escalation, answers not built, an answered
        escalation, an approved READY, a stall, a Ready built by hand, and any other need, whose words
        are `needs_of()`'s own, its `fix:` ones counted as one; a need a named state's words leave out
        is counted, ` · N more`. While a patch round runs on a stopped landing (`patching`, 516), its
        words and `why` say to wait for the round, never to fix it and land. `path`
        reads a factory run at `test` with a decision and no stopped landing, `detour` off the happy
        path (an ESCALATE, or an answer not built), else `straight`.
        `detail` is every need but the `fix:` ones, each pending decision, each unbuilt answer's line
        and a stall's, which says how long it has sat from the entry's `now` (`sdlc.idle_for()`);
        `problems` the card's own, its stop's and a landing track's; `command` its next
        step, or a stall's own. It reads no file and no clock."""
        column = entry.get("column")
        if column not in WAITING:
            return None
        needs = entry.get("needs") or []
    ...
    </persisted-output>

### Call 84

Command:
    python3 - <<'E'
    import ast
    def show(p,names):
        s=open(p,encoding='utf-8').read();L=s.splitlines()
        for f in ast.parse(s).body:
            if getattr(f,'name','') in names: print(f"--- {p}:{f.lineno}"); print("\n".join(L[f.lineno-1:f.end_lineno]))
    show("scripts/closing.py",{"_close_target","_close_preview"})
    show("tests/test_deploy_lifecycle.py",{"test_the_scan_finds_what_reads_the_record","test_every_reader_says_what_its_cell_does","test_every_reader_has_a_cell_for_every_state"})
    E
    sed -n 200,420p tests/test_deploy_lifecycle.py
Exit: 0
Output:
    ) -> None:
        """R6: another change's deploy holds `close` and `close --check` in every state but those
        `closes` lists, one no state the table declares included; a dropped change is never held; and
        the table is what close reads, before the merge and again under the lock."""
        assert LIFECYCLE["closes"] == (None,)
        root = lifecycles.copy_repo(made["shipped"], tmp_path / "held")
        (sdlc.git_common_dir(root) / "deploy-exit").write_text("0", encoding="utf-8")
        for state in (*LIFECYCLE["states"], *OLD):
            with _at(root, OTHER, state):
                assert _held(root, "001", True, capsys, monkeypatch), state
                assert _held(root, "001", False, capsys, monkeypatch), state
                assert not _held(root, "002", True, capsys, monkeypatch), state
        with _at(root, OTHER, None):
            assert not _held(root, "001", True, capsys, monkeypatch)
        # A state added to the guard lets the close through, all the way.
        monkeypatch.setitem(LIFECYCLE, "closes", (None, "stopped"))
        with _at(root, OTHER, "stopped"):
            assert not _held(root, "001", True, capsys, monkeypatch)
            assert not _held(root, "001", False, capsys, monkeypatch)
        assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {MINE}"

### Call 85

Command:
    sed -n 760,1010p scripts/board.py
Exit: 0
Output:
            return found, {"samples": found["samples"], "tier": tier, "depth": depth, "window": WINDOW}
        if found := table.get(f"{key}/{tier}"):
            return found, {"samples": found["samples"], "tier": tier, "depth": None, "window": WINDOW}
        return None, None


    def _spec_progress(entry: dict, folder: Path, now: float) -> dict | None:
        """A card under Designing whose spec is being drafted (319): at `plan` or `design`, its
        `spec.md` missing or a scaffold, a one-step `spec` track from the records the run already
        writes, none written for it. `current`, timed from the session's start and `running`, while
        a spec-writer session runs, a first draft or a revision (`run_records.spec_running()`);
        `paused`,
        the page's `waiting on you:`, once its draft waits for the person's yes
        (`runs/spec-draft.md`). A recheck (`agent --task spec --recheck`) resumes the spec-writer
        with no `(person, revise)` line and appends no session id, so `spec_running()` sees nothing
        running and the card reads `waiting on you: spec draft` while it runs.
        None otherwise, so the card reads as it did, and always once
        `runs/step.md` exists: only a first draft records no step, and an upgraded run's spec keeps
        its paused build track (112 R13)."""
        if entry["stage"] not in ("plan", "design") or (folder / sdlc.run_records.STEP).exists():

### Call 86

Command:
    sed -n 1280,1440p scripts/board.py; sed -n 185,232p scripts/board.py; sed -n 436,463p scripts/board.py
Exit: 0
Output:
        """The folders the board shows: every open change's, and a shipped or dropped one's while its
        worktree stands, which is what `status` lists under Landing, or while a rebase is stopped
        in it (a landing's, on a conflict its agent resolves), when `ready_to_close()` can't see
        its branch."""
        closing = {r["branch"] for r in sdlc.ready_to_close(root)}
        closing |= sdlc.rebasing_branches(root) if rebasing is None else rebasing
        return [f for f in sdlc.change_dirs(root) if sdlc._stage(f) not in CLOSED or f.name in closing]


    def _issue_base(home: Path, cfg: dict) -> str | None:
        """`https://github.com/<owner>/<repo>/issues/` when changes take their GitHub issue's number,
        read from the remote's URL: nothing records an issue's link, and the board makes no call."""
        try:
            if sdlc.ids_mode(home, cfg) != "github":
                return None
        except Exception:
            return None
        url = sdlc._git(home, "remote", "get-url", cfg["release"]["remote"] or "origin") or ""
        m = GITHUB_RE.search(url)
        return f"https://github.com/{m.group(1)}/{m.group(2)}/issues/" if m else None

### Call 87

Command:
    sed -n '/^def loop_state/,/^def /p' plugins/factory/scripts/run_state.py | head -190; grep -n "BY_STAGE\b" -A8 scripts/sdlc.py | head -20; sed -n '/^def _unlanded_shipped/,/^def /p' plugins/factory/scripts/patch_round.py; grep -n "def put_back" -A25 scripts/sdlc.py; grep -n "def landing\b\|def in_train\|def landed_tip\|def run_span" -A28 scripts/run_records.py | head -150
Exit: 0
Output:
    1842-        return None
    1843-    ended = None
    1844-    if decided and stage in ("test", "shipped", "dropped"):
    1845-        sinces = land_sinces(_text_or_empty(folder / LAND_TIMES))
    1846-        landing = min(sinces) if sinces else None
    1847-        done = [r[1] for r in rows if r[2] == "approver" and (landing is None or r[0] < landing)]
    1848-        ended = max(done).timestamp() if done else None
    1849-    return {"started": started, "ended": ended}
    1850-
    1851-
    1852-def _reply_note(lines: list[str], rel: str, unrun: dict[str, str]) -> dict:
    1853-    """A review reply's note: its verdict word, `CHANGES` with its count, `UNRUN` for one the
    1854-    `UNRUN` note lists, or `no verdict`, as `card_reading()` reads each."""
    1855-    if rel in unrun:
    1856-        return {"note": "UNRUN", "tone": None}
    1857-    answer = opening(lines, VERDICT_RE)
    1858-    if not answer:
    1859-        return {"note": "no verdict", "tone": "stop"}
    1860-    at, m = answer
    1861-    word = m.group(1)

### Call 88

Command:
    cat > tests/test_stage_lifecycle.py <<'E'
    """A change's stages (523): `run_records.STAGE_LIFECYCLE` declares them in order, what moves a
    change from one to the next, and which of them let each guarded step go ahead, and these hold the
    code to it with the checks every lifecycle shares (`tests/lifecycles.py`). A stage added there fails
    here until every function that decides by one has its cell, or says what it names. The files that
    hold what each command does stay as they are; this holds which stage it leaves, which it refuses,
    and what each reader makes of one."""

    from __future__ import annotations

    import ast
    import json
    import re
    from collections.abc import Callable
    from pathlib import Path

    import in_process
    import intents
    import lifecycles
    import pytest
    from factory_helpers import NAME, ROOT, _escalated, _files, _git, factory, sdlc

    STAGES = sdlc.run_records.STAGE_LIFECYCLE
    STATES = lifecycles.states(STAGES)
    WORK = Path(".sdlc") / "work" / NAME


    @pytest.fixture(autouse=True)
    def _in_process(monkeypatch, as_the_person) -> None:
        in_process.in_process(monkeypatch, factory, sdlc)


    @pytest.fixture(scope="module")
    def made(tmp_path_factory) -> dict[int | None, Path]:
        """The repos every case copies: `None`, no change yet; and by tier, change 008 opened in its
        worktree, written as its skills leave it, a Tier 2's spec and plan too."""
        where = tmp_path_factory.mktemp("stages")
        empty = where / "none"
        (empty / ".sdlc").mkdir(parents=True)
        (empty / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        (empty / ".sdlc" / "last-id").write_text("7\n", encoding="utf-8")
        _git(empty, "init", "-q", "-b", "main")
        _git(empty, "add", "-A")
        _git(empty, "commit", "-q", "-m", "init")
        repos: dict[int | None, Path] = {None: empty}
        for tier in (1, 2):
            root = repos[tier] = lifecycles.copy_repo(empty, where / f"tier-{tier}")
            assert sdlc.cmd_new(root, "reopen-drafts", tier, None, worktree=True) == 0
            folder = _tree(root) / WORK
            text = intents.write(folder / "intent.md").read_text(encoding="utf-8")
            text = text.replace("impact:\n", "impact: none\n", 1) + "\n## Dropped\n\nNo.\n"
            (folder / "intent.md").write_text(text, encoding="utf-8")
            if tier == 2:
                _owed(folder)
        return repos


    def _owed(folder: Path) -> None:
        """A Tier 2's spec and plan, written."""
        spec = "# 008 — spec\n\n## Requirements\n\nR1. It holds.\n"
        (folder / "spec.md").write_text(spec, encoding="utf-8")
        (folder / "plan.md").write_text("# 008 — plan\n\nWritten.\n", encoding="utf-8")


    def _tree(root: Path) -> Path:
        return root / ".claude" / "worktrees" / NAME


    def _put(root: Path, stage: str) -> Path:
        """Change 008's folder in the repo `root`, its `stage:` line set to `stage`."""
        intent = _tree(root) / WORK / "intent.md"
        text, unplaced = factory.set_stage(intent.read_text(encoding="utf-8"), stage, "2026-12-22")
        assert not unplaced
        intent.write_text(text, encoding="utf-8", newline="\n")
        return intent.parent


    def _stage(root: Path) -> str | None:
        """The stage change 008 stands at in the repo `root`, None once it has no folder."""
        folders = [p for p in sdlc.change_dirs(root) if p.name == NAME]
        return sdlc._stage(folders[0]) if folders else None


    def _out(capsys, fn: Callable, *args) -> tuple[int, dict]:
        capsys.readouterr()
        code = fn(*args)
        return code, json.loads(capsys.readouterr().out)


    # ---------------------------------------------------------------- the two guards fixed (R15, R16)


    def test_stage_makes_only_a_declared_move(tmp_path, capsys, made) -> None:
        """R15: `factory.py stage`, from each stage to each it takes: a declared move is made, the
        stage a change is at already is set again, and any other is refused, naming the stage it is
        at and those it may go to, its files byte for byte as they were."""
        root = lifecycles.copy_repo(made[1], tmp_path / "host")
        for at in STAGES["states"]:
            may = [to for a, to, by in STAGES["transitions"] if (a, by) == (at, "stage")]
            for to in factory.STAGES:
                folder = _put(root, at)
                waits = folder / factory.run_records.READY_WAITS
                waits.parent.mkdir(exist_ok=True)
                waits.write_text("{}\n", encoding="utf-8")
                before = _files(folder)
                code, out = _out(capsys, factory.cmd_stage, _tree(root), "008", to)
                if to == at or to in may:
                    assert (code, _stage(root)) == (0, to), (at, to, out)
                    continue
                assert code == 1 and _files(folder) == before, (at, to, out)
                assert f"at stage: {at}" in out["refusals"][0], out
                assert all(each in out["refusals"][0].split("at stage:")[1] for each in may), out
                assert (at in ("shipped", "dropped")) == ("nowhere" in out["refusals"][0]), out


    def test_no_move_the_factory_makes_is_refused(tmp_path, capsys, made) -> None:
        """R15: the moves autopilot's steps and the build skill's commands make, each run in order
        from the stage its change is at, and run twice, as a rerun does."""
        steps = {
            step: [argv[2] for argv in argvs if argv[0] == "stage"]
            for step, argvs in factory.autopilot.AUTOPILOT_STEPS.items()
        }
        at = {"spec": "plan", "start": "plan", "finish": "build"}
        assert {step for step, to in steps.items() if to} == set(at)
        skill = ROOT / "plugins" / "factory" / "skills" / "build"
        text = "".join(p.read_text(encoding="utf-8") for p in sorted(skill.glob("*.md")))
        named = re.findall(r"stage <NNN> (\w+)", text)
        walks = [*((at[s], steps[s]) for s in at), ("plan", ["design", "build", "test"])]
        walks.append(("plan", ["build", "test"]))
        assert named and set(named) <= {to for _, walk in walks for to in walk}
        root = lifecycles.copy_repo(made[2], tmp_path / "host")
        for start, walk in walks:
            _put(root, start)
            for to in walk:
                for _ in range(2):
                    code, out = _out(capsys, factory.cmd_stage, _tree(root), "008", to)
                    assert (code, _stage(root)) == (0, to), (start, walk, out)


    def test_ship_refuses_a_dropped_change(tmp_path, capsys, made) -> None:
        """R16: a dropped change is never stamped shipped: refused before the first write, naming the
        close that records it."""
        root = lifecycles.copy_repo(made[1], tmp_path / "host")
        folder = _put(root, "dropped")
        before, index = _files(folder), _git(_tree(root), "status", "--porcelain")
        assert sdlc.cmd_ship(_tree(root), "008") == 1
        assert "/sdlc:close 008" in capsys.readouterr().err
        assert _files(folder) == before and _git(_tree(root), "status", "--porcelain") == index
    E
    uv run --group dev pytest -q tests/test_stage_lifecycle.py 2>&1 | tail -40
Exit: 0
Output:
    E               AssertionError: ('plan', 'test', {'change': '008-reopen-drafts', 'stage': 'test', 'cost': {'usd': 0.0, 'by_role': {}, 'by_model': {}, 'runs': 0, ...}})
    E               assert (0 == 1)

    tests/test_stage_lifecycle.py:109: AssertionError
    ---------------------------- Captured stdout setup -----------------------------
      created  worktree <tmp>/pytest-of-<user>/pytest-4224/stages0/tier-1/.claude/worktrees/008-reopen-drafts  (branch 008-reopen-drafts, from main, main checkout /private/var/folders/9f/0hv
      created  <tmp>/pytest-of-<user>/pytest-4224/stages0/tier-1/.claude/worktrees/008-reopen-drafts/.sdlc/work/008-reopen-drafts/intent.md  (plugin template)

    ■ 008-reopen-drafts — tier 1, stage: plan
        next: fill in <tmp>/pytest-of-<user>/pytest-4224/stages0/tier-1/.claude/worktrees/008-reopen-drafts/.sdlc/work/008-reopen-drafts/intent.md (Problem → Outcome → Approach)
      created  worktree <tmp>/pytest-of-<user>/pytest-4224/stages0/tier-2/.claude/worktrees/008-reopen-drafts  (branch 008-reopen-drafts, from main, main checkout /private/var/folders/9f/0hv
      created  <tmp>/pytest-of-<user>/pytest-4224/stages0/tier-2/.claude/worktrees/008-reopen-drafts/.sdlc/work/008-reopen-drafts/intent.md  (plugin template)
      created  <tmp>/pytest-of-<user>/pytest-4224/stages0/tier-2/.claude/worktrees/008-reopen-drafts/.sdlc/work/008-reopen-drafts/spec.md  (plugin template)
      created  <tmp>/pytest-of-<user>/pytest-4224/stages0/tier-2/.claude/worktrees/008-reopen-drafts/.sdlc/work/008-reopen-drafts/plan.md  (plugin template)

    ■ 008-reopen-drafts — tier 2, stage: plan
        next: fill in <tmp>/pytest-of-<user>/pytest-4224/stages0/tier-2/.claude/worktrees/008-reopen-drafts/.sdlc/work/008-reopen-drafts/intent.md (Problem → Outcome, then /sdlc:spec)
    =========================== short test summary info ============================
    FAILED tests/test_stage_lifecycle.py::test_stage_makes_only_a_declared_move
    1 failed, 2 passed in 2.17s

### Call 89

Command:
    cat > /tmp/edit523b.py <<'E'
    p="plugins/factory/scripts/factory.py"
    s=open(p,encoding="utf-8").read()
    old='''    if stage not in STAGES:
            return emit({"refusals": [f"a factory step sets one of {', '.join(STAGES)}"]}, 1)
        intent = folder / "intent.md"
        text, unplaced = set_stage(intent.read_text(encoding="utf-8"), stage, date.today().isoformat())
        if unplaced:
            return emit({"refusals": [f"intent.md has no {', '.join(unplaced)} line"]}, 1)
    '''
    new='''    if stage not in STAGES:
            return emit({"refusals": [f"a factory step sets one of {', '.join(STAGES)}"]}, 1)
        intent = folder / "intent.md"
        was = intent.read_text(encoding="utf-8")
        text, unplaced = set_stage(was, stage, date.today().isoformat())
        if unplaced:
            return emit({"refusals": [f"intent.md has no {', '.join(unplaced)} line"]}, 1)
        # Only a move the table declares (523), or the stage it is at already, as a rerun sets it: a
        # shipped or dropped change never goes back to a build.
        at = run_records.frontmatter(was).get("stage") or None
        may = run_records.moves_to(run_records.STAGE_LIFECYCLE, at, "stage")
        if stage != at and stage not in may:
            why = f"{folder.name} is at stage: {at}, which this moves to {' or '.join(may) or 'nowhere'}"
            return emit({"refusals": [f"{why}, never to {stage}"]}, 1)
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    s=s.replace('''def cmd_stage(root: Path, ident: str, stage: str) -> int:
    ''','''def cmd_stage(root: Path, ident: str, stage: str) -> int:
        """Set change `ident`'s `stage:` line to `stage`, in place, by a move `STAGE_LIFECYCLE`
        declares for `stage`; any other is refused, writing nothing. At `test`, the handback, it also
        notes the time in `runs/ready-waits.jsonl` and prints what the run cost."""
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/edit523b.py; uv run --group dev pytest -q tests/test_stage_lifecycle.py 2>&1 | tail -4; cat /tmp/m.sh /tmp/mutate.py; uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_seed.py 2>&1 | tail -20
Exit: 0
Output:
            moved = {rel: (folder / rel).read_bytes() for rel in
                     ("runs/spec-writer.sessions", "runs/costs.jsonl", "runs/spec-questions.md",
                      "decisions.md")}  # fmt: skip
            _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
            code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
            assert code == 0, out
            tree, change = _change_of(root, out["change"])
            assert {rel: (change / rel).read_bytes() for rel in moved} == moved
            _run(capsys, factory.cmd_write_spec, tree, out["change"][:3])
            _run(capsys, factory.cmd_stage, tree, out["change"][:3], "design")
            code, staged = _run(capsys, factory.cmd_stage, tree, out["change"][:3], "test")
    >       assert code == 0 and staged["cost"]["runs"] == 2, staged
    E       AssertionError: {'refusals': ['001-keep-drafts is at stage: design, which this moves to build, never to test']}
    E       assert (1 == 0)

    tests/test_factory_seed.py:972: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_the_hand_back_says_what_the_run_cost
    FAILED tests/test_factory_seed.py::test_seed_spend_is_counted_in_the_change
    2 failed, 676 passed in 215.24s (0:03:35)

### Call 90

Command:
    cat > /tmp/e.py <<'E'
    def r(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    r("tests/test_stage_lifecycle.py",('''            assert (at in ("shipped", "dropped")) == ("nowhere" in out["refusals"][0]), out
    ''','''            assert bool(may) != ("moves to nowhere" in out["refusals"][0]), out
    '''))
    r("tests/test_factory_agent.py",('''    code, out = _run(capsys, factory.cmd_stage, root, "008", "test")
        assert code == 0 and out["cost"]["usd"] == 1.375
    ''','''    code, out = _run(capsys, factory.cmd_stage, root, "008", "build")
        assert "cost" not in out, "only the hand-back reports it"
        code, out = _run(capsys, factory.cmd_stage, root, "008", "test")
        assert code == 0 and out["cost"]["usd"] == 1.375
    '''),('''    assert out["cost"]["by_model"] == {"opus": 1.0, "sonnet": 0.375}
        code, out = _run(capsys, factory.cmd_stage, root, "008", "build")
        assert "cost" not in out, "only the hand-back reports it"
    ''','''    assert out["cost"]["by_model"] == {"opus": 1.0, "sonnet": 0.375}
    '''))
    r("tests/test_factory_seed.py",('''    _run(capsys, factory.cmd_stage, tree, out["change"][:3], "design")
        code, staged''','''    for stage in ("design", "build"):
            _run(capsys, factory.cmd_stage, tree, out["change"][:3], stage)
        code, staged'''))
    E
    python3 /tmp/e.py; git grep -n "factory.cmd_stage\|\"stage\", \"008\"\|cmd_stage(" tests | grep -v "_loop\|_agent\|_decisions\|_seed\|stage_life"
    uv run --group dev pytest -q tests/test_stage_lifecycle.py tests/test_factory_agent.py::test_the_hand_back_says_what_the_run_cost tests/test_factory_seed.py::test_seed_spend_is_counted_in_the_change 2>&1 | tail -3
    . /tmp/m.sh
    OLD='    if stage != at and stage not in may:' NEW='    if False:' m plugins/factory/scripts/factory.py tests/test_stage_lifecycle.py::test_stage_makes_only_a_declared_move
    OLD='("plan", "design"), ("plan", "build"), ("design", "build"), ("build", "test"),' NEW='("plan", "design"), ("plan", "build"), ("build", "test"),' m scripts/run_records.py tests/test_stage_lifecycle.py::test_no_move_the_factory_makes_is_refused
    OLD='    if _stage(path) == "dropped":' NEW='    if False:' m scripts/sdlc.py tests/test_stage_lifecycle.py::test_ship_refuses_a_dropped_change
Exit: 0
Output:
    FAILED tests/test_stage_lifecycle.py::test_stage_makes_only_a_declared_move
    1 failed in 0.44s
    RED
    E                   AssertionError: ('plan', ['design', 'build'], {'refusals': ['008-reopen-drafts is at stage: design, which this moves to nowhere, never to build']})
    E                   assert (1, 'design') == (0, 'build')
    E
    E                     At index 0 diff: 1 != 0
    E                     Use -v to get more diff
    tests/test_stage_lifecycle.py:136: AssertionError
    FAILED tests/test_stage_lifecycle.py::test_no_move_the_factory_makes_is_refused
    1 failed in 2.84s
    RED
    E       AssertionError: assert 0 == 1
    E        +  where 0 = <function cmd_ship at 0x10791eda0>(PosixPath('<tmp>/pytest-of-<user>/pytest-4230/test_ship_refuses_a_dropped_ch0/host/.claude/worktrees/008-reopen-drafts'
    E        +    where <function cmd_ship at 0x10791eda0> = sdlc.cmd_ship
    E        +    and   PosixPath('<tmp>/pytest-of-<user>/pytest-4230/test_ship_refuses_a_dropped_ch0/host/.claude/worktrees/008-reopen-drafts') = _tree(PosixPath('/private/var/fol
    tests/test_stage_lifecycle.py:145: AssertionError
    tests/test_stage_lifecycle.py:145: AssertionError
    FAILED tests/test_stage_lifecycle.py::test_ship_refuses_a_dropped_change - As...
    1 failed in 0.59s

### Call 91

Command:
    grep -n '"upgrade"\|stage' plugins/factory/scripts/run_state.py | head -40; grep -n "approves=\"build\"\|def _approved\|def _hold" tests/test_holding.py | head; sed -n '/^def _tier1_run/,/^def /p' tests/factory_helpers.py; grep -n "def dep_states" -A40 plugins/factory/scripts/holding.py | head -60; grep -n "def held_record" -A25 plugins/factory/scripts/holding.py; grep -n "def cmd_intake\|def cmd_groups\|def cmd_mark_spec" scripts/sdlc.py; grep -n "PATCH_WORDS\|person, patch" plugins/factory/scripts/*.py | head -5
Exit: 0
Output:
    248-    for key, regex in (("since", factory.run_records.SINCE_RE),
    249-                       ("approves", factory.run_records.APPROVES_RE), ("run", factory.RUN_RE),
    250-                       ("released", factory.run_records.RELEASED_RE)):  # fmt: skip
    251-        found[key] = next((m.group(1) for m in map(regex.match, text.splitlines()) if m), None)
    252-    seen = next((m.group(1) for m in map(factory.SEEN_RE.match, text.splitlines()) if m), "")
    253-    found["seen"] = [i.strip() for i in seen.split(",") if i.strip()]
    254-    return found
    255-
    256-
    257-def _change_trees(root: Path) -> dict[str, dict]:
    258-    """Each change with a worktree of its own, by name: its `tree`, `stage` and `depends_on`."""
    259-    found: dict[str, dict] = {}
    260-    for path, branch in factory.worktrees(root):
    3264:def cmd_mark_spec(root: Path, ident: str) -> int:
    3683:def cmd_groups(root: Path, texts: list[str]) -> int:
    11445:def cmd_intake(root: Path) -> int:
    plugins/factory/scripts/factory.py:7920:PATCH_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, patch\): (.+?)\s*$")
    plugins/factory/scripts/patch_round.py:46:    """The words of `ident` (`R3`) for a patch round: the person's `(person, patch)` line, or a
    plugins/factory/scripts/patch_round.py:50:        m = factory.PATCH_WORDS_RE.match(line)
    plugins/factory/scripts/patch_round.py:329:        why = f"{words} isn't a `- [x] {words} (person, patch): …` line in decisions.md"

### Call 92

Command:
    cat > /tmp/e.py <<'E'
    p="scripts/sdlc.py"
    s=open(p,encoding="utf-8").read()
    a='''        if rec["stage"] not in ("shipped", "dropped"):
                for n in rec.get("closes") or []:'''
    b='''        "open": [r for r in changes if r["stage"] not in ("shipped", "dropped")],'''
    assert s.count(a)==1 and s.count(b)==1
    s=s.replace(a,a.replace('("shipped", "dropped")','run_records.STAGE_LIFECYCLE["closes"]'))
    s=s.replace(b,b.replace('("shipped", "dropped")','run_records.STAGE_LIFECYCLE["closes"]'))
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/e.py
    cat >> tests/test_stage_lifecycle.py <<'E'


    # ---------------------------------------------------------------- the stages and their moves (R12, R14)


    @pytest.mark.portable
    def test_the_stages_and_their_order_are_the_tables() -> None:
        """R12: every stage `sdlc.py` knows and every one a factory step sets, by name and in order,
        which history holds, and both read from the table."""
        declared = ["plan", "spike", "design", "build", "test", "ship", "shipped", "dropped"]
        assert list(STAGES["states"]) == declared == sdlc.STAGES
        assert factory.STAGES == ("plan", "design", "build", "test")
        for script in (sdlc, factory):
            source = Path(script.__file__).read_text(encoding="utf-8")
            given = next(n.value for n in ast.parse(source).body if isinstance(n, ast.Assign)
                         and getattr(n.targets[0], "id", "") == "STAGES")  # fmt: skip
            named = {n.value for n in ast.walk(given) if isinstance(n, ast.Constant)}
            assert "STAGE_LIFECYCLE" in ast.unparse(given) and not named & set(declared), script


    def test_each_command_makes_its_declared_moves_and_no_other(
        tmp_path, capsys, monkeypatch, made
    ) -> None:
        """R14: `new`, `stage`, `upgrade`, `restart`, `ship`, `drop` and `close`, run on a change in
        each stage, make the declared moves alone, and every declared one is seen."""

        def run(state: str | None, command: str, way: str | None) -> list[str | None]:
            root = lifecycles.copy_repo(made[1 if state else None], tmp_path / f"{state}-{command}-{way}")
            tree = _tree(root) if state else root
            if state:
                _put(root, state)
            if state and command == "restart":
                _escalated(tree)
            if state and command == "close":
                _git(tree, "add", "-A")
                _git(tree, "commit", "-q", "-m", "008's folder")
            monkeypatch.chdir(tree)
            before = _stage(root)
            {
                "new": lambda: sdlc.cmd_new(root, "reopen-drafts", 1, None, worktree=True),
                "stage": lambda: factory.cmd_stage(tree, "008", way),
                "upgrade": lambda: sdlc.cmd_upgrade(tree, "008"),
                "restart": lambda: factory.cmd_restart(tree, "008", None),
                "ship": lambda: sdlc.cmd_ship(tree, "008"),
                "drop": lambda: sdlc.cmd_drop(tree, "008"),
                "close": lambda: sdlc.closing.cmd_close(root, "008", False),
            }[command]()
            monkeypatch.chdir(tmp_path)
            return [before, _stage(root)]

        ways = {(state, "stage"): factory.STAGES for state in STATES}
        wrong = lifecycles.wrong_moves(STAGES, run, ways)
        capsys.readouterr()
        assert not wrong, wrong


    def test_vet_accepts_each_move_a_person_makes(tmp_path, made) -> None:
        """R14: each `by hand` row is an edit of the `stage:` line, checked as one: `vet` accepts the
        stage it sets on a change with what its tier owes, and refuses one the table doesn't declare."""
        for tier in (1, 2):
            root = lifecycles.copy_repo(made[tier], tmp_path / f"tier-{tier}")
            rows = [(at, to) for at, to, by in STAGES["transitions"] if by == lifecycles.BY_HAND]
            assert rows
            for at, to in rows:
                _put(root, at)
                _put(root, to)
                assert not sdlc.analyze(root)["problems"], (tier, at, to)
            _put(root, "review")
            assert "stage must be one of" in str(sdlc.analyze(root)["problems"])


    # ---------------------------------------------------------------- the guards (R13, R18)


    def _decided(root: Path) -> None:
        """Change 008 as a stopped train leaves it: its approver's READY, its landing commit made and
        not closed, and what each step past the decision asks for."""
        folder = _put(root, "shipped")
        (folder / "decision.md").write_text("DECISION: READY\n\n- IMPACT: none\n", encoding="utf-8")
        check = "# Checks\n\n## It holds\n\n```sh\nmake it\n```\n"
        (folder / "checks.md").write_text(check, encoding="utf-8")
        said = "# Decisions\n\n- [x] R1 (person, patch): Say it plainly.\n"
        (folder / "decisions.md").write_text(said, encoding="utf-8")
        _git(_tree(root), "add", "-A")
        _git(_tree(root), "commit", "-q", "-m", f"It lands\n\n{factory.run_records.LANDED}: by=person")


    def _upgrading(root: Path) -> None:
        """Change 008's builder asked for a Tier 2 and the person said yes."""
        _build_report(_tree(root), 1, f"- DECISION: [blocking] {UPGRADE_Q}\n")
        ledger = _tree(root) / WORK / "decisions.md"
        ledger.write_text(f"# Decisions\n\n{UPGRADE_LINE}", encoding="utf-8")


    def _other(root: Path) -> None:
        """Another change open, 009, for 008 to wait on."""
        assert sdlc.cmd_new(root, "other", 1, None, worktree=True) == 0


    def _approved(root: Path) -> None:
        """008 held for 009 by a yes that approved its run, and 009 closed since."""
        _other(root)
        tier = factory.change_tier(_put(root, "design"))
        _put(root, "plan" if tier == 1 else "design")
        out = factory._start_out(_tree(root), "008", "build")[0]
        held = factory.holding.cmd_hold(_tree(root), "008", "009", "build", out["hold"]["run"])
        assert held == 0
        _git(root, "commit", "-q", "--allow-empty", "-m", "Close 009-other")


    def _committed(root: Path, stage: str, capsys) -> bool:
        _git(_tree(root), "add", "-A")
        _git(_tree(root), "commit", "-q", "--allow-empty", "-m", "008's folder")
        return _out(capsys, sdlc.closing.cmd_close, root, "008", True)[0] == 0


    def _ran(fn: Callable, *args) -> Callable:
        """Whether the command goes ahead on change 008, from its worktree."""
        return lambda root, stage, capsys: _out(capsys, fn, _tree(root), "008", *args)[0] == 0


    def _not_owed(name: str) -> Callable:
        """Whether the change may stand in its stage with no file `name`, as `vet` reads it and as
        `artifact_gaps()` does."""

        def ask(root: Path, stage: str, capsys) -> bool:
            folder = _tree(root) / WORK
            (folder / name).unlink()
            gaps = [g["file"] for g in sdlc.artifact_gaps(folder, root, "vet")]
            found = [p["detail"] for p in sdlc.analyze(root)["problems"]]
            assert (name in gaps) == any(f"has no {name}" in d for d in found) or stage == "dropped"
            return name in gaps

        return ask


    def _started(root: Path, stage: str, capsys) -> bool:
        return not factory._start_out(_tree(root), "008", "build")[0]["refusals"]


    def _released(root: Path, stage: str, capsys) -> bool:
        out, folder = factory._start_out(_tree(root), "008", "build")
        return factory.holding.release_state(_tree(root), folder, out)["starts"]


    def _lands(root: Path, stage: str, capsys) -> bool:
        folder = _tree(root) / WORK
        return factory.landing._land_readiness(_tree(root), folder, "person")["refusal"] is None


    def _listed(root: Path, stage: str, capsys) -> bool:
        return [r["change"] for r in factory.parking.ready(root)] == [NAME]


    # Each guarded step: its guard in the table, the tiers it takes, how its change is made ready but
    # for its stage, and whether it goes ahead. A guard named for a command is where its moves start.
    GUARDED = {
        "factory.cmd_start": ("starts", (1, 2), None, _started),
        "factory.cmd_fresh": ("starts", (1, 2), None, _ran(factory.cmd_fresh)),
        "patch_round.cmd_patch": ("patches", (1,), _decided, _ran(factory.patch_round.cmd_patch, "R1")),
        "factory.cmd_restart": ("restart", (1,), lambda root: _escalated(_tree(root)),
                                _ran(factory.cmd_restart, None)),
        "sdlc.cmd_upgrade": ("upgrade", (1,), None, _ran(sdlc.cmd_upgrade)),
        "factory.cmd_upgrade": ("upgrade", (1,), _upgrading, _ran(factory.cmd_upgrade)),
        "holding.cmd_hold": ("holds", (1, 2), _other, _ran(factory.holding.cmd_hold, "009")),
        "holding.release_state": ("holds", (1, 2), _approved, _released),
        "landing.cmd_precheck": ("prechecks", (1,), _decided, _ran(factory.landing.cmd_precheck)),
        "sdlc.artifact_gaps spec": ("owes_spec", (2,), None, _not_owed("spec.md")),
        "sdlc.artifact_gaps plan": ("owes_plan", (2,), None, _not_owed("plan.md")),
        "landing._land_readiness": ("lands", (1,), _decided, _lands),
        "parking.ready": ("lands", (1,), _decided, _listed),
        "closing._close_refusals": ("closes", (1,), None, _committed),
    }  # fmt: skip


    def _allowed(guard: str, tier: int) -> set[str]:
        """The stages the table lets a step guarded by `guard` go ahead in, for a change at `tier`."""
        if guard not in STAGES:
            return set(sdlc.run_records.starts_from(STAGES, guard))
        return {each if isinstance(each, str) else each[1] for each in STAGES[guard]
                if isinstance(each, str) or each[0] == tier}  # fmt: skip


    @pytest.fixture(scope="module")
    def readied(made, tmp_path_factory) -> Callable[[str, int], Path]:
        """The repo a guarded step's cases copy, change 008 ready for it but for its stage."""
        where, repos = tmp_path_factory.mktemp("readied"), {}

        def of(step: str, tier: int) -> Path:
            ready = GUARDED[step][2]
            if ready is None:
                return made[tier]
            if (ready, tier) not in repos:
                repos[ready, tier] = lifecycles.copy_repo(made[tier], where / str(len(repos)))
                ready(repos[ready, tier])
            return repos[ready, tier]

        return of


    def _goes_ahead(step: str, tier: int, stage: str, made: Path, where: Path, capsys) -> bool:
        root = lifecycles.copy_repo(made, where / f"{tier}-{stage}")
        _put(root, stage)
        return GUARDED[step][3](root, stage, capsys)


    @pytest.mark.parametrize("step", GUARDED)
    def test_a_guarded_step_refuses_every_stage_its_guard_leaves_out(
        tmp_path, capsys, readied, step
    ) -> None:
        """R18: the step, run on a change in every stage, goes ahead in those its guard names and is
        refused in the rest."""
        guard, tiers, *_ = GUARDED[step]
        for tier in tiers:
            made = readied(step, tier)
            ahead = {s for s in STAGES["states"]
                     if _goes_ahead(step, tier, s, made, tmp_path, capsys)}  # fmt: skip
            assert ahead == _allowed(guard, tier), (step, tier)


    @pytest.mark.parametrize("step", GUARDED)
    def test_a_guarded_step_follows_a_stage_added_to_its_guard(
        tmp_path, capsys, monkeypatch, readied, step
    ) -> None:
        """R13: `spike`, in no guard, is refused, and goes ahead once the step's guard in the table
        names it: the function holds no list of its own."""
        guard, tiers, *_ = GUARDED[step]
        tier = tiers[-1]
        made = readied(step, tier)
        assert not _goes_ahead(step, tier, "spike", made, tmp_path / "before", capsys)
        _add(monkeypatch, guard, "spike", tier)
        assert _goes_ahead(step, tier, "spike", made, tmp_path / "after", capsys)


    # What each script names at load, as the table's own value: `(script, name, guard)`.
    NAMED = (
        (factory, "STARTS", "starts"), (factory, "HOLDS", "holds"), (sdlc, "UPGRADE_FROM", "upgrade"),
        (sdlc, "SPEC_REQUIRED_FROM", "owes_spec"), (sdlc, "PLAN_REQUIRED_FROM", "owes_plan"),
    )  # fmt: skip


    def _add(monkeypatch, guard: str, stage: str, tier: int) -> None:
        """`stage` added to `guard` in the table, in each script's copy of it, and in the name each
        script gives the guard at load."""
        for script in (sdlc, factory):
            table = script.run_records.STAGE_LIFECYCLE
            if guard in table:
                pair = isinstance(table[guard][0], tuple)
                monkeypatch.setitem(table, guard, (*table[guard], (tier, stage) if pair else stage))
            else:
                row = next(row for row in table["transitions"] if row[2] == guard)
                monkeypatch.setitem(table, "transitions", (*table["transitions"], (stage, *row[1:])))
            for owner, name, key in NAMED:
                if owner is script and key == guard:
                    read = table.get(guard) or script.run_records.starts_from(table, guard)
                    given = {"build": read} if name == "STARTS" else read
                    monkeypatch.setattr(script, name, given)


    @pytest.mark.portable
    def test_no_guard_holds_a_stage_list_of_its_own() -> None:
        """R13: each guard's name is the table's own value, and no guarded function compares a stage
        with a list written in it. The finder is shown to catch a sample."""
        for script, name, guard in NAMED:
            table = script.run_records.STAGE_LIFECYCLE
            given = getattr(script, name)
            given = given["build"] if name == "STARTS" else given
            if guard in table:
                assert given is table[guard], name
            else:
                assert given == script.run_records.starts_from(table, guard), name
            source = ast.parse(Path(script.__file__).read_text(encoding="utf-8"))
            value = next(n.value for n in source.body if isinstance(n, ast.Assign)
                         and getattr(n.targets[0], "id", "") == name)  # fmt: skip
            assert "STAGE_LIFECYCLE" in ast.unparse(value), name

        def lists(fn: ast.AST) -> list[str]:
            """Each comparison in `fn` with a tuple, list or set holding a stage, or a pair of one."""
            found = []
            for n in ast.walk(fn):
                if not isinstance(n, ast.Compare) or not isinstance(n.ops[0], ast.In | ast.NotIn):
                    continue
                held = [c for c in n.comparators if isinstance(c, ast.Tuple | ast.List | ast.Set)]
                words = {x.value for c in held for x in ast.walk(c) if isinstance(x, ast.Constant)}
                found += [ast.unparse(n)] if words & set(STAGES["states"]) else []
            return found

        sample = "def f(stage, tier):\n    return stage in ('test', 'shipped') or stage == 'test'\n"
        assert lists(ast.parse(sample)) == ["stage in ('test', 'shipped')"]
        functions = lifecycles.all_functions()
        guarded = {step.split()[0] for step in GUARDED} | {
            "factory._start_out", "patch_round.patch_offer", "sdlc.analyze", "holding.hold_wait",
            "factory.cmd_stage",
        }  # fmt: skip
        held = {name: lists(functions[name]) for name in guarded if lists(functions[name])}
        assert not held, held
    E
    python3 - <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p).read()
    s=s.replace("from factory_helpers import NAME, ROOT, _escalated, _files, _git, factory, sdlc\n","""from factory_helpers import (
        NAME,
        ROOT,
        UPGRADE_LINE,
        UPGRADE_Q,
        _build_report,
        _escalated,
        _files,
        _git,
        factory,
        sdlc,
    )
    """)
    open(p,"w").write(s)
    E
    uv run --group dev ruff format tests/test_stage_lifecycle.py; uv run --group dev ruff check tests/test_stage_lifecycle.py; uv run --group dev pytest -q --durations=8 tests/test_stage_lifecycle.py 2>&1 | grep "^E  \|^FAILED\|passed\|s call\|s setup" | cut -c1-260
Exit: 0
Output:
    161 | # ---------------------------------------------------------------- the stages and their moves (R12, R14)
        |                                                                                                     ^^^^

    Found 1 error.
    E       AssertionError: ['never seen: shipped to None by close', 'never seen: dropped to None by close']
    E       assert not ['never seen: shipped to None by close', 'never seen: dropped to None by close']
    E       TypeError: 'NoneType' object is not subscriptable
    E       TypeError: 'NoneType' object is not subscriptable
    6.07s call     tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other
    1.44s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_start]
    0.98s call     tests/test_stage_lifecycle.py::test_no_guard_holds_a_stage_list_of_its_own
    0.83s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_upgrade]
    0.78s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_fresh]
    0.72s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.cmd_hold]
    0.68s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[landing._land_readiness]
    0.65s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[closing._close_refusals]
    FAILED tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other
    FAILED tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.release_state]
    FAILED tests/test_stage_lifecycle.py::test_a_guarded_step_follows_a_stage_added_to_its_guard[holding.release_state]
    3 failed, 32 passed in 18.08s

### Call 93

Command:
    sed -n 540,585p tests/test_holding.py; cat > /tmp/dbg.py <<'E'
    E
    uv run --group dev python - <<'E' 2>&1 | tail -30
    import sys,os,tempfile,shutil
    sys.path.insert(0,"tests")
    from pathlib import Path
    import intents, lifecycles
    import test_stage_lifecycle as T
    from factory_helpers import *
    from factory_helpers import _git
    w=Path(tempfile.mkdtemp())
    class F:
        def mktemp(s,n): (w/n).mkdir(); return w/n
    made=T.made.__wrapped__(F()) if hasattr(T.made,"__wrapped__") else None
    root=lifecycles.copy_repo(made[1],w/"x"); T._put(root,"shipped"); tree=T._tree(root)
    _git(tree,"add","-A"); _git(tree,"commit","-qm","x"); os.chdir(root)
    print(sdlc.closing.cmd_close(root,"008",False)); print(T._stage(root), list(sdlc.change_dirs(root)))
    E
Exit: 0
Output:
        "remote": "origin",
        "branch": "main",
        "off_because": "git.push doesn't name close"
      },
      "measure": {
        "coverage": "none: no transcripts for this repo",
        "trailers": [
          "Sdlc-Mode: manual",
          "Sdlc-Coverage: none: no transcripts for this repo",
          "Sdlc-Totals: elapsed=832 required=3 target=4 allowance=1",
          "Sdlc-Rework: final=0",
          "Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0",
          "Sdlc-Lead: lead=0 ready_wait=0 source=git",
          "Sdlc-Runtime: plugin=2.1.0",
          "Sdlc-Machine: cores=10 mem_gb=32 arch=arm64 class=eb898ffd"
        ]
      }
    }
    0
    None []

### Call 94

Command:
    cat > /tmp/e2.py <<'E'
    exec(open("/tmp/e.py").read().split("r(\"tests")[0]) if False else None
    def r(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    r("tests/test_stage_lifecycle.py",
    ("# ---------------------------------------------------------------- the stages and their moves (R12, R14)","# ---------------------------------------------------------------- the moves (R12, R14)"),
    ("        monkeypatch.chdir(tree)\n        before","        monkeypatch.chdir(root if command == \"close\" else tree)\n        before"),
    ('''    tier = factory.change_tier(_put(root, "design"))
        _put(root, "plan" if tier == 1 else "design")
    ''','''    folder = _put(root, "design")
        if factory.change_tier(folder) == 1:
            _put(root, "plan")
        intent = folder / "intent.md"
        text = factory.holding.set_depends(intent.read_text(encoding="utf-8"), ["009"])
        intent.write_text(text, encoding="utf-8")
    '''))
    E
    python3 /tmp/e2.py; uv run --group dev ruff check tests/test_stage_lifecycle.py;uv run --group dev ruff format tests/test_stage_lifecycle.py; uv run --group dev pytest -q --durations=3 tests/test_stage_lifecycle.py 2>&1 | grep "^E  \|^FAILED\|passed\|s call\|s setup" | cut -c1-260
Exit: 0
Output:
    All checks passed!
    1 file left unchanged
    6.16s call     tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other
    3.10s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.release_state]
    1.40s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_start]
    35 passed in 21.14s

### Call 95

Command:
    python3 - <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p).read()
    s=s.replace('''def _not_owed(name: str) -> Callable:
        """Whether the change may stand in its stage with no file `name`, as `vet` reads it and as
        `artifact_gaps()` does."""''','''def _owes(name: str) -> Callable:
        """Whether the change owes file `name` in its stage, as `artifact_gaps()` reads it, and `vet`
        with it but for a dropped change, exempt before it asks."""''').replace("_not_owed(","_owes(")
    open(p,"w").write(s)
    E
    cat > /tmp/guards.py <<'E'
    """Take one state out of each stage guard, run R18's test, put it back; then swap code for a literal."""
    import subprocess
    from pathlib import Path
    def go(f,old,new,*t):
        p=Path(f); s=p.read_text(); assert s.count(old)==1,(s.count(old),old)
        try:
            p.write_text(s.replace(old,new))
            r=subprocess.run(["uv","run","--group","dev","pytest","-q","--no-header",*t],capture_output=True,text=True)
            fails=[l.split("::")[1].split(" - ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED")]
            why=[l.strip()[:150] for l in r.stdout.splitlines() if l.startswith("E  ") and "Error" in l][:2]
            print("RED " if r.returncode==1 else f"!!{r.returncode}",old[:60].strip(),"->",new[:50].strip(),"\n    ",fails,why,flush=True)
        finally: p.write_text(s)
    R="scripts/run_records.py"; T="tests/test_stage_lifecycle.py::"
    def g(old,new): go(R,old,new,"tests/test_stage_lifecycle.py","-k","leaves_out")
    E
    cat > /tmp/g1.py <<'E'
    exec(open("/tmp/guards.py").read())
    # table edits alone change both sides, so R18 compares code to table: break the code
    F="plugins/factory/scripts/factory.py"
    K=lambda s:("tests/test_stage_lifecycle.py","-k",s)
    go(F,'STARTS = {"build": run_records.STAGE_LIFECYCLE["starts"]}','STARTS = {"build": run_records.STAGE_LIFECYCLE["starts"][1:]}',*K("cmd_start or cmd_fresh or stage_list"))
    go(F,'HOLDS = run_records.STAGE_LIFECYCLE["holds"]','HOLDS = run_records.STAGE_LIFECYCLE["holds"][1:]',*K("holding or stage_list"))
    go("plugins/factory/scripts/patch_round.py",'factory.run_records.STAGE_LIFECYCLE["patches"]','("test",)',*K("cmd_patch or stage_list"))
    go(F,'    if stage not in restarts or tier not in (1, 2):','    if stage not in ("build",) or tier not in (1, 2):',*K("cmd_restart or stage_list"))
    go("scripts/sdlc.py",'UPGRADE_FROM = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")','UPGRADE_FROM = ("plan",)',*K("sdlc.cmd_upgrade or stage_list"))
    go(F,'    if stage not in upgrades:','    if stage not in ("plan",):',*K("factory.cmd_upgrade or stage_list"))
    go("plugins/factory/scripts/landing.py",'    if meta.get("stage") not in prechecks:','    if meta.get("stage") not in ("test",):',*K("precheck or stage_list"))
    go("scripts/sdlc.py",'SPEC_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_spec"]','SPEC_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_spec"][1:]',*K("spec or stage_list"))
    go("scripts/sdlc.py",'PLAN_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_plan"]','PLAN_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_plan"][1:]',*K("plan or stage_list"))
    go("plugins/factory/scripts/landing.py",'    if meta.get("stage") not in lands or decision','    if meta.get("stage") not in ("test",) or decision',*K("readiness or stage_list"))
    go("plugins/factory/scripts/parking.py",'        if meta.get("stage") not in lands or decision','        if meta.get("stage") not in ("test",) or decision',*K("ready or stage_list"))
    go("scripts/closing.py",'    if kind not in sdlc.run_records.STAGE_LIFECYCLE["closes"]:','    if kind not in ("shipped",):',*K("closing or stage_list"))
    go(R,'("build", "plan", "upgrade"),','("build", "plan", "upgrade"), ("test", "plan", "upgrade"),',*K("declared_moves"))
    go(R,'        ("test", "build", "restart"),\n','',*K("declared_moves"))
    go(R,'"states": (*_OPEN, "shipped", "dropped")','"states": (*_OPEN, "dropped", "shipped")',*K("order"))
    go("scripts/sdlc.py",'STAGES = list(run_records.STAGE_LIFECYCLE["states"])','STAGES = ["plan", "spike", "design", "build", "test", "ship", "shipped", "dropped"]',*K("order"))
    go("scripts/sdlc.py",'STAGES = list(run_records.STAGE_LIFECYCLE["states"])','STAGES = list(s for s in run_records.STAGE_LIFECYCLE["states"] if s != "ship")',*K("vet_accepts"))
    E
    python3 /tmp/g1.py; git diff --stat
Exit: 0
Output:
    !!0 ("test", "build", "restart"), ->
         [] []
    RED  "states": (*_OPEN, "shipped", "dropped") -> "states": (*_OPEN, "dropped", "shipped")
         ['test_the_stages_and_their_order_are_the_tables'] ["E       AssertionError: assert ['plan', 'spi..., 'ship', ...] == ['plan', 'spi..., 'ship', ...]"]
    RED  STAGES = list(run_records.STAGE_LIFECYCLE["states"]) -> STAGES = ["plan", "spike", "design", "build", "tes
         ['test_the_stages_and_their_order_are_the_tables'] ["E           AssertionError: <module 'sdlc_for_factory' from '<path-to-clone>/.claude/worktrees/523-lifecycle-tables/scripts/sd"]
    RED  STAGES = list(run_records.STAGE_LIFECYCLE["states"]) -> STAGES = list(s for s in run_records.STAGE_LIFECYC
         ['test_vet_accepts_each_move_a_person_makes'] ["E               AssertionError: (1, 'test', 'ship')"]
     plugins/factory/scripts/factory.py     |  73 +++++++++++++----
     plugins/factory/scripts/landing.py     |   9 ++-
     plugins/factory/scripts/parking.py     |   3 +-
     plugins/factory/scripts/patch_round.py |   8 +-
     plugins/factory/scripts/train.py       |  10 +--
     scripts/closing.py                     |  21 ++---
     scripts/run_records.py                 | 143 +++++++++++++++++++++++++++++++++
     scripts/sdlc.py                        |  68 +++++++++-------
     tests/test_factory_agent.py            |   4 +-
     tests/test_factory_seed.py             |   3 +-
     tests/test_patch_lifecycle.py          | 114 +++++++++-----------------
     11 files changed, 311 insertions(+), 145 deletions(-)

### Call 96

Command:
    cat > /tmp/g2.py <<'E'
    exec(open("/tmp/guards.py").read())
    K=lambda s:("tests/test_stage_lifecycle.py","-k",s)
    go(R,'*((source, "shipped", "ship") for source in _OPEN)','*((source, "shipped", "ship") for source in _OPEN[1:])',*K("declared_moves"))
    go(R,'        ("dropped", None, "close"),\n','',*K("declared_moves"))
    go("plugins/factory/scripts/factory.py",'intent.read_text(encoding="utf-8"), "build", today)','intent.read_text(encoding="utf-8"), "design", today)',*K("declared_moves"))
    go("scripts/sdlc.py",'    if stage == "shipped":\n        report["refusals"].append(f"{name} is shipped: close','    if stage == "nope":\n        report["refusals"].append(f"{name} is shipped: close',*K("declared_moves"))
    E
    python3 /tmp/g2.py; uv run --group dev python /tmp/sscan.py | grep -v "^==\|^   [0-9 ]*[0-9] "
Exit: 0
Output:
    ('test', 'shipped', 'dropped') 1
        run_records.run_span
    ('build',) 11
        sdlc.artifact_gaps sdlc._stall_reading sdlc.stalled_of sdlc.seen_stage autopilot.hand_back factory._record_owed factory.fable_refusals factory.cmd_tell factory.cmd_sweep factory.cmd_fresh run_state.loop_state
    ('plan', 'build', 'dropped') 1
        sdlc.analyze
    ('plan', 'build', 'test', 'shipped', 'dropped') 1
        sdlc.needs_of
    ('plan', 'test', 'shipped', 'dropped') 1
        sdlc.column
    ('ship', 'shipped', 'dropped') 1
        sdlc.cmd_intake
    ('plan', 'design', 'build', 'test') 1
        sdlc.cli_status
    ('plan', 'build') 1
        factory._start_out
    ('plan',) 2
        factory.cmd_write_spec holding.cmd_hold
    ('build', 'test', 'shipped') 1
        factory.accept_build

### Call 97

Command:
    sed -n '/^def hold_wait/,/^def /p' plugins/factory/scripts/holding.py; python3 - <<'E'
    import ast,sys
    def show(p,names):
        s=open(p,encoding='utf-8').read();L=s.splitlines()
        for f in ast.parse(s).body:
            if getattr(f,'name','') in names:
                print(f"--- {p} {f.name}")
                for i in range(f.lineno,f.end_lineno+1):
                    l=L[i-1]
                    if any(w in l for w in ("stage","kind","CLOSED","_stage(")) : print(i,l.strip()[:150])
    show("scripts/sdlc.py",{"cmd_intake","cmd_gate","ready_to_close","held_by_rebase","cmd_preflight","_change_lines","print_status","_stalled_changes","next_up","_change_record","render_issue","_hand_dependents","_nit_claims","_open_claims","recorded_issues","cmd_groups","cmd_mark_spec"})
    show("scripts/retro.py",{"retro","_host_safe","_intent_follow"})
    show("plugins/factory/scripts/holding.py",{"_change_trees","waits_on"})
    show("plugins/factory/scripts/landing.py",{"_stage","_amend_record","_amend_patch","_land_step"})
    show("plugins/factory/scripts/train.py",{"_settle_counter","cmd_resolve"})
    show("plugins/factory/scripts/factory.py",{"_land_task","set_stage","cmd_ask","_before_commit","accept_build","cmd_sweep","cmd_tell","_record_owed","fable_refusals","deleted_sides"})
    show("plugins/factory/scripts/autopilot.py",{"hand_back"})
    show("scripts/closing.py",{"_close_steps","_step_verify","_machine_line","_use_lines","_spec_trailer","measure_change","_step_merge"})
    E
Exit: 0
Output:
    1886 moved to `stage: test` for the person's landing (265): the hold's own move, retried. It is
    1896 factory.run_records.frontmatter(intent.read_text(encoding="utf-8")).get("stage")
    1902 note(main, state, name, f"not handed back at stage: test: {why}")
    1904 note(main, state, name, "handed back at stage: test, held for your landing")
    --- scripts/closing.py _spec_trailer
    584 if tier != 2 or sdlc.frontmatter_list(text, "stage") == ["dropped"]:
    --- scripts/closing.py _use_lines
    603 if way != "factory" or sdlc.frontmatter_list(intent, "stage") == ["dropped"]:
    --- scripts/closing.py _machine_line
    672 if sdlc.frontmatter_list(intent, "stage") == ["dropped"]:
    --- scripts/closing.py measure_change
    743 if sdlc.frontmatter_list(text, "stage") != ["dropped"]:
    --- scripts/closing.py _close_steps
    1523 """The steps for the change's kind, as `(name, step)`, the names the report shows. Built on
    1525 if c.kind == "dropped":
    --- scripts/closing.py _step_merge
    --- scripts/closing.py _step_verify
    1607 ok = text is not None and frontmatter.loads(text).get("stage") == c.kind
    1611 return f"{c.branch}'s commit doesn't hold {intent}, {c.kind}"
    1612 if c.kind == "dropped":

### Call 98

Command:
    python3 - <<'E'
    import ast
    def show(p,names):
        s=open(p,encoding='utf-8').read();L=s.splitlines()
        for f in ast.parse(s).body:
            if getattr(f,'name','') in names: print("\n".join(L[f.lineno-1:f.end_lineno]))
    show("scripts/board.py",{"_patching","_land_progress"})
    E
    sed -n '/^def _spec_progress/,/^def /p' scripts/board.py | tail -32; grep -n "^def specifying\|^def spec_running\|^def card_reading" -A22 scripts/run_records.py | head -80; grep -n "def _write_ship_marker\|def _mark_ship\|SHIP_STEPS =" -A14 scripts/sdlc.py | head -40; grep -n "^def owed\|^def write_owed\|OWED =" -A14 scripts/run_records.py | head -50; grep -n "def _entry_of\|def _card\|_entry(" tests/test_board.py | head; grep -n "metrics\.\|STAGES" scripts/retro.py | head -20
Exit: 0
Output:
    3:`sdlc.py` loads this file by path, as it loads `metrics.py`, and binds `sdlc` here to a live view of
    6:test's stand-in on the loaded `sdlc` module reaches it. Unlike `metrics.py` and `indicators.py` it
    148:    """`scripts/indicators.py`, the architecture pass's counts, by path like `metrics.py`: beside
    894:        stages = sorted({s for m in ms for s in m["stages"]}, key=sdlc.metrics.STAGES.index)
    954:    kinds = {k: {"count": 0, "changes": 0} for k in sdlc.metrics.EXTRA_KINDS}
    1385:                line = sdlc.metrics.spec_line(show("spec.md"), counts, 2)
    1386:                fields = (sdlc.metrics.parse_trailers(line) or {}).get("spec") if line else None
    1703:    `metrics.LANDED_GATES` and `unknown` (a `Sdlc-Landed` without `gate=`, every landing from
    1713:    kinds = dict.fromkeys((*sdlc.metrics.LANDED_GATES, "unknown"), 0)
    1951:    for stage in sdlc.metrics.HAPPY_STAGES:
    2043:    stages = tuple(sdlc.metrics.BY_HAND_OPENERS)
    2058:# The parts of a change's lead time (`metrics.LEAD_PARTS`), as the report names them.
    2065:# What a ready change waited on (`metrics.READY_CAUSES`, 308, 343, 518), as the report names
    2078:# What a factory change's idle time went on (`metrics.IDLE_CAUSES`, 343), as the report names
    2115:    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
    2153:        _cause_shares(split, "ready_wait", "wait_", sdlc.metrics.READY_CAUSES)
    2162:    idle_causes = _cause_shares(idled, "idle", "idle_", sdlc.metrics.IDLE_CAUSES)
    2637:    names = [k.replace("_", " ") for k in sdlc.metrics.BEHAVIOURS]
    2647:                    *(g["median"][k] for k in sdlc.metrics.BEHAVIOURS),
    2828:    Every reason is a phrase with no path (`metrics._word_text()`), whatever a hand-written

### Call 99

Command:
    cat >> /tmp/probe_tail.py <<'E'
    E
    cat > /tmp/add17.py <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    r('''def _committed(root: Path, stage: str, capsys) -> bool:''','''def _held(root: Path) -> None:
        """008 held for 009, still open."""
        _other(root)
        _put(root, "plan")
        assert factory.holding.cmd_hold(_tree(root), "008", "009") == 0


    def _waits(root: Path, stage: str, capsys) -> bool:
        """Whether `hold --wait` waits on, rather than answer at once."""

        class Waited(Exception):
            pass

        def pause(seconds: float) -> None:
            raise Waited

        with pytest.MonkeyPatch.context() as patched:
            patched.setattr(factory.holding, "_pause", pause)
            try:
                factory.holding.cmd_hold(_tree(root), "008", None, wait=True)
            except Waited:
                return True
        return False


    def _committed(root: Path, stage: str, capsys) -> bool:''')
    r('''    "holding.release_state": (''','''    "holding.hold_wait": ("holds", (1, 2), _held, _waits),
        "holding.release_state": (''')
    r('''        "factory._start_out", "patch_round.patch_offer", "sdlc.analyze", "holding.hold_wait",
            "factory.cmd_stage",
        }  # fmt: skip
    ''' if '''        "factory._start_out", "patch_round.patch_offer", "sdlc.analyze", "holding.hold_wait",
    ''' in s else s[s.index('    guarded = {step.split()[0] for step in GUARDED} | {'):s.index('    held = {name: lists')].split('\n',1)[1], '''        "factory._start_out", "patch_round.patch_offer", "sdlc.analyze", "factory.cmd_stage",
        }  # fmt: skip
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/add17.py; grep -n "guarded = " -A6 tests/test_stage_lifecycle.py
    cat >> tests/test_stage_lifecycle.py <<'E'


    # ---------------------------------------------------------------- the readers (R17)

    board = sdlc._load_board()
    NOW = 1_800_000_000.0


    def _rec(stage: str | None, **more) -> dict:
        """A factory change's fields as `status` and the board read them, each signal that counts at
        some stage standing, so an answer turns on `stage` alone."""
        rec = {
            "id": "008", "change": NAME, "tier": 2, "stage": stage, "mode": "factory", "problems": [],
            "decision": "ESCALATE", "pending": [{"id": "D1", "text": "Keep it?"}],
            "spec_filled": True, "land_stop": {"after": "gate"}, "now": "2026-12-22T10:00:00Z",
        }  # fmt: skip
        return rec | more


    PATCH = {"state": "running", "round": 1, "built": [], "gate": None, "reviews": [], "builds": []}
    STALL = {
        "owed": {"owed": "supervisor", "next": "gate", "at": "2026-12-22T08:00:00Z"}, "live": False,
        "land_stop": None, "pending": [], "spec_filled": False, "decision": None,
    }  # fmt: skip


    def _card(root: Path, stage: str | None) -> tuple:
        """008's own card, from its files: its column, and its track's kind and step."""
        entry = board._entry(root, root, _tree(root) / WORK, "main", None, NOW)
        track = entry["progress"] if entry["mode"] == "factory" else None
        return entry["column"], track and (track["kind"], track["step"])


    READERS = {
        "sdlc.needs_of": lambda root, stage: sdlc.needs_of(_rec(stage)),
    }
    E
    sed -n '/^def specifying/,/^def /p' scripts/run_records.py >/dev/null; grep -n "def status_section\|■ " scripts/sdlc.py | sed -n 1,40p; sed -n '/^def print_status/,/^def /p' scripts/sdlc.py | grep -n "STATUS_STATES\|shown\|_by_state" ; grep -n "STATUS_STATES =" -A10 scripts/sdlc.py; sed -n '/^def _change_lines/,/^def /p' scripts/sdlc.py | head -110
Exit: 0
Output:
            lines.append(f"{indent}{rec['title']}")
        if mend := rec.get("mend_running"):
            # A stop its supervisor is mending (233): what it waits on, not the stop's way on.
            lines.append(f"{indent}→ the factory is mending the {mend['role']}: wait for it")
        elif rec.get("stopped"):
            for problem in rec["stopped"]["problems"]:
                lines.append(f"{indent}⚠ {_cut(problem, STATUS_WIDTH - len(indent) - 2)}")
            lines.append(f"{indent}→ {rec['stopped']['next']}")
        elif rec.get("parked"):
            # The park's line in two, at its `; `, since its stamps alone fill most of a line.
            held, _, when = park_line(rec["parked"]).partition("; ")
            lines.append(f"{indent}⏸ {_cut(held + ';', STATUS_WIDTH - len(indent) - 2)}")
            lines.append(f"{indent}  {when}")
        elif step := held_step(rec):
            # A change held until what it waits on lands (291): the wait, then the build.
            lines.append(f"{indent}→ {step}")
        return lines


    def culprit_line(reading: dict) -> str | None:

### Call 100

Command:
    sed -n 10640,10662p scripts/sdlc.py; grep -n "\blive\b" scripts/sdlc.py | sed -n '/1066\|107\|108/p'; grep -n "_change_record(\|_hand_dependents(\|_open_claims(\|_nit_claims(\|_open_change_names(\|cmd_groups(" scripts/*.py | grep -v "def "; sed -n '/^def _hand_dependents/,/^def /p' scripts/sdlc.py | head -30; sed -n '/^def _land_task/,/^def /p' plugins/factory/scripts/factory.py | grep -n "stage" ; grep -n "^def waiting_on" -A14 scripts/sdlc.py; grep -n "LAND_STEP =\|^STEP =" -B1 -A2 scripts/run_records.py; grep -n "def timed_rows" -A22 scripts/run_records.py
Exit: 0
Output:
    2545-    over."""
    2546-    out = []
    2547-    for row in _json_rows(text):
    2548-        start, end = _run_time(row.get("started")), _run_time(row.get("ended"))
    2549-        if start and end and start <= end:
    2550-            out.append((start, end, str(row.get("role") or "")))
    2551-    return out
    2552-
    2553-
    2554-def ejections(show) -> list[dict]:
    2555-    """`runs/ejections.jsonl`'s rows, read through `show`, in order: each time a train put the
    2556-    change back, `{"at", "land", "cause", "train"}` (`train`, the train's `began`, from 180 on). A
    2557-    line that doesn't parse as an object is passed over."""
    2558-    return _json_rows(show(EJECTIONS.as_posix()) or "")
    2559-
    2560-
    2561-def land_asks(listing) -> int:
    2562-    """How many fixes the person asked for at landing: the change's `build/land-<n>.ask.md`
    2563-    files (`LAND_ASK_RE`), read through `listing`."""
    2564-    return sum(1 for path in (listing("build") or "").splitlines() if LAND_ASK_RE.match(path))

### Call 101

Command:
    sed -n 10680,10696p scripts/sdlc.py; sed -n 10795,10850p scripts/sdlc.py; grep -n "^def ideas_of" -A12 scripts/sdlc.py; sed -n '/^def _placed/,/^def /p' tests/test_next_up.py | head -5; grep -n "SEED = \|\[idea\]" tests/test_next_up.py | head -5; sed -n '/^def set_stage/,/^def /p' plugins/factory/scripts/factory.py | head -28
Exit: 0
Output:
        was, and the keys it couldn't find. Edited by line, never round-tripped through YAML, which
        would turn `id: 008` into 8 and reorder the keys."""
        lines = text.splitlines(keepends=True)
        if not lines or lines[0].strip() != "---":
            return text, ["a --- frontmatter block"]
        wanted = {"stage": stage, "updated": today}
        seen = set()
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                break
            key = lines[i].split(":", 1)[0].strip()
            if key in wanted:
                end = "\n" if lines[i].endswith("\n") else ""
                lines[i] = f"{key}: {wanted[key]}{end}"
                seen.add(key)
        return "".join(lines), [k for k in wanted if k not in seen]


    @memo_call
    def cmd_stage(root: Path, ident: str, stage: str) -> int:

### Call 102

Command:
    cat > /tmp/readers.py <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    i=s.index("# ---------------------------------------------------------------- the readers (R17)")
    s=s[:i]+'''# ---------------------------------------------------------------- the readers (R17)

    board = sdlc._load_board()
    NOW = 1_800_000_000.0
    AT = "2026-12-22T08:00:00Z"
    PATCH = {"state": "running", "round": 1, "built": [], "gate": None, "reviews": [], "builds": []}


    def _rec(stage: str | None, **more) -> dict:
        """A change's fields as `status` and the board read them, each signal that counts at some
        stage standing, so an answer turns on `stage` alone."""
        rec = {
            "id": "008", "slug": "reopen-drafts", "change": NAME, "tier": 2, "stage": stage,
            "mode": "factory", "problems": [], "decision": "ESCALATE", "spec_filled": True,
            "pending": [{"id": "D1", "text": "Keep it?"}], "land_stop": {"after": "gate"},
            "now": "2026-12-22T10:00:00Z", "patch": PATCH, "patch_rounds": [PATCH],
        }  # fmt: skip
        return rec | more


    def _run(root: Path) -> Path:
        """008's folder with a factory run's records: a review round's reading, a landing's under way,
        the approver's call, a drafted spec, a step owed and what the run cost."""
        folder = _tree(root) / WORK
        records = {
            "decision.md": "DECISION: READY\\n", "runs/step.md": "STEP: review\\nROUND: 1\\n",
            "runs/land-step.md": "STEP: gate\\n", "runs/spec-draft.md": "Drafted.\\n",
            "runs/owed.md": f"OWED: supervisor\\nNEXT: gate\\nBY: verdicts\\nAT: {AT}\\n",
            "runs/costs.jsonl": json.dumps({"role": "approver", "started": AT, "ended": AT}) + "\\n",
        }  # fmt: skip
        for name, text in records.items():
            (folder / name).parent.mkdir(exist_ok=True)
            (folder / name).write_text(text, encoding="utf-8")
        return folder


    def _card(root: Path) -> dict:
        return board._entry(root, root, _tree(root) / WORK, "main", None, NOW)


    def _both(ask: Callable) -> Callable:
        """`ask` of the change built by hand, then of the factory's."""

        def asked(root: Path, stage: str | None, capsys) -> tuple:
            by_hand = ask(root, stage, capsys)
            _run(root)
            return by_hand, ask(root, stage, capsys)

        return asked


    def _shown(root: Path, stage: str | None, capsys) -> str | None:
        """The heading `status` shows the change under."""
        capsys.readouterr()
        assert sdlc.cli_status(root, root, sdlc._parser("", True).parse_args(["status"])) == 0
        said, under = [], ""
        for line in capsys.readouterr().out.splitlines():
            under = line.split(":")[0].removeprefix("■ ") if line.startswith("■") else under
            said += [under] if line.startswith("    008") else []
        return ", ".join(said) or None


    def _track(root: Path, stage: str | None, capsys) -> str | None:
        """The card's track, by the record each stage reads it from."""
        _run(root)
        track = _card(root)["progress"]
        return track and f"{track['kind']}, at {track['step']}"


    def _drafting(root: Path, stage: str | None, capsys) -> bool:
        folder = _run(root)
        (folder / "runs" / "step.md").unlink()
        return board._spec_progress(_rec(stage, artifacts=[], unfilled=[]), folder, NOW) is not None


    def _seen(root: Path, stage: str | None, capsys) -> tuple:
        """How far a change built by hand has got, its review written, at Tier 1 and at Tier 2."""
        folder = _tree(root) / WORK
        (folder / "findings.md").write_text("# Findings\\n", encoding="utf-8")
        recs = [_rec(stage, tier=tier, mode="manual") for tier in (1, 2)]
        return tuple(sdlc.seen_stage(rec, folder, root, "main") for rec in recs)


    def _on_board(root: Path, stage: str | None, capsys) -> tuple[bool, bool]:
        """Whether the board shows the change from its worktree, and once only its folder is left."""
        intent = (_tree(root) / WORK / "intent.md").read_text(encoding="utf-8")
        left = root / ".sdlc" / "work" / "007-left"
        left.mkdir(parents=True)
        (left / "intent.md").write_text(intent, encoding="utf-8")
        shown = [folder.name for folder in board._on_board(root)]
        return NAME in shown, "007-left" in shown


    def _shipping(root: Path, stage: str | None, capsys) -> bool:
        sdlc._write_ship_marker(root, NAME, "gate")
        now = sdlc.datetime.now(sdlc.UTC).timestamp()
        return sdlc.shipping_of(root, NAME, stage, now) is not None


    def _waited_on(root: Path, stage: str | None, capsys) -> list[str]:
        """What another card that names 008 in its `depends_on` waits on."""
        after = _rec("plan", id="009", slug="other", change="009-other", depends_on=[8])
        board._mark_waits([_rec(stage), after], NOW)
        return after["waits_on"]


    def _building(root: Path, stage: str | None, capsys) -> str:
        """How `next_up()` shows the seed 008 takes."""
        register = root / ".sdlc" / "work" / "inbox.md"
        register.parent.mkdir(parents=True, exist_ok=True)
        register.write_text("# Inbox\\n\\n## 2026-12-01-1 [seed] Keep drafts\\n\\nKeep.\\n", encoding="utf-8")
        cfg = sdlc.load_config(root)[0]
        found = sdlc.next_up(root, cfg, [_rec(stage, idea="2026-12-01-1")], sdlc.date(2026, 12, 22))
        return repr(found["seeds"])


    def _of(fn: Callable, **more) -> Callable:
        """`fn` asked of the change's fields, none read from a file."""
        return lambda root, stage, capsys: fn(_rec(stage, **more))


    IDLE = {"owed": {"owed": "supervisor", "next": "gate", "at": AT}, "live": False}
    ANSWERED = {"pending": [], "land_stop": None, "ledger_lines": ["D1"], "patch": None}
    READERS = {
        "sdlc.cli_status": (_both(_shown), {}),
        "board._entry": (_both(lambda root, stage, capsys: _card(root)["column"]), {}),
        "sdlc.column": (_of(lambda rec: tuple(
            sdlc.column(rec | {"mode": mode, "decision": said})
            for mode, said in (("manual", None), ("factory", None), ("factory", "READY"))
        ), patch=None), {}),
        "sdlc.needs_of": (_of(sdlc.needs_of), {}),
        "sdlc.seen_stage": (_seen, {}),
        "sdlc.held_step": (_of(sdlc.held_step, held=["009"]), {}),
        "sdlc.decide_step": (_of(sdlc.decide_step, needs=["decide D1"]), {}),
        "sdlc.patching_step": (_of(lambda rec: tuple(
            sdlc.patching_step(rec | {"put_back": back}) is not None for back in (False, True))), {}),
        "sdlc.answered": (_of(sdlc.answered, **ANSWERED), {}),
        "sdlc.stalled_of": (_of(lambda rec: sdlc.stalled_of(rec) is not None, **IDLE), {}),
        "sdlc._stall_reading": (lambda root, stage, capsys: sdlc._stall_reading(root)(
            _run(root), _rec(stage))["owed"] is not None, {}),
        "sdlc.shipping_of": (_shipping, {}),
        "sdlc.next_up": (_building, {}),
        "board.next_action": (_of(lambda rec: tuple(
            board.next_action(rec | {"mode": "manual", "put_back": back}) for back in (False, True)
        ), patch=None, decision=None), {}),
        "board._progress": (_track, {}),
        "board._spec_progress": (_drafting, {}),
        "board._patching": (_of(lambda rec: tuple(
            board._patching(rec | {"put_back": back}) is not None for back in (False, True))), {}),
        "board.unbuilt_row": (_of(lambda rec: board.unbuilt_row(rec)["unbuilt_row"], unbuilt=[
            {"id": "D1", "source": "code round 1", "question": "Keep it?"}]), {}),
        "board.yours": (_of(lambda rec: board.yours(rec)["words"], column="needs-you",
                            needs=["decide D1"], land_stop=None), {}),
        "board._on_board": (_on_board, {}),
        "board._open_names": (_of(lambda rec: board._open_names([rec])), {}),
        "board._mark_waits": (_waited_on, {}),
        "run_records.landing": (lambda root, stage, capsys: sdlc.run_records.landing(
            _run(root), stage)[0], {}),
        "run_records.run_span": (lambda root, stage, capsys: sdlc.run_records.run_span(
            _run(root), stage, True)["ended"] is not None, {}),
    }  # fmt: skip


    @pytest.mark.parametrize("state", STATES)
    def test_every_reader_says_what_its_cell_does(tmp_path, capsys, made, state) -> None:
        """R17: each reader, asked of a change in `state`, says its cell."""

        def answer(ask: Callable):
            root = lifecycles.copy_repo(made[1], tmp_path / str(len(list(tmp_path.iterdir()))))
            _put(root, state)
            return ask(root, state, capsys)

        wrong = lifecycles.wrong_cells(READERS, state, answer)
        assert not wrong, "\\n".join(wrong)
    '''
    s=s.replace('''def _put(root: Path, stage: str) -> Path:
        """Change 008's folder in the repo `root`, its `stage:` line set to `stage`."""
        intent = _tree(root) / WORK / "intent.md"
        text, unplaced = factory.set_stage(intent.read_text(encoding="utf-8"), stage, "2026-12-22")
    ''','''def _put(root: Path, stage: str | None) -> Path:
        """Change 008's folder in the repo `root`, its `stage:` line set to `stage`, empty for None."""
        intent = _tree(root) / WORK / "intent.md"
        text = intent.read_text(encoding="utf-8")
        text, unplaced = factory.set_stage(text, stage or "", "2026-12-22")
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/readers.py
    cat > tests/zz_probe.py <<'E'
    E
    rm tests/zz_probe.py
    uv run --group dev pytest -q tests/test_stage_lifecycle.py -k "says_what_its_cell" 2>&1 | grep "says\|Error\|passed" | sed 's/, its cell.*//' | sort -u | cut -c1-420
Exit: 0
Output:
    E       AssertionError: sdlc.cli_status in test says ('Needs you', 'Landing')
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[build]
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[design]
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[dropped]
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[None]
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[plan]
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[ship]
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[shipped]
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[spike]
    FAILED tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[test]
    tests/test_stage_lifecycle.py:662: AssertionError
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4254/test_every_reader_says_what_it0')
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4254/test_every_reader_says_what_it1')
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4254/test_every_reader_says_what_it2')
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4254/test_every_reader_says_what_it3')
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4254/test_every_reader_says_what_it4')
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4254/test_every_reader_says_what_it5')
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4254/test_every_reader_says_what_it6')
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4254/test_every_reader_says_what_it7')
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4254/test_every_reader_says_what_it8')

### Call 103

Command:
    sed -n '/^def read_owed/,/^def /p' scripts/run_records.py | head -40; cat > /tmp/fix.py <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('"# Inbox\\n\\n## 2026-12-01-1 [seed] Keep drafts\\n\\nKeep.\\n"','"# Inbox\\n\\n## [2026-12-01-1] [idea] Keep drafts\\n\\nKeep.\\n"') if '"# Inbox\\n\\n## 2026-12-01-1 [seed]' in s else None
    r('board.next_action(rec | {"mode": "manual", "put_back": back})','board.next_action(rec | {"mode": "manual", "put_back": back and rec["stage"] == "shipped"})')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/fix.py; grep -n "2026-12-01-1" tests/test_stage_lifecycle.py; uv run --group dev pytest -q tests/test_stage_lifecycle.py -k "says_what_its_cell" 2>&1 | grep "next_up\|stall_reading" | grep says | cut -c1-300
Exit: 0
Output:
    599:    register.write_text("# Inbox\n\n## [2026-12-01-1] [idea] Keep drafts\n\nKeep.\n", encoding="utf-8")
    601:    found = sdlc.next_up(root, cfg, [_rec(stage, idea="2026-12-01-1")], sdlc.date(2026, 12, 22))
    E         sdlc._stall_reading in None says False, its cell 'no cell'
    E         sdlc.next_up in None says "{'2026-12-01-1': {'state': 'building', 'change': '008-reopen-drafts', 'after': [], 'depends_on': []}}", its cell 'no cell'
    E         sdlc._stall_reading in plan says False, its cell 'no cell'
    E         sdlc.next_up in plan says "{'2026-12-01-1': {'state': 'building', 'change': '008-reopen-drafts', 'after': [], 'depends_on': []}}", its cell 'no cell'
    E         sdlc._stall_reading in spike says False, its cell 'no cell'
    E         sdlc.next_up in spike says "{'2026-12-01-1': {'state': 'building', 'change': '008-reopen-drafts', 'after': [], 'depends_on': []}}", its cell 'no cell'
    E         sdlc._stall_reading in design says False, its cell 'no cell'
    E         sdlc.next_up in design says "{'2026-12-01-1': {'state': 'building', 'change': '008-reopen-drafts', 'after': [], 'depends_on': []}}", its cell 'no cell'
    E         sdlc._stall_reading in build says False, its cell 'no cell'
    E         sdlc.next_up in build says "{'2026-12-01-1': {'state': 'building', 'change': '008-reopen-drafts', 'after': [], 'depends_on': []}}", its cell 'no cell'
    E         sdlc._stall_reading in test says False, its cell 'no cell'
    E         sdlc.next_up in test says "{'2026-12-01-1': {'state': 'building', 'change': '008-reopen-drafts', 'after': [], 'depends_on': []}}", its cell 'no cell'
    E         sdlc._stall_reading in ship says False, its cell 'no cell'
    E         sdlc.next_up in ship says "{'2026-12-01-1': {'state': 'building', 'change': '008-reopen-drafts', 'after': [], 'depends_on': []}}", its cell 'no cell'
    E         sdlc._stall_reading in shipped says False, its cell 'no cell'
    E         sdlc.next_up in shipped says "{'2026-12-01-1': {'state': 'building', 'change': '008-reopen-drafts', 'after': [], 'depends_on': []}}", its cell 'no cell'
    E         sdlc._stall_reading in dropped says False, its cell 'no cell'
    E         sdlc.next_up in dropped says "{'2026-12-01-1': {'state': 'building', 'change': '008-reopen-drafts', 'after': [], 'depends_on': []}}", its cell 'no cell'

### Call 104

Command:
    cat > /tmp/fix.py <<'E'
    import re
    p="tests/test_stage_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('f"OWED: supervisor\\nNEXT: gate\\nBY: verdicts\\nAT: {AT}\\n"','f"NEXT: gate\\nOWED: supervisor\\nBY: verdicts\\nAT: {AT}\\n"')
    i=s.index("def _building(root"); j=s.index("def _of(fn")
    s=s[:i]+'''def _seeds_wait(root: Path, stage: str | None, capsys) -> list[str]:
        """What a seed waits on whose `After:` names the seed 008 takes, as `next_up()` reads it."""
        register = root / ".sdlc" / "work" / "inbox.md"
        register.parent.mkdir(parents=True, exist_ok=True)
        register.write_text(
            "# Inbox\\n\\n## [2026-12-01-1] [idea] Keep drafts\\n\\nKeep.\\n\\n"
            "## [2026-12-01-2] [idea] Sort drafts\\n\\nSort.\\nAfter: Keep drafts\\n",
            encoding="utf-8",
        )
        cfg, today = sdlc.load_config(root)[0], sdlc.date(2026, 12, 22)
        found = sdlc.next_up(root, cfg, [_rec(stage, idea="2026-12-01-1")], today)
        return found["seeds"]["2026-12-01-2"]["depends_on"]


    def _cells(*answers: tuple) -> dict:
        """Each state's cell from `(answer, "<states>")`, `-` for no readable stage: every state is
        written out, so one added to the table has no cell until it is."""
        return {None if at == "-" else at: said for said, states in answers for at in states.split()}


    '''+s[j:]
    r('(_building, {})','(_seeds_wait, {})')
    C={
    "sdlc.cli_status":'''(("Needs you", "Needs you"), "- spike ship"), (("Planned", "Designing"), "plan"),
            (("Designing", "Designing"), "design"), (("Building", "Building"), "build"),
            (("Needs you", "Landing"), "test"), (("Landing", "Landing"), "shipped dropped"),''',
    "board._entry":'''(("needs-you", "needs-you"), "- spike ship"), (("planned", "designing"), "plan"),
            (("designing", "designing"), "design"), (("building", "building"), "build"),
            (("needs-you", "landing"), "test"), (("landing", "landing"), "shipped dropped"),''',
    "sdlc.column":'''(("needs-you",) * 3, "- spike ship"), (("planned",) * 3, "plan"),
            (("designing",) * 3, "design"), (("building",) * 3, "build"),
            (("needs-you", "building", "ready"), "test"), (("landing",) * 3, "shipped dropped"),''',
    "sdlc.needs_of":'''([], "- spike design ship dropped"), (["approve its spec"], "plan"), (["decide D1"], "build"),
            (["landing stopped at gate", "decide D1", "read the escalation"], "test"),
            (["landing stopped at gate"], "shipped"),''',
    "sdlc.seen_stage":'''(("ready", None), "plan"), (("ready", "ready"), "design build"),
            ((None, None), "- spike test ship shipped dropped"),''',
    "sdlc.held_step":'''("/sdlc-factory:build 008", "plan design"),
            (None, "- spike build test ship shipped dropped"),''',
    "sdlc.decide_step":'''("/sdlc-factory:decide 008", "test"),
            (None, "- plan spike design build ship shipped dropped"),''',
    "sdlc.patching_step":'''PATCHED''',
    "sdlc.answered":'''(True, "test"), (False, "- plan spike design build ship shipped dropped"),''',
    "sdlc.stalled_of":'''(True, "build"), (False, "- plan spike design test ship shipped dropped"),''',
    "sdlc._stall_reading":'''(True, "build"), (False, "- plan spike design test ship shipped dropped"),''',
    "sdlc.shipping_of":'''(True, "- plan spike design build test ship"), (False, "shipped dropped"),''',
    "sdlc.next_up":'''(["008"], "- plan spike design build test ship shipped"), ([], "dropped"),''',
    "board.next_action":'''(("/sdlc:ship",) * 2, "- spike test ship"), (("/sdlc:spec",) * 2, "plan"),
            (("plan mode, then build it",) * 2, "design"),
            (("build it, then /sdlc:ship",) * 2, "build"),
            (("/sdlc:close 008", "/sdlc-factory:land 008"), "shipped"),
            (("/sdlc:close 008",) * 2, "dropped"),''',
    "board._progress":'''("build, at review", "- plan spike design build ship"),
            ("land, at gate", "test shipped"), ("build, at done", "dropped"),''',
    "board._spec_progress":'''(True, "plan design"), (False, "- spike build test ship shipped dropped"),''',
    "board._patching":"PATCHED",
    "board.unbuilt_row":'''("Answers not built · build it first", "test"),
            (None, "- plan spike design build ship shipped dropped"),''',
    "board.yours":'''("Escalated · answer D1", "test"),
            ("decide D1", "- plan spike design build ship shipped dropped"),''',
    "board._on_board":'''((True, True), "- plan spike design build test ship"),
            ((True, False), "shipped dropped"),''',
    "board._open_names":'''([NAME], "- plan spike design build test ship shipped"), ([], "dropped"),''',
    "board._mark_waits":'''(["008"], "- plan spike design build test ship shipped"), ([], "dropped"),''',
    "run_records.landing":'''(True, "test shipped"), (False, "- plan spike design build ship dropped"),''',
    "run_records.run_span":'''(True, "test shipped dropped"), (False, "- plan spike design build ship"),''',
    }
    for k,v in C.items():
        i=s.index(f'    "{k}": (', s.index("READERS = {")); j=s.index("{})",i)
        s=s[:j]+("PATCHED)" if v=="PATCHED" else "_cells(\n        "+v+"\n    ))")+s[j+3:]
    r("READERS = {\n",'''# A patch round runs at `test`, and at `shipped` on a change a train put back alone: each cell is
    # the change as it is, then put back.
    PATCHED = _cells(
        ((True, True), "test"), ((False, True), "shipped"),
        ((False, False), "- plan spike design build ship dropped"),
    )  # fmt: skip
    # What each function that says what `status` or the board shows by a change's stage makes of one
    # in each: the function, how it is asked, and its answer by stage. Asked twice where a change built
    # by hand and the factory's differ, by hand first.
    READERS = {
    ''')
    r('''@pytest.mark.parametrize("state", STATES)
    def test_every_reader_says''','''@pytest.mark.portable
    def test_every_reader_has_a_cell_for_every_stage() -> None:
        """R17: a stage declared and left out of a reader is named."""
        gone = lifecycles.missing_cells(STAGES, READERS)
        assert not gone, "no cell for " + ", ".join(gone)


    @pytest.mark.parametrize("state", STATES)
    def test_every_reader_says''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/fix.py; uv run --group dev ruff format tests/test_stage_lifecycle.py; uv run --group dev ruff check tests/test_stage_lifecycle.py; uv run --group dev pytest -q tests/test_stage_lifecycle.py -k "every_reader" --durations=3 2>&1 | grep " says '\| says \[\| says (\| says [TF]\|passed\|Error\|s call" | cut -c1-300
Exit: 0
Output:
    E       AssertionError: sdlc.next_up in design says [], its cell ['008']
    E       assert not ["sdlc.next_up in design says [], its cell ['008']"]
    tests/test_stage_lifecycle.py:751: AssertionError
    E       AssertionError: board._entry in build says ('building', 'stalled'), its cell ('building', 'building')
    E         sdlc.next_up in build says [], its cell ['008']
    E       assert not ["board._entry in build says ('building', 'stalled'), its cell ('building', 'building')", "sdlc.next_up in build says [], its cell ['008']"]
    tests/test_stage_lifecycle.py:751: AssertionError
    E       AssertionError: sdlc.next_up in test says [], its cell ['008']
    E       assert not ["sdlc.next_up in test says [], its cell ['008']"]
    tests/test_stage_lifecycle.py:751: AssertionError
    E       AssertionError: sdlc.next_up in ship says [], its cell ['008']
    E       assert not ["sdlc.next_up in ship says [], its cell ['008']"]
    tests/test_stage_lifecycle.py:751: AssertionError
    E       AssertionError: sdlc.next_up in shipped says [], its cell ['008']
    E       assert not ["sdlc.next_up in shipped says [], its cell ['008']"]
    tests/test_stage_lifecycle.py:751: AssertionError
    0.66s call     tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[shipped]
    0.65s call     tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[design]
    0.65s call     tests/test_stage_lifecycle.py::test_every_reader_says_what_its_cell_does[build]
    8 failed, 2 passed, 37 deselected in 6.62s

### Call 105

Command:
    grep -n "After:" tests/test_next_up.py | head -5; cat > /tmp/fix.py <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('''        "runs/owed.md": f"NEXT: gate\\nOWED: supervisor\\nBY: verdicts\\nAT: {AT}\\n",
    ''','')
    r('the approver\'s call, a drafted spec, a step owed and what the run cost.','the approver\'s call, a drafted spec and what the run cost.')
    r('''def _shipping(root''','''def _owed_read(root: Path, stage: str | None, capsys) -> bool:
        """Whether a reading takes the step the run's supervisor owes."""
        folder = _run(root)
        owed = f"NEXT: gate\\nOWED: supervisor\\nBY: verdicts\\nAT: {AT}\\n"
        (folder / "runs" / "owed.md").write_text(owed, encoding="utf-8")
        return sdlc._stall_reading(root)(folder, _rec(stage))["owed"] is not None


    def _next(rec: dict) -> tuple:
        """The step the board names for a change built by hand, and for one a train put back, which
        only a shipped one can be."""
        backs = (False, rec["stage"] == "shipped")
        return tuple(board.next_action(rec | {"mode": "manual", "put_back": b}) for b in backs)


    def _patched(fn: Callable) -> Callable:
        """Whether `fn` shows a patch round under way, on the change as it is, then put back."""
        return _of(lambda rec: tuple(fn(rec | {"put_back": b}) is not None for b in (False, True)))


    def _shipping(root''')
    i=s.index('    "sdlc._stall_reading": ('); j=s.index("_cells(",i)
    s=s[:i]+'    "sdlc._stall_reading": (_owed_read, '+s[j:]
    i=s.index('    "board.next_action": ('); j=s.index("_cells(",i)
    s=s[:i]+'    "board.next_action": (_of(_next, patch=None, decision=None), '+s[j:]
    i=s.index('    "sdlc.patching_step": ('); j=s.index('    "sdlc.answered"',i)
    s=s[:i]+'    "sdlc.patching_step": (_patched(sdlc.patching_step), PATCHED),\n'+s[j:]
    i=s.index('    "board._patching": ('); j=s.index('    "board.unbuilt_row"',i)
    s=s[:i]+'    "board._patching": (_patched(board._patching), PATCHED),\n'+s[j:]
    r('(["approve its spec"], "plan"), (["decide D1"], "build"),','(["approve its spec"], "plan"),\n        (["decide D1"], "build"),')
    # _of before first use
    a=s.index("def _of(fn"); b=s.index("IDLE = {")
    of=s[a:b]; s=s[:a]+s[b:]
    r("def _owed_read(root",of+"def _owed_read(root")
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/fix.py
Exit: 0
Output:
    67:    line = f"\nAfter: {after}\n" if after else ""
    378:    """R7 (nit 2026-10-25-15): an open milestone and a dangling `After:` both read the closed
    499:        _entry("2026-10-06", "Follows a shipped one", "idea", 'After: "Reopen drafts"'),
    750:        _entry("2026-10-02", "Share drafts", "idea", 'After: "Reopen drafts"'),
    1071:    return _entry(day, title, "idea", "After: " + ", ".join(f'"{t}"' for t in after))

### Call 106

Command:
    cat > /tmp/fix.py <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('After: Keep drafts','After: \\"Keep drafts\\"')
    s+='''

    # The guarded functions the cells above don't hold: every stage of each is run, with what its step
    # does in it, by the test named.
    RUN_IN_EVERY_STAGE = {
        "factory._start_out": "R18, as `start`", "patch_round.patch_offer": "R18, as `patch`",
        "sdlc.analyze": "R18, beside `artifact_gaps()`", "factory.cmd_stage": "R14, R15",
        "sdlc.cmd_ship": "R14, R16", "sdlc.cmd_drop": "R14",
    } | {step.split()[0]: "R18" for step in GUARDED if step != "factory.cmd_start"}  # fmt: skip

    # The functions that ask only whether the stage is one of a few, by the stages each one's source
    # names and those it doesn't: a stage added to the table is in neither, so each group fails until
    # it says there what it makes of it.
    NAMES = {
        ("dropped", "plan spike design build test ship shipped"): (
            "closing._close_steps closing._machine_line closing._spec_trailer closing._use_lines "
            "closing._step_verify closing.measure_change factory._open_names holding.dep_states "
            "holding.waits_on landing.released_by machine_pool.gate_dependents retro._intent_follow "
            "sdlc._change_record sdlc._hand_dependents sdlc._nit_claims sdlc._open_claims "
            "sdlc.recorded_issues"
        ),
        ("shipped dropped", "plan spike design build test ship"): (
            "closing._close_preview sdlc._open_change_names sdlc.cmd_groups sdlc.cmd_mark_spec "
            "sdlc.held_by_rebase sdlc.load_change sdlc.ready_to_close"
        ),
        ("shipped", "plan spike design build test ship dropped"): (
            "factory._commit_failed run_records.landed_tip sdlc._shipped"
        ),
        ("ship shipped dropped", "plan spike design build test"): "sdlc.cmd_intake",
        ("test", "plan spike design build ship shipped dropped"): (
            "factory._before_commit factory.cmd_ask sdlc.cmd_gate"
        ),
        ("test shipped", "plan spike design build ship dropped"): (
            "landing._land_step landing._unreviewed_at_test"
        ),
        ("build", "plan spike design test ship shipped dropped"): (
            "autopilot.hand_back factory._record_owed factory.cmd_sweep factory.cmd_tell "
            "factory.fable_refusals run_state.loop_state"
        ),
        ("build test shipped", "plan spike design ship dropped"): "factory.accept_build",
        ("plan", "spike design build test ship shipped dropped"): "factory.cmd_write_spec",
    }
    # The functions that hand the stage on, or take the word for something else, each why.
    PASSES_ON = {
        "sdlc._stage": "reads the `stage:` line for the rest",
    }
    '''
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/fix.py
    cat >> tests/test_stage_lifecycle.py <<'E'


    def _constants(node: ast.AST) -> set[str]:
        return {n.value for n in ast.walk(node) if isinstance(n, ast.Constant)
                and isinstance(n.value, str)}  # fmt: skip


    def _assigned(body: ast.AST) -> dict[str, ast.AST]:
        """Each plain name `body` assigns, wherever in it, with what it was given."""
        return {n.targets[0].id: n.value for n in ast.walk(body)
                if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}  # fmt: skip


    def _is_stage(module: str, node: ast.AST) -> bool:
        """Whether expression `node` holds a change's stage: a `stage` name, key or parameter, a call
        of `sdlc._stage()` (never `landing._stage()`, which stages a file), or a close's `kind`."""
        for n in ast.walk(node):
            name = getattr(n, "id", getattr(n, "attr", None))
            if isinstance(n, ast.Constant) and n.value == "stage" or name == "stage":
                return True
            if name == "_stage" and module in ("sdlc", "board", "closing", "retro"):
                return True
            if name == "kind" and module == "closing":
                return True
        return False


    def _reads(module: str, fn: ast.AST) -> bool:
        """Whether a function reads a change's stage. `metrics.py`'s own `STAGES` are the parts of a
        change's time, `intent` to `close`, never this line."""
        given = {a.arg for a in [*fn.args.args, *fn.args.kwonlyargs]}
        body = ast.Module([n for n in fn.body if not isinstance(n, ast.Expr)
                           or not isinstance(n.value, ast.Constant)], [])  # fmt: skip
        taken = "stage" in given or fn.name == "_stage" and module == "sdlc"
        loads = [n for n in ast.walk(body) if isinstance(n, ast.Subscript | ast.Call | ast.Attribute)
                 and isinstance(getattr(n, "ctx", ast.Load()), ast.Load)]  # fmt: skip
        asked = any(
            _is_stage(module, n.slice if isinstance(n, ast.Subscript) else n.func)
            or isinstance(n, ast.Call) and any(
                isinstance(a, ast.Constant) and a.value == "stage" for a in n.args)
            for n in loads if not isinstance(n, ast.Attribute)
        ) or any(isinstance(n, ast.Attribute) and n.attr == "kind" and module == "closing"
                 for n in loads)  # fmt: skip
        return module != "metrics" and (taken or asked)


    def _named(module: str, fn: ast.AST, shared: dict[str, ast.AST]) -> tuple[str, ...]:
        """The stages a function's source names: in each comparison with the stage, itself or through
        a name given it, those written there or in a collection the name compared with was given, in
        the function or, from `shared`, at the top of its script."""
        own = _assigned(fn)
        stages = {name for name, value in own.items() if _is_stage(module, value)
                  and not any(isinstance(n, ast.Compare) for n in ast.walk(value))}  # fmt: skip
        found: set[str] = set()
        for n in ast.walk(fn):
            if not isinstance(n, ast.Compare):
                continue
            names = {x.id for x in ast.walk(n) if isinstance(x, ast.Name)}
            if not _is_stage(module, n) and not names & stages:
                continue
            found |= _constants(n)
            for name in names - stages:
                found |= _constants(own.get(name) or shared.get(name) or ast.Tuple([], ast.Load()))
        return tuple(s for s in STAGES["states"] if s in found)
    E
    cat > /tmp/show.py <<'E'
    import sys; sys.path.insert(0,"tests")
    import ast, test_stage_lifecycle as T, lifecycles as L
    from pathlib import Path
    shared={}
    for folder in (L.ROOT/"scripts",L.ROOT/"plugins/factory/scripts"):
        for p in folder.rglob("*.py"):
            shared[p.stem]=T._assigned(ast.Module([n for n in ast.parse(p.read_text()).body if isinstance(n,ast.Assign)],[]))
    F=L.all_functions()
    reads={n for n,f in F.items() if T._reads(n.split(".")[0],f)}
    names={n:T._named(n.split(".")[0],F[n],shared[n.split(".")[0]]) for n in F if n.split(".")[0]!="metrics"}
    print("named but not read:",[ (n,v) for n,v in names.items() if v and n not in reads])
    listed={n for v in T.NAMES.values() for n in v.split()}
    for (a,b),v in T.NAMES.items():
        for n in v.split():
            if names.get(n)!=tuple(a.split()): print("MISMATCH",n,a,names.get(n), n in reads)
    cells=set(T.READERS)|set(T.RUN_IN_EVERY_STAGE)
    print("cells not found",sorted(cells-reads))
    for n in sorted(reads-cells-listed): print(n,names[n])
    E
    uv run --group dev python /tmp/show.py
Exit: 0
Output:
    named but not read: []
    cells not found []
    closing._close_target ()
    factory._land_task ()
    factory.set_stage ()
    holding._change_trees ()
    retro._host_safe ()
    retro.retro ()
    run_records.in_train ()
    sdlc._by_state ()
    sdlc._change_lines ()
    sdlc._reached_before ('shipped', 'dropped')
    sdlc._stage ()
    sdlc._stalled_changes ()
    sdlc.cmd_preflight ()
    sdlc.print_status ()
    sdlc.render_issue ()

### Call 107

Command:
    sed -n '/^def _reached_before/,/^def /p' scripts/sdlc.py | head -30; sed -n 6115,6126p scripts/retro.py; sed -n 5130,5142p scripts/retro.py; sed -n '/^def in_train/,/^def /p' scripts/run_records.py | head -12
    cat > /tmp/fix.py <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('''    "sdlc._stage": "reads the `stage:` line for the rest",
    }
    ''','''    "sdlc._stage": "reads the `stage:` line, for the rest to ask of",
        "sdlc._by_state": "gives a record with no column yet to `column()`",
        "sdlc._change_lines": "prints it on the change's line in `status`",
        "sdlc._stalled_changes": "puts it in `status --json` beside `stalled_of()`'s answer",
        "sdlc.cmd_preflight": "puts it in the report ship reads",
        "sdlc.print_status": "prints a change under the column `cli_status()` read for it",
        "sdlc.render_issue": "gives it to the issue's template",
        "closing._close_target": "sets the close's `kind`, which `_close_refusals()` asks of",
        "factory._land_task": "git's index stage in a conflict, never a change's",
        "factory.set_stage": "writes the line, for `cmd_stage()` and `cmd_restart()`, which refuse",
        "holding._change_trees": "gives each open change's to `dep_states()` and `waits_on()`",
        "retro._host_safe": "keeps the stage names of a host's figures that are in the plugin's words",
        "retro.retro": "puts each open change's in the report",
        "run_records.in_train": "gives it to `landing()`",
    }
    ''')
    r('''"closing._close_preview sdlc._open_change_names''','''"closing._close_preview sdlc._open_change_names sdlc._reached_before''')
    s+='''

    def _scripts() -> dict[str, dict[str, ast.AST]]:
        """What each script's top-level names are given, by its module."""
        folders = (ROOT / "scripts", ROOT / "plugins" / "factory" / "scripts")
        return {
            path.stem: _assigned(ast.Module(
                [n for n in ast.parse(path.read_text(encoding="utf-8")).body
                 if isinstance(n, ast.Assign)], []))
            for folder in folders for path in folder.rglob("*.py")
        }  # fmt: skip


    @pytest.mark.portable
    def test_no_function_that_decides_by_a_stage_is_left_out() -> None:
        """R17: every function in the scripts that reads a change's stage is in one of the lists, and
        none that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def key(rec):\\n    return rec['stage'] == 'test'\\n"
            "def got(rec):\\n    return rec.get('stage')\\n"
            "def given(stage):\\n    return stage\\n"
            "def called(folder):\\n    return sdlc._stage(folder)\\n"
            "def writes(rec):\\n    rec['stage'] = 'test'\\n"
            "def other(rec):\\n    \\"\\"\\"Its stage.\\"\\"\\"\\n    return rec['tier']\\n"
        )
        assert lifecycles.found_in("board", sample, _reads) == {
            "board.key", "board.got", "board.given", "board.called",
        }  # fmt: skip
        named = [name for group in NAMES.values() for name in group.split()]
        lists = (READERS, RUN_IN_EVERY_STAGE, named, PASSES_ON)
        assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
        left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), *lists)
        assert not left, "\\n".join(left)


    @pytest.mark.portable
    def test_a_function_names_the_stages_its_entry_says() -> None:
        """R17: the stages each function's source names are its entry's, each entry says what it
        makes of every declared stage, and a function that passes the stage on names none. The reading
        is shown on a sample, through a name given the stage and a collection named."""
        sample = (
            "def direct(rec):\\n    return rec['stage'] not in ('test', 'ship') and rec['x'] == 'build'\\n"
            "def through(rec):\\n    at = rec['stage']\\n    return at == 'plan' or at in CLOSED\\n"
        )
        shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}
        found = {n: _named("board", fn, shared) for n, fn in
                 lifecycles.functions("board", sample).items()}  # fmt: skip
        assert found == {"board.direct": ("test", "ship"), "board.through": (
            "plan", "shipped", "dropped")}  # fmt: skip
        functions, scripts, wrong = lifecycles.all_functions(), _scripts(), []
        for (says, leaves), group in NAMES.items():
            if gone := set(STAGES["states"]) - {*says.split(), *leaves.split()}:
                wrong.append(f"{', '.join(gone)}: say what {group} makes of it")
            entries = dict.fromkeys(group.split(), tuple(says.split()))
            for name, named in entries.items():
                module = name.split(".")[0]
                got = _named(module, functions[name], scripts[module])
                wrong += [f"{name} names {got}, its entry {named}"] if set(got) != set(named) else []
        for name in PASSES_ON:
            module = name.split(".")[0]
            if got := _named(module, functions[name], scripts[module]):
                wrong.append(f"{name} names {got}: it decides by the stage")
        assert not wrong, "\\n".join(wrong)
    '''
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/fix.py; uv run --group dev ruff format tests/test_stage_lifecycle.py; uv run --group dev ruff check tests/test_stage_lifecycle.py; uv run --group dev pytest -q tests/test_stage_lifecycle.py --durations=4 2>&1 | grep "^E  \|passed\|s call" | cut -c1-300
Exit: 0
Output:
    791 |     ),
        |

    E501 Line too long (101 > 100)
       --> tests/test_stage_lifecycle.py:931:101
        |
    929 |     is shown on a sample, through a name given the stage and a collection named."""
    930 |     sample = (
    931 |         "def direct(rec):\n    return rec['stage'] not in ('test', 'ship') and rec['x'] == 'build'\n"
        |                                                                                                     ^
    932 |         "def through(rec):\n    at = rec['stage']\n    return at == 'plan' or at in CLOSED\n"
    933 |     )
        |

    Found 2 errors.
    6.17s call     tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other
    3.17s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.release_state]
    1.42s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_start]
    1.18s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.hold_wait]
    49 passed in 31.28s

### Call 108

Command:
    cat > /tmp/fix.py <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('''sdlc._reached_before sdlc.cmd_groups sdlc.cmd_mark_spec "
            "sdlc.held_by_rebase sdlc''','''sdlc._reached_before "
            "sdlc.cmd_groups sdlc.cmd_mark_spec sdlc.held_by_rebase sdlc''')
    r("rec['stage'] not in ('test', 'ship') and rec['x'] == 'build'","rec['stage'] in ('test', 'ship') and rec['x'] == 'plan'")
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/fix.py; uv run --group dev ruff format tests/test_stage_lifecycle.py; uv run --group dev ruff check tests/test_stage_lifecycle.py scripts plugins
    cat > /tmp/g3.py <<'E'
    exec(open("/tmp/guards.py").read())
    K=lambda s:("tests/test_stage_lifecycle.py","-k",s)
    go("scripts/sdlc.py",'        if folder.name == change or _stage(folder) == "dropped":','        if folder.name == change or _stage(folder) in ("shipped", "dropped"):',*K("its_entry_says"))
    go("scripts/board.py",'def _open_names(changes','def _extra(rec):\n    return rec["stage"]\n\n\ndef _open_names(changes',*K("left_out"))
    go("scripts/run_records.py",'    if stage not in ("test", "shipped"):\n        return False, None','    if stage not in ("test",):\n        return False, None',*K("every_reader"))
    go("scripts/sdlc.py",'    if not rec.get("held") or rec.get("stage") not in ("plan", "design"):','    if not rec.get("held") or rec.get("stage") not in ("plan",):',*K("every_reader"))
    go(R,'"states": (*_OPEN, "shipped", "dropped")','"states": (*_OPEN, "review", "shipped", "dropped")',*K("cell_for_every or its_entry_says"))
    E
    python3 /tmp/g3.py; uv run --group dev pytest -q tests/test_stage_lifecycle.py 2>&1 | tail -1; git status --short
Exit: 0
Output:
         ['test_every_reader_has_a_cell_for_every_stage', 'test_a_function_names_the_stages_its_entry_says'] ['E       AssertionError: no cell for review in sdlc.cli_status, review in board._entry, review in sdlc.column, review in sdlc.needs_of
    49 passed in 31.59s
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_factory_seed.py
     M tests/test_patch_lifecycle.py
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py
    [This command modified 2 files you've previously read: scripts/run_records.py, scripts/board.py. Call Read before editing.]

### Call 109

Command:
    cat > /tmp/fix.py <<'E'
    def r(p,a,b):
        s=open(p,encoding="utf-8").read()
        assert s.count(a)==1,(s.count(a),a); open(p,"w",encoding="utf-8",newline="\n").write(s.replace(a,b))
    r("tests/test_stage_lifecycle.py",'sdlc.held_by_rebase sdlc.load_change sdlc.ready_to_close"','sdlc.held_by_rebase sdlc.load_change "\n        "sdlc.ready_to_close"')
    r("plugins/factory/scripts/factory.py",'''        why = f"{folder.name} is at stage: {at}, which this moves to {' or '.join(may) or 'nowhere'}"
            return emit({"refusals": [f"{why}, never to {stage}"]}, 1)''','''        to = " or ".join(may) or "nowhere"
            why = f"{folder.name} is at stage: {at}, which this moves to {to}, never to {stage}"
            return emit({"refusals": [why]}, 1)''')
    E
    python3 /tmp/fix.py; uv run --group dev ruff format --check scripts plugins tests; uv run --group dev ruff check scripts plugins tests
    cat tests/test_lifecycles.py | tail -60; grep -n "^#" docs/PROCESS.md; head -30 docs/PROCESS.md; grep -n "A patch round's states" -B3 -A32 docs/CONTRIBUTING.md; git grep -n "PATCH_LIFECYCLE\|test_patch_lifecycle" -- docs AGENTS.md plugins README.md; grep -n "PROCESS" tests/test_feature_map.py | head -20; uv run --group dev python -c "
    import sys;sys.path[:0]=['tests','scripts'];import lifecycles as L,run_records as R
    for n,t in L.tables(R).items(): print(n);print(L.diagram(t))"
Exit: 0
Output:
        dropped
        state "plan, design or spike" as any_1
        state "plan, design, build, test or ship" as any_2
        state "plan, spike, design, build, test or ship" as any_3
        [*] --> plan: new
        plan --> design: stage, by hand
        spike --> design: stage, by hand
        any_1 --> build: stage, by hand
        build --> test: stage, by hand
        spike --> test: stage, by hand
        spike --> plan: stage, by hand
        test --> ship: by hand
        spike --> ship: by hand
        any_2 --> spike: by hand
        build --> plan: upgrade
        test --> build: restart
        any_3 --> shipped: ship
        any_3 --> dropped: drop
        shipped --> [*]: close
        dropped --> [*]: close

### Call 110

Command:
    sed -n 130,215p tests/test_feature_map.py; sed -n 440,470p tests/test_feature_map.py; sed -n 72,140p docs/PROCESS.md; grep -n "PROCESS.md" -r README.md docs AGENTS.md plugins/factory/README.md skills guide | head; sed -n 1690,1712p plugins/factory/README.md; grep -n "train.json\|TRAIN_STATE\|train's state\|state file" plugins/factory/README.md | head -20; grep -n "stage: test\b" plugins/factory/README.md | head -20
Exit: 0
Output:
    The build loop's one reading, `loop_state()`, which `verdicts` prints and `agent` builds its
    prompt from, lives in `scripts/run_state.py`, loaded and bound the same way: what `verdicts`
    decides from (the rounds alone, and the few vouched state files it names) and the helpers only it
    calls. Its docstring is the reading's rules: change a rule there, not here.

    A few rules hold across those modules. A gate, build or accept record is read as a verdict only
    while the records ledger in the git common dir vouches for it (`vouched()`, `RECORDS_LEDGER`),
    377:  hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
    923:common dir, beside the train's state, so it never rides a change's branch and outlives the session's
    1708:decides from (the rounds alone, and the few vouched state files it names) and the helpers only it
    1765:  (`TRAIN_STATE`), for a landed change's deploy's way on, whether its `order` names the change
    153:  decision (naming the change), and stops at `stage: test` with everything **uncommitted**, and
    157:- **`/sdlc-factory:decide NNN`**, on one change at `stage: test`: its open decisions and assumed
    690:- **An ESCALATE can go back.** `/sdlc-factory:build NNN` on an escalated change at `stage: test`
    774:`stage: test`: it names that `build/round-<N>.md`, which no gate or reviewer has read, and its way
    779:An answer you give at `stage: test`, through `/sdlc-factory:decide`, is one no builder was sent,
    793:On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
    1282:prompt or a reply. The hand-back to `stage: test` and `factory.py ready` give each change's total,
    1548:is still handed back at `stage: test`, as the supervisor's own run leaves one, so
    1556:flight is taken on to `stage: test` and left there unlanded; once the dollar cap or the hours are

### Call 111

Command:
    cat >> tests/test_lifecycles.py <<'E'


    @pytest.mark.parametrize("name", sorted(TABLES))
    def test_every_table_is_drawn_in_the_process_doc(name) -> None:
        """R19: `docs/PROCESS.md`'s *Lifecycles* has each table's diagram, drawn from it, under text
        that says what puts it in each state. To change one, paste the diagram this prints."""
        text = (lifecycles.ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
        section = text.split("\n## Lifecycles\n")[1].split("\n## ")[0]
        parts = [part for part in section.split("\n### ")[1:] if f"`{name}`" in part.splitlines()[0]]
        wanted = f"```mermaid\n{lifecycles.diagram(TABLES[name])}```\n"
        assert len(parts) == 1, f"give {name} one heading under ## Lifecycles, then:\n\n{wanted}"
        said, _, drawn = parts[0].partition("```mermaid\n")
        unsaid = [state for state in TABLES[name]["states"] if f"`{state}`" not in said]
        assert not unsaid, f"say what puts it in {unsaid}, above {name}'s diagram"
        assert "```mermaid\n" + drawn.partition("```\n")[0] + "```\n" == wanted, (
            f"docs/PROCESS.md's diagram of {name} should be:\n\n{wanted}"
        )
    E
    uv run --group dev pytest -q tests/test_lifecycles.py -k drawn 2>&1 | tail -8
    sed -n '/^PATCH_LIFECYCLE/,/^}/p;/^DEPLOY_LIFECYCLE/,/^}/p;/^TRAIN_LIFECYCLE/,/^}/p;/^MEMBER_LIFECYCLE/,/^}/p' scripts/run_records.py; grep -n "LIFECYCLE = " -B8 scripts/run_records.py | grep "#"; sed -n '/^def patch_state/,/"""$/p;' plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    1366-# The landing train (523), as two tables: a train under way can hold a landed change and a live one,
    1367-# so one state can't say both. `TRAIN_LIFECYCLE` is the train's own, `running` while a `train --run`
    1368-# holds its lock; `begins` holds the states a second one may begin in. `MEMBER_LIFECYCLE` is one
    1369-# change's in it; `builds` holds the states a build may start on the change in. How a train ended,
    1370-# stopped or done, and whether a branch was put back are no states: no record of the train says so.
    1371-# `tests/test_train_lifecycle.py`.
    1377-        ("running", "under way", "train --run"),  # it stopped
    1379-        ("running", None, "train --run"),  # nothing was left
    1381-        ("under way", None, "train"),  # nothing was left
    1422-# stage and left to any (nothing records which it came from, so the table can't say `back`). `by
    1423-# hand` is a person's, or a skill's, edit of the line. A hand-built change ships from whatever
    1424-# stage its line says, since nothing moves that line between `plan` and `shipped`. `stays` is each
    1425-# stage a command may run in without moving it. The guards, each read where its step is taken:
    1426-# `starts` (a build) and `holds` by tier and stage, `patches` (a patch round), `prechecks`, `lands`
    1427-# and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at. Where a
    1428-# restart or an upgrade may begin is `starts_from()`. `tests/test_stage_lifecycle.py`.
    def patch_state(root: Path, folder: Path) -> dict | None:
        """The newest patch round whose ask record the records ledger vouches for, as `{round, state,
        why}`: `done` with a vouched done record, `stopped` with a vouched stop record (its `WHY:`),
        else `running`; None with none. An ask record the ledger doesn't vouch for opens nothing."""

### Call 112

Command:
    cat > /tmp/docs.py <<'E'
    import sys; sys.path[:0]=["tests","scripts"]
    import lifecycles as L, run_records as R
    def r(p,a,b):
        s=open(p,encoding="utf-8").read()
        assert s.count(a)==1,(p,s.count(a),a); open(p,"w",encoding="utf-8",newline="\n").write(s.replace(a,b))
    T=L.tables(R)
    def d(n): return "```mermaid\n"+L.diagram(T[n])+"```\n"
    sec=f'''
    ## Lifecycles

    What stands between two commands is in one of a few states, each declared once in
    `scripts/run_records.py` with the moves between them and the guards that ask which state it is in.
    Each diagram below is drawn from its table, and `tests/test_lifecycles.py` fails when the two
    differ, printing the one to paste. A start or an end (`[*]`) is no record of it at all. No state
    but a change's stage is stored: it is worked out on each read, from the records and locks named
    here.

    ### A change's stages: `STAGE_LIFECYCLE`

    The `stage:` line of the change's `intent.md` is the state. `plan` is a change opened, `design` a
    Tier 2 whose spec is approved, `build` and `test` one being built and one built and reviewed,
    `ship` one a person marks as being shipped. `spike` is a throwaway, set and left by hand, and
    nothing records which stage it came from. `shipped` is one ship stamped and `dropped` one drop
    stamped, each until close removes its folder. An arrow marked `by hand` is an edit of that line. A
    change built by hand may ship from any stage before `shipped`, since nothing moves its line on the
    way. `upgrade` also runs at `plan`, and leaves the stage there.

    {d("STAGE_LIFECYCLE")}
    ### A patch round: `PATCH_LIFECYCLE`

    The round's records in `build/`, each vouched for by the records ledger, put it in its state: it is
    `running` once its ask record is written, `done` with a done record and `stopped` with a stop
    record.

    {d("PATCH_LIFECYCLE")}
    ### The landing train: `TRAIN_LIFECYCLE`

    The train's state file, `sdlc-factory-train.json` in the git common dir, puts it `under way`, and
    it is `running` while a `train --run` holds the run lock. How a train ended is no state: both ways
    remove the file. After `train --cancel` the step in flight finishes, and the loop ends then.

    {d("TRAIN_LIFECYCLE")}
    ### A change in the train: `MEMBER_LIFECYCLE`

    The change's own entry in that file: `live` while the train still has it to land, `landed` once it
    is on the base branch, and `ejected` once it was taken out. No build starts on a live one.

    {d("MEMBER_LIFECYCLE")}
    ### A landed change's deploy: `DEPLOY_LIFECYCLE`

    The change's entry in the deploy record, and its close's deploy lock. Both `running` and
    `deploying` are an entry the close wrote as it began: it is `running` while the lock is held, and
    `deploying` once that close ended before its deploy did, which running close again takes up.
    `stopped` is a deploy that failed, and `waiting` one handed to a person. While a deploy is in any of
    them, no other change closes.

    {d("DEPLOY_LIFECYCLE")}'''
    s=open("docs/PROCESS.md",encoding="utf-8").read().rstrip("\n")+"\n"
    open("docs/PROCESS.md","w",encoding="utf-8",newline="\n").write(s+sec.rstrip("\n")+"\n")
    r("docs/PROCESS.md","skill, a stage or a WAIT is missing from these maps.\n","skill, a stage or a WAIT is missing from these maps. After the loops, *Lifecycles* draws the states\nthat a change, its patch round, a landing train and a deploy each go through.\n")
    r("README.md","the change, release and retro loops as maps, with each","the change, release and retro loops as maps, with each") 
    r("tests/test_lifecycles.py",'''    section = text.split("\\n## Lifecycles\\n")[1].split("\\n## ")[0]
    ''','''    section = text.partition("\\n## Lifecycles\\n")[2].split("\\n## ")[0]
    ''')
    r("plugins/factory/README.md",'''`factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    `run_records.py`. Each docstring is its module's
    rules: change a rule
    there, not here.
    ''','''`factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    `run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    `MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and
    `docs/PROCESS.md`'s *Lifecycles* draws them. Each docstring is its module's rules: change a rule
    there, not here.
    ''')
    a=open("docs/CONTRIBUTING.md",encoding="utf-8").read()
    i=a.index("### A patch round's states\n"); j=a.index("## The skills' cases\n")
    a=a[:i]+'''### The lifecycle tables

    Five tables in `scripts/run_records.py` declare what the plugin's records go through, each once,
    and `docs/PROCESS.md`'s *Lifecycles* draws them:

    | Table | Whose states | Read by | Its tests |
    |---|---|---|---|
    | `STAGE_LIFECYCLE` | a change's, on its `stage:` line | the line itself | `tests/test_stage_lifecycle.py` |
    | `PATCH_LIFECYCLE` | a patch round's | `patch_state()`, `patch_reading()` | `tests/test_patch_lifecycle.py` |
    | `TRAIN_LIFECYCLE` | the landing train's | `train_state()` | `tests/test_train_lifecycle.py` |
    | `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |
    | `DEPLOY_LIFECYCLE` | a landed change's deploy's | `deploy_state()` | `tests/test_deploy_lifecycle.py` |

    A table holds its `states`; its `transitions`, each from, to and the command that makes it, or
    `by hand` for an edit a person makes; and its guards. A guard is a key named for a step, holding the
    states the step may go ahead in, so a state nobody thought of is refused. The step reads its guard
    from the table and never holds a list of its own. `None` is no record, where a move may start or
    end, and never a state. Nothing but the stage is stored: the reader works the state out from the
    records and locks on every read, and a record never gains a field to hold it.

    To add a state, edit the table, then follow the tests it fails, each of which says what it wants:

    - **`tests/test_lifecycles.py`**, over every table: each name is a declared state or a real command
      with the flags it takes, and `docs/PROCESS.md` holds the diagram the table draws. It prints the
      one to paste.
    - **The table's own file**: a fixture that puts a real record in the state; each command run in
      every state, making its declared moves and no other; each guarded step run in every state,
      refusing those its guard leaves out; and for each function in `READERS` a cell, what it says of
      the state. A new function that reads the state goes in `READERS`, or in `PASSES_ON` with why, if
      it only hands the reading on; a scan of the scripts fails on one in neither. For a stage, a
      function that only asks whether it is one of a few goes in `NAMES`, under the stages its source
      names and those it doesn't.

    A new table is found by its `_LIFECYCLE` name. The checks its test file calls are in
    `tests/lifecycles.py`, which `tests/test_lifecycles.py` shows failing on a sample.

    '''+a[j:]
    open("docs/CONTRIBUTING.md","w",encoding="utf-8",newline="\n").write(a)
    E
    uv run --group dev python /tmp/docs.py; uv run --group dev pytest -q tests/test_lifecycles.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_defaults.py tests/test_nothing_local.py 2>&1 | tail -8; grep -n "sdlc-factory-train" scripts/run_records.py plugins/factory/scripts/*.py| head -4; git grep -n -i "patch round's states\|PROCESS.md\`): \|loops as maps" -- docs README.md AGENTS.md; sed -n 244,252p README.md; git diff --stat README.md
Exit: 0
Output:
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - asser...
    1 failed, 219 passed in 6.58s
    scripts/run_records.py:286:TRAIN_RUN_LOCK = "sdlc-factory-train-run.lock"
    scripts/run_records.py:289:TRAIN_STATE = "sdlc-factory-train.json"
    scripts/run_records.py:329:TRAIN_LOG = "sdlc-factory-trains.jsonl"
    plugins/factory/scripts/factory.py:73:`sdlc-factory-train.json` in the git common dir, and `sdlc.py close` lands it; `train --run`
    README.md:248:- [`docs/PROCESS.md`](docs/PROCESS.md): the change, release and retro loops as maps, with each
    docs/PROCESS.md:3:The plugin's three loops as maps, in `docs/FEATURES.md`'s terms: the **change loop** that takes one
    - [`docs/REFERENCE.md`](docs/REFERENCE.md): every config key, the templates, the docs, numbering,
      trackers, releases, retrospectives and metrics.
    - [`docs/FEATURES.md`](docs/FEATURES.md): every feature, each defined in the plugin's own words,
      where it is specified and what it depends on.
    - [`docs/PROCESS.md`](docs/PROCESS.md): the change, release and retro loops as maps, with each
      stage's skill, commands, checks, WAIT and what it writes.
    - [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md): working on the plugin itself, its design, and
      how a change to it is made.

### Call 113

Command:
    grep -n "Tiers and stages" -A8 AGENTS.md; grep -n "SPEC_REQUIRED_FROM" -r docs AGENTS.md; grep -n "DEPLOY_RECORD" -B1 -A10 AGENTS.md | sed -n 1,16p; grep -n "a batch lands as a train" -B2 -A4 AGENTS.md; sed -n 688,694p plugins/factory/README.md; sed -n 766,772p plugins/factory/README.md; sed -n 790,812p plugins/factory/README.md; grep -n "dropped" docs/REFERENCE.md | head -20; sed -n 2748,2757p docs/REFERENCE.md
Exit: 0
Output:
    1106:committed and on its way to the base branch: shipped or dropped and waiting on close, or a factory
    1158:decision, so a change they shipped, dropped or put back to `build` leaves Needs you for the column
    1279:open change (one in `/sdlc:status`'s open or Landing lists, not dropped) carries `waits on 288,
    1294:`CHANGES 2`, `UNRUN`), the arbiter's `kept 1 · dropped 0`, a decision's `READY` or `ESCALATE`, a
    1514:  change removed by hand before it reaches `main` frees its number; one dropped with `/sdlc:drop`
    1543:  comment. A dropped change's issue is closed as not planned. Each issue on the intent's
    1807:dropped (tier, impact, size, days open, the first paragraph of each problem, what they cost),
    1902:to the register, each `done` (a change in the window names it on `idea:` or `fixes:`), `dropped`
    1905:Done or when every change and seed they group has closed, shipped or been dropped with at least
    1906:one closed or shipped, `dropped` when struck Dropped or Revised or when every row they group was
    `sdlc-factory-trains.jsonl`), `wait_pool` and `wait_memory` (a factory step waiting for the
    machine's slots, or for cores when admitted by measured fit, or for memory, from its `runs/machine-waits.jsonl`), `wait_gate` (the hand gate
    running, its `Seconds:` lines), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines),
    `wait_depends` (a change on its `depends_on:` line not yet closed, from ready to that change's
    `Close` commit on the base branch; 0 with no `depends_on:`, and nothing for one with no `Close`
    commit, which was dropped), `wait_handed` (handed back, `factory.py stage <NNN> test`, and no
    landing started, from the latest handback row in its `runs/ready-waits.jsonl` before the landing;
    left out when there is none, as for a change built by an older factory) and `wait_rest`, the
    minutes the others leave, so they add up to `ready_wait`. A moment two of the timed ones share
    counts once, for the first in that order; `wait_depends` and `wait_handed` take only what the

### Call 114

Command:
    sed -n 666,674p docs/REFERENCE.md; cat > /tmp/docs2.py <<'E'
    def r(p,a,b):
        s=open(p,encoding="utf-8").read()
        assert s.count(a)==1,(p,s.count(a),a); open(p,"w",encoding="utf-8",newline="\n").write(s.replace(a,b))
    r("docs/CONTRIBUTING.md","A new table is found by its `_LIFECYCLE` name. The checks its test file calls are in\n`tests/lifecycles.py`, which `tests/test_lifecycles.py` shows failing on a sample.","A new table is found by its `_LIFECYCLE` name. `tests/lifecycles.py` holds what its test file\ncalls, and `tests/test_lifecycles.py` shows each of them failing on a sample.")
    r("README.md","as maps, with each\n  stage's skill, commands, checks, WAIT and what it writes.","as maps, with each\n  stage's skill, commands, checks, WAIT and what it writes, and the states a change, a patch round,\n  a train and a deploy go through.")
    r("AGENTS.md","and `plan.md`. `STAGES`, `TIER_ARTIFACTS`, `SPEC_REQUIRED_FROM` and `PLAN_REQUIRED_FROM` define\nwhat `vet` requires.","and `plan.md`. `run_records.py`'s `STAGE_LIFECYCLE` declares the stages in order, what moves a\nchange between them and each step's guard, and `STAGES`, `SPEC_REQUIRED_FROM` and\n`PLAN_REQUIRED_FROM` are read from it: with `TIER_ARTIFACTS`, they define what `vet` requires. It\nand the tables for a patch round (`PATCH_LIFECYCLE`), a train (`TRAIN_LIFECYCLE`, and\n`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are the one place a\nstate, a move or a guard is written; no function holds a stage list a guard has: CONTRIBUTING.md,\n*The lifecycle tables*.")
    r("AGENTS.md","(`_step_deploy()`). Close refuses another change while the record holds one (`_open_deploys()`).","(`_step_deploy()`). Close refuses another change while the record holds one (`_open_deploys()`,\nby `DEPLOY_LIFECYCLE`'s `closes`).")
    r("AGENTS.md","which commits nothing, its `train --run` loop under a run lock that `--cancel` stops between steps.","which commits nothing, its `train --run` loop under a run lock that `--cancel` stops between steps\n(`TRAIN_LIFECYCLE`), and no build starts on a change live in one (`MEMBER_LIFECYCLE`'s `builds`).")
    r("plugins/factory/README.md","`factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |","`factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in; like every `stage`, it makes only a move `STAGE_LIFECYCLE` declares, never one back from `shipped` or `dropped` | the next step taken: the loop names it until it runs |")
    r("plugins/factory/README.md","and at `stage: shipped` for a change a train put back. Its question","and at `stage: shipped` for a change a train put back. While a landing train still has the change\nto land, `start --for build`, `patch` and `restart` all refuse, naming the train: finish it or\nstop it first. Its question")
    E
    python3 /tmp/docs2.py
    cat > .sdlc/work/523-lifecycle-tables/checks.md <<'E'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## the docs name each table

    The docs name each table by hand, in prose no test reads, so only an edit that takes the name out
    fails it.

    ```sh
    grep -q '^### The lifecycle tables$' docs/CONTRIBUTING.md && ! grep -q "patch round's states" docs/CONTRIBUTING.md && grep -q STAGE_LIFECYCLE docs/CONTRIBUTING.md && grep -q PATCH_LIFECYCLE docs/CONTRIBUTING.md && grep -q TRAIN_LIFECYCLE docs/CONTRIBUTING.md && grep -q MEMBER_LIFECYCLE docs/CONTRIBUTING.md && grep -q DEPLOY_LIFECYCLE docs/CONTRIBUTING.md && grep -q test_stage_lifecycle docs/CONTRIBUTING.md && grep -q test_lifecycles docs/CONTRIBUTING.md && grep -q STAGE_LIFECYCLE AGENTS.md && grep -q PATCH_LIFECYCLE AGENTS.md && grep -q TRAIN_LIFECYCLE AGENTS.md && grep -q MEMBER_LIFECYCLE AGENTS.md && grep -q DEPLOY_LIFECYCLE AGENTS.md && grep -q STAGE_LIFECYCLE plugins/factory/README.md && grep -q PATCH_LIFECYCLE plugins/factory/README.md && grep -q TRAIN_LIFECYCLE plugins/factory/README.md && grep -q MEMBER_LIFECYCLE plugins/factory/README.md
    ```
    E
    PATH=/opt/homebrew/bin:$PATH uv run --quiet --script scripts/sdlc.py accept 523 2>&1 | tail -12
    uv run --group dev pytest -q tests/test_lifecycles.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_defaults.py tests/test_nothing_local.py tests/test_skills.py tests/test_comment_health.py 2>&1 | tail -4; git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/PROCESS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_factory_seed.py
     M tests/test_patch_lifecycle.py
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py

### Call 115

Command:
    sed -n 360,392p tests/test_feature_map.py; uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | grep "^E  "; git diff AGENTS.md | grep '^[+-]'
Exit: 0
Output:
    E       AssertionError: '**The factory: `plugins/factory/`.** `sdlc-factory`, optiona' runs to 31 lines, past 30: move its detail where its pointer leads
    E       assert 31 <= 30
    E        +  where 31 = len(['**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README', "and `factory....r `sdlc` runs', "`factory.py`: each reads the other's files with copies of its parsing, pinn
    --- a/AGENTS.md
    +++ b/AGENTS.md
    -and `plan.md`. `STAGES`, `TIER_ARTIFACTS`, `SPEC_REQUIRED_FROM` and `PLAN_REQUIRED_FROM` define
    -what `vet` requires. A file with two or more lines starting with `<` is an unfilled scaffold.
    +and `plan.md`. `run_records.py`'s `STAGE_LIFECYCLE` declares the stages in order, what moves a
    +change between them and each step's guard, and `STAGES`, `SPEC_REQUIRED_FROM` and
    +`PLAN_REQUIRED_FROM` are read from it: with `TIER_ARTIFACTS`, they define what `vet` requires. It
    +and the tables for a patch round (`PATCH_LIFECYCLE`), a train (`TRAIN_LIFECYCLE`, and
    +`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are the one place a
    +state, a move or a guard is written; no function holds a stage list a guard has: CONTRIBUTING.md,
    +*The lifecycle tables*. A file with two or more lines starting with `<` is an unfilled scaffold.
    -(`_step_deploy()`). Close refuses another change while the record holds one (`_open_deploys()`).
    +(`_step_deploy()`). Close refuses another change while the record holds one (`_open_deploys()`,
    +by `DEPLOY_LIFECYCLE`'s `closes`).
    -which commits nothing, its `train --run` loop under a run lock that `--cancel` stops between steps.
    +which commits nothing, its `train --run` loop under a run lock that `--cancel` stops between steps
    +(`TRAIN_LIFECYCLE`), and no build starts on a change live in one (`MEMBER_LIFECYCLE`'s `builds`).

### Call 116

Command:
    cat > /tmp/reflow.py <<'E'
    import textwrap
    p="AGENTS.md"; s=open(p,encoding="utf-8").read()
    a="its `train --run` loop under a run lock that `--cancel` stops between steps\n(`TRAIN_LIFECYCLE`), and no build starts on a change live in one (`MEMBER_LIFECYCLE`'s `builds`)."
    assert s.count(a)==1
    s=s.replace(a,"its `train --run` loop under a run lock that `--cancel` stops between steps\n(`TRAIN_LIFECYCLE`; a build starts on no change live in it, `MEMBER_LIFECYCLE`).")
    i=s.index("which commits nothing, its `train"); start=s.rfind("\n\n",0,i)+2; end=s.index("\n\n",i)
    tail_from=s.rfind("\n",0,i)+1
    head,tail=s[start:tail_from],s[tail_from:end]
    t="\n".join(textwrap.wrap(" ".join(tail.split()),100,break_long_words=False,break_on_hyphens=False))
    s=s[:tail_from]+t+s[end:]
    print((head+t).count("\n")+1)
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/reflow.py; git diff --stat AGENTS.md; uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -3; git diff AGENTS.md | grep "^[+-]" | tail -22
Exit: 0
Output:
    -`SessionStart` on `compact`, which prints the supervisor's `prompts/orienting.md` whole, then the
    -open instruction lines (`instruct --hook`). The eval and the review write only under
    -`.sdlc/reports/`, and never the register. `landing.py`, `train.py`, `patch_round.py`,
    -`autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and `run_state.py` are
    -each loaded by path and bound to `factory.py`'s names, each one's docstring its rules, and the
    -README's *Mechanism* names each; `STEPS` and the README's table bound every step.
    +which commits nothing, its `train --run` loop under a run lock that `--cancel` stops between steps
    +(`TRAIN_LIFECYCLE`; a build starts on no change live in it, `MEMBER_LIFECYCLE`). No agent edits an
    +approved spec: `move`, `amend` and `rewrite` are its only edits, each fixed, on the person's answer;
    +`tell` and `instruct` are the person's writes, refused in an agent's session. A gate, build or
    +accept record is a verdict only while the records ledger vouches for it (`vouched()`). The landing's
    +WAIT approves itself only when no change carries a risk signal, recorded as `Sdlc-Landed: by=auto`,
    +never as the person's. Every heavy step holds its weight of `[machine] slots`, on locks in the git
    +common dir, never `sdlc.lock`. The factory's one hook is `SessionStart` on `compact`, which prints
    +the supervisor's `prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`).
    +The eval and the review write only under `.sdlc/reports/`, and never the register. `landing.py`,
    +`train.py`, `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`,
    +`machine_pool.py` and `run_state.py` are each loaded by path and bound to `factory.py`'s names, each
    +one's docstring its rules, and the README's *Mechanism* names each; `STEPS` and the README's table
    +bound every step.

### Call 117

Command:
    cat > /tmp/undo.py <<'E'
    import subprocess
    p="AGENTS.md"; s=open(p,encoding="utf-8").read()
    o=subprocess.run(["git","show","HEAD:AGENTS.md"],capture_output=True,text=True).stdout
    def block(t):
        i=t.index("which commits nothing, its `train"); return t[i:t.index("\n\n",i)]
    old=block(o); a="which commits nothing, its `train --run` loop under a run lock that `--cancel` stops between steps."
    assert old.startswith(a)
    new="which commits nothing, its `--run` loop (`TRAIN_LIFECYCLE`) under a lock that `--cancel` stops between\nsteps."
    line="which commits nothing, its `--run` loop (`TRAIN_LIFECYCLE`) under a run lock `--cancel` ends it by."
    line="which commits nothing, its `--run` loop (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`."
    print(len(line)); s=s.replace(block(s),old.replace(a,line)); open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/undo.py; git diff AGENTS.md | grep "^[+-]"|tail -8; uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py 2>&1 | tail -3; git grep -n "run lock" AGENTS.md | head
Exit: 0
Output:
    96
    +`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are the one place a
    +state, a move or a guard is written; no function holds a stage list a guard has: CONTRIBUTING.md,
    +*The lifecycle tables*. A file with two or more lines starting with `<` is an unfilled scaffold.
    -(`_step_deploy()`). Close refuses another change while the record holds one (`_open_deploys()`).
    +(`_step_deploy()`). Close refuses another change while the record holds one (`_open_deploys()`,
    +by `DEPLOY_LIFECYCLE`'s `closes`).
    -which commits nothing, its `train --run` loop under a run lock that `--cancel` stops between steps.
    +which commits nothing, its `--run` loop (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`.
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 28.43s
    AGENTS.md:241:holds the train's run lock, which the board opens read-only, never creating it, and tries only while
    AGENTS.md:403:(`AUTOPILOT_STATE`) and run lock (`AUTOPILOT_RUN_LOCK`) are in the git common dir, and each step is

### Call 118

Command:
    cat > /tmp/p.py <<'E'
    def r(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    r("AGENTS.md",("no function holds a stage list a guard has: CONTRIBUTING.md,\n*The lifecycle tables*.","no guarded function holds a list of its own: CONTRIBUTING.md,\n*The lifecycle tables*."))
    r(".sdlc/work/523-lifecycle-tables/plan.md",
    ("  `member_state()` and `may_run()` (the states a command may start from: its transitions' and the\n  table's `stays`). Pure: each takes what the caller read.","  `member_state()`, `starts_from()` (the states a command may start from: its transitions' and the\n  table's `stays`) and `moves_to()` (where a command may take one). Pure: each takes what the\n  caller read."),
    ("  `PLAN_REQUIRED_FROM`, `SPEC_REQUIRED_FROM` and `UPGRADE_FROM`; `deploys_of()` asks\n  `deploy_state()`; `cmd_ship()` refuses a dropped change (R16).","  `PLAN_REQUIRED_FROM`, `SPEC_REQUIRED_FROM` and `UPGRADE_FROM`; `analyze()` tells an open change\n  from a closed one by `closes`; `cmd_ship()` refuses a dropped change (R16)."),
    ("- `tests/test_patch_lifecycle.py`: moved onto the harness, its cells unchanged.","- `tests/test_patch_lifecycle.py`: moved onto the harness, its cells unchanged.\n- `tests/test_factory_agent.py`, `tests/test_factory_seed.py`: two tests took a change from `design`\n  to `test`, or from `test` to `build`, by `stage`, which R15 now refuses; each goes by `build`."),
    ("- `docs/PROCESS.md` (*Lifecycles*), `docs/CONTRIBUTING.md` (one section on all the tables),\n  `AGENTS.md`, `plugins/factory/README.md`.","- `docs/PROCESS.md` (*Lifecycles*), `docs/CONTRIBUTING.md` (*The lifecycle tables*), `AGENTS.md`,\n  `plugins/factory/README.md`, `README.md` (what `docs/PROCESS.md` holds)."),
    )
    E
    python3 /tmp/p.py
    cat > /tmp/g4.py <<'E'
    exec(open("/tmp/guards.py").read())
    go("docs/PROCESS.md","    build --> plan: upgrade\n","",*("tests/test_lifecycles.py","-k","drawn"))
    go("docs/PROCESS.md","### The landing train: `TRAIN_LIFECYCLE`","### The landing train",*("tests/test_lifecycles.py","-k","drawn"))
    go(R,'        ("live", "ejected", "train --eject"),\n','',*("tests/test_lifecycles.py","-k","drawn"))
    go("docs/PROCESS.md","`ejected` once it was taken out","ejected once it was taken out",*("tests/test_lifecycles.py","-k","drawn"))
    E
    python3 /tmp/g4.py; uv run --group dev pytest -q tests/test_lifecycles.py tests/test_feature_map.py 2>&1 | tail -1;  git diff scripts/run_records.py | grep "eject"; git log -1 --format=%h; git log --since=yesterday --oneline | head -3; ls .sdlc/work/523-lifecycle-tables; nl -ba .sdlc/work/523-lifecycle-tables/spec.md | sed -n '/## Verification/,$p'
Exit: 0
Output:
    spec.md
       324	## Verification
       325
       326	Run unattended:
       327
       328	- `./check.sh`: green.
       329	- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_patch_lifecycle.py
       330	  tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py
       331	  tests/test_feature_map.py tests/test_modules.py`: all pass.
       332	- The same four lifecycle files with `--durations=15`, and the whole suite's time before and after.
       333	  The build report gives both. The suite should grow by seconds; a file that adds more than about
       334	  half a minute of test time gets its fixtures shared further.
       335	- For each guard in the tables, take one state out, run its test and see it fail on its assertion,
       336	  then put it back. The build report lists them.
       337
       338	The person's:
       339
       340	- Look at the five diagrams in `docs/PROCESS.md` as GitHub renders them, the stages' most of all.
       341	- No paid run is needed: no skill or case changes.
       342

### Call 119

Command:
    cat > /tmp/p2.py <<'E'
    p="tests/test_stage_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    a='''@pytest.fixture(scope="module")
    def readied('''
    assert s.count(a)==1
    s=s.replace(a,'''@pytest.mark.portable
    def test_each_guard_lets_its_step_go_ahead_where_it_always_has() -> None:
        """R13: what each guard holds, written out: the code follows the table, so a state taken out of
        one changes what the step does, and shows here."""
        late = {"build", "test", "ship", "shipped"}
        assert {guard: tuple(_allowed(guard, tier) for tier in (1, 2)) for guard in [
            *lifecycles.guards(STAGES), "restart", "upgrade"]} == {
            "starts": ({"plan", "build"}, {"plan", "design", "build"}),
            "holds": ({"plan"}, {"plan", "design"}),
            "patches": ({"test", "shipped"},) * 2, "prechecks": ({"build"},) * 2,
            "owes_spec": (late | {"design"},) * 2, "owes_plan": (late,) * 2,
            "lands": ({"test", "shipped"},) * 2, "closes": ({"shipped", "dropped"},) * 2,
            "restart": ({"test"},) * 2, "upgrade": ({"plan", "build"},) * 2,
        }  # fmt: skip


    '''+a)
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/p2.py; uv run --group dev ruff format tests; uv run --group dev ruff check tests
    cat > /tmp/g5.py <<'E'
    exec(open("/tmp/guards.py").read())
    S=("tests/test_stage_lifecycle.py","-k","always_has")
    for old,new in [
     ('"starts": ((1, "plan"), (1, "build"),','"starts": ((1, "plan"),'),
     ('"holds": ((1, "plan"), (2, "plan"), (2, "design"))','"holds": ((1, "plan"), (2, "plan"))'),
     ('"patches": ("test", "shipped")','"patches": ("test",)'),
     ('"prechecks": ("build",)','"prechecks": ()'),
     ('"owes_spec": ("design", "build",','"owes_spec": ("build",'),
     ('"owes_plan": ("build", "test",','"owes_plan": ("test",'),
     ('    "lands": ("test", "shipped"),','    "lands": ("test",),'),
     ('    "closes": ("shipped", "dropped"),','    "closes": ("shipped",),'),
     ('        ("test", "build", "restart"),\n',''),
     ('    "stays": (("plan", "upgrade"),),\n',''),
    ]: go(R,old,new,*S)
    go(R,'"lands": (None, "done"),','"lands": (None,),',"tests/test_patch_lifecycle.py")
    go(R,'    "closes": (None,),','    "closes": (),',"tests/test_deploy_lifecycle.py","-k","goes_ahead")
    go(R,'    "begins": (None,),','    "begins": (),',"tests/test_train_lifecycle.py","-k","begins_only")
    go(R,'    "builds": (None, "landed", "ejected"),','    "builds": (None, "landed"),',"tests/test_train_lifecycle.py","-k","no_build_starts")
    E
    python3 /tmp/g5.py
Exit: 0
Output:
         ['test_each_guard_lets_its_step_go_ahead_where_it_always_has'] ["E       AssertionError: assert {'starts': ({...build'}), ...} == {'starts': ({...build'}), ...}"]
    RED  "owes_plan": ("build", "test", -> "owes_plan": ("test",
         ['test_each_guard_lets_its_step_go_ahead_where_it_always_has'] ["E       AssertionError: assert {'starts': ({...build'}), ...} == {'starts': ({...build'}), ...}"]
    RED  "lands": ("test", "shipped"), -> "lands": ("test",),
         ['test_each_guard_lets_its_step_go_ahead_where_it_always_has'] ["E       AssertionError: assert {'starts': ({...build'}), ...} == {'starts': ({...build'}), ...}"]
    RED  "closes": ("shipped", "dropped"), -> "closes": ("shipped",),
         ['test_each_guard_lets_its_step_go_ahead_where_it_always_has'] ["E       AssertionError: assert {'starts': ({...build'}), ...} == {'starts': ({...build'}), ...}"]
    RED  ("test", "build", "restart"), ->
         ['test_each_guard_lets_its_step_go_ahead_where_it_always_has'] ["E       AssertionError: assert {'starts': ({...build'}), ...} == {'starts': ({...build'}), ...}"]
    RED  "stays": (("plan", "upgrade"),), ->
         ['test_each_guard_lets_its_step_go_ahead_where_it_always_has'] ["E       AssertionError: assert {'starts': ({...build'}), ...} == {'starts': ({...build'}), ...}"]
    RED  "lands": (None, "done"), -> "lands": (None,),
         ['test_every_reader_says_what_its_cell_does[done]'] ['E       AssertionError: ["landing.unbuilt_signals in done says [\'patch round 1 is done: /sdlc-factory:build 008\'], its cell []"]']
    RED  "closes": (None,), -> "closes": (),
         ['test_a_close_goes_ahead_only_in_the_states_the_table_lets_it'] []
    RED  "begins": (None,), -> "begins": (),
         [] ["E       TypeError: 'NoneType' object is not subscriptable"]
    RED  "builds": (None, "landed", "ejected"), -> "builds": (None, "landed"),
         ['test_no_build_starts_on_a_change_live_in_a_train[start --for build]', 'test_no_build_starts_on_a_change_live_in_a_train[patch]', 'test_no_build_starts_on_a_change_live_in_a_train[restart]'] ["E       AssertionError: assert {'ejected'
    [This command modified 1 file you've previously read: scripts/run_records.py. Call Read before editing.]

### Call 120

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 523 > /tmp/check523.txt 2>&1; echo "exit $?"; tail -40 /tmp/check523.txt | cut -c1-300
Exit: 0
Output:
            assert "run_in_background" in flat
            assert flat.index("factory.py accept <NNN>") < flat.index("train --begin")
            assert flat.index("factory.py cases <NNN>") < flat.index("train --begin")
            assert flat.index("train --begin") < flat.index("train --run")
            for word in ("train --cancel", "way_on", "`cause`", "train --eject <NNN>", "train --stop"):
                assert word in flat, word
            assert "session of its own" not in land["description"]
            assert "session of its own" not in land.content
            for doc in (ROOT / "plugins" / "factory" / "README.md", ROOT / "docs" / "REFERENCE.md",
                        ROOT / "AGENTS.md"):  # fmt: skip
                text = " ".join(doc.read_text(encoding="utf-8").split())
                for word in ("train --run", "--cancel", "run lock"):
    >               assert word in text, (doc.name, word)
    E               AssertionError: ('AGENTS.md', 'train --run')
    E               assert 'train --run' in '# AGENTS.md This file provides guidance to coding agents, Claude Code included, when working with code in this reposi...`MIT`, matching `LICENSE`. Tests load `scripts/sdlc.py` by path with `importlib

    tests/test_skills.py:2097: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_land_runs_the_train_unattended - AssertionE...
    1 failed, 7900 passed, 108 skipped, 1 xfailed in 461.45s (0:07:41)

### Call 121

Command:
    cat > /tmp/p3.py <<'E'
    p="AGENTS.md"; s=open(p,encoding="utf-8").read()
    a="its `--run` loop (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`."
    assert s.count(a)==1
    s=s.replace(a,"its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`.")
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/p3.py; awk 'length>100' AGENTS.md
    git log --all --format='%h %s' -- '.sdlc/work/522-*/build/*gate*' | head -3; for c in $(git log -3 --format=%h --diff-filter=D -- '.sdlc/work/52*'); do git show "$c^1" --name-only >/dev/null; git ls-tree -r --name-only "$c^1" | grep "52.*gate.md" | while read f; do echo "$c $f"; git show "$c^1:$f" | grep -i "seconds\|passed in\|verdict\|scope\|slots\|cpus" | head -6; done; done
    git grep -n "five tables\|Nine, each\|three loops" -- README.md docs AGENTS.md plugins/factory/README.md; git grep -n "test_patch_lifecycle" -- docs README.md AGENTS.md plugins scripts
Exit: 0
Output:
    Seconds: 407.0
    438ee483 .sdlc/work/521-board-page-tests-under-node/build/land-1.gate.md
    Verdict: PASS
    Seconds: 464.8
    438ee483 .sdlc/work/521-board-page-tests-under-node/build/round-1.gate.md
    Verdict: PASS
    Scope: round
    Seconds: 250.0
    dba21484 .sdlc/work/520-autopilot-ranking-file-safe/build/land-1.gate.md
    Verdict: PASS
    Seconds: 480.5
    dba21484 .sdlc/work/520-autopilot-ranking-file-safe/build/round-1.gate.md
    Verdict: PASS
    Scope: round
    Seconds: 243.1
    AGENTS.md:128:**Writes before a WAIT.** Nine, each a named exception to confirm-before-writing: ship's `base` and
    docs/CONTRIBUTING.md:303:three loops) and [`.sdlc/SDLC.md`](../.sdlc/SDLC.md) this repo's answers to it (what is always
    docs/PROCESS.md:3:The plugin's three loops as maps, in `docs/FEATURES.md`'s terms: the **change loop** that takes one
    docs/CONTRIBUTING.md:229:| `PATCH_LIFECYCLE` | a patch round's | `patch_state()`, `patch_reading()` | `tests/test_patch_lifecycle.py` |
    scripts/run_records.py:1320:# read. Every function that reads it answers for each state in `tests/test_patch_lifecycle.py`'s

### Call 122

Command:
    uv run --group dev pytest -q --durations=15 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py
Exit: 0
Output:
    ........................................................................ [ 72%]
    ............................                                             [100%]
    ============================= slowest 15 durations =============================
    6.30s call     tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other
    5.08s call     tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    3.99s call     tests/test_deploy_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    3.23s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.release_state]
    1.67s call     tests/test_patch_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    1.52s call     tests/test_deploy_lifecycle.py::test_a_close_goes_ahead_only_in_the_states_the_table_lets_it
    1.48s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_start]
    1.33s call     tests/test_train_lifecycle.py::test_each_command_makes_the_trains_declared_moves_and_no_other
    1.27s call     tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[live]
    1.24s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.hold_wait]
    1.20s call     tests/test_patch_lifecycle.py::test_the_landing_takes_only_the_states_the_declaration_lets_land
    1.04s call     tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[running]
    1.03s call     tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[under way]
    1.03s call     tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[restart]
    0.95s call     tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out
    100 passed in 63.05s (0:01:03)

### Call 123

Command:
    grep -n "factory.py fresh\|factory.py start\|\`fresh\`" plugins/factory/skills/build/*.md | head; sed -n 163,172p plugins/factory/skills/build/SKILL.md; git diff plugins/factory/scripts/train.py scripts/sdlc.py | grep "^[-+]" | head -120; sed -n '/^STAGE_LIFECYCLE/,/^}/!d' /dev/null; sed -n 1408,1432p scripts/run_records.py
Exit: 0
Output:
        None with no train, or one that doesn't name it."""
        mine = (train or {}).get("changes", {}).get(name)
        if mine is None:
            return None
        return "landed" if mine.get("landed") else "ejected" if mine.get("ejected") else "live"


    # A change's stage (523), its intent's `stage:` line, which is the state: no function gives it. The
    # states are in the order a change goes through them, `spike` aside, which is entered from any open
    # stage and left to any (nothing records which it came from, so the table can't say `back`). `by
    # hand` is a person's, or a skill's, edit of the line. A hand-built change ships from whatever
    # stage its line says, since nothing moves that line between `plan` and `shipped`. `stays` is each
    # stage a command may run in without moving it. The guards, each read where its step is taken:
    # `starts` (a build) and `holds` by tier and stage, `patches` (a patch round), `prechecks`, `lands`
    # and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at. Where a
    # restart or an upgrade may begin is `starts_from()`. `tests/test_stage_lifecycle.py`.
    _OPEN = ("plan", "spike", "design", "build", "test", "ship")
    STAGE_LIFECYCLE = {
        "states": (*_OPEN, "shipped", "dropped"),
        "transitions": (

### Call 124

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 523 > /tmp/check523.txt 2>&1; echo "exit $?"; tail -4 /tmp/check523.txt | cut -c1-300; git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/PROCESS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_factory_seed.py
     M tests/test_patch_lifecycle.py
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py

### Call 125

Command:
    grep -n "fresh <NNN>\|start <NNN>" plugins/factory/skills/build/SKILL.md; cat > /tmp/test_fresh_probe.py <<'E'
    import sys; sys.path.insert(0,"tests")
    from test_train_lifecycle import *
    from test_train_lifecycle import _in_process
    def test_probe(tmp_path, made, capsys, as_the_person):
        root = lifecycles.copy_repo(made["begun"], tmp_path/"host")
        tree = root/".claude"/"worktrees"/NEXT
        folder = tree/".sdlc"/"work"/NEXT
        for d,t in (("ESCALATE","DECISION: ESCALATE\n\n- D9: x\n\n## Reconsider the approach\n\nSplit it.\n"),):
            (folder/"decision.md").write_text(t)
        (root/"moved.txt").write_text("x\n"); _git(root,"add","-A"); _git(root,"commit","-qm","main moves")
        before=_git(tree,"rev-parse","HEAD"); capsys.readouterr()
        code=factory.cmd_fresh(tree,"002"); out=json.loads(capsys.readouterr().out)
        s=factory._start_out(tree,"002","build")[0]
        raise SystemError([code,out["state"],out["refusals"],before!=_git(tree,"rev-parse","HEAD"),records.member_state(factory.read_train(root),NEXT), s["refusals"], factory.run_records.frontmatter((folder/"intent.md").read_text())["stage"]])
    E
    cp /tmp/test_fresh_probe.py tests/test_zz_probe.py; uv run --group dev pytest -q tests/test_zz_probe.py -k test_probe 2>&1 | grep "^E  " | cut -c1-900; rm tests/test_zz_probe.py; git status --short tests
Exit: 0
Output:
    122:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build
    219:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    E       NameError: name '_git' is not defined
     M tests/test_factory_agent.py
     M tests/test_factory_seed.py
     M tests/test_patch_lifecycle.py
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py

### Call 126

Command:
    sed -n 205,232p plugins/factory/skills/build/SKILL.md; grep -n "refus" plugins/factory/skills/build/SKILL.md | sed -n 1,12p | cut -c1-200; ls tests/test_zz* 2>&1; grep -n "523" .sdlc/work/523-lifecycle-tables/plan.md | head -3; test -f .sdlc/work/523-lifecycle-tables/decisions.md && cat .sdlc/work/523-lifecycle-tables/decisions.md
Exit: 1
Output:
    gave a `patch`, which moves
    nothing, since its rounds were gated and reviewed on
    the base they had and landing rebases and gates it again; or `refused`, with the worktree as it
    was. A conflict git can't settle is aborted and refused, naming its files: the person resolves it
    3:description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in
    63:order they choose; `/sdlc:ship`, from the change's worktree, is only for a change land refuses
    148:`.sdlc/reports/shots/`, and stops the server; a shot that fails refuses that review, so neither
    173:before the gate, and every refusal: no worktree for the change, or a stage this can't start from
    176:writes only two things: with no refusal, what the change closes, in the records ledger; and on a
    186:refusals, show them and stop.** Show each of `start`'s `warnings`, one line each. `start` also
    216:With no refusals, bring the change up to date before any agent reads it:
    231:the base they had and landing rebases and gates it again; or `refused`, with the worktree as it
    232:was. A conflict git can't settle is aborted and refused, naming its files: the person resolves it
    234:**If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not `start`'s: it is
    404:out or refused is a no. If the tool is unavailable or refused, ask the same text, answers in
    439:`write-spec` copies `runs/spec-draft.md` exactly as shown, byte for byte, and refuses, writing
    (eval):1: no matches found: tests/test_zz*
    2:id: 523
    9:# 523 — The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests · plan
    45:- `.sdlc/work/523-lifecycle-tables/checks.md` (new): `the docs name each table` (R20).

### Call 127

Command:
    uv run --group dev pytest -q --durations=15 tests/test_patch_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_stage_lifecycle.py
Exit: 0
Output:
    ........................................................................ [ 72%]
    ............................                                             [100%]
    ============================= slowest 15 durations =============================
    6.67s call     tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other
    5.20s call     tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    4.10s call     tests/test_deploy_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    3.41s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.release_state]
    1.85s call     tests/test_patch_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    1.54s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_start]
    1.52s call     tests/test_deploy_lifecycle.py::test_a_close_goes_ahead_only_in_the_states_the_table_lets_it
    1.41s call     tests/test_patch_lifecycle.py::test_the_landing_takes_only_the_states_the_declaration_lets_land
    1.34s call     tests/test_train_lifecycle.py::test_each_command_makes_the_trains_declared_moves_and_no_other
    1.34s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.hold_wait]
    1.25s call     tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[live]
    1.16s call     tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[restart]
    1.10s call     tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[running]
    1.09s call     tests/test_train_lifecycle.py::test_every_reader_of_the_trains_state_says_what_its_cell_does[under way]
    1.08s call     tests/test_stage_lifecycle.py::test_no_guard_holds_a_stage_list_of_its_own
    100 passed in 66.26s (0:01:06)

### Call 128

Command:
    uv run --group dev pytest -q tests/test_lifecycles.py tests/test_feature_map.py tests/test_modules.py tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 55%]
    ........................................................................ [ 64%]
    ........................................................................ [ 74%]
    ........................................................................ [ 83%]
    ........................................................................ [ 92%]
    .........................................................                [100%]
    777 passed in 31.94s

### Call 129

Command:
    uv run --quiet --script scripts/sdlc.py accept 523
Exit: 0
Output:
    {
      "change": "523-lifecycle-tables",
      "checks": [
        {
          "name": "the docs name each table",
          "command": "grep -q '^### The lifecycle tables$' docs/CONTRIBUTING.md && ! grep -q \"patch round's states\" docs/CONTRIBUTING.md && grep -q STAGE_LIFECYCLE docs/CONTRIBUTING.md && grep -q PATCH_LIFECYCLE docs/CONTRIBUTING.md && grep -
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "0557a75b6687f7fb65dfc21527896a3eeefcc221",
      "problems": [],
      "warnings": []
    }

### Call 130

Command:
    ! git grep -n "patch round's states" -- docs AGENTS.md README.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 131

Command:
    git grep -n "_LIFECYCLE" -- docs AGENTS.md README.md plugins/factory/README.md
Exit: 0
Output:
    AGENTS.md:94:and `plan.md`. `run_records.py`'s `STAGE_LIFECYCLE` declares the stages in order, what moves a
    AGENTS.md:97:and the tables for a patch round (`PATCH_LIFECYCLE`), a train (`TRAIN_LIFECYCLE`, and
    AGENTS.md:98:`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are the one place a
    AGENTS.md:180:by `DEPLOY_LIFECYCLE`'s `closes`).
    AGENTS.md:385:which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`.
    docs/CONTRIBUTING.md:228:| `STAGE_LIFECYCLE` | a change's, on its `stage:` line | the line itself | `tests/test_stage_lifecycle.py` |
    docs/CONTRIBUTING.md:229:| `PATCH_LIFECYCLE` | a patch round's | `patch_state()`, `patch_reading()` | `tests/test_patch_lifecycle.py` |
    docs/CONTRIBUTING.md:230:| `TRAIN_LIFECYCLE` | the landing train's | `train_state()` | `tests/test_train_lifecycle.py` |
    docs/CONTRIBUTING.md:231:| `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |
    docs/CONTRIBUTING.md:232:| `DEPLOY_LIFECYCLE` | a landed change's deploy's | `deploy_state()` | `tests/test_deploy_lifecycle.py` |
    docs/CONTRIBUTING.md:254:A new table is found by its `_LIFECYCLE` name. `tests/lifecycles.py` holds what its test file
    docs/PROCESS.md:113:### A change's stages: `STAGE_LIFECYCLE`
    docs/PROCESS.md:154:### A patch round: `PATCH_LIFECYCLE`
    docs/PROCESS.md:172:### The landing train: `TRAIN_LIFECYCLE`
    docs/PROCESS.md:189:### A change in the train: `MEMBER_LIFECYCLE`
    docs/PROCESS.md:209:### A landed change's deploy: `DEPLOY_LIFECYCLE`
    plugins/factory/README.md:769:| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in; like every `stage`, it makes only a move `STAGE_LIFECYCLE` declares, never one back from `
    plugins/factory/README.md:1703:`factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    plugins/factory/README.md:1704:`run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    plugins/factory/README.md:1705:`MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and

### Call 132

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 523
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (6)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/523-lifecycle-tables/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

