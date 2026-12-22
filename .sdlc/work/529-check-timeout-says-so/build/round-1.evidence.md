# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc98f45d-8976-418b-b802-6f8235e204b2
Task: build

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git status --short; git log --oneline -3; ls -R .sdlc/work/529-check-timeout-says-so; cat .sdlc/work/529-check-timeout-says-so/*.md
Exit: 0
Output:
    - **Adding the key to the landing's `commands` signal.** That signal covers what a close runs. This
      key is read only once it is on the base, and is bounded.

    ## Verification

    Run by the gate, or with no person present:

    - `./check.sh` exits 0.
    - `uv run --group dev pytest -q tests/test_acceptance.py tests/test_config_resolution.py tests/test_modules.py tests/test_land.py tests/test_train.py tests/test_autopilot.py -n auto --dist worksteal`
      passes.
    - `uv run --quiet --script scripts/sdlc.py drift` reports nothing, after `sdlc.py record` from the
      change's checkout.
    - `sdlc.py accept <NNN>` passes this change's two `checks.md` sections, each a grep for a short
      token in the files R17 and R18 name.

    The person's, and no requirement's check:

    - In a scratch repo with `timeout = 400` committed on the base, a check of `sleep 310` passes. The
      suite proves this with short sleeps and a recorded limit, never a five-minute wait.
    - The skills' cases for `ship`, if ship's preflight puts them in scope. They are paid.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git grep -n -i "timeout\|timed out" -- plugins/factory/scripts scripts plugins/factory/README.md docs | cut -c1-220 | head -200
Exit: 0
Output:
    scripts/retro.py:5429:                why = "timed out"
    scripts/retro.py:5929:HOST_FETCH_TIMEOUT = 60  # seconds, for each host's one `git fetch`
    scripts/retro.py:6009:    refusal or a timeout is `unreachable`; anything raised is `failed`, never raised."""
    scripts/retro.py:6024:                timeout=HOST_FETCH_TIMEOUT,
    scripts/retro.py:6027:    except subprocess.TimeoutExpired:
    scripts/retro.py:6462:HARNESS_TIMEOUT = 30  # seconds, for `--version`, `--help` and `plugin list`, each
    scripts/retro.py:6463:HARNESS_PROBE_TIMEOUT = 120  # seconds, for the one paid `claude -p`
    scripts/retro.py:6515:def _claude_text(claude: str, args: list[str], cwd: Path, timeout: int) -> tuple[str | None, str]:
    scripts/retro.py:6522:            env=sdlc.host_env(), timeout=timeout,
    scripts/retro.py:6524:    except subprocess.TimeoutExpired:
    scripts/retro.py:6525:        return None, f"claude {said} timed out after {timeout}s"
    scripts/retro.py:6586:            HARNESS_PROBE_TIMEOUT,
    scripts/retro.py:6631:    version_text, said = _claude_text(claude, ["--version"], home, HARNESS_TIMEOUT)
    scripts/retro.py:6635:    help_text, said = _claude_text(claude, ["--help"], home, HARNESS_TIMEOUT)
    scripts/run_records.py:223:AGENT_TIMEOUT = 3 * 3600
    scripts/run_records.py:616:    `role`, `round`, `since` and `deadline`, the agent's own timeout past `since`, as stamps. None
    scripts/run_records.py:626:    deadline = datetime.fromtimestamp(since.timestamp() + AGENT_TIMEOUT, UTC)
    scripts/run_records.py:758:    `plan.md` now: a builder session started less than `AGENT_TIMEOUT` ago (no session outlives
    scripts/run_records.py:764:        if time.time() - started >= AGENT_TIMEOUT:
    scripts/run_records.py:793:    round P, written less than `AGENT_TIMEOUT` ago (the builder is resumed, so its session file is

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git grep -n "CHECK_TIMEOUT\|def acceptance\|acceptance(\|INT_KEYS\|INT_MIN\|_checks_report\|def _config_at\|_config_at(\|def cmd_accept\|def cmd_checks\|checks_problem" -- scripts tests plugins | cut -c1-200; git grep -n "_accept_state\|_accept_attempt\|_write_accept\|_checks_now\|checks_clearance\|land_verdict\|RUN_EJECTS\|_run_plan\|SDLC_TIMEOUT\|read_gate_file\|read_gate_attempts\|acceptance checks" -- plugins scripts tests | cut -c1-190
Exit: 0
Output:
    scripts/sdlc.py:665:    warnings for the rest: `load_config()`'s reading, and `_config_at()`'s."""
    scripts/sdlc.py:693:            elif key in INT_KEYS:
    scripts/sdlc.py:694:                least = INT_MIN.get(key, 0)
    scripts/sdlc.py:716:def _config_at(home: Path, ref: str) -> dict | None:
    scripts/sdlc.py:1914:CHECK_TIMEOUT = 300  # seconds for one check; a hung one fails rather than holds ship
    scripts/sdlc.py:1926:def acceptance(folder: Path) -> dict:
    scripts/sdlc.py:2655:        for detail in acceptance(folder)["problems"]:
    scripts/sdlc.py:3805:def cmd_checks(root: Path, ident: str) -> int:
    scripts/sdlc.py:3811:    found = _checks_report(path)
    scripts/sdlc.py:3825:def _checks_report(path: Path) -> dict:
    scripts/sdlc.py:3827:    return {"change": path.name, **acceptance(path)}
    scripts/sdlc.py:3904:def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
    scripts/sdlc.py:3906:    which pass. A check passes when it exits 0 within CHECK_TIMEOUT and leaves the working tree as
    scripts/sdlc.py:3915:    found = acceptance(path)
    scripts/sdlc.py:3950:            stdout, stderr = _communicate_whole(proc, CHECK_TIMEOUT)
    scripts/sdlc.py:3954:            output = f"{text(e.stdout)}{text(e.stderr)}\ntimed out after {CHECK_TIMEOUT}s"
    scripts/sdlc.py:5082:    cfg = _config_at(home, f"refs/heads/{trunk}")
    scripts/sdlc.py:5649:    (`_config_at()`), so a change can't add, drop or reword its own (313 R4), and the `commit`
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; wc -l scripts/*.py plugins/factory/scripts/*.py tests/*.py; cat templates/checks.md; git grep -n "300 s\|300s\|five minutes\|5 minutes" -- docs plugins skills templates defaults guide README.md
Exit: 0
Output:
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## <What the check proves, as its name>

    <Why only a revert could fail it, in a sentence.>

    ```sh
    <the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    ```
    docs/REFERENCE.md:1037:<step> for 25 minutes: /sdlc-factory:build NNN`, how long it has sat (in hours past the hour,
    docs/REFERENCE.md:1127:land it`), a stall (`Stalled at arbitrate for 25 minutes`), a Ready built by hand (`Ready · ship
    docs/REFERENCE.md:1395:check holding one `sh` block, which passes when it exits 0 within 300 seconds and leaves the
    docs/RETRO-SCORECARD.md:104:  ready but not landed. *Baseline:* changes 139–148 showed 43.5 minutes of `elapsed` against a
    plugins/factory/README.md:411:  after 5 minutes (below). A gate run by hand (`sdlc.py gate`) takes a gate's weight from the same
    plugins/factory/README.md:485:  is held as any other. A command whose slot doesn't come free in 5 minutes never runs: it
    plugins/factory/README.md:492:  defaults) are raised by those 5 minutes, so a command never has less time to run. A call's own
    plugins/factory/README.md:496:  raises the call's `timeout` by those 5 minutes, capped at the raised `BASH_MAX_TIMEOUT_MS`,

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; cat <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-529-check-timeout-says-so/bc98f45d-8976-418b-b802-6f8235e204b2/tool-results/bub5rr2ii.txt | tail -n +27
Exit: 0
Output:
    scripts/sdlc.py:11712:        "checks": _checks_report(path),
    tests/test_acceptance.py:98:    return sdlc.acceptance(repo / ".sdlc" / "work" / NAME)
    tests/test_acceptance.py:162:def test_checks_problem(repo: Path, text: str, why: str) -> None:
    tests/test_acceptance.py:214:    monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 1)
    tests/test_acceptance.py:223:    """458: a check past `CHECK_TIMEOUT` has its whole process group ended, the grandchild its
    tests/test_acceptance.py:225:    monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 1)
    tests/test_acceptance.py:283:    monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 1)
    tests/test_acceptance.py:291:    monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 2)
    tests/test_board.py:4329:def test_the_tracks_and_chip_say_arbitrate_and_acceptance() -> None:
    plugins/factory/README.md:123:  `/sdlc:ship` reviews it as it would any change, with its own gate and acceptance checks, its
    plugins/factory/README.md:209:  your yes the skill runs the acceptance checks not already passed on the build as it stands (the
    plugins/factory/README.md:213:  yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
    plugins/factory/README.md:275:  landing review kept, a carried fix, a running or a stopped patch round), acceptance checks not already
    plugins/factory/README.md:287:  it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
    plugins/factory/README.md:685:  shows each change's steps as `person`, under `Person's steps` right after its acceptance checks,
    plugins/factory/README.md:768:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its accep
    plugins/factory/README.md:1132:  build/land-accept.md          the acceptance checks a landing ran, in a gate record's shape;
    plugins/factory/README.md:1638:its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    ...
    </persisted-output>

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 330,535p scripts/sdlc.py; echo -------; sed -n 600,760p scripts/sdlc.py
Exit: 0
Output:
        cfg["git"]["base"], cfg["git"]["base_source"] = _resolve_trunk(root, cfg["git"]["base"])
        if cfg["git"]["push"] is None:
            cfg["git"]["push"] = list(PUSH_POINTS) if cfg["archive"]["target"] == "github" else []
        cfg["release"]["units"] = _resolve_units(cfg)
        return cfg


    def _resolve_trunk(root: Path, given: str | None) -> tuple[str | None, str]:
        """The base branch and where it came from: `git.base` as set (`config`); else `main` when the
        repo has one, else the local branch `origin/HEAD` names (`detected`); else (None, `unset`).
        Never the checkout's current branch or `init.defaultBranch`, which describe one machine, and
        never GitHub's default branch, which would be a network call from core. A detected branch is
        cached per checkout, since `load_config` runs many times in one command; `unset` never is, as
        the branch can still be made."""
        if given:
            return given, "config"
        key = root.resolve()
        if key in _TRUNKS:
            return _TRUNKS[key], "detected"
        if _git(root, "rev-parse", "--verify", "-q", f"refs/heads/{DEFAULT_TRUNK}") is not None:

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 1880,2015p scripts/sdlc.py; echo -------; sed -n 3795,4010p scripts/sdlc.py; echo ------; sed -n 5060,5100p scripts/sdlc.py
Exit: 0
Output:
            return _refused(refusal)
        cfg = _config_at(home, f"refs/heads/{trunk}")
        if cfg is None:
            return _refused(f"the base branch's {HOST_DIR}/config.toml doesn't parse")
        command = cfg["commands"]["check"]
        if not isinstance(command, str) or not command.strip():
            return _refused(f"the base branch's {HOST_DIR}/config.toml has no [commands] check")
        folder = _one_change(root, ident)
        if folder is None:
            return 1
        if (folder / "runs").is_dir() and _stage(folder) != "test":
            return _refused(f"{folder.name} is a factory run: its gate is `factory.py gate`")
        checkout = checkout_of(folder)
        branch = _git(checkout, "rev-parse", "--abbrev-ref", "HEAD")
        if branch != folder.name:
            return _refused(
                f"{_shown(checkout, home)} is on {branch or '?'!r}, not {folder.name}: the record "
                "must judge the change's own branch"
            )
        # Never appended to a record no script wrote (199): its forged attempts would be vouched too.

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; cat tests/test_acceptance.py
Exit: 0
Output:
        A file with no such check has none."""
        _git(repo, "checkout", "-q", "-b", NAME)
        _write(repo, _checks(_check("Plain", "true"), _check("Unchanged", MERGE_BASE_CHECK),
                             _check("Hyphenated", "echo no-merge-base-here")))  # fmt: skip
        found = _read(repo)
        assert found["problems"] == [] and len(found["warnings"]) == 1, found
        warning = found["warnings"][0]
        assert warning.startswith("checks.md: ## Unchanged: "), warning
        assert "git merge-base" in warning and '"$SDLC_BASE"' in warning, warning
        assert "stack" in warning, warning
        code, out = _cmd(capsys, sdlc.cmd_checks, repo)
        assert code == 0 and out["warnings"] == [warning], out
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 0 and out["passed"] and out["warnings"] == [warning], out
        assert [c["name"] for c in out["checks"]] == ["Plain", "Unchanged", "Hyphenated"]
        assert [p for p in sdlc.analyze(repo)["problems"] if p["kind"] == "checks"] == []
        sdlc.cmd_preflight(repo, "001")
        assert json.loads(capsys.readouterr().out)["checks"]["warnings"] == [warning]
        _write(repo, _checks(_check("Plain", "true")))
        assert _read(repo)["warnings"] == []

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; tail -n +38 <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-529-check-timeout-says-so/bc98f45d-8976-418b-b802-6f8235e204b2/tool-results/bhuoi79c6.txt | grep -v "^tests/test_factory_gate\|^plugins/factory/README" | head -150
Exit: 0
Output:
    tests/test_autopilot.py:2662:> The change's acceptance checks.
    tests/test_autopilot.py:2677:    check its `gate` runs, and the acceptance checks its `accept` runs through `sdlc.py`, never
    tests/test_autopilot.py:3655:    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    tests/test_autopilot.py:4096:    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    tests/test_autopilot.py:4134:    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    tests/test_autopilot.py:4247:    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    tests/test_board.py:3118:    # 145 R26: the acceptance checks rerun after the commit, a position of their own.
    tests/test_factory_agent.py:2566:            _verdicts(root, capsys), _run(capsys, factory.landing.cmd_land_verdicts, root, "008"),
    tests/test_factory_depth.py:285:    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    tests/test_factory_depth.py:396:    "an arbiter weighs each round's findings, the approver decides, its acceptance checks run "
    tests/test_factory_depth.py:468:        "the approver decides again, its acceptance checks run before stage: test when every "
    tests/test_factory_depth.py:486:        "findings, the approver decides, its acceptance checks run before stage: test when "
    tests/test_factory_edits.py:175:    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    tests/test_factory_edits.py:180:    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    tests/test_factory_loop.py:399:    assert factory._write_accept(root, folder, "HELD", "Held: x", build, [])[1] is None
    tests/test_feature_map.py:162:VOCABULARY = ("gate", "slow gate", "approval", "WAIT", "acceptance checks", "vet", "arbiter",
    tests/test_feature_map.py:196:    (r"\b(the|its|a change's|the change's|own) checks\b", "acceptance checks, or acceptance"),
    tests/test_hand_gate.py:1113:    assert factory.read_gate_file(record)["attempts"][-1]["build"] == build, "well formed"
    tests/test_land.py:538:    code, out = _run(capsys, factory.landing.cmd_land_verdicts, second, "002")
    tests/test_land.py:582:    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")

### Call 10

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 10770,11290p plugins/factory/scripts/factory.py
Exit: 0
Output:
        build: str,
        lines: list[str],
        by: str | None = None,
    ) -> tuple[int, str | None]:
        """Add an attempt to `build/land-accept.md`, vouched before it is written: `ACCEPT: <head>`
        first, the latest, the attempts before it as they were, then `## Attempt <n>` with its `mark`
        line (`Verdict: PASS`, `Verdict: FAIL`, or a held attempt's `Held: <why>`, which no reader
        takes for a verdict), its `Build:`, `by` (`PRECHECK_BY`, `TRAIN_BY` or `AUTOPILOT_BY`) when
        given, and `lines`. The attempt's number, or why nothing was written."""
        path = accept_path(folder)
        attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        by_line = f"{by}\n" if by else ""
        section = f"## Attempt {attempt}\n\n{mark}\nBuild: {build}\n{by_line}\n" + (
            "".join(lines) or "- no checks\n"
        )
        earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
        path.parent.mkdir(parents=True, exist_ok=True)
        text = f"ACCEPT: {head}\n{earlier}\n{section}"
        try:

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 11290,11330p plugins/factory/scripts/factory.py; grep -n "def read_gate_file" -A75 plugins/factory/scripts/factory.py; sed -n 330,420p scripts/run_records.py; sed -n 2890,3010p scripts/run_records.py
Exit: 0
Output:
    def _through_links(text: str, main: Path) -> str:
        """`text` with each absolute path that resolves under the main checkout `main` written as
        `CLONE_MARK` and its place there (305): a path through a symlink, which git never names,
        reads as the checkout it reaches, a trailing `/` kept. Only its leading part is resolved, the
        shortest that reaches the checkout or a place under it, past which no `..` is written, and the
        rest is kept as written, so a link inside the checkout that points out of it (`.venv/bin/
        python`) reads as a direct citation of it does (318). One that resolves elsewhere, or can't be
        resolved, is left."""
        try:
            home = main.resolve()
        except (OSError, RuntimeError):
            return text

        def mark(m: re.Match) -> str:
            parts = Path(m[0]).parts
            for i in range(1, len(parts) + 1):
                if ".." in parts[i:]:
                    continue

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 620,720p plugins/factory/scripts/landing.py; echo ------; sed -n 2185,2440p plugins/factory/scripts/landing.py; echo -----; sed -n 3585,3755p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def kept_at_landing(folder: Path) -> dict | None:
        """What the newest landing round with a reply kept (311 R1), for a patch round to build (456
        R9): `{round, lines}`, each line `<role>: <change>` as the reviewer asked it
        (`read_verified()`). None when that round kept nothing, or its `verified.md` is missing or
        doesn't read (the mend's business). An empty round a stack opened is passed over."""
        found = [p for p in (folder / "reviews").glob("land-*") if p.is_dir() and p.name[5:].isdigit()]
        for path in sorted(found, key=lambda p: int(p.name[5:]), reverse=True):
            roles = sorted(p.stem for p in path.glob("*.md") if p.name != factory.run_records.VERIFIED)
            if not roles:
                continue
            k = int(path.name[5:])
            reviews = land_reviews(path, roles)
            verified, wrong = factory.read_verified(path / factory.run_records.VERIFIED, k, reviews)
            if wrong or not verified or not verified["kept"]:
                return None
            lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
            return {"round": k, "lines": lines}
        return None

### Call 13

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 480,530p plugins/factory/scripts/train.py; echo -----; sed -n 660,960p plugins/factory/scripts/train.py; echo; echo -----; sed -n 1500,1720p plugins/factory/scripts/train.py; echo ------; sed -n 1860,2080p plugins/factory/scripts/train.py
Exit: 0
Output:
        # a change by that round's replies (`_fresh_round()` opens a new one).
        before, approved = {}, {}
        for r in picked:
            tree = Path(r["worktree"])
            folder = tree / factory.work_rel(tree) / r["change"]
            before[r["change"]] = factory.land_round(folder)
            # What the person's yes covered of its acceptance checks (185 R1): the file's hash, and
            # each check as the parser that runs them reads it. Where preflight can't be read, this
            # records `checks: []` beside the hash, which is safe: every check then counts as changed.
            sha = factory.landing.checks_sha(folder)
            # And the findings its question listed (479 R7): only those does `land --by person` tick.
            saw = [f["id"] for f in factory.landing.open_findings(factory.read_ledger(folder))]
            approved[r["change"]] = {
                "checks_sha": sha,
                "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
                "findings": saw,
            }
        state = {
    ...
    </persisted-output>

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -n "accept\|_checks_now" plugins/factory/scripts/autopilot.py; grep -n "\"checks\"\|'checks'\|land-checks\|checks_now" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:875:            for k in c["checks"]
    plugins/factory/scripts/landing.py:1206:    "assumed", "settled", "resolved", "unbuilt", "unreviewed", "auto_off", "undone", "checks",
    plugins/factory/scripts/landing.py:1668:    if n := sum(not c["passed"] for c in parts["checks"]):
    plugins/factory/scripts/landing.py:1669:        add("checks", f"acceptance checks to run: {n}")
    plugins/factory/scripts/landing.py:1672:    add("checks", *(c["warning"] for c in parts["checks"] if c.get("warning")))
    plugins/factory/scripts/landing.py:1784:    checked = [c for c in batch if c["checks"]]
    plugins/factory/scripts/landing.py:1785:    if checked and all(k.get("passed") for c in checked for k in c["checks"]):
    plugins/factory/scripts/landing.py:2197:def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
    plugins/factory/scripts/landing.py:2203:    part = pre.get("checks") or {}
    plugins/factory/scripts/landing.py:2206:    return [{"name": c["name"], "command": c["command"]} for c in part.get("checks") or []], None
    plugins/factory/scripts/landing.py:2249:    approved = mine.get("checks") or []
    plugins/factory/scripts/landing.py:2258:    current, problem = _checks_now(folder, tree)
    plugins/factory/scripts/landing.py:2274:        return {**out, "step": "checks", "why": f"{CHANGED}: the approver judges what changed"}
    plugins/factory/scripts/landing.py:2325:    checks, unread = _checks_now(folder, root)
    plugins/factory/scripts/landing.py:2359:    row = {"cause": "checks", "since": since, "until": factory._utc_now()}
    plugins/factory/scripts/landing.py:2709:    checks = (pre.get("checks") or {}).get("checks")
    plugins/factory/scripts/train.py:513:            "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
    plugins/factory/scripts/train.py:1487:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    plugins/factory/scripts/train.py:1504:    "checks": (("agent", "{change}", "--task", "land-checks"),),
    plugins/factory/scripts/train.py:1656:        said, now = reading.get("checks") or {}, _clearance_now(main, reading)

### Call 15

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 735,960p plugins/factory/scripts/train.py
Exit: 0
Output:
            factory.risk_paths(paths, factory._sensitive(tree, base))
        )


    def _train_build(main: Path, state: dict, trees: dict[str, Path]) -> dict | None:
        """The build's step, after the tip's gate is green or none is due (185 R13, R14): None when
        the base branch names no `[commands] build`, no live change calls for it (`build_due()`), or a
        PASS sits on a commit that has the tip's stacked commit as an ancestor, which covers every
        change stacked under it, as a gate's PASS does, or an earlier landing's green build is reused
        for it (`_reusable_build()`, 427), noted in the state's `reused` for the reading; `build` at
        the tip when no attempt sits on its stacked commit; `stop` when the last one there is red.
        Never bisected: a slow build that needs what no change caused is the person's to read."""
        base = state["base"]
        live = train_live(state)
        if factory._base_command(main, base, "build") is None:
            return None
        if not any(build_due(trees[name], base) for name in live):
            return None
        if forged := _read_builds(main, state, trees):
            return {"next": "stop", "reason": _forged_reason(forged)}

### Call 16

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 1480,1715p plugins/factory/scripts/train.py
Exit: 0
Output:
            groups.append([
                ([part.format(**fill, role=role) for part in template], cwd) for role in each
            ])  # fmt: skip
        return groups, None


    def _clearance_now(main: Path, reading: dict) -> dict:
        """`checks_clearance()` for the change a reading names, from the train's state and its
        `checks.md` as they are now; not clear when no live train names it."""
        state, name = factory.read_train(main), reading.get("change")
        if state is None or name not in train_live(state) or not reading.get("worktree"):
            return {"clear": False, "why": f"no train under way names {name}"}
        tree = Path(reading["worktree"])
        return factory.landing.checks_clearance(
            tree, tree / factory.work_rel(tree) / name, state["changes"][name]
        )


    def deploy_said(deploy: dict) -> str:
        """How a close's deploy that isn't done ended, from its own fields, as `sdlc.py`'s

### Call 17

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 1840,2080p plugins/factory/scripts/train.py
Exit: 0
Output:
        return True


    def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:
        """A rebase that conflicts, left for an agent: exactly one of `--onto` and `--continue`.
        `--onto <commit>` in a train is the train's stack: the change's own commits (from `on`, where
        the train found them) rebased onto `onto`, the commit of the change before it or the base's
        tip, its dirty records amended in first, a landing round opened when it moves: `current`
        (already there), `stacked`, or `conflict`, for `agent --task train-resolve`. On a conflict it
        keeps each path's stage ids in the train's state (`_conflict_stages()`) before any agent runs,
        and replays the resolution the change's pre-train commit kept for the same sides
        (`_replay()`), when it can, so the train skips the resolver (289 R3, R6). Outside a train
        `--onto` takes only the base branch, by name or by its tip: the change's own commits, from
        their merge base with it, rebased onto it, with no train state and no landing round: `current`,
        `stacked` or `conflict`. Either way `.sdlc/last-id` settles itself (`_rebase_settling()`).
        `--continue` refuses when no rebase is under way, since `REBASE_HEAD` outlives one. It checks
        no conflict marker is left in the conflicted files, that a file the resolution deleted (staged
        or not) is one side of a modify/delete (`factory.deleted_sides()`, which reads one whose
        deletion is already staged from the commits), that nothing in the worktree changed outside
        them, the files a modify/delete's deleting commit added or changed (`carried` when their text

### Call 18

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 1060,1085p plugins/factory/scripts/autopilot.py; sed -n 1495,1560p plugins/factory/scripts/autopilot.py; sed -n 9995,10035p plugins/factory/scripts/factory.py; sed -n 845,900p plugins/factory/scripts/landing.py; cat plugins/factory/prompts/*land-checks* 2>/dev/null; ls plugins/factory/prompts | head -80; cat tests/prompts/land-checks.txt
Exit: 0
Output:
    arbitrate.md
    autopilot.md
    build.md
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-review.md
    mend.md
    orienting.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. The person approved this change's acceptance checks word for word when they said yes to its landing, and its `checks.md` has changed since. A train runs a change's acceptance ch

### Call 19

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 1560,1680p plugins/factory/scripts/autopilot.py; sed -n 840,875p plugins/factory/scripts/autopilot.py; grep -n "def _run_end" -A75 plugins/factory/scripts/train.py; grep -n "def ejecting" -B3 -A25 plugins/factory/scripts/train.py
Exit: 0
Output:
    681-    live = train_live(state)
    682-    if not live:
    683-        return done("done")
    684-    if state["moves"] > cfg["land"]["moves"]:
    685-        return stopping(
    686-            f"{base} moved {state['moves']} times while the train landed, past [land] moves = "
    687-            f"{cfg['land']['moves']}: run /sdlc-factory:land again"
    688-        )
    689-    # 1. Every change committed, in order, each in its worktree.
    690-    for name in live:
    691-        mine, tree = state["changes"][name], trees.get(name)
    692-        if tree is None:
    693-            return stopping(f"{name}'s worktree is gone: close or drop it by hand")
    694-        mine["worktree"] = str(tree)
    695-        folder = tree / factory.work_rel(tree) / name
    696-        if mine.get("failed"):
    697-            # A refusal whose worktree changed since is retried at its step (400 R8): the step's
    698-            # own checks re-check its cause. With nothing changed, or no print to compare (R11),
    699-            # it is the person's to leave out.
    700-            now = _worktree_print(tree, folder) if mine.get("failed_print") else None

### Call 20

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; ls skills skills/ship plugins/factory/skills/*; grep -n -i "accept\|checks" skills/ship/*.md plugins/factory/skills/land/*.md plugins/factory/skills/build/*.md plugins/factory/skills/autopilot/*.md | cut -c1-600
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:368:excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    plugins/factory/skills/land/SKILL.md:386:  `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
    plugins/factory/skills/land/SKILL.md:387:  checks the yes covered or both the list and the approver cleared.
    plugins/factory/skills/build/answers.md:77:  with the answer, and the next review checks the new requirement with the rest. A refusal from
    plugins/factory/skills/build/SKILL.md:82:**Under the factory, the plan is accepted by approving this run.** The builder writes `plan.md` and
    plugins/factory/skills/build/SKILL.md:274:"review checks it", or what the process doc's *Checks only a person runs* lists): that check
    plugins/factory/skills/build/SKILL.md:309:as it ran it, which the script checks against what the session ran), or the change stops: the
    plugins/factory/skills/build/SKILL.md:310:behaviour check runs the spec's end-to-end path, and reads `checks.md`
    plugins/factory/skills/build/SKILL.md:325:> `⚠ No gate configured: nothing checks a build before its reviewers read it.`
    plugins/factory/skills/build/SKILL.md:338:> approver decides, its acceptance checks run before stage: test when every command is on the
    plugins/factory/skills/build/SKILL.md:628:     `checks.md` with no attempt recorded on the build as it stands. Clear its acceptance checks
    plugins/factory/skills/build/SKILL.md:635:     Its acceptance checks can take minutes, so run it with `run_in_background`, and read its
    plugins/factory/skills/build/SKILL.md:636:     JSON when it exits. It runs them through `sdlc.py accept` only when every command is on the script's
    plugins/factory/skills/build/SKILL.md:637:     read-only list, recording `verdict` `PASS` or `FAIL` in `build/land-accept.md`; otherwise it
    plugins/factory/skills/build/SKILL.md:640:     for the change, reported; it stays at `stage: build`. Never run `factory.py accept` here: it
    plugins/factory/skills/build/SKILL.md:681:     (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
    plugins/factory/skills/build/SKILL.md:693:how many changes the arbiter kept and dropped, the decision and its first reason, its acceptance
    plugins/factory/skills/build/SKILL.md:694:checks as `precheck` left them (passed, failed, or held and why, or that it has none), the decisions
    plugins/factory/skills/autopilot/SKILL.md:31:goes to a fresh agent session with no Write, whose reply the script files and checks: the planner
    plugins/factory/skills/autopilot/SKILL.md:40:to Tier 2, never runs the skills' cases or an acceptance check the read-only list refuses, and it

### Call 21

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git grep -n -i "checks.md\|sdlc.py accept\|sdlc.py checks\|land-accept" -- docs README.md plugins/factory/README.md guide defaults .sdlc/*.md plugins/factory/agents agents skills | cut -c1-420
Exit: 0
Output:
    plugins/factory/agents/reviewer-behaviour.md:3:description: Runs one change the way a person would check it worked — the end-to-end path its spec describes, on a build the script's gate already passed — and returns a VERDICT with what ran,
    plugins/factory/agents/reviewer-behaviour.md:67:## checks.md: read, never run
    plugins/factory/agents/reviewer-behaviour.md:69:The change's acceptance checks in `.sdlc/work/NNN-slug/checks.md` are commands an agent may have
    plugins/factory/agents/reviewer-behaviour.md:70:written. The landing runs them (`factory.py accept` at `/sdlc-factory:land`, `sdlc.py accept` at
    plugins/factory/agents/reviewer-behaviour.md:130:Then `## Notes`: each check in `checks.md` and what you expect of it, and anything you couldn't
    plugins/factory/agents/reviewer-code.md:68:   only a revert could fail it and the change's `checks.md` holds the check that proves it: then
    plugins/factory/agents/reviewer-code.md:70:   `checks.md` section yourself**: an agent may have written it, and the landing runs it
    plugins/factory/agents/reviewer-code.md:108:with no code, or with neither a test that would fail without it nor a `checks.md` check that
    plugins/factory/agents/reviewer-test.md:65:  `checks.md` instead of a test in the suite, a CHANGE even when the spec's requirement names
    plugins/factory/agents/reviewer-test.md:68:  `/sdlc-factory:land`, `sdlc.py accept` at `/sdlc:ship` for a change shipped by hand) after a
    plugins/factory/agents/reviewer-test.md:152:`checks.md` and what you expect of it, and the test command you ran with its count.
    plugins/factory/agents/spec-writer.md:48:  the factory runs with no person present: a test, a command, a `checks.md` section, or a file
    plugins/factory/agents/spec-writer.md:50:  retired, a sentence added) names a `checks.md` section as its check, never a new test in the
    skills/ship/SKILL.md:147:**Then the change's own acceptance checks,** the `## ` sections of its `checks.md`: proof that
    skills/ship/SKILL.md:153:command, as listed, with each line of the part's `warnings` naming it, and only then run `sdlc.py accept <NNN> --shipping`, the same way. It has no rule here on
    skills/ship/SKILL.md:158:`checks.md` itself, which the `checks` part reports, stops here too.
    skills/ship/SKILL.md:197:   Outcome), name its code and its test, with the line whose removal fails it, or its `checks.md`
    skills/ship/behaviour.md:11:Leave out every command in the change's `checks.md`: Step 1 ran those as the acceptance checks, so
    skills/spec/SKILL.md:99:  names a check that runs with no person present (a test, a command, a `checks.md` section),
    skills/spec/SKILL.md:100:  and one only a deliberate revert could break names a `checks.md` section, never a suite test

### Call 22

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 1385,1415p docs/REFERENCE.md; grep -n "^\[\|cases\]\|scope = \|idle_minutes\|stop_allowance\|land_deploy_handover" docs/REFERENCE.md | head -60; echo; sed -n 120,170p skills/ship/SKILL.md; sed -n 460,480p skills/ship/SKILL.md; echo ------; cat plugins/factory/skills/land/resume.md; echo -----; sed -n 215,240p plugins/factory/skills/land/SKILL.md; sed -n 325,345p plugins/factory/skills/land/SKILL.md; sed -n 360,392p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    Then each hold the landing released, from the loop's `released`, naming the change: each open
    change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
    item's `instructions` names a line, show its `id` and `words` with the released change before
    saying it may start. A `released_problem` is said
    as it is worded.

    ## Out of scope

    - A change built by hand: `/sdlc:ship` and `/sdlc:close`.
    - Running a check or a case from this skill's own rules, or by `sdlc.py` directly: only through
      `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
      checks the yes covered or both the list and the approver cleared.
    - Wording a disposition, a confirmation or `How to recover:` the approver didn't propose: a change
      that needs another goes to `/sdlc:ship`.
    - `--force`, a merge that isn't a fast-forward, a stash, or resolving a conflict any way but by
      the train's landing agent, reviewed again.
    - A step the train's reading didn't name, a step the loop is taking, or a second train or

### Call 23

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 625,642p plugins/factory/skills/build/SKILL.md; sed -n 688,700p plugins/factory/skills/build/SKILL.md; for r in 205,220 270,295 765,770 1128,1136 ; do echo "== $r"; sed -n ${r}p plugins/factory/README.md; done; grep -n "READS_CONFIG" -A40 tests/test_skills.py | head -80; git grep -n "templates/checks.md\|checks\.md" -- tests/test_prompts.py tests/test_factory_docs.py tests/test_skills.py tests/test_defaults.py tests/test_playbook.py | head -30; sed -n 105,140p plugins/factory/agents/builder.md
Exit: 0
Output:
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## <What the check proves, as its name>

    <Why only a revert could fail it, in a sentence.>

    ```sh
    <the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    ```
    ````

    A check that compares the change with where it began (a section unchanged, only docstrings
    changed) names `"$SDLC_BASE"`, quoted, and never `git merge-base`. `sdlc.py accept` sets it for
    every check to the commit the change's own work sits on: its merge base in its worktree, and the
    commit below it once a landing train stacks the change, where `git merge-base` lies below the
    change underneath and takes in its diff too, so the check fails as stacked. For example:
    `git diff --quiet "$SDLC_BASE" -- <file>`. To try a check by hand, set the value first:
    `SDLC_BASE=$(git merge-base HEAD <base>) sh -c '…'`. Keep the quotes: unset and unquoted,
    `$SDLC_BASE` vanishes, and `git diff` compares against the index instead and passes silently.

### Call 24

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -n "test_failing_acceptance_checks_as_stacked" -B5 -A60 tests/test_train.py; grep -n "land-checks\|checks_clearance\|_checks_now\|checks_sha" tests/*.py | cut -c1-160; grep -n "_accept_attempt\|cmd_accept\|cmd_precheck\|_write_accept\|ACCEPT: \|SDLC_TIMEOUT\|_sdlc\b" tests/*.py | cut -c1-170 | head -90
Exit: 0
Output:
    tests/test_factory_seed.py:991:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:1010:    real_sdlc, real_seeded = factory._sdlc, factory.seeded_intent
    tests/test_factory_seed.py:1014:        return real_sdlc(args, cwd)
    tests/test_factory_seed.py:1019:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:1058:    """A stand-in for `_sdlc()` that records each subcommand and runs the real one."""
    tests/test_factory_seed.py:1061:        self.ran, self.real = [], factory._sdlc
    tests/test_factory_seed.py:1102:    monkeypatch.setattr(factory, "_sdlc", spy)
    tests/test_factory_seed.py:1126:    monkeypatch.setattr(factory, "_sdlc", spy)
    tests/test_factory_seed.py:1237:    monkeypatch.setattr(factory, "_sdlc", spy)
    tests/test_factory_seed.py:1859:    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **k: (1, None, "boom"))
    tests/test_factory_seed.py:1964:    real_sdlc = factory._sdlc
    tests/test_factory_seed.py:1968:        return real_sdlc(args, cwd)
    tests/test_factory_seed.py:1970:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_git_reads.py:146:def test_closing_and_the_board_read_the_common_dir_through_sdlc(tmp_path, monkeypatch) -> None:
    tests/test_land.py:119:    """269 R1: `_sdlc(..., pinned=True)` runs `sdlc.py` with the variable set to `factory`, so the
    tests/test_land.py:132:    code, data, said = factory._sdlc(["ship", "001-x"], tmp_path, pinned=True)
    tests/test_land.py:134:    code, data, said = factory._sdlc(["ship", "001-x"], tmp_path)
    tests/test_land.py:145:    """349 R1: the in-process `_sdlc` and the real one, through `uv run --script`, give the same
    tests/test_land.py:150:        code, data, said = factory._sdlc(args, root, pinned=True)
    tests/test_land.py:153:    assert factory._sdlc(["ship", "999"], root)[0] != 0, "a refused ship"

### Call 25

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 1504,1600p tests/test_train.py; cat tests/train_driver.py; cat tests/in_process.py | sed -n 185,258p; grep -n '"--run"' tests/test_train.py | head -40; sed -n 4175,4345p tests/test_train.py
Exit: 0
Output:
        assert last["next"] == "done" and not last["ejected"], last
        assert last["landed"] == [trees[0].name, trees[1].name], last
        steps = [(r["next"], r.get("change")) for r in readings]
        assert steps.count(("accept", trees[1].name)) == 1, "run again as stacked"
        # The `Close` commit's first parent is the change's own, which still holds its folder.
        record = _git(root, "show", f"main^:.sdlc/work/{trees[1].name}/build/land-accept.md")
        assert record.startswith("ACCEPT: PASS") and record.count("## Attempt") == 2, record


    @needs_uv
    def test_a_check_on_merge_base_fails_as_stacked(tmp_path, capsys) -> None:
        """511 R5: the same check written with `git merge-base HEAD main` passes before the stack and
        fails as stacked, where the merge base lies below change 1: change 2 is ejected."""
        check = 'git diff --quiet "$(git merge-base HEAD main)" HEAD -- aa.txt'
        root, trees = _stacked_check(tmp_path, check)
        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys)
        last = readings[-1]
    ...
    </persisted-output>

### Call 26

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 2160,2345p tests/test_autopilot.py; sed -n 425,470p tests/test_autopilot.py; grep -n "test_both_gate_readers" -B12 -A70 tests/test_modules.py; sed -n 370,410p tests/test_prompts.py
Exit: 0
Output:
        return c.land("land-review", "code")


    def _land_arbitrate(c: Case) -> str:
        c.write("reviews/land-1/code.md", "VERDICT: CHANGES\n- CHANGE: src/a.py:1: rename a\n")
        c.write("reviews/land-1/test.md", "VERDICT: PASS\n")
        return c.land("land-arbitrate", "arbiter")


    def _land_checks(c: Case) -> str:
        approved = [{"name": "Its file", "command": "test -f src/a.py"}]
        edited = {"name": "Says it", "command": "grep -q 'keep' src/a.py"}
        cleared = {"step": "checks", "why": "", "approved": approved, "current": [*approved, edited],
                   "changed": [edited], "removed": []}  # fmt: skip
        c.mp.setattr(factory.landing, "checks_clearance", lambda root, folder, mine: cleared)
        return c.land("land-checks", "approver")


    def _land_mend(c: Case, role: str) -> str:
        c.preamble = role == "code"

### Call 27

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -n "land-accept\|\"accept\"\|precheck\|def test_.*accept\|def test_.*check" tests/test_land.py tests/factory_helpers.py | cut -c1-170; sed -n 1520,1570p tests/test_land.py; grep -n "def cmd_vet\|def _count_int\|idle_minutes" tests/test_config_resolution.py tests/test_sdlc.py tests/test_metrics.py | head; sed -n 60,140p tests/test_config_resolution.py; grep -n "whole number" tests/*.py | head
Exit: 0
Output:
            "exists": True,
            "source": "host",
            "layout": "answers",
            "guide": str(sdlc.GUIDE_DIR / "review.md"),
        }
        assert out["docs"]["read_before_design"] == [
            {"path": "docs/conventions.md", "exists": True, "source": "host"}
        ]
        assert out["docs"]["context"] == [
            {"path": "docs/conventions.md", "exists": True, "source": "host"}
    tests/test_board.py:1355:    gauge's `--slots`, a whole number checked first; the step's time reads against its typical
    tests/test_board.py:6193:    assert odd_gauge["attrs"]["style"] == "--slots: 0", "only a whole number styles the gauge"
    tests/test_config_resolution.py:183:        assert "retro.after_releases must be a whole number, 0 or more" in out["warnings"], bad
    tests/test_config_resolution.py:200:    assert "metrics.stop_allowance must be a whole number, 0 or more" in out["warnings"]
    tests/test_config_resolution.py:202:    assert "metrics.idle_minutes must be a whole number, 1 or more" in out["warnings"]
    tests/test_config_resolution.py:225:    """516 R1: a `land_deploy_handover` that isn't a list of whole numbers from 2 to 125 is a
    tests/test_gate_queue.py:1165:    well-formed (a finite number of 0 or more; a whole number of 1 or more; a bool), each None
    tests/test_gate_queue.py:1192:        # Each figure checked alone: whole numbers, never a bool, a float or text.
    tests/test_gate_queue.py:1201:        # Only the four names are kept, each a whole number of 0 or more.
    tests/test_gate_queue.py:1211:    """464 R4: `read_reading()` gives `mem_wanted` (a whole number of 0 or more), `mem_has` (1 or

### Call 28

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git grep -n "land_deploy_handover\|stop_allowance" -- ':!tests' ':!.sdlc/work' | cut -c1-200; sed -n 11685,11760p scripts/sdlc.py; grep -n '"fault"\|fault_cause\|fault=' plugins/factory/scripts/*.py; sed -n 640,674p plugins/factory/scripts/train.py; grep -n "def _communicate_whole" -A20 scripts/sdlc.py; grep -n "PROMPT_RE =\|UNFILLED_THRESHOLD =\|^FENCE_RE" scripts/sdlc.py
Exit: 0
Output:
    5767-    output read before the group ended, as `subprocess.run`'s does. A copy in `factory.py`,
    5768-    pinned by a test."""
    5769-    try:
    5770-        return proc.communicate(timeout=timeout)
    5771-    except subprocess.TimeoutExpired as e:
    5772-        read = _kill_group(proc)
    5773-        if read is not None:
    5774-            e.stdout, e.stderr = read
    5775-        raise
    5776-    except BaseException:
    5777-        _kill_group(proc)
    5778-        raise
    5779-
    5780-
    5781-def _host_scope(tree: Path, checkout: Path, merge_base: str, command: str) -> dict:
    5782-    """Run a host's `scope` once, from the base branch's `tree` (`_base_tree()`, 325 R1),
    5783-    `{base}` the merge base and `{checkout}` the change's checkout, in a process group of its own
    208:PROMPT_RE = re.compile(r"^<[^>]", re.M)
    212:UNFILLED_THRESHOLD = 2
    252:FENCE_RE = re.compile(r"^\s*(```|~~~)")

### Call 29

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -n "_loop(\|def _loop\|def _run_train\|_run_loop\|_train_run" tests/test_train.py | head -30; sed -n 1,140p tests/train_driver.py; sed -n 185,258p tests/in_process.py
Exit: 0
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

### Call 30

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 4175,4345p tests/test_train.py; sed -n 770,870p tests/test_land.py; sed -n 2790,2925p tests/test_land.py; grep -n "^GATE_RECORDS" -A50 tests/test_modules.py; sed -n 4390,4425p tests/test_land.py
Exit: 0
Output:
        assert _stack(root, tree, capsys, "person")["state"] == "stacked"
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "gate", out
        assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "accept" and out["missing"] == ["behaviour"], out
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "review", out

        (tree / "broken.txt").write_text("", encoding="utf-8")
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "stop" and "build/land-accept.md" in out["problems"][0], out


    def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
        """Begin a train over `trees`' changes, unless one is under way."""
        if factory.read_train(root) is not None:

### Call 31

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; cat > .sdlc/work/529-check-timeout-says-so/plan.md <<'EOF'
    ---
    id: 529
    slug: check-timeout-says-so
    kind: plan
    created: 2026-12-22
    updated: 2026-12-22
    ---

    # 529 — An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out · plan

    > Written by the builder after reading the code, before building.

    ## Files to change

    Code:

    - `scripts/sdlc.py`: `[checks] timeout` in `CONFIG_KEYS`, `INT_KEYS`, `INT_MIN` and a new `INT_MAX`,
      both bounds checked in `_apply_config()`; `acceptance()` reads the `Timeout:` line (a `timeout` on
      a check only when its line sets one, so its shape is unchanged without); a helper beside it gives
      each check the limit that applies and `timeout_set`, the default from `_config_at()` on the base
      branch; `_checks_report()` and `cmd_accept()` both use it; `cmd_accept()` adds `timed_out` to each
      result and to the report. `CHECK_TIMEOUT` goes: the default lives in `CONFIG_KEYS`.
    - `scripts/run_records.py`: `TIMED_OUT_RE`, and `timed_out` in `read_gate_attempts()`.
    - `plugins/factory/scripts/factory.py`: `read_gate_file()` gives `timed_out`; `_accept_attempt()`
      words a timed-out check and passes `_write_accept()` the header line; `_sdlc()` takes a `timeout`,
      which `accept_timeout()` works out from `sdlc.py checks`; `land-checks`' `listed()` says a limit.
    - `plugins/factory/scripts/landing.py`: `_accept_last()`, the attempt `_accept_state()` reads its
      verdict from; `land_verdict()`'s words and `timed_out`; `_checks_now()`, `checks_clearance()`,
      `land_parts()` and `land_blocks()` carry a check's own limit.
    - `plugins/factory/scripts/train.py`: the `eject` reading's `timed_out`, and `_run_plan()`'s way on.
    - `plugins/factory/scripts/autopilot.py`: `land_batch()` holds a timed-out change, never rerun.

    Tests: `tests/test_acceptance.py`, `tests/test_config_resolution.py`, `tests/test_modules.py`,
    `tests/test_land.py`, `tests/test_train.py`, `tests/test_autopilot.py`, `tests/test_skills.py`
    (`READS_CONFIG`), and `tests/in_process.py` (its `_sdlc()` stand-in takes `timeout`).

    Docs: `docs/REFERENCE.md`, `templates/checks.md` and its copy in
    `plugins/factory/agents/builder.md`, `skills/ship/SKILL.md`, the land skill (`SKILL.md`,
    `resume.md`), `plugins/factory/skills/build/SKILL.md`, `plugins/factory/README.md`,
    `.sdlc/setup.json` (by `sdlc.py record`).

    Reused, not re-derived: `_config_at()` and `main_root()` as `cmd_gate()` reads its command,
    `load_config()`'s resolved base as `_accept_base()` does, `_communicate_whole()`, `_write_accept()`,
    `accept_build()`.

    ## Work order

    1. **The limit and the state, in core** (R1–R7): key, line, `checks`/`accept`/`preflight` output.
    2. **The record** (R8–R10, R14): the shared pattern, both readers, `accept` and `precheck`, the
       outer limit.
    3. **The landing** (R11–R13, R15, R16): the train's words and way on, autopilot's hold, a changed
       limit as a changed check, the question.
    4. **The words** (R17–R19): docs, skills, template and its copy, `checks.md`, `sdlc.py record`.

    ## Tests

    - R1: `test_config_resolution.py`, default, a good value, both ends and each bad value.
    - R2–R7: `test_acceptance.py`; short sleeps against a limit committed on the base, and a stand-in
      for `_communicate_whole()` that records the limit where a real wait would be minutes.
    - R8, R10, R14, R16: `test_land.py`; `accept` and `precheck` for real, the whole record's text,
      the limit `_accept_attempt()` passes.
    - R9: `test_modules.py`, `timed_out` in the pinned keys and a record whose output imitates the line.
    - R11, R12, R15: `test_train.py`; a real two-change train whose second check sleeps past its limit
      only as stacked, both ways on; `checks_clearance()` and the `land-checks` prompt.
    - R13: `test_autopilot.py`, `land_batch()`.
    - R17, R18: two `checks.md` sections. R18's `READS_CONFIG` part: `test_skills.py`.
    - R19: the gate (`sdlc.py drift`).

    ## Rollback

    `git revert` covers the code and docs. It doesn't undo a host's own edits: a `[checks] timeout` in a
    host's config would then be an unknown-section warning and a `Timeout:` line plain prose, so the
    limit goes back to 300 seconds; remove both by hand. A `Timed out:` line in a record already
    committed is read by nothing after a revert and still says `Verdict: FAIL`. A host that copied
    `templates/checks.md` into `.sdlc/templates/` keeps the note until it is corrected there; the next
    release's note says so.
    EOF
    python3 - <<'EOF'
    import re
    p='scripts/sdlc.py'; s=open(p,encoding='utf-8').read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('''    # A host's own skills' cases (313), read only from the base branch's config, both or neither.
        "cases": {''','''    # A change's acceptance checks (`checks.md`), read from the base branch's config.
        "checks": {
            # Seconds one check may run, 1 to 1800 (`INT_MAX`), when its own `Timeout:` line sets none.
            # Never off: a hung check is stopped rather than holding ship or a train (529).
            "timeout": 300,
        },
        # A host's own skills' cases (313), read only from the base branch's config, both or neither.
        "cases": {''')
    r('''    "nudge_after_changes",
    )  # fmt: skip
    INT_MIN = {"idle_minutes": 1}
    ''','''    "nudge_after_changes", "timeout",
    )  # fmt: skip
    INT_MIN = {"idle_minutes": 1, "timeout": 1}
    # The most one may hold, where there is a most: a check's limit stops at the gate's and the
    # deploy's, so a typo never holds a landing for hours.
    INT_MAX = {"timeout": 1800}
    ''')
    r('''                least = INT_MIN.get(key, 0)
                    if isinstance(value, int) and not isinstance(value, bool) and value >= least:
                        cfg[section][key] = value
                    else:
                        warnings.append(f"{section}.{key} must be a whole number, {least} or more")
    ''','''                least, most = INT_MIN.get(key, 0), INT_MAX.get(key)
                    whole = isinstance(value, int) and not isinstance(value, bool)
                    if whole and value >= least and (most is None or value <= most):
                        cfg[section][key] = value
                    else:
                        span = f"{least} or more" if most is None else f"from {least} to {most}"
                        warnings.append(f"{section}.{key} must be a whole number, {span}")
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    sed -n 175,205p tests/test_config_resolution.py
Exit: 0
Output:
    def test_metrics_reads_transcripts_by_default_and_a_host_can_turn_it_off(tmp_path: Path, capsys):
        _, out = _config(tmp_path, capsys)
        assert out["metrics"] == {"transcripts": True, "idle_minutes": 30, "stop_allowance": 1}
        host = tmp_path / ".sdlc"
        host.mkdir()
        toml = host / "config.toml"
        toml.write_text("[metrics]\ntranscripts = false\nidle_minutes = 45\nstop_allowance = 0\n")
        _, out = _config(tmp_path, capsys)
        assert out["metrics"] == {"transcripts": False, "idle_minutes": 45, "stop_allowance": 0}
        assert not any("metrics" in w for w in out["warnings"])
        toml.write_text('[metrics]\ntranscripts = "no"\nidle_minutes = 0\nstop_allowance = -1\n')
        _, out = _config(tmp_path, capsys)
        assert out["metrics"]["transcripts"] is True and out["metrics"]["idle_minutes"] == 30
        assert out["metrics"]["stop_allowance"] == 1
        assert "metrics.stop_allowance must be a whole number, 0 or more" in out["warnings"]
        assert "metrics.transcripts must be true or false" in out["warnings"]
        assert "metrics.idle_minutes must be a whole number, 1 or more" in out["warnings"]


    def test_land_deploy_is_a_known_key_unset_by_default(tmp_path: Path, capsys):

### Call 32

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    p='tests/test_config_resolution.py'; s=open(p,encoding='utf-8').read()
    a='''def test_land_deploy_is_a_known_key_unset_by_default('''
    assert s.count(a)==1
    s=s.replace(a,'''def test_the_check_limit_is_whole_seconds_within_a_range(tmp_path: Path, capsys):
        """529 R1: `[checks] timeout` is 300 by default and any whole number from 1 to 1800; any other
        value is a warning naming the key and the range, and the limit stays 300."""
        _, out = _config(tmp_path, capsys)
        assert out["checks"] == {"timeout": 300}
        host = tmp_path / ".sdlc"
        host.mkdir()
        toml = host / "config.toml"
        for good in (1, 600, 1800):
            toml.write_text(f"[checks]\\ntimeout = {good}\\n", encoding="utf-8")
            _, out = _config(tmp_path, capsys)
            assert out["checks"]["timeout"] == good
            assert not any("checks" in w for w in out["warnings"]), out["warnings"]
        for bad in ("0", "-5", "1801", "true", '"600"', "2.5"):
            toml.write_text(f"[checks]\\ntimeout = {bad}\\n", encoding="utf-8")
            _, out = _config(tmp_path, capsys)
            assert out["checks"]["timeout"] == 300, bad
            assert "checks.timeout must be a whole number, from 1 to 1800" in out["warnings"], bad


    '''+a)
    open(p,'w',encoding='utf-8',newline='\n').write(s)

    p='tests/test_acceptance.py'; s=open(p,encoding='utf-8').read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('''def _read(repo: Path) -> dict:
    ''','''def _limit(repo: Path, seconds: int) -> None:
        """`[checks] timeout` committed on the branch checked out."""
        path = repo / ".sdlc" / "config.toml"
        path.write_text(f"[checks]\\ntimeout = {seconds}\\n", encoding="utf-8", newline="\\n")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", f"timeout {seconds}")


    def _read(repo: Path) -> dict:
    ''')
    r('''def test_accept_times_out(repo: Path, capsys, monkeypatch) -> None:
        monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 1)
    ''','''def test_accept_times_out(repo: Path, capsys) -> None:
        _limit(repo, 1)
    ''')
    r('''def test_accept_timing_out_ends_its_whole_tree(repo: Path, capsys, monkeypatch) -> None:
        """458: a check past `CHECK_TIMEOUT` has its whole process group ended, the grandchild its
        `sh` started included, and its output so far kept."""
        monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 1)
    ''','''def test_accept_timing_out_ends_its_whole_tree(repo: Path, capsys) -> None:
        """458: a check past its limit has its whole process group ended, the grandchild its
        `sh` started included, and its output so far kept."""
        _limit(repo, 1)
    ''')
    r('''def test_a_timed_out_checks_output_is_text(repo: Path, capsys, monkeypatch) -> None:
        monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 1)
    ''','''def test_a_timed_out_checks_output_is_text(repo: Path, capsys) -> None:
        _limit(repo, 1)
    ''')
    r('''def test_a_check_reading_stdin_gets_nothing_and_never_waits(repo: Path, capsys, monkeypatch):
        monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 2)
    ''','''def test_a_check_reading_stdin_gets_nothing_and_never_waits(repo: Path, capsys):
        _limit(repo, 2)
    ''')
    r('''    assert code == 0 and out == {"change": NAME, "checks": [], "passed": True, "base": head,
                                     "problems": [], "warnings": []}  # fmt: skip
    ''','''    assert code == 0 and out == {"change": NAME, "checks": [], "passed": True,
                                     "timed_out": False, "base": head, "problems": [],
                                     "warnings": []}  # fmt: skip
    ''')
    r('''        (_checks("## Open\\n\\n```sh\\ntrue\\n"), "a fenced block is never closed"),
        ],
        ids=["no-sh", "two-sh", "duplicate", "above", "unclosed"],
    ''','''        (_checks("## Open\\n\\n```sh\\ntrue\\n"), "a fenced block is never closed"),
            *(
                (_checks(_check("Slow", "true", f"Timeout: {bad}")), "## Slow: " + LIMIT_RULE)
                for bad in ("0", "1801", "-5", "2.5", "10m", "")
            ),
            (
                _checks(_check("Slow", "true", "Timeout: 5\\nTimeout: 6")),
                "## Slow: holds 2 `Timeout:` lines, not one: " + LIMIT_RULE,
            ),
        ],
        ids=["no-sh", "two-sh", "duplicate", "above", "unclosed", "limit-zero", "limit-over",
             "limit-negative", "limit-part", "limit-unit", "limit-empty", "two-limits"],
    ''')
    r('''@pytest.mark.parametrize(
        ("text", "why"),
    ''','''# What a section whose `Timeout:` line won't read is told (529 R5).
    LIMIT_RULE = "`Timeout:` must be a whole number of seconds from 1 to 1800"


    @pytest.mark.parametrize(
        ("text", "why"),
    ''')
    s+='''

    # ---------------------------------------------------------------- 529: the limit, and running out


    def _limits(monkeypatch) -> list[float]:
        """The limit each check is run under, as `_communicate_whole()` is given it."""
        seen: list[float] = []
        real = sdlc._communicate_whole

        def recorded(proc, timeout):
            seen.append(timeout)
            return real(proc, timeout)

        monkeypatch.setattr(sdlc, "_communicate_whole", recorded)
        return seen


    @pytest.mark.parametrize(
        ("base", "own", "sleep", "passes"), [(1, 5, 3, False), (5, 1, 2, True)], ids=["low", "high"]
    )
    def test_the_default_limit_is_the_base_branchs(
        repo: Path, capsys, base: int, own: int, sleep: int, passes: bool
    ) -> None:
        """529 R2: the limit is read from the base branch's committed config, so a change that sets
        another on its own branch runs under the base's, whichever is higher."""
        _limit(repo, base)
        _git(repo, "checkout", "-q", "-b", NAME)
        _limit(repo, own)
        _write(repo, _checks(_check("Sleeps", f"sleep {sleep}")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert out["passed"] is passes and code == (0 if passes else 1), out
        assert out["checks"][0]["timed_out"] is not passes and out["checks"][0]["timeout"] == base


    @pytest.mark.parametrize("how", ["no key", "no base", "unparsed", "uncommitted"])
    def test_the_limit_is_300_with_no_setting(repo: Path, capsys, monkeypatch, how: str) -> None:
        """529 R3: with no key, no base branch or a base config that won't parse, a check runs under
        300 seconds; an edit not committed on the base sets nothing."""
        _write(repo, _checks(_check("Holds", "true")))
        config = repo / ".sdlc" / "config.toml"
        if how == "no base":
            _limit(repo, 7)
            _git(repo, "branch", "-m", "main", "trunk-less")
        elif how == "unparsed":
            config.write_text("[checks\\ntimeout = 7\\n", encoding="utf-8", newline="\\n")
            _git(repo, "add", "-A")
            _git(repo, "commit", "-q", "-m", "broken")
        elif how == "uncommitted":
            config.write_text("[checks]\\ntimeout = 7\\n", encoding="utf-8", newline="\\n")
        seen = _limits(monkeypatch)
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 0 and seen == [300], (seen, out)


    def test_a_check_sets_its_own_limit_in_either_direction(repo: Path, capsys, monkeypatch) -> None:
        """529 R4, R6: a `Timeout:` line outside a fence is that check's limit over the repo's, longer
        or shorter; one inside a fence is output or a command, never a limit. `checks`, `accept` and
        `preflight` each say the limit that applies and whether the check's own line set it."""
        _limit(repo, 900)
        fenced = "What it printed:\\n\\n```text\\nTimeout: 3\\n```\\n"
        _write(repo, _checks(_check("Plain", "true"), _check("Longer", "true", "Timeout: 1200"),
                             _check("Shorter", "sleep 3", "Slow.\\n\\nTimeout: 1"),
                             _check("Fenced", "true", fenced)))  # fmt: skip
        want = [("Plain", 900, False), ("Longer", 1200, True), ("Shorter", 1, True),
                ("Fenced", 900, False)]  # fmt: skip

        def said(checks: list[dict]) -> list[tuple]:
            return [(c["name"], c["timeout"], c["timeout_set"]) for c in checks]

        code, out = _cmd(capsys, sdlc.cmd_checks, repo)
        assert code == 0 and said(out["checks"]) == want, out
        sdlc.cmd_preflight(repo, "001")
        assert said(json.loads(capsys.readouterr().out)["checks"]["checks"]) == want
        seen = _limits(monkeypatch)
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert said(out["checks"]) == want and seen == [900, 1200, 1, 900], (seen, out)
        assert [c["passed"] for c in out["checks"]] == [True, True, False, True], out


    def test_a_raised_limit_lets_a_slower_check_finish(repo: Path, capsys) -> None:
        """529 R4: a check past the repo's limit passes within the longer one its own line sets."""
        _limit(repo, 1)
        _write(repo, _checks(_check("Slow", "sleep 2", "Timeout: 5")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 0 and out["passed"] and out["timed_out"] is False, out


    def test_a_bad_limit_stops_checks_accept_and_vet(repo: Path, capsys) -> None:
        """529 R5: a `Timeout:` line that won't read is a problem everywhere `checks.md` is read, and
        its check never runs under a limit nobody asked for."""
        _write(repo, _checks(_check("Slow", "touch ran.txt", "Timeout: 2h")))
        for fn in (sdlc.cmd_checks, sdlc.cmd_accept):
            code, out = _cmd(capsys, fn, repo)
            assert code == 1 and out["problems"] == [f"checks.md: ## Slow: {LIMIT_RULE}"], out
        assert out["timed_out"] is False and not (repo / "ran.txt").exists()
        found = [p for p in sdlc.analyze(repo)["problems"] if p["kind"] == "checks"]
        assert len(found) == 1 and LIMIT_RULE in found[0]["detail"], found


    HANGS = _check("Hangs", "sleep 5", "Timeout: 1")
    BROKE = _check("Broke", "exit 3")
    IMITATES = _check("Imitates", "echo timed out after 300s; exit 1")


    @pytest.mark.parametrize(
        ("sections", "each", "whole"),
        [
            ([HANGS, _check("Holds", "true")], [True, False], True),
            ([HANGS, BROKE], [True, False], False),
            ([BROKE], [False], False),
            ([IMITATES], [False], False),
            ([HANGS, "## No command\\n\\nJust prose.\\n"], [True], False),
        ],
        ids=["alone", "beside-a-failure", "a-failure", "imitated", "beside-a-problem"],
    )
    def test_a_timeout_is_told_from_a_failure(
        repo: Path, capsys, sections: list[str], each: list[bool], whole: bool
    ) -> None:
        """529 R7: a check stopped at its limit is `timed_out`, never by what it printed; the run is
        only when nothing but timeouts kept it from passing."""
        _write(repo, _checks(*sections))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 1 and out["passed"] is False
        assert [c["timed_out"] for c in out["checks"]] == each and out["timed_out"] is whole, out
        for check in out["checks"]:
            if check["timed_out"]:
                assert check["exit"] is None and check["passed"] is False, check
                assert check["output"].endswith("timed out after 1s"), check


    def test_a_check_that_cant_start_didnt_time_out(repo: Path, capsys, monkeypatch) -> None:
        """529 R7: a check that couldn't start has no exit either, and is a failure, not a timeout."""

        def refuses(proc, timeout):
            proc.communicate()
            raise OSError("no room")

        monkeypatch.setattr(sdlc, "_communicate_whole", refuses)
        _write(repo, _checks(_check("Holds", "true")))
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 1 and out["checks"][0]["exit"] is None, out
        assert out["checks"][0]["timed_out"] is False and out["timed_out"] is False, out
    '''
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    grep -n '"detail"' scripts/sdlc.py | head -3
    uv run --group dev pytest -q tests/test_acceptance.py tests/test_config_resolution.py -n 4 2>&1 | tail -45
Exit: 0
Output:
    FAILED tests/test_acceptance.py::test_checks_problem[two-limits] - AssertionE...
    FAILED tests/test_acceptance.py::test_checks_problem[limit-over] - AssertionE...
    FAILED tests/test_acceptance.py::test_checks_problem[limit-negative] - Assert...
    FAILED tests/test_acceptance.py::test_accept_with_no_file_passes - AssertionE...
    FAILED tests/test_acceptance.py::test_the_default_limit_is_the_base_branchs[low]
    FAILED tests/test_acceptance.py::test_accept_times_out - assert 0 == 1
    FAILED tests/test_acceptance.py::test_the_default_limit_is_the_base_branchs[high]
    FAILED tests/test_acceptance.py::test_a_timed_out_checks_output_is_text - ass...
    FAILED tests/test_acceptance.py::test_a_check_sets_its_own_limit_in_either_direction
    FAILED tests/test_acceptance.py::test_a_timeout_is_told_from_a_failure[beside-a-failure]
    FAILED tests/test_config_resolution.py::test_the_check_limit_is_whole_seconds_within_a_range
    FAILED tests/test_acceptance.py::test_a_timeout_is_told_from_a_failure[a-failure]
    FAILED tests/test_acceptance.py::test_a_timeout_is_told_from_a_failure[imitated]
    FAILED tests/test_acceptance.py::test_a_raised_limit_lets_a_slower_check_finish
    FAILED tests/test_acceptance.py::test_a_bad_limit_stops_checks_accept_and_vet
    FAILED tests/test_acceptance.py::test_a_timeout_is_told_from_a_failure[beside-a-problem]
    FAILED tests/test_acceptance.py::test_a_check_that_cant_start_didnt_time_out
    FAILED tests/test_acceptance.py::test_a_timeout_is_told_from_a_failure[alone]
    FAILED tests/test_acceptance.py::test_accept_timing_out_ends_its_whole_tree
    23 failed, 76 passed in 66.58s (0:01:06)

### Call 33

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    p='scripts/sdlc.py'; s=open(p,encoding='utf-8').read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('''CHECK_TIMEOUT = 300  # seconds for one check; a hung one fails rather than holds ship
    CHECK_OUTPUT_LINES = 40
    ''','''CHECK_OUTPUT_LINES = 40
    # A check's own time limit, a line of its section outside any fence, over the repo's `[checks]
    # timeout` and within the same range (529).
    CHECK_LIMIT_RE = re.compile(r"^Timeout:\\s*(.*?)\\s*$")
    CHECK_LIMIT_RULE = (
        f"`Timeout:` must be a whole number of seconds from {INT_MIN['timeout']} to "
        f"{INT_MAX['timeout']}"
    )
    ''')
    r('''    `warnings`, one for each check naming `merge-base` (`MERGE_BASE_RE`), which never refuse.
        Never raises: an unreadable or malformed file is a problem, and a section with one is left
        out."""
    ''','''    `warnings`, one for each check naming `merge-base` (`MERGE_BASE_RE`), which never refuse.
        A check whose section sets its own limit holds it as `timeout`; `_limited()` fills in the
        rest. Never raises: an unreadable or malformed file is a problem, and a section with one is
        left out."""
    ''')
    r('''    sections: list[tuple[str | None, list[str]]] = [(None, [])]
    ''','''    sections: list[tuple[str | None, list[str], list[str]]] = [(None, [], [])]
    ''')
    r('''            sections.append((line[3:].strip(), []))
    ''','''            sections.append((line[3:].strip(), [], []))
            elif m := CHECK_LIMIT_RE.match(line):
                sections[-1][2].append(m.group(1))
    ''')
    r('''    for name, blocks in sections:
            if name is None:
                if blocks:''','''    for name, blocks, limits in sections:
            if name is None:
                if blocks:''')
    r('''            wrong.append(f"holds {len(blocks)} `sh` blocks, not one")
            seen.add(name)
    ''','''            wrong.append(f"holds {len(blocks)} `sh` blocks, not one")
            limit = _check_limit(limits[0]) if limits else None
            if len(limits) > 1:
                wrong.append(f"holds {len(limits)} `Timeout:` lines, not one: {CHECK_LIMIT_RULE}")
            elif limits and limit is None:
                wrong.append(CHECK_LIMIT_RULE)
            seen.add(name)
    ''')
    r('''        out["checks"].append({"name": name, "command": blocks[0]})
            if MERGE_BASE_RE.search(blocks[0]):
                out["warnings"].append(f"{CHECKS}: ## {name}: {MERGE_BASE_WARNING}")
        return out
    ''','''        own = {} if limit is None else {"timeout": limit}
            out["checks"].append({"name": name, "command": blocks[0], **own})
            if MERGE_BASE_RE.search(blocks[0]):
                out["warnings"].append(f"{CHECKS}: ## {name}: {MERGE_BASE_WARNING}")
        return out


    def _check_limit(text: str) -> int | None:
        """The seconds a `Timeout:` line asks for, or None when it isn't a whole number in the range
        `[checks] timeout` may hold: the limit can be raised, never turned off."""
        if not re.fullmatch(r"[0-9]{1,9}", text):
            return None
        seconds = int(text)
        return seconds if INT_MIN["timeout"] <= seconds <= INT_MAX["timeout"] else None


    def _limited(root: Path, path: Path) -> dict:
        """`acceptance()` with each check's `timeout`, the seconds that apply to it, and
        `timeout_set`, whether its own line set it. The rest take `[checks] timeout` from the base
        branch's committed config (`_config_at()`), as the gate takes its command, so a change can't
        raise the default it is judged under; the shipped default with no base or one that won't
        parse."""
        found = acceptance(path)
        home = main_root(root)
        trunk = load_config(home)[0]["git"]["base"]
        cfg = (_config_at(home, f"refs/heads/{trunk}") if trunk else None) or CONFIG_KEYS
        default = cfg["checks"]["timeout"]
        found["checks"] = [
            {**c, "timeout": c.get("timeout", default), "timeout_set": "timeout" in c}
            for c in found["checks"]
        ]
        return found
    ''')
    r('''    found = _checks_report(path)
        print(json.dumps(found''','''    found = _checks_report(root, path)
        print(json.dumps(found''')
    r('''def _checks_report(path: Path) -> dict:
        """A change's acceptance checks, for `checks` and `preflight`."""
        return {"change": path.name, **acceptance(path)}
    ''','''def _checks_report(root: Path, path: Path) -> dict:
        """A change's acceptance checks, each with its limit, for `checks` and `preflight`."""
        return {"change": path.name, **_limited(root, path)}
    ''')
    r('''        "checks": _checks_report(path),
    ''','''        "checks": _checks_report(root, path),
    ''')
    r('''    which pass. A check passes when it exits 0 within CHECK_TIMEOUT and leaves the working tree as
        it found it: ship commits that tree. Each is told''','''    which pass. A check passes when it exits 0 within its limit (`_limited()`) and leaves the
        working tree as it found it: ship commits that tree. One stopped at its limit is `timed_out`,
        and so is a run nothing else kept from passing (529). Each is told''')
    r('''    found = acceptance(path)
        checkout = checkout_of(path)
        sha, refused''','''    found = _limited(root, path)
        checkout = checkout_of(path)
        sha, refused''')
    r('''        report = {"change": path.name, "checks": [], "passed": False, "base": None}
    ''','''        report = {"change": path.name, "checks": [], "passed": False, "timed_out": False,
                      "base": None}  # fmt: skip
    ''')
    r('''        before = _status_lines(checkout)
            start = datetime.now(UTC)
            try:
                # In a process''','''        before = _status_lines(checkout)
            limit, timed_out = check["timeout"], False
            start = datetime.now(UTC)
            try:
                # In a process''')
    r('''_communicate_whole(proc, CHECK_TIMEOUT)''','''_communicate_whole(proc, limit)''')
    r('''            code = None
                output = f"{text(e.stdout)}{text(e.stderr)}\\ntimed out after {CHECK_TIMEOUT}s"
    ''','''            code, timed_out = None, True
                output = f"{text(e.stdout)}{text(e.stderr)}\\ntimed out after {limit}s"
    ''')
    r('''                "passed": code == 0 and not left,
                    "seconds": seconds,
    ''','''                "passed": code == 0 and not left,
                    "timed_out": timed_out,
                    "timeout": limit,
                    "timeout_set": check["timeout_set"],
                    "seconds": seconds,
    ''')
    r('''    report = {"change": path.name, "checks": results, "passed": passed, "base": sha}
    ''','''    slow = not passed and not found["problems"] and all(
            r["passed"] or r["timed_out"] for r in results
        )  # fmt: skip
        report = {"change": path.name, "checks": results, "passed": passed, "timed_out": slow,
                  "base": sha}  # fmt: skip
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    grep -rn "CHECK_TIMEOUT" scripts plugins tests
    uv run --group dev pytest -q tests/test_acceptance.py tests/test_config_resolution.py -n 4 2>&1 | tail -45
Exit: 0
Output:
    ...........................                                              [100%]
    =================================== FAILURES ===================================
    _____________ test_the_check_limit_is_whole_seconds_within_a_range _____________
    [gw3] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/529-check-timeout-says-so/.venv/bin/python

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4459/popen-gw3/test_the_check_limit_is_whole_0')
    capsys = <_pytest.capture.CaptureFixture object at 0x10b830e50>

        def test_the_check_limit_is_whole_seconds_within_a_range(tmp_path: Path, capsys):
            """529 R1: `[checks] timeout` is 300 by default and any whole number from 1 to 1800; any other
            value is a warning naming the key and the range, and the limit stays 300."""
            _, out = _config(tmp_path, capsys)
    >       assert out["checks"] == {"timeout": 300}
                   ^^^^^^^^^^^^^
    E       KeyError: 'checks'

    tests/test_config_resolution.py:209: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_the_check_limit_is_whole_seconds_within_a_range
    1 failed, 98 passed in 11.37s

### Call 34

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -n '"cases": cfg\|cfg\["cases"\]\|"metrics": ' scripts/sdlc.py; grep -n "^def cmd_config" -A75 scripts/sdlc.py; grep -n "def child_exempt\|config --\|'config'" scripts/sdlc.py | head
Exit: 0
Output:
    965-        "config_file": f"{HOST_DIR}/config.toml" if cfg_file.is_file() else None,
    966-        # This checkout's: a change's folder is committed on its branch, in its worktree.
    967-        # The file entries go in, `.sdlc/work/inbox.md`, named so a skill never starts a second
    968-        # register beside the one being read.
    969-        "work": {
    970-            "dir": str(work_dir(root)),
    971-            "rel": work_rel(root),
    972-            "ignored": ignored,
    973-            # Each rule that ignores part of a change's folder, `folder_ignores()`'s hits (335).
    974-            "ignores": ignores,
    975-            "register": str(register_path(work_dir(root))),
    976-        },
    977-        "commands": cfg["commands"],
    978-        "docs": docs,
    979-        # Whether close can archive here, and why not when it can't; no network is touched.
    980-        "archive": {
    981-            **cfg["archive"],
    982-            "unavailable": archive_unavailable(home, cfg),
    983-            "ids_from": ids_mode(home, cfg),
    984-        },

### Call 35

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    p='scripts/sdlc.py'; s=open(p,encoding='utf-8').read()
    a='''        "cases": cfg["cases"],
    '''
    assert s.count(a)==1
    s=s.replace(a,'''        "checks": cfg["checks"],
    '''+a)
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    sed -n 980,1003p scripts/sdlc.py
    uv run --group dev pytest -q tests/test_acceptance.py tests/test_config_resolution.py tests/test_preflight.py tests/test_git_reads.py -n 4 2>&1 | tail -8; grep -n "def _limited" scripts/sdlc.py; grep -n "slow = not passed" scripts/sdlc.py; grep -n "least, most" scripts/sdlc.py
Exit: 0
Output:
            # Whether intent may offer to hand the change to the factory: settings files alone.
            "factory": dict(zip(("enabled", "scope"), factory_enabled(home), strict=True)),
            "templates": templates,
            "warnings": warnings,
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0 if parsed else 1


    @command("config", "the host's .sdlc/config.toml, resolved, as JSON; writes nothing")
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 35%]
    ........................................................................ [ 71%]
    ..........................................................               [100%]
    202 passed in 15.21s
    2020:def _limited(root: Path, path: Path) -> dict:
    4031:    slow = not passed and not found["problems"] and all(
    703:                least, most = INT_MIN.get(key, 0), INT_MAX.get(key)

### Call 36

Command:
    uv run --group dev pytest -q tests/test_acceptance.py tests/test_config_resolution.py -n 4 -k "whole_seconds or base_branchs or checks_problem or told_from" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | cut -c1-170
Exit: 0
Output:
    E
    E         Use -v to get more diff and True is False)
    >       assert out["passed"] is passes and code == (0 if passes else 1), out
    E       AssertionError: {'change': '001-reopen-drafts', 'checks': [{'name': 'Sleeps', 'command': 'sleep 3', 'exit': 0, 'passed': True, ...}], 'passed': True, 'timed_out':
    E       assert (True is False)
    E           AssertionError: 1801
    E           assert 1801 == 300
    FAILED tests/test_acceptance.py::test_checks_problem[limit-over] - AssertionE...
    FAILED tests/test_acceptance.py::test_checks_problem[limit-negative] - Assert...
    FAILED tests/test_acceptance.py::test_checks_problem[limit-zero] - AssertionE...
    FAILED tests/test_acceptance.py::test_checks_problem[limit-part] - AssertionE...
    FAILED tests/test_acceptance.py::test_checks_problem[limit-unit] - AssertionE...
    FAILED tests/test_acceptance.py::test_checks_problem[limit-empty] - Assertion...
    FAILED tests/test_acceptance.py::test_a_timeout_is_told_from_a_failure[beside-a-failure]
    FAILED tests/test_acceptance.py::test_the_default_limit_is_the_base_branchs[high]
    FAILED tests/test_acceptance.py::test_a_timeout_is_told_from_a_failure[a-failure]
    FAILED tests/test_acceptance.py::test_a_timeout_is_told_from_a_failure[imitated]
    FAILED tests/test_acceptance.py::test_the_default_limit_is_the_base_branchs[low]
    FAILED tests/test_config_resolution.py::test_the_check_limit_is_whole_seconds_within_a_range
    12 failed, 8 passed in 6.84s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -n 4 -k "300_with_no or either_direction or slower_check" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | cut -c1-170
Exit: 0
Output:
    E         At index 0 diff: 60 != 300
    E         Use -v to get more diff)
    E       AssertionError: ([60], {'change': '001-reopen-drafts', 'checks': [{'name': 'Holds', 'command': 'true', 'exit': 0, 'passed': True, ...}], 'passed': True, 'timed_ou
    E       assert (0 == 0 and [60] == [300]
    E
    E         At index 0 diff: 60 != 300
    E         Use -v to get more diff)
    E       AssertionError: {'change': '001-reopen-drafts', 'path': 'checks.md', 'exists': True, 'checks': [{'name': 'Plain', 'command': 'true', '...timeout': 900, 'timeout_s
    E       assert (0 == 0 and [('Plain', 90..., 900, False)] == [('Plain', 90..., 900, False)]
    E
    E         At index 1 diff: ('Longer', 900, True) != ('Longer', 1200, True)
    E         Use -v to get more diff)
    >       assert code == 0 and out["passed"] and out["timed_out"] is False, out
    E       AssertionError: {'change': '001-reopen-drafts', 'checks': [{'name': 'Slow', 'command': 'sleep 2', 'exit': None, 'passed': False, ...}], 'passed': False, 'timed_ou
    E       assert (1 == 0)
    FAILED tests/test_acceptance.py::test_the_limit_is_300_with_no_setting[unparsed]
    FAILED tests/test_acceptance.py::test_the_limit_is_300_with_no_setting[no base]
    FAILED tests/test_acceptance.py::test_a_check_sets_its_own_limit_in_either_direction
    FAILED tests/test_acceptance.py::test_a_raised_limit_lets_a_slower_check_finish
    4 failed, 2 passed in 1.86s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -n 4 -k "300_with_no or either_direction or slower_check" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | cut -c1-170
Exit: 0
Output:
    E       AssertionError: {'change': '001-reopen-drafts', 'path': 'checks.md', 'exists': True, 'checks': [{'name': 'Plain', 'command': 'true', '..., 'timeout': 1, 'timeout_
    E       assert (0 == 0 and [('Plain', 90...', 900, True)] == [('Plain', 90..., 900, False)]
    E
    E         At index 0 diff: ('Plain', 900, True) != ('Plain', 900, False)
    E         Use -v to get more diff)
    FAILED tests/test_acceptance.py::test_a_check_sets_its_own_limit_in_either_direction
    1 failed, 5 passed in 2.79s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_acceptance.py tests/test_config_resolution.py -n 4 2>&1 | tail -3; git diff scripts/sdlc.py | grep "^[+-]"
Exit: 0
Output:
    +        report = {"change": path.name, "checks": [], "passed": False, "timed_out": False,
    +                  "base": None}  # fmt: skip
    +        limit, timed_out = check["timeout"], False
    -            stdout, stderr = _communicate_whole(proc, CHECK_TIMEOUT)
    +            stdout, stderr = _communicate_whole(proc, limit)
    -            code = None
    -            output = f"{text(e.stdout)}{text(e.stderr)}\ntimed out after {CHECK_TIMEOUT}s"
    +            code, timed_out = None, True
    +            output = f"{text(e.stdout)}{text(e.stderr)}\ntimed out after {limit}s"
    +                "timed_out": timed_out,
    +                "timeout": limit,
    +                "timeout_set": check["timeout_set"],
    -    report = {"change": path.name, "checks": results, "passed": passed, "base": sha}
    +    slow = not passed and not found["problems"] and all(
    +        r["passed"] or r["timed_out"] for r in results
    +    )  # fmt: skip
    +    report = {"change": path.name, "checks": results, "passed": passed, "timed_out": slow,
    +              "base": sha}  # fmt: skip
    -        "checks": _checks_report(path),
    +        "checks": _checks_report(root, path),

### Call 40

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    p='scripts/sdlc.py'; s=open(p,encoding='utf-8').read()
    a=s.index('    which pass. A check passes when it exits 0 within its limit'); b=s.index('    first."""',a)
    s=s[:a]+'''    which pass. A check passes when it exits 0 within its limit (`_limited()`) and leaves the
        working tree as it found it: ship commits that tree. One stopped at its limit is `timed_out`,
        and so is a run that only timeouts kept from passing (529). Each is told `SDLC_BASE`
        (`_accept_base()`, over any value inherited), or has it taken out when no base is found; a
        `base` that names no ancestor of `HEAD` is refused before any check runs. Never in ALLOW_RULES
        or a skill's allowed-tools, since an agent may have written the commands: a person sees them
        listed and answers a prompt first."""'''+s[b+len('    first."""'):]
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    sed -n 3955,3975p scripts/sdlc.py
    grep -n "^CHECKS = " -A6 tests/test_land.py; grep -n "^def _config\b" -A12 tests/*.py; grep -n "^def load_config" -A45 plugins/factory/scripts/factory.py; sed -n 3015,3050p tests/test_land.py; grep -n "TAIL_RE =\|BUILD_RE =\|SCOPE_RE =" scripts/run_records.py
Exit: 0
Output:
            [factory.run_records.PRECHECK_BY],
            [factory.run_records.TRAIN_BY],
            [factory.run_records.AUTOPILOT_BY],
            [],
        ], bys

        def show(rel: str) -> str | None:
            path = folder / rel
            return path.read_text(encoding="utf-8") if path.is_file() else None

        def listing(rel: str) -> str:
            return "\n".join(
                p.relative_to(folder).as_posix() for p in (folder / rel).rglob("*") if p.is_file()
            )

        assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 1

    2825:BUILD_RE = re.compile(r"^Build: ([0-9a-f]+)\s*$")
    2831:TAIL_RE = re.compile(r"^Last \d+ lines of its output:\s*$")
    2834:SCOPE_RE = re.compile(r"^Scope: (round|land_rest)\s*$")

### Call 41

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 2010,2185p plugins/factory/scripts/landing.py; sed -n 2815,2840p scripts/run_records.py
Exit: 0
Output:
    HOME_MARK = "<home>"
    TMP_MARK = "<tmp>"
    USER_MARK = "<user>"
    ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")
    BUILD_RE = re.compile(r"^Build: ([0-9a-f]+)\s*$")
    # How long an attempt ran, which the board reads from a closed change's history for its estimates.
    SECONDS_RE = re.compile(r"^Seconds: (\d+(?:\.\d+)?)\s*$")
    # The slot wait before the attempt, from 175 on: an attempt without it has no wait, never 0.
    WAITED_RE = re.compile(r"^Waited: (\d+(?:\.\d+)?)\s*$")
    # The heading the gate's output tail follows, each of its lines indented by four spaces.
    TAIL_RE = re.compile(r"^Last \d+ lines of its output:\s*$")
    # A round check's attempt (321), or a landing's run of `land_rest` (484 R10): the line after
    # `Command:`; an attempt without it is full.
    SCOPE_RE = re.compile(r"^Scope: (round|land_rest)\s*$")
    # The record, in the change's folder: beside the factory's round files, and matched by none of
    # their readers (`round-*`, `*.gate.md`).
    HAND_GATE = Path("build") / "gate.md"
    # A run's records by the paths a host's ignore rule could catch (335): `sdlc.py`'s `PROBE_PATHS`
    # asks git about each, so a rule on `runs/`, `build/`, `reviews/` or one record is named before
    # a change opens, and ship refuses a folder that would land without it. Relative to the change's

### Call 42

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    p='tests/test_land.py'; s=open(p,encoding='utf-8').read()
    a='''def test_precheck_holds_a_check_off_the_list(tmp_path, capsys) -> None:
    '''
    assert s.count("@needs_uv\n"+a)==1
    new='''def _named(name: str, command: str, why: str = "") -> str:
        """A `checks.md` section, `why` its prose."""
        return f"## {name}\\n\\n{why}\\n\\n```sh\\n{command}\\n```\\n"


    @needs_uv
    @pytest.mark.parametrize("cmd", ["accept", "precheck"])
    def test_a_check_out_of_time_is_recorded_as_timed_out(tmp_path, capsys, cmd) -> None:
        """529 R8: a run only a timeout kept from passing is a `FAIL` whose header names each check
        that ran out and its limit, and whose check line says so; `accept` and `precheck` both say it
        in their JSON, and `precheck` still exits 0. One real failure and the header line is gone,
        the timed-out check's own line as it was. The next attempt that passes says neither."""
        root = _repo(tmp_path)
        slow = [_named("It hangs", "tail -f README.md", "Timeout: 1"),
                _named("So does it", "echo so far; tail -f README.md".replace("echo so far; ", ""),
                       "Timeout: 2")]  # fmt: skip
        tree, folder = _at_build(root, "slow", "# Checks\\n\\n> x.\\n\\n" + "\\n".join(slow))
        fn, code_ = (factory.cmd_accept, 1) if cmd == "accept" else (factory.landing.cmd_precheck, 0)
        code, out = _run(capsys, fn, tree, "001")
        assert (code, out["verdict"], out["timed_out"]) == (code_, "FAIL", True), out
        record = folder / "build" / "land-accept.md"
        text = record.read_text(encoding="utf-8")
        by = "By: precheck\\n" if cmd == "precheck" else ""
        head = (f"ACCEPT: FAIL\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nBuild: "
                f"{factory.accept_build(tree, folder)}\\n{by}"
                "Timed out: It hangs (1s), So does it (2s)\\n\\n- It hangs: timed out after 1s\\n")  # fmt: skip
        assert text.startswith(head) and "\\n- So does it: timed out after 2s\\n" in text, text
        assert "exit None" not in text and factory.vouched(tree, folder, record)
        [attempt] = factory.read_gate_file(record)["attempts"]
        assert attempt["timed_out"] == "It hangs (1s), So does it (2s)", attempt

        broke = _named("It broke", "grep -q nowhere README.md")
        (folder / "checks.md").write_text(f"# Checks\\n\\n> x.\\n\\n{slow[0]}\\n{broke}", encoding="utf-8")
        code, out = _run(capsys, fn, tree, "001")
        assert (code, out["verdict"], out["timed_out"]) == (code_, "FAIL", False), out
        second = record.read_text(encoding="utf-8").split("## Attempt 2")[1]
        assert "Timed out:" not in second and "- It hangs: timed out after 1s\\n" in second, second
        assert "- It broke: exit 1, failed\\n" in second, second
        assert factory.read_gate_file(record)["attempts"][1]["timed_out"] is None


    @needs_uv
    def test_a_record_with_no_timeout_reads_as_it_did(tmp_path, capsys) -> None:
        """529 R10: with no check out of time, a passing and a failing attempt are byte for byte what
        they were before a check could time out."""
        root = _repo(tmp_path)
        tree, folder = _at_build(root, "plain", CHECKS.replace("true", "echo three"))
        first = factory.accept_build(tree, folder)
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
        record = folder / "build" / "land-accept.md"
        passed = f"## Attempt 1\\n\\nVerdict: PASS\\nBuild: {first}\\n\\n- It runs: exit 0, passed\\n    three\\n"
        assert record.read_text(encoding="utf-8") == f"ACCEPT: PASS\\n\\n{passed}"
        (folder / "checks.md").write_text(
            CHECKS.replace("true", "touch left.txt; exit 3") + _named("Holds", "true"), "utf-8"
        )
        second = factory.accept_build(tree, folder)
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
        assert record.read_text(encoding="utf-8") == (
            f"ACCEPT: FAIL\\n\\n{passed}\\n## Attempt 2\\n\\nVerdict: FAIL\\nBuild: {second}\\n\\n"
            "- It runs: exit 3, failed, left ?? left.txt\\n    (no output)\\n"
            "- Holds: exit 0, passed\\n    (no output)\\n"
        )


    @pytest.mark.parametrize(
        ("listed", "limit"),
        [
            ([1800, 1800, 1800], 3 * 1800 + 600),
            ([300], 3600),
            (None, 3600),
        ],
        ids=["three-raised", "one-default", "unread"],
    )
    def test_an_accept_is_given_the_time_its_checks_may_take(
        tmp_path, monkeypatch, listed, limit
    ) -> None:
        """529 R14: the outer limit on `sdlc.py accept` is the larger of `SDLC_TIMEOUT` and the sum of
        its checks' own limits and ten minutes, so it never cuts off checks each within its limit; it
        stays `SDLC_TIMEOUT` when the checks can't be read."""
        folder = tmp_path / ".sdlc" / "work" / "001-x"
        folder.mkdir(parents=True)
        given = {}

        def fake(args, cwd, *, pinned=False, cpus=None, timeout=None):
            if args[0] == "checks":
                found = None if listed is None else {"checks": [{"timeout": n} for n in listed]}
                return (0 if found else 1), found, ""
            given[args[0]] = timeout
            return 1, None, "stopped here"

        monkeypatch.setattr(factory, "_sdlc", fake)
        monkeypatch.setattr(factory, "accept_base", lambda root, folder: None)
        assert "stopped here" in factory._accept_attempt(tmp_path, folder, "f0f0")[1]
        assert given == {"accept": limit}


    def test_sdlc_is_run_under_the_time_it_is_given(tmp_path, monkeypatch) -> None:
        """529 R14: `_sdlc()` hands its `timeout` to the process it starts, an hour without one."""
        seen = []

        def run(argv, **kwargs):
            seen.append(kwargs["timeout"])
            return subprocess.CompletedProcess(argv, 0, "{}", "")

        monkeypatch.setattr(factory, "sdlc_path", lambda: (tmp_path / "sdlc.py", None))
        monkeypatch.setattr(factory.subprocess, "run", run)
        real = getattr(factory._sdlc, "__wrapped__", factory._sdlc)
        real(["accept", "001"], tmp_path, timeout=6000)
        real(["ship", "001"], tmp_path)
        assert seen == [6000, factory.SDLC_TIMEOUT] and factory.SDLC_TIMEOUT == 3600


    '''
    s=s.replace("@needs_uv\n"+a, new+"@needs_uv\n"+a)
    s=s.replace('''         "worktree": None, "changed": None, "untracked": 0, "reused": None, "tail": []}
        ]  # fmt: skip
        assert factory.accept_build(tree, folder) == build''','''         "worktree": None, "changed": None, "untracked": 0, "reused": None, "timed_out": None,
             "tail": []}
        ]  # fmt: skip
        assert factory.accept_build(tree, folder) == build''')
    s=s.replace('''_named("So does it", "echo so far; tail -f README.md".replace("echo so far; ", ""),
                       "Timeout: 2")''','''_named("So does it", "tail -f README.md", "Timeout: 2")''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)

    p='tests/test_modules.py'; s=open(p,encoding='utf-8').read()
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    r('''    "    Scope: round\\n",
    ]
    ''','''    "    Scope: round\\n",
        # 529: a check out of time, named in the attempt's header; a `Timed out:` line a check printed
        # is indented, so never read as the record's.
        "ACCEPT: FAIL\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nBuild: abc\\nBy: train\\n"
        "Timed out: The tables match (300s), It builds (5s)\\n\\n"
        "- The tables match: timed out after 300s\\n    Timed out: nothing (1s)\\n\\n"
        "## Attempt 2\\n\\nVerdict: FAIL\\nBuild: abc\\n\\n- It broke: exit 1, failed\\n"
        "    Timed out: The tables match (300s)\\n",
    ]
    ''')
    r('''    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7) and output
        tail as''','''    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7), the checks
        that ran out of time (529 R9) and output tail as''')
    r('''    keys = ("verdict", "build", "exit", "command", "scope", "tail")
    ''','''    keys = ("verdict", "build", "exit", "command", "scope", "timed_out", "tail")
    ''')
    r('''    assert all("Exit: 7" not in str(a["exit"]) for a in ours), "a tail line is never the record's"
    ''','''    assert all("Exit: 7" not in str(a["exit"]) for a in ours), "a tail line is never the record's"
        named = [a["timed_out"] for a in ours]
        if text.startswith("ACCEPT: "):
            assert named == ["The tables match (300s), It builds (5s)", None], named
        else:
            assert set(named) == {None}, named
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    p='tests/in_process.py'; s=open(p,encoding='utf-8').read()
    r('''    def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None):
    ''','''    def _sdlc(
            args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None,
            timeout: int | None = None,
        ):  # fmt: skip
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    grep -n "^import\|^from" tests/test_land.py
    uv run --group dev pytest -q tests/test_land.py tests/test_modules.py -n 4 -k "out_of_time or no_timeout_reads or time_its_checks or time_it_is_given or both_gate_readers or factory_accept_records" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | cut -c1-200
Exit: 0
Output:
    E             three
    E
    E             timed out after 2s
    E
    E       assert (False)
    E        +  where False = <built-in method startswith of str object at 0x10effc290>('ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: df90be00dbc05169\nTimed out: It hangs (1s), So does it (2s)\n
    E        +    where <built-in method startswith of str object at 0x10effc290> = "ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: df90be00dbc05169\n\n- It hangs: exit None, failed\n    slow's o..
    FAILED tests/test_land.py::test_an_accept_is_given_the_time_its_checks_may_take[unread]
    FAILED tests/test_land.py::test_an_accept_is_given_the_time_its_checks_may_take[three-raised]
    FAILED tests/test_land.py::test_sdlc_is_run_under_the_time_it_is_given - Type...
    FAILED tests/test_land.py::test_an_accept_is_given_the_time_its_checks_may_take[one-default]
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\nExit: 0\n]
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: ./check.sh\nBuild: abc\nExit: 1\nSeconds: 3.0\n\nLast 80 line
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: PASS\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: make check\nExit: timeout\n\nLast 80 lines of its output:\n\n
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: ./round-check.sh\nScope: round\nExit: 0\n\nLast 80 lines of i
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: abc\nBy: train\nTimed out: The tables match (300s), It builds
    FAILED tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict
    FAILED tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out[precheck]
    FAILED tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out[accept]
    12 failed, 1 passed in 5.83s

### Call 43

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    def edit(p, pairs):
        s=open(p,encoding='utf-8').read()
        for a,b in pairs:
            assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    edit('scripts/run_records.py',[
    ('''SCOPE_RE = re.compile(r"^Scope: (round|land_rest)\\s*$")
    ''','''SCOPE_RE = re.compile(r"^Scope: (round|land_rest)\\s*$")
    # An accept attempt's checks that ran out of time, `<name> (<n>s)` each, in one that failed for
    # nothing else (529): the `Verdict: FAIL` above it stands, so a reader of verdicts alone still
    # reads checks that haven't passed.
    TIMED_OUT_RE = re.compile(r"^Timed out: (.+?)\\s*$")
    '''),
    ('''    attempt, `land_rest` for a landing's remainder, else `full`) and its output's tail,
        unindented (`tail`, [] for
        none), read by line''','''    attempt, `land_rest` for a landing's remainder, else `full`), the acceptance checks that ran
        out of time (`timed_out`, as `TIMED_OUT_RE` reads them, else None) and its output's tail,
        unindented (`tail`, [] for none), read by line'''),
    ('''                 "command": None, "scope": "full", "tail": []}
    ''','''                 "command": None, "scope": "full", "timed_out": None, "tail": []}
    '''),
    ('''            attempts[-1]["scope"] = m.group(1)
            elif attempts and TAIL_RE''','''            attempts[-1]["scope"] = m.group(1)
            elif attempts and (m := TIMED_OUT_RE.match(line)):
                attempts[-1]["timed_out"] = m.group(1)
            elif attempts and TAIL_RE'''),
    ])
    edit('plugins/factory/scripts/factory.py',[
    ('''    None when absent (484 R1), how many paths outside the change folders were untracked as it ran
        (`untracked`, 0 when absent), and its output's tail, unindented ([] for none)."""
    ''','''    None when absent (484 R1), how many paths outside the change folders were untracked as it ran
        (`untracked`, 0 when absent), the acceptance checks that ran out of time (`timed_out`, None
        when absent, 529), and its output's tail, unindented ([] for none)."""
    '''),
    ('''                             "untracked": 0, "reused": None, "tail": []})  # fmt: skip
    ''','''                             "untracked": 0, "reused": None, "timed_out": None,
                                 "tail": []})  # fmt: skip
    '''),
    ('''            attempts[-1]["reused"] = m.group(1)
            elif attempts and run_records.TAIL_RE''','''            attempts[-1]["reused"] = m.group(1)
            elif attempts and (m := run_records.TIMED_OUT_RE.match(line)):
                attempts[-1]["timed_out"] = m.group(1)
            elif attempts and run_records.TAIL_RE'''),
    ('''SDLC_TIMEOUT = 3600
    ''','''SDLC_TIMEOUT = 3600
    # What `accept_timeout()` allows an `accept` beyond its checks' own limits: starting `uv`, git's
    # reads, and ending a check that ran out.
    ACCEPT_SPARE = 600
    '''),
    ('''    args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None
    ) -> tuple[int, dict | None, str]:
        """Run `sdlc.py''','''    args: list[str], cwd: Path, *, pinned: bool = False, cpus: int | None = None,
        timeout: int | None = None,
    ) -> tuple[int, dict | None, str]:  # fmt: skip
        """Run `sdlc.py'''),
    ('''    over any value already there, for the acceptance checks `accept` runs (355 R11)."""
    ''','''    over any value already there, for the acceptance checks `accept` runs (355 R11); `timeout`,
        the seconds it may take, `SDLC_TIMEOUT` without one."""
    '''),
    ('''env=env, timeout=SDLC_TIMEOUT,
    ''','''env=env, timeout=timeout or SDLC_TIMEOUT,
    '''),
    ('''def _accept_attempt(
    ''','''def accept_timeout(root: Path, folder: Path) -> int:
        """The seconds `sdlc.py accept` may take on change `folder` (529 R14): what its checks' limits
        add up to, as `sdlc.py checks` gives them, and `ACCEPT_SPARE`, never under `SDLC_TIMEOUT`, so
        checks each within its limit are never cut off with nothing recorded. `SDLC_TIMEOUT` when
        they can't be read."""
        _, found, _ = _sdlc(["checks", folder.name], root)
        limits = sum(c.get("timeout") or 0 for c in (found or {}).get("checks") or [])
        return max(SDLC_TIMEOUT, limits + ACCEPT_SPARE) if limits else SDLC_TIMEOUT


    def _accept_attempt(
    '''),
    ('''    run, each holding its weight in the machine's pool. `sdlc.py accept`'s JSON with the
        `verdict`, `attempt` and `to`; or why nothing was recorded."""
    ''','''    run, each holding its weight in the machine's pool. A check stopped at its limit is recorded
        as timed out, and a run that only timeouts kept from passing names them in its header (529
        R8). `sdlc.py accept`'s JSON with the `verdict`, `attempt` and `to`; or why nothing was
        recorded."""
    '''),
    ('''    code, found, said = _sdlc(["accept", folder.name, *told], root, cpus=cpus)
    ''','''    code, found, said = _sdlc(
            ["accept", folder.name, *told], root, cpus=cpus, timeout=accept_timeout(root, folder)
        )
    '''),
    ('''    lines = []
        for check in found.get("checks") or []:
            mark = "passed" if check.get("passed") else "failed"
            left = f", left {', '.join(check['left'])}" if check.get("left") else ""
            lines.append(f"- {check.get('name')}: exit {check.get('exit')}, {mark}{left}\\n")
    ''','''    lines, late = [], []
        for check in found.get("checks") or []:
            mark = f"exit {check.get('exit')}, {'passed' if check.get('passed') else 'failed'}"
            if check.get("timed_out"):
                mark = f"timed out after {check.get('timeout')}s"
                late.append(f"{check.get('name')} ({check.get('timeout')}s)")
            left = f", left {', '.join(check['left'])}" if check.get("left") else ""
            lines.append(f"- {check.get('name')}: {mark}{left}\\n")
    '''),
    ('''    attempt, why = _write_accept(root, folder, verdict, f"Verdict: {verdict}", build, lines, by)
    ''','''    timed_out = ", ".join(late) if found.get("timed_out") else None
        attempt, why = _write_accept(
            root, folder, verdict, f"Verdict: {verdict}", build, lines, by, timed_out
        )
    '''),
    ('''    by: str | None = None,
    ) -> tuple[int, str | None]:
        """Add an attempt to `build/land-accept.md`''','''    by: str | None = None,
        timed_out: str | None = None,
    ) -> tuple[int, str | None]:
        """Add an attempt to `build/land-accept.md`'''),
    ('''    takes for a verdict), its `Build:`, `by` (`PRECHECK_BY`, `TRAIN_BY` or `AUTOPILOT_BY`) when
        given, and `lines`. The''','''    takes for a verdict), its `Build:`, `by` (`PRECHECK_BY`, `TRAIN_BY` or `AUTOPILOT_BY`) when
        given, its `Timed out:` line when `timed_out` names the checks that ran out of time
        (`run_records.TIMED_OUT_RE`), and `lines`. The'''),
    ('''    by_line = f"{by}\\n" if by else ""
        section = f"## Attempt {attempt}\\n\\n{mark}\\nBuild: {build}\\n{by_line}\\n" + (
    ''','''    by_line = f"{by}\\n" if by else ""
        late = f"Timed out: {timed_out}\\n" if timed_out else ""
        section = f"## Attempt {attempt}\\n\\n{mark}\\nBuild: {build}\\n{by_line}{late}\\n" + (
    '''),
    ])
    EOF
    uv run --group dev pytest -q tests/test_land.py tests/test_modules.py -n 4 -k "out_of_time or no_timeout_reads or time_its_checks or time_it_is_given or both_gate_readers or factory_accept_records" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | cut -c1-200
Exit: 0
Output:
    13 passed in 6.37s

### Call 44

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -n 'if found.get("timed_out") else None\|return max(SDLC_TIMEOUT' plugins/factory/scripts/factory.py; grep -n 'attempts\[-1\]\["timed_out"\]' scripts/run_records.py plugins/factory/scripts/factory.py; grep -n '^    late = f"Timed' plugins/factory/scripts/factory.py
Exit: 0
Output:
    11248:    return max(SDLC_TIMEOUT, limits + ACCEPT_SPARE) if limits else SDLC_TIMEOUT
    11285:    timed_out = ", ".join(late) if found.get("timed_out") else None
    scripts/run_records.py:2934:            attempts[-1]["timed_out"] = m.group(1)
    plugins/factory/scripts/factory.py:5315:            attempts[-1]["timed_out"] = m.group(1)
    11314:    late = f"Timed out: {timed_out}\n" if timed_out else ""

### Call 45

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_modules.py -n 4 -k "out_of_time or time_its_checks or both_gate_readers" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | grep -v "^E    *$" | cut -c1-160 | grep -E "FAILED|Assert|passed"
Exit: 0
Output:
    E       AssertionError: assert [{'verdict': ...': None, ...}] == [{'verdict': ...': None, ...}]
    E       AssertionError: assert {'accept': 3600} == {'accept': 6000}
    E       AssertionError:
    E       AssertionError:
    FAILED tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike[ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: abc\nBy: train\nTimed
    FAILED tests/test_land.py::test_an_accept_is_given_the_time_its_checks_may_take[three-raised]
    FAILED tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out[accept]
    FAILED tests/test_land.py::test_a_check_out_of_time_is_recorded_as_timed_out[precheck]
    4 failed, 6 passed in 12.76s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_land.py -n 4 -k "no_timeout_reads" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-160 | head -8
Exit: 0
Output:
            passed = f"## Attempt 1\n\nVerdict: PASS\nBuild: {first}\n\n- It runs: exit 0, passed\n    three\n"
    >       assert record.read_text(encoding="utf-8") == f"ACCEPT: PASS\n\n{passed}"
    E       AssertionError: assert 'ACCEPT: PASS...\n    three\n' == 'ACCEPT: PASS...\n    three\n'
    E
    E         Skipping 56 identical leading characters in diff, use -v to show
    E           55d4cf3e1
    E         + Timed out: None
    E

### Call 47

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_modules.py -n 6 -k "accept or check or gate_readers or time_it_is" 2>&1 | tail -4
Exit: 0
Output:
    bringing up nodes...

    ....................................................................     [100%]
    68 passed in 15.16s

### Call 48

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 2895,2925p tests/test_train.py; sed -n 3018,3070p tests/test_train.py; sed -n 3205,3300p tests/test_train.py; grep -n "^def _three\|^def _begin\|^def _repo\|^def _ready\|^def _checks\|^def _move\|^def _to_the_stack\|^def _closes\|^def _step" -A22 tests/test_train.py | head -230
Exit: 0
Output:
    4050-    drive_train(factory, root, capsys, trees, by, until=lambda o: o.get("next") == "stack")
    4051-
    4052-
    4053-@needs_uv
    4054-def test_begin_records_each_changes_approved_checks(tmp_path, capsys) -> None:
    4055-    """185 R1: `--begin` records each change's `checks_sha` (its `checks.md`'s sha256, or null
    4056-    with none) and its `checks`, each name and command as `sdlc.py preflight` gives them."""
    4057-    root = _repo(tmp_path, check="true")
    4058-    checked = _ready(root, "checked", {"checked.txt": "checked\n"})
    4059-    plain = _ready(root, "plain", {"plain.txt": "plain\n"})
    4060-    path = _checks(
    4061-        checked, ("Its file", "test -f checked.txt"), ("Says it", "grep -q c checked.txt")
    4062-    )
    4063-    _begin(root, capsys, "person")
    4064-    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    4065-    mine, other = state["changes"][checked.name], state["changes"][plain.name]
    4066-    assert mine["checks_sha"] == _sha(path), mine
    4067-    assert mine["checks"] == [
    4068-        {"name": "Its file", "command": "test -f checked.txt"},
    4069-        {"name": "Says it", "command": "grep -q c checked.txt"},

### Call 49

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    def edit(p, pairs):
        s=open(p,encoding='utf-8').read()
        for a,b in pairs:
            assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    a='''@pytest.mark.parametrize(
        ("entry", "given"),
        [
            (None, None),
            ({"on": None, "stacking": None}, None),
    '''
    edit('tests/test_train.py',[(a,'''def _slow_once_stacked(tmp_path: Path) -> tuple[Path, list[Path], Path]:
        """Two ready changes, aa and bb; bb's check passes alone and, once aa is under it, outlives
        the second it asks for until `warm` exists, as a check does whose first build is slow."""
        root, trees = _three(tmp_path, check="true", n=2)
        warm = tmp_path / "warm"
        (_folder(trees[1]) / "checks.md").write_text(
            "# Checks\\n\\n> Acceptance checks.\\n\\n## The tables match\\n\\nTimeout: 1\\n\\n"
            f"```sh\\ntest ! -f aa.txt || test -f '{warm.as_posix()}' || sleep 5\\n```\\n",
            encoding="utf-8",
        )
        return root, trees, warm


    @needs_uv
    @pytest.mark.parametrize("then", ["run it again", "leave it out"])
    def test_a_stacked_check_out_of_time_pauses_the_train(tmp_path, capsys, monkeypatch, then) -> None:
        """529 R11, R12: change 2's check passes alone and runs out of time once stacked: the loop
        stops with cause `review`, ejecting nothing, and says it ran out of time, which check, its
        limit and the record, never that it failed or to ship it by hand; its way on is that rerun
        first, then leaving it out. A rerun that passes lands both with no ejection; the landing
        rerun instead leaves change 2 out, as any review stop does."""
        root, trees, warm = _slow_once_stacked(tmp_path)
        fake_claude(tmp_path, monkeypatch)
        _to_the_stack(root, capsys, trees)
        code, out, _ = _loop(root, capsys)
        assert code == 1 and not out["ejected"], out
        stopped = out["stopped"]
        two = trees[1].name
        assert (stopped["next"], stopped["cause"], stopped["change"]) == ("eject", "review", two), out
        why = stopped["reason"]
        for said in ("ran out of time", "The tables match (1s)", "build/land-accept.md",
                     "run them again", "raise the limit"):  # fmt: skip
            assert said in why, why
        assert "failed" not in why and "ship it by hand" not in why, why
        way = stopped["way_on"]
        assert way.startswith("factory.py accept 002, then rerun /sdlc-factory:land"), way
        assert way.index("factory.py accept 002") < way.index("leave 002 out"), way
        if then == "run it again":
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


    @needs_uv
    def test_a_timeout_beside_another_fault_isnt_only_a_rerun(tmp_path, capsys, monkeypatch) -> None:
        """529 R12: with another problem in the round, running the checks again wouldn't land the
        change, so the reading gives no timeout to run again and the way on doesn't offer it."""
        root, trees, _ = _slow_once_stacked(tmp_path)
        _to_the_stack(root, capsys, trees)
        late = drive_train(factory, root, capsys, until=lambda r: r.get("next") == "eject")[-1]
        assert late["timed_out"] == "The tables match (1s)", late
        monkeypatch.setattr(factory, "edit_problems", lambda root, folder: ["an agent edited spec.md"])
        code, both = _run(capsys, factory.train.cmd_train, root)
        assert both["next"] == "eject" and not both.get("timed_out"), both
        assert "ran out of time" in both["reason"] and "edited spec.md" in both["reason"], both
        stopped = factory.train._run_plan(root, both)[1]
        assert "factory.py accept" not in stopped["way_on"], stopped


    '''+a),
    ('''@pytest.mark.portable
    def test_harmless_never_clears_a_command_off_the_list(''','''@pytest.mark.portable
    @pytest.mark.parametrize(
        ("before", "after", "told"),
        [
            (None, 600, "Its file: \\"test -f bb.txt\\" (limit 600s)"),
            (600, 900, "Its file: \\"test -f bb.txt\\" (limit 900s)"),
            (600, None, "Its file: \\"test -f bb.txt\\""),
            (None, None, None),
            (600, 600, None),
        ],
        ids=["added", "changed", "removed", "never-had-one", "kept"],
    )
    def test_a_changed_limit_is_a_changed_check(tmp_path, monkeypatch, before, after, told) -> None:
        """529 R15: a check whose own `Timeout:` line was added, changed or removed since the yes is
        an edited check: the approver judges it, told the limit, before it runs unattended. An entry
        from before 529 holds no limits, and reads as a check that set none; a check whose limit is
        the repo's is never edited by the repo's moving."""
        own = {} if after is None else {"timeout": after}
        current = [{**APPROVED[0], "timeout": 1200, "timeout_set": False, **own}]
        if own:
            current[0]["timeout_set"] = True
        other = {"name": "Says it", "command": "grep -q bb bb.txt", "timeout": 1200,
                 "timeout_set": False}  # fmt: skip
        tree, folder, mine = _judging(tmp_path, monkeypatch, [*current, other])
        kept = {"name": other["name"], "command": other["command"]}
        mine["checks"] = [{**APPROVED[0], **({} if before is None else {"timeout": before})}, kept]
        found = factory.landing.checks_clearance(tree, folder, mine)
        assert found["changed"] == ([{**APPROVED[0], **own}] if told else []), found
        assert (found["clear"], found["step"]) == (False, "checks"), found
        if told is None:
            return
        monkeypatch.setattr(factory.train, "train_names", lambda root, folder: ({}, mine))
        prompt = factory._land_task(tree, folder, "land-checks", "approver")[0]
        assert f"Added or edited: {told}. Removed" in prompt, prompt
        assert prompt.count(f"(limit {before}s)") == (0 if before is None else 2), prompt
        _judged(folder, "CHECKS: HARMLESS\\n\\nIt only reads.\\n")
        assert factory.landing.checks_clearance(tree, folder, mine)["clear"], "read-only, and judged"


    @pytest.mark.portable
    def test_harmless_never_clears_a_command_off_the_list('''),
    ])
    edit('tests/test_land.py',[('''@needs_uv
    def test_land_check_shows_each_changes_checks_cases_notes_decisions_and_recovery(
    ''','''@needs_uv
    def test_the_landing_shows_a_limit_a_check_sets(tmp_path, capsys) -> None:
        """529 R16: the question shows a check's own limit right after its command; one that sets none
        reads as it did, whatever the repo's default."""
        root = _repo(tmp_path)
        _config(root, "[checks]\\ntimeout = 900\\n")
        tree = _ready(root, "slow", "slow's one")
        (_folder(tree) / "checks.md").write_text(
            CHECKS + "\\n" + _named("The tables match", "true", "Timeout: 1200"), encoding="utf-8"
        )
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert "  - It runs: true\\n  - The tables match: true (limit 1200s)" in batch["shown"]
        assert batch["batch"][0]["checks"] == [
            {"name": "It runs", "command": "true", "passed": False, "warning": None},
            {"name": "The tables match", "command": "true", "passed": False, "warning": None,
             "timeout": 1200},
        ]  # fmt: skip


    @needs_uv
    def test_land_check_shows_each_changes_checks_cases_notes_decisions_and_recovery(
    ''')])
    edit('tests/test_autopilot.py',[('''def test_autopilot_takes_precheck(tmp_path, capsys, monkeypatch) -> None:
    ''','''def test_autopilot_holds_a_check_out_of_time_and_never_reruns_it(tmp_path, monkeypatch) -> None:
        """529 R13: a change whose own `accept` ran out of time is held saying so, one that failed in
        the words it was; one whose record on the build as it stands already says it ran out of time
        (`precheck`'s) is held with nothing run again. Each is only the person's to run again."""
        late, broke, before = "008-late", "009-broke", "010-before"
        names = [late, broke, before]
        state = {"changes": {n: {"worktree": str(tmp_path)} for n in names}}
        check = [{"name": "It builds", "command": "true"}]
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: (check, None))
        monkeypatch.setattr(factory, "accept_build", lambda root, folder: "f0f0")
        record = tmp_path / ".sdlc" / "work" / before / "build" / "land-accept.md"
        record.parent.mkdir(parents=True)
        record.write_text(
            "ACCEPT: FAIL\\n\\n## Attempt 1\\n\\nVerdict: FAIL\\nBuild: f0f0\\nBy: precheck\\n"
            "Timed out: It builds (300s)\\n\\n- It builds: timed out after 300s\\n",
            encoding="utf-8",
        )
        calls: list[list[str]] = []

        def step(main, argv, cwd):
            calls.append(list(argv))
            out = {"verdict": "FAIL", "timed_out": argv[1] == "008"}
            return {"argv": list(argv), "code": 1, "out": out, "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.land_batch(tmp_path, state, names)
        assert calls == [["accept", "008"], ["accept", "009"]], calls
        assert got["held"] == {
            late: "its acceptance checks timed out",
            broke: "its acceptance checks didn't pass",
            before: "its acceptance checks timed out",
        }, got["held"]


    def test_autopilot_takes_precheck(tmp_path, capsys, monkeypatch) -> None:
    ''')])
    EOF
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py -n 6 -k "out_of_time or another_fault or changed_limit or limit_a_check_sets or acceptance_checks_as_stacked" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-220
Exit: 0
Output:
    E       AssertionError: {'clear': False, 'step': 'checks', 'why': 'checks.md changed since the yes: the approver judges what changed', 'sha': '3802a7ffc5d5b604040df9f206e7b60555b59cc887e3c1f17af25b5bd442abdb', ...}
    E       assert [] == [{'name': 'It...imeout': 600}]
    E
    E         Right contains one more item: {'name': 'Its file', 'command': 'test -f bb.txt', 'timeout': 600}
    E         Use -v to get more diff
            limit and the record, never that it failed or to ship it by hand; its way on is that rerun
    E           AssertionError: its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand
    E           assert 'ran out of time' in 'its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand'
            limit and the record, never that it failed or to ship it by hand; its way on is that rerun
    E           AssertionError: its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand
    E           assert 'ran out of time' in 'its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand'
    FAILED tests/test_autopilot.py::test_autopilot_holds_a_check_out_of_time_and_never_reruns_it
    FAILED tests/test_train.py::test_a_changed_limit_is_a_changed_check[changed]
    FAILED tests/test_train.py::test_a_changed_limit_is_a_changed_check[removed]
    FAILED tests/test_land.py::test_the_landing_shows_a_limit_a_check_sets - asse...
    FAILED tests/test_train.py::test_a_timeout_beside_another_fault_isnt_only_a_rerun
    FAILED tests/test_train.py::test_a_changed_limit_is_a_changed_check[added] - ...
    FAILED tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train[run it again]
    FAILED tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train[leave it out]
    8 failed, 5 passed in 11.58s

### Call 50

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    def edit(p, pairs):
        s=open(p,encoding='utf-8').read()
        for a,b in pairs:
            assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    edit('plugins/factory/scripts/landing.py',[
    ('''    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), and its `warning`, the
        line `sdlc.py` wrote of it, else None (`warnings_by_check()`, 511 R7), its person's steps
    ''','''    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its `warning`, the
        line `sdlc.py` wrote of it, else None (`warnings_by_check()`, 511 R7), and its `timeout` when
        it sets its own (`own_limit()`, 529), its person's steps
    '''),
    ('''                    "warning": warned.get(c["name"])} for c in checks],
    ''','''                    "warning": warned.get(c["name"]), **own_limit(c)} for c in checks],
    '''),
    ('''            f"{k['name']}: {k['command']}"
                + (" (passed''','''            f"{k['name']}: {k['command']}{limit_said(k)}"
                + (" (passed'''),
    ('''has: its checks (each passed one saying so,''','''has: its checks (one with its own limit saying it, each passed one saying so,'''),
    ('''def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
        """Each acceptance check as `sdlc.py preflight` gives it (`acceptance()`, the parser `sdlc.py
        accept` runs them with), `name` and `command`; or why they can't be read."""
    ''','''def own_limit(check: dict) -> dict:
        """`{"timeout": <seconds>}` for a check, as `sdlc.py` gives it, whose own `Timeout:` line set
        its limit, else empty (529 R15): the repo's default is no part of a check, so moving it never
        makes an unchanged one read as edited."""
        return {"timeout": check["timeout"]} if check.get("timeout_set") else {}


    def limit_said(check: dict) -> str:
        """` (limit <n>s)` for a check that sets its own limit (`own_limit()`), else nothing."""
        return f" (limit {check['timeout']}s)" if check.get("timeout") else ""


    def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
        """Each acceptance check as `sdlc.py preflight` gives it (`acceptance()`, the parser `sdlc.py
        accept` runs them with), `name`, `command` and the `timeout` it sets, if it does
        (`own_limit()`); or why they can't be read."""
    '''),
    ('''    return [{"name": c["name"], "command": c["command"]} for c in part.get("checks") or []], None
    ''','''    return [{"name": c["name"], "command": c["command"], **own_limit(c)}
                for c in part.get("checks") or []], None  # fmt: skip
    '''),
    ('''    added or edited (`changed`: a name and command not among the approved) must each pass
    ''','''    added or edited (`changed`: a name, command and own limit not among the approved, 529 R15)
        must each pass
    '''),
    ('''    pairs = {(c["name"], c["command"]) for c in approved}
        now = {(c["name"], c["command"]) for c in current}
        out["current"] = current
        out["changed"] = [c for c in current if (c["name"], c["command"]) not in pairs]
        out["removed"] = [c for c in approved if (c["name"], c["command"]) not in now]
    ''','''
        def key(check: dict) -> tuple:
            return check["name"], check["command"], check.get("timeout")

        before, now = {key(c) for c in approved}, {key(c) for c in current}
        out["current"] = current
        out["changed"] = [c for c in current if key(c) not in before]
        out["removed"] = [c for c in approved if key(c) not in now]
    '''),
    ('''def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
        """The latest accept attempt's verdict when it ran on the build as it stands, else None.
        `settled` reads a landing round already reviewed, as `_land_gate_state()` does: its verdict
        stands whatever `HEAD` is now, which the landing's own record and later rebases move."""
        record = factory.read_gate_file(factory.accept_path(folder)) or {"attempts": []}
        last = record["attempts"][-1] if record["attempts"] else None
        ran_on = last and (settled or last["build"] == factory.accept_build(root, folder))
        return last["verdict"] if ran_on else None
    ''','''def _accept_last(root: Path, folder: Path, settled: bool = False) -> dict | None:
        """The latest accept attempt (`factory.read_gate_file()`) when it ran on the build as it
        stands, else None. `settled` reads a landing round already reviewed, as `_land_gate_state()`
        does: its verdict stands whatever `HEAD` is now, which the landing's own record and later
        rebases move."""
        record = factory.read_gate_file(factory.accept_path(folder)) or {"attempts": []}
        last = record["attempts"][-1] if record["attempts"] else None
        ran_on = last and (settled or last["build"] == factory.accept_build(root, folder))
        return last if ran_on else None


    def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
        """`_accept_last()`'s verdict, else None."""
        return (_accept_last(root, folder, settled) or {}).get("verdict")
    '''),
    ('''    the round under way: the one reading of whether a landing review passed, which
        `resolution_signals()` asks too, `settled` (see `_land_gate_state()`)."""
    ''','''    the round under way: the one reading of whether a landing review passed, which
        `resolution_signals()` asks too, `settled` (see `_land_gate_state()`). Its `timed_out` names
        the acceptance checks that ran out of time when nothing else failed among them, else None: a
        problem still, worded apart from a failure, since running them again may be all it needs
        (529 R11)."""
    '''),
    ('''    accept = _accept_state(root, folder, settled) if has_checks else "PASS"
        if accept == "FAIL":
            problems.append(
                f"its acceptance checks failed on the change as rebased, in "
                f"{factory.accept_path(folder).relative_to(folder).as_posix()}: ship it by hand"
            )
    ''','''    ran = (_accept_last(root, folder, settled) or {}) if has_checks else {"verdict": "PASS"}
        accept, timed_out = ran.get("verdict"), ran.get("timed_out")
        where = factory.accept_path(folder).relative_to(folder).as_posix()
        if accept == "FAIL" and timed_out:
            problems.append(
                f"its acceptance checks ran out of time on the change as rebased: {timed_out}, in "
                f"{where}: run them again, or raise the limit ([checks] timeout on the base branch, or "
                "the check's own Timeout: line)"
            )
        elif accept == "FAIL":
            problems.append(
                f"its acceptance checks failed on the change as rebased, in {where}: ship it by hand"
            )
    '''),
    ('''           "resolved": resolved, "gate": gate, "accept": accept,
    ''','''           "resolved": resolved, "gate": gate, "accept": accept, "timed_out": timed_out,
    '''),
    ])
    edit('plugins/factory/scripts/factory.py',[
    ('''            return "; ".join(f"{c['name']}: {json.dumps(c['command'])}" for c in checks) or "none"
    ''','''            return "; ".join(
                    f"{c['name']}: {json.dumps(c['command'])}{landing.limit_said(c)}" for c in checks
                ) or "none"  # fmt: skip
    '''),
    ])
    edit('plugins/factory/scripts/train.py',[
    ('''    def ejecting(name: str, why: str, cause: str) -> int:
            """The change at fault, and why (R16): `gate`, the first red prefix's last change;
            `review`, a landing round that stops; `refusal`, a landing command's own."""
            state["changes"][name].update(fault=why, fault_cause=cause)
            return done("eject", name, reason=why, cause=cause)
    ''','''    def ejecting(name: str, why: str, cause: str, **more) -> int:
            """The change at fault, and why (R16): `gate`, the first red prefix's last change;
            `review`, a landing round that stops; `refusal`, a landing command's own."""
            state["changes"][name].update(fault=why, fault_cause=cause)
            return done("eject", name, reason=why, cause=cause, **more)
    '''),
    ('''            return ejecting(name, "; ".join(verdict["problems"]), "review")
    ''','''            # Only checks out of time, alone in the round: running them again may land it (529 R12).
                only = verdict["timed_out"] if len(verdict["problems"]) == 1 else None
                late = {"timed_out": only} if only else {}
                return ejecting(name, "; ".join(verdict["problems"]), "review", **late)
    '''),
    ('''    if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:
            return stop(
                reading.get("reason") or f"the train names a fault in {name}",
                f"{RERUN} to leave {num} out and go on, or {PUT_BACK}",
            )
    ''','''    if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:
            # Checks that only ran out of time may pass a second run, which is the person's to choose:
            # one can be a paid build (529 R12). A passing one is read as any other, and lands it.
            again = f"factory.py accept {num}, then {RERUN}; or " if reading.get("timed_out") else ""
            return stop(
                reading.get("reason") or f"the train names a fault in {name}",
                f"{again}{RERUN} to leave {num} out and go on, or {PUT_BACK}",
            )
    '''),
    ])
    edit('plugins/factory/scripts/autopilot.py',[
    ('''    """Land `names` as a train by autopilot: each one's read-only checks run first (`accept`),
        unless its accept record is already a current `PASS` (`precheck`'s, 308), then
    ''','''    """Land `names` as a train by autopilot: each one's read-only checks run first (`accept`),
        unless its accept record is already a current `PASS` (`precheck`'s, 308); one whose checks ran
        out of time is held, there or in that record, and never run again (529 R13): only the person
        weighs another run. Then
    '''),
    ('''        if (
                factory.landing._checks_now(folder, tree)[0]
                and factory.landing._accept_state(tree, folder) != "PASS"
            ):
                result''','''        if (
                factory.landing._checks_now(folder, tree)[0]
                and factory.landing._accept_state(tree, folder) != "PASS"
            ):
                if (factory.landing._accept_last(tree, folder) or {}).get("timed_out"):
                    held[name] = CHECKS_TIMED_OUT
                    continue
                result'''),
    ('''            if _failed(result) or (result["out"] or {}).get("verdict") not in (None, "PASS"):
                    held[name] = "its acceptance checks didn't pass"
    ''','''            if _failed(result) or (result["out"] or {}).get("verdict") not in (None, "PASS"):
                    late = (result["out"] or {}).get("timed_out")
                    held[name] = CHECKS_TIMED_OUT if late else "its acceptance checks didn't pass"
    '''),
    ('''def land_batch(main: Path''','''# Why a change whose own acceptance checks ran out of time is held.
    CHECKS_TIMED_OUT = "its acceptance checks timed out"


    def land_batch(main: Path'''),
    ])
    EOF
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py -n 6 -k "out_of_time or another_fault or changed_limit or limit_a_check_sets or acceptance_checks_as_stacked" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-220
Exit: 0
Output:
    13 passed in 13.59s

### Call 51

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -n 'accept == "FAIL" and timed_out\|return check\["name"\], check\["command"\]\|^    return f" (limit' plugins/factory/scripts/landing.py; grep -n 'again = f"factory' plugins/factory/scripts/train.py; grep -n 'CHECKS_TIMED_OUT if late' plugins/factory/scripts/autopilot.py; sed -n 1,3p plugins/factory/scripts/landing.py
Exit: 0
Output:
    2207:    return f" (limit {check['timeout']}s)" if check.get("timeout") else ""
    2279:        return check["name"], check["command"], check.get("timeout")
    3703:    if accept == "FAIL" and timed_out:
    1680:        again = f"factory.py accept {num}, then {RERUN}; or " if reading.get("timed_out") else ""
    1530:                held[name] = CHECKS_TIMED_OUT if late else "its acceptance checks didn't pass"
    """landing — the factory's landing, apart from `factory.py` so a review can name it.

    What lives here is the factory's one place that commits: `land` (`cmd_land()`,

### Call 52

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py -n 6 -k "out_of_time_pauses or changed_limit or never_reruns" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200
Exit: 0
Output:
    E         Use -v to get more diff
            limit and the record, never that it failed or to ship it by hand; its way on is that rerun
    E           AssertionError: its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand
    E           assert 'ran out of time' in 'its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand'
            limit and the record, never that it failed or to ship it by hand; its way on is that rerun
    E           AssertionError: its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand
    E           assert 'ran out of time' in 'its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand'
            """529 R13: a change whose own `accept` ran out of time is held saying so, one that failed in
    E       AssertionError: [['accept', '008'], ['accept', '009'], ['accept', '010']]
    E       assert [['accept', '...cept', '010']] == [['accept', '...cept', '009']]
    E
    E         Left contains one more item: ['accept', '010']
    E         Use -v to get more diff
    FAILED tests/test_train.py::test_a_changed_limit_is_a_changed_check[added] - ...
    FAILED tests/test_train.py::test_a_changed_limit_is_a_changed_check[changed]
    FAILED tests/test_train.py::test_a_changed_limit_is_a_changed_check[removed]
    FAILED tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train[leave it out]
    FAILED tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train[run it again]
    FAILED tests/test_autopilot.py::test_autopilot_holds_a_check_out_of_time_and_never_reruns_it
    6 failed, 2 passed in 5.75s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_land.py -n 6 -k "out_of_time_pauses or limit_a_check_sets" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       assert '  - It runs: true\n  - The tables match: true (limit 1200s)' in "001-slow — slow\n  Impact: minor (its approver's)\n  Acceptance checks:\n  - It runs: true\n  - The tables match: true"
            limit and the record, never that it failed or to ship it by hand; its way on is that rerun
            assert "failed" not in why and "ship it by hand" not in why, why
    E       AssertionError: rerun /sdlc-factory:land to leave 002 out and go on, or train --stop to put every change not landed back
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x10a0fc990>('factory.py accept 002, then rerun /sdlc-factory:land')
    E        +    where <built-in method startswith of str object at 0x10a0fc990> = 'rerun /sdlc-factory:land to leave 002 out and go on, or train --stop to put every change not landed back'.startswith
            limit and the record, never that it failed or to ship it by hand; its way on is that rerun
            assert "failed" not in why and "ship it by hand" not in why, why
    E       AssertionError: rerun /sdlc-factory:land to leave 002 out and go on, or train --stop to put every change not landed back
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x10a37faf0>('factory.py accept 002, then rerun /sdlc-factory:land')
    E        +    where <built-in method startswith of str object at 0x10a37faf0> = 'rerun /sdlc-factory:land to leave 002 out and go on, or train --stop to put every change not landed back'.startswith
    FAILED tests/test_land.py::test_the_landing_shows_a_limit_a_check_sets - asse...
    FAILED tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train[run it again]
    FAILED tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train[leave it out]
    3 failed in 6.05s

### Call 54

Command:
    grep -n 'def limit_said' -A3 plugins/factory/scripts/landing.py; git diff plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/autopilot.py | grep "^[-+]"
Exit: 0
Output:
    -            f"{factory.accept_path(folder).relative_to(folder).as_posix()}: ship it by hand"
    +            f"its acceptance checks failed on the change as rebased, in {where}: ship it by hand"
    -           "resolved": resolved, "gate": gate, "accept": accept,
    +           "resolved": resolved, "gate": gate, "accept": accept, "timed_out": timed_out,
    --- a/plugins/factory/scripts/train.py
    +++ b/plugins/factory/scripts/train.py
    -    def ejecting(name: str, why: str, cause: str) -> int:
    +    def ejecting(name: str, why: str, cause: str, **more) -> int:
    -        return done("eject", name, reason=why, cause=cause)
    +        return done("eject", name, reason=why, cause=cause, **more)
    -            return ejecting(name, "; ".join(verdict["problems"]), "review")
    +            # Only checks out of time, alone in the round: running them again may land it (529 R12).
    +            only = verdict["timed_out"] if len(verdict["problems"]) == 1 else None
    +            late = {"timed_out": only} if only else {}
    +            return ejecting(name, "; ".join(verdict["problems"]), "review", **late)
    +        # Checks that only ran out of time may pass a second run, which is the person's to choose:
    +        # one can be a paid build (529 R12). A passing one is read as any other, and lands it.
    +        again = f"factory.py accept {num}, then {RERUN}; or " if reading.get("timed_out") else ""
    -            f"{RERUN} to leave {num} out and go on, or {PUT_BACK}",
    +            f"{again}{RERUN} to leave {num} out and go on, or {PUT_BACK}",

### Call 55

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'; s=open(p,encoding='utf-8').read()
    i=s.index('has: its checks (one with its own limit'); print(s[i-120:i+330])
    EOF
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py -n 6 -k "out_of_time or another_fault or changed_limit or limit_a_check_sets or acceptance_checks_as_stacked" 2>&1 | tail -2
    sed -n 84,110p docs/REFERENCE.md; sed -n 140,156p docs/REFERENCE.md; sed -n 108,122p docs/REFERENCE.md; grep -n "ship it by hand" docs/REFERENCE.md plugins/factory/README.md docs/*.md | cut -c1-200; grep -n "as_stacked\|as stacked" plugins/factory/README.md docs/*.md | cut -c1-180; sed -n 220,226p plugins/factory/README.md; grep -n "Autopilot" plugins/factory/README.md | head; cat docs/FEATURES.md | grep -n "metrics.stop\|key \|config key" | head
Exit: 0
Output:
    docs/REFERENCE.md:1244:again as stacked or a refused push, recording the stop and the way on in the change's
    docs/REFERENCE.md:1409:never keep a batch from approving itself; the train still runs them again as stacked. A failing
    docs/REFERENCE.md:2230:build's `precheck`'s, run or held, marked `By: precheck`; the train loop's, on a change as stacked,
      land-<n>`, and the loop's output says so), and stops only where you're needed (any other ejection, a train stop, a red
      build, checks changed since your yes that the script's read-only list and the approver haven't
      both cleared, a refused push, a deploy that stopped, a command or agent that fails), naming
      why and the way on. When the base branch names `[commands] land_deploy`, each change's
      `sdlc.py close` runs its deploy after its close (the factory runs none of its own), every
      change carries a `deploy` signal so the batch never passes itself, and the question's details name
      the command. A deploy that stopped (any exit but 0, a timeout, or one that never ran) stops the
    233:  run), else its last line. Do that step, then the same two. Autopilot ends its run at either.
    921:approved spec. Autopilot holds a change at `direct` for you.
    1007:`Findings seen:`. Autopilot never answers a finding, and holds a change that carries one.
    1085:the same way. Autopilot never runs a session on Fable: `--begin` refuses while `[models]` names
    1446:## Autopilot
    1659:Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
    1775:- **Autopilot's state and run lock in the git common dir** (`AUTOPILOT_STATE`,
    8:script command and config key is listed with its use by `sdlc.py retro`'s `surface`, not here
    206:- **`Sdlc-AfterGate`**: the stops typed after a skill's WAIT was answered, its approval given, by skill; the key keeps its name. Specified: `scripts/metrics.py`. Depends on: `WAIT`, `approval`.
    228:- **`surface`**: every skill, script command and config key, built from the code, with its use in the window. Specified: `scripts/retro.py`. Depends on: `Sdlc-Skill`, `Sdlc-Tool`.

### Call 56

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -n -i "read-only list\|didn't pass\|acceptance check" plugins/factory/README.md plugins/factory/skills/autopilot/SKILL.md plugins/factory/prompts/orienting.md docs/PROCESS.md docs/CONTRIBUTING.md README.md | cut -c1-200; sed -n 1446,1540p plugins/factory/README.md | grep -n -i "hold" | cut -c1-200; sed -n 1236,1250p docs/REFERENCE.md; sed -n 2224,2236p docs/REFERENCE.md; sed -n 76,90p plugins/factory/skills/land/SKILL.md; sed -n 116,124p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    depends on), or those named: `batch`, each with its `intent` (its `title`, `problem` and
    `outcome`, quoted from its `intent.md`), its decision, the impact its approver proposed,
    the others it `overlaps`, its `signals`, and what the yes approves for it: `checks` (each
    acceptance check's `name` and `command`, and `passed`, true when its `precheck` passed them on
    the build as it stands), `person` (each person's step its builder reports
    name, `- PERSON:`, for the person to run or confirm, never a check and never run by the loop),
    `cases` (the skills' cases in `scope`, with `cap_usd`,
    the ceiling of its own run, `unread`, why a host's `[cases]` scope didn't read, when it didn't, whether its note says anything of them yet, `noted`, and from that note
    the cases that `failed`, each with its failing `graders`, those that hit the `environment`, why
    they were `skipped`, whether a host's run was `inconclusive`, and the `run`), `undone` (each unticked `notes.md` item, with the `seed` title, the
    `dropped` reason or, for a `pre-existing:` item, the `bug` its approver proposed, with its
    ## Step 1 — Show it

    Show the batch in its order. Open each change with what it is, its `intent` quoted as the script
    gives it, never summarised: its name and `title`, then its Problem and its Outcome. Then its
    decision, its impact, the changes it overlaps (where a rebase may conflict), and each signal.
    Under each change, what the yes approves for it, each part only when it has one: each acceptance check's name and its command, as written, and that it passed on the build as it stands when `passed`; each person's step, as written,
    which the person runs or confirms before answering (a step they couldn't do is `leave one out`);
    the skills' cases in scope and their cap (`at most $<cap_usd>`, a paid run, or `cap unknown`
    when a host's scope is `unread` and its `cap_usd` null); each undone item and its

### Call 57

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 1534,1545p plugins/factory/README.md; python3 - <<'EOF'
    def edit(p, pairs):
        s=open(p,encoding='utf-8').read()
        for a,b in pairs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    old='''stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.
    '''
    new='''stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.
    '''
    edit('templates/checks.md',[(old,new)])
    edit('plugins/factory/agents/builder.md',[(old,new)])
    edit('plugins/factory/scripts/landing.py',[('''    has: its checks (one with its own limit saying it, each passed one saying so, and a check's `warning` on the line after its
        command, 511 R7),''','''    has: its checks (one that sets its own limit saying it, 529 R16, each passed one saying so,
        and a check's `warning` on the line after its command, 511 R7),''')])
    edit('docs/REFERENCE.md',[
    ('''[cases]
    scope = "./cases scope {base} {checkout}"''','''[checks]
    timeout = 300                               # the default: seconds one acceptance check may run, 1 to 1800; read from the base branch

    [cases]
    scope = "./cases scope {base} {checkout}"'''),
    ('''check holding one `sh` block, which passes when it exits 0 within 300 seconds and leaves the
    working tree as it found it. `sdlc.py checks NNN` lists them and runs nothing; `sdlc.py accept NNN`
    runs each from the change's checkout root. Every check''','''check holding one `sh` block, which passes when it exits 0 within its time limit and leaves the
    working tree as it found it. `sdlc.py checks NNN` lists them and runs nothing; `sdlc.py accept NNN`
    runs each from the change's checkout root. The limit is `[checks] timeout`, whole seconds from 1 to
    1800, 300 when unset, read from the base branch's committed config, so a change can't raise the
    default it is judged under. A check sets its own, longer or shorter, with one line of its section
    outside any fence, `Timeout: 600`, in the same range; any other value, or a second such line, is a
    problem in the file, and the limit is never off. `checks`, `accept` and `preflight` give each
    check's `timeout` and whether its own line set it (`timeout_set`). A check past its limit is
    stopped with everything it started and is never a pass, but it isn't a failure either: `accept`
    marks it `timed_out`, and the whole run too when nothing but timeouts kept it from passing. The
    factory's record, `build/land-accept.md`, then says `Verdict: FAIL` with a `Timed out: <name>
    (<n>s)` line under it, and a train that meets one as stacked stops, asking you to run it again or
    raise the limit. Every check'''),
    ('''person ran (at the landing's Step 3, or behind a train's `accept` stop), each a stop for the
    ''','''person ran (at the landing's Step 3, behind a train's `accept` stop, or after a check that ran out
    of time as stacked), each a stop for the
    '''),
    ('''found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    again as stacked or a refused push,''','''found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    again as stacked (its own run of them ran out of time, or they changed since the yes) or a refused push,'''),
    ])
    edit('skills/ship/SKILL.md',[
    ('''With none listed, say "no acceptance checks" and go on. Otherwise show each check's name and its
    command, as listed, with each line of the part's `warnings` naming it, and only then run `sdlc.py accept <NNN> --shipping`, the same way. It has no rule here on
    purpose: an agent may have written those commands, so the person sees them above and answers the
    prompt it raises. It runs each from the checkout root and must exit 0. A check fails when its
    command exits non-zero, times out, or leaves the working tree changed (`left`). **A failure stops
    here, as a failing gate does:** report each failing check's name, `output` and `left`. A problem in
    `checks.md` itself, which the `checks` part reports, stops here too.
    ''','''With none listed, say "no acceptance checks" and go on. Otherwise show each check's name and its
    command, as listed, with its limit when it sets its own (`timeout_set`: `limit <timeout>s`) and each line of the part's `warnings` naming it, and only then run `sdlc.py accept <NNN> --shipping`, the same way,
    with `run_in_background` when the checks' `timeout`s add up past ten minutes. It has no rule here on
    purpose: an agent may have written those commands, so the person sees them above and answers the
    prompt it raises. It runs each from the checkout root and must exit 0. A check fails when its
    command exits non-zero or leaves the working tree changed (`left`). **A failure stops
    here, as a failing gate does:** report each failing check's name, `output` and `left`. A problem in
    `checks.md` itself, which the `checks` part reports, stops here too.

    **A check with `timed_out` true stops here too, reported as timed out, never as failed:** it was
    stopped at its `timeout` before it could say either way. Name it with its limit, and its two ways
    on: run `accept` again, or raise the limit, with a `Timeout: <seconds>` line in that check's section or
    `checks.timeout` in the base branch's config (300 seconds unless set, 1800 at most). Never rerun it
    unasked: a check can be a paid build.
    '''),
    ('''name and its result (or that the change has none), whether the slow gate''','''name and its result, passed, failed or timed out (or that the change has none), whether the slow gate'''),
    ])
    edit('plugins/factory/skills/land/resume.md',[
    ('''mend, acceptance checks failing as stacked; `refusal`''','''mend, acceptance checks failing or running out of time as stacked; `refusal`'''),
    ('''  nothing
      in the change's worktree''' if False else '''- `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:
    ''','''- `eject` with `timed_out`: its acceptance checks only ran out of time as stacked, which says
      nothing against the change. The stop's way on put a rerun of them first, so ask the person with
      `AskUserQuestion`, `header` the skill's name, which they want, unless their message says: `run
      them again` (each check and its limit, as `timed_out` names them; one can be a paid build),
      `leave <NNN> out` or `stop the train`. Nothing runs before the answer, and dismissed or empty runs
      nothing. `run them again` is `factory.py accept <NNN>`, as `SKILL.md`'s Step 3 runs it, behind the
      harness's prompt: once it passes, the loop goes on with the change and lands it, with no
      ejection. Timed out again, say so, and that its limit can be raised: `[checks] timeout` on the
      base branch, or the check's own `Timeout:` line, which is then a changed check, judged as one.
      `leave <NNN> out` and `stop the train` are the commands below.
    - `eject` otherwise, any `cause` but `gate`: the person chose to leave the change out and go on:
    '''),
    ])
    edit('plugins/factory/skills/land/SKILL.md',[
    ('''acceptance check's `name` and `command`, and `passed`, true when''','''acceptance check's `name` and `command`, its `timeout` in seconds when it sets its own limit, and `passed`, true when'''),
    ('''each acceptance check's name and its command, as written, and that it passed''','''each acceptance check's name and its command, as written, with its limit when it sets one, and that it passed'''),
    ('''  only while the reading clears them, read again from `checks.md` just before the run; a check
      that fails is the landing round's to read, an ejection with `cause` `review`.
    ''','''  only while the reading clears them, read again from `checks.md` just before the run; a check
      that fails is the landing round's to read, an ejection with `cause` `review`. One that only ran
      out of time stops the loop there too, worded as that, for the person to run again (`resume.md`).
    '''),
    ('''For a landed change, each acceptance check and its result (and again as stacked), the''','''For a landed change, each acceptance check and its result, passed, failed or timed out (and again as stacked), the'''),
    ])
    edit('plugins/factory/skills/build/SKILL.md',[
    ('''     read-only list, recording `verdict` `PASS` or `FAIL` in `build/land-accept.md`; otherwise it
    ''','''     read-only list, recording `verdict` `PASS` or `FAIL` in `build/land-accept.md`, with `timed_out`
         true when checks only ran out of time, which finds no fault in the build; otherwise it
    '''),
    ('''checks as `precheck` left them (passed, failed, or held and why, or that it has none), the decisions
    ''','''checks as `precheck` left them (passed, failed, timed out and at what limit, or held and why, or
    that it has none), the decisions
    '''),
    ])
    edit('plugins/factory/README.md',[
    ('''  build, checks changed since your yes that the script's read-only list and the approver haven't
      both cleared, a refused push,''','''  build, acceptance checks that ran out of time as stacked, checks changed since your yes that the
      script's read-only list and the approver haven't both cleared, a refused push,'''),
    ('''its acceptance checks run when every command is on the read-only list, else held, an attempt recorded either way on the build as it stands |''','''its acceptance checks run when every command is on the read-only list, else held, an attempt recorded either way on the build as it stands, one that ran out of time as timed out |'''),
    ('''  build/land-accept.md          the acceptance checks a landing ran, in a gate record's shape;
    ''','''  build/land-accept.md          the acceptance checks a landing ran, in a gate record's shape,
                                    with Timed out: <name> (<n>s) under a FAIL that only timeouts made;
    '''),
    ('''  judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one), and the
    ''','''  judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one; a check
      stopped at its time limit, the repo's `[checks] timeout` or its own `Timeout:` line, shown beside
      it, is no failure: the loop stops, ejecting nothing, and its way on is `factory.py accept <NNN>`
      again, which lands the change if it passes, or leaving it out), and the
    '''),
    ])
    EOF
    sed -n 1534,1545p plugins/factory/README.md
Exit: 0
Output:
    outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
    excludes or the train stops on; one with an acceptance check the read-only list refuses, or with
    skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't
    read, which only you weigh; one whose own diff sets what a close runs (a `commands` signal), held
    as `it sets what a close runs: only the person's yes lands it`; one with an `unbuilt` signal (an
    answer, kept change or carried fix the build doesn't follow yet, or a running or stopped patch
    round), held as
    `an answer, kept change or patch round the build doesn't follow yet: <the signal>; only the
    into (`sdlc`'s `scripts/`, `templates/`, `guide/`, `hooks/` and `.claude-plugin/`, the factory's
    `scripts/`, `agents/`, `prompts/` and `.claude-plugin/`), so no run lands, unseen, the code its
    later steps would run; a change touching a path in `guards` (unset, the policy and review docs,
    `[review] irreversible` and `[review] sensitive`); one any agent's reply says can only
    be built by breaking a contract (`- CONTRACT:`) or would be far simpler with one relaxed
    (`- RELAX:`), which the spec-writer, builder and approver are asked for only under autopilot; an
    approver's ESCALATE that asks to reconsider the approach or gives a `gate` reason; an open default
    a reviewer or the approver raised that no later builder round says it built (`- BUILT: D<n>`,
    outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
    excludes or the train stops on; one with an acceptance check the read-only list refuses, or with
    skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't
    read, which only you weigh; one whose own diff sets what a close runs (a `commands` signal), held

### Call 58

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    def edit(p, pairs):
        s=open(p,encoding='utf-8').read()
        for a,b in pairs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    p='plugins/factory/skills/land/resume.md'
    s=open(p,encoding='utf-8').read()
    i=s.index("- `eject` with `timed_out`"); j=s.index("- `eject` otherwise, any `cause` but `gate`")
    s=s[:i]+s[j:].replace("- `eject` otherwise, any `cause` but `gate`","- `eject`, any `cause` but `gate`",1)
    a='''  round
      builds them'''
    k='''  `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship` from its worktree only where the reason
      says `ship it by hand`.
    '''
    assert s.count(k)==1
    s=s.replace(k,k+'''  One whose acceptance checks only ran out of time (`timed_out`, each with its limit) had a rerun
      of them first in the stop's way on, since nothing was found wrong with it. When the person asks
      for that, run `factory.py accept <NNN>` instead of the `--eject`, as `SKILL.md`'s Step 3 says,
      behind the harness's prompt, and never unasked: a check can be a paid build. Once it passes, the
      loop goes on with the change and lands it with no ejection. Timed out again, say so, and that the
      limit can be raised: `[checks] timeout` on the base branch, or a `Timeout: <seconds>` line in the
      check's section, which makes it a changed check.
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    edit('plugins/factory/README.md',[('''excludes or the train stops on; one with an acceptance check the read-only list refuses, or with
    ''','''excludes or the train stops on; one whose own acceptance checks failed, or ran out of time, which it
    never runs again (`its acceptance checks timed out`); one with an acceptance check the read-only list refuses, or with
    ''')])
    p='tests/test_skills.py'
    edit(p,[('''        "review.sensitive",
            "review.irreversible",
        ],
        "sdlc:close": [''','''        "review.sensitive",
            "review.irreversible",
            "checks.timeout",
        ],
        "sdlc:close": [''')])
    EOF
    cat > .sdlc/work/529-check-timeout-says-so/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The limit is documented

    The reference names the key and its range and no longer says a fixed 300 seconds, and the template
    and the builder's copy of its note name the optional line. Only a revert of the prose could fail it.

    ```sh
    grep -q '^timeout = 300 .*1 to 1800' docs/REFERENCE.md && grep -q 'timeout_set' docs/REFERENCE.md && ! grep -q 'within 300 seconds' docs/REFERENCE.md && grep -q 'Timeout: 600' docs/REFERENCE.md && grep -q 'Timeout: 600' templates/checks.md && grep -q 'Timeout: 600' plugins/factory/agents/builder.md
    ```

    ## The skills name a timeout

    Ship, the land skill's resume steps, the build skill and the factory README each say what a check out
    of time is. Only a revert of the prose could fail it.

    ```sh
    grep -q 'timed_out' skills/ship/SKILL.md && grep -q 'timeout_set' skills/ship/SKILL.md && grep -q 'timed_out' plugins/factory/skills/land/resume.md && grep -q 'timed_out' plugins/factory/skills/build/SKILL.md && grep -q 'timed out and at what limit' plugins/factory/skills/build/SKILL.md && grep -q 'Timed out: <name>' plugins/factory/README.md
    ```
    EOF
    uv run --quiet --script scripts/sdlc.py drift | head -20; uv run --quiet --script scripts/sdlc.py record; git status --short; git diff .sdlc/setup.json; uv run --quiet --script scripts/sdlc.py drift | head -20
Exit: 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "2.1.0",
        "plugin": "2.1.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/529-check-timeout-says-so/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/529-check-timeout-says-so/guide/review.md"
        },

### Call 59

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; uv run --group dev ruff check . ; uv run --group dev ruff format --check . ; uv run --quiet --script scripts/sdlc.py accept 529; git diff docs plugins/factory/README.md plugins/factory/skills skills | grep "^[-+]" | cut -c1-240
Exit: 0
Output:
    +  for that, run `factory.py accept <NNN>` instead of the `--eject`, as `SKILL.md`'s Step 3 says,
    +  behind the harness's prompt, and never unasked: a check can be a paid build. Once it passes, the
    +  loop goes on with the change and lands it with no ejection. Timed out again, say so, and that the
    +  limit can be raised: `[checks] timeout` on the base branch, or a `Timeout: <seconds>` line in the
    +  check's section, which makes it a changed check.
    --- a/skills/ship/SKILL.md
    +++ b/skills/ship/SKILL.md
    -command, as listed, with each line of the part's `warnings` naming it, and only then run `sdlc.py accept <NNN> --shipping`, the same way. It has no rule here on
    +command, as listed, with its limit when it sets its own (`timeout_set`: `limit <timeout>s`) and each line of the part's `warnings` naming it, and only then run `sdlc.py accept <NNN> --shipping`, the same way,
    +with `run_in_background` when the checks' `timeout`s add up past ten minutes. It has no rule here on
    -command exits non-zero, times out, or leaves the working tree changed (`left`). **A failure stops
    +command exits non-zero or leaves the working tree changed (`left`). **A failure stops
    +**A check with `timed_out` true stops here too, reported as timed out, never as failed:** it was
    +stopped at its `timeout` before it could say either way. Name it with its limit, and its two ways
    +on: run `accept` again, or raise the limit, with a `Timeout: <seconds>` line in that check's section or
    +`checks.timeout` in the base branch's config (300 seconds unless set, 1800 at most). Never rerun it
    +unasked: a check can be a paid build.
    +
    -name and its result (or that the change has none), whether the slow gate ran and what it said, how many findings there were by rank and pass and what became of each, the fixes made inside the yes and what the rerun said of them, whether th
    +name and its result, passed, failed or timed out (or that the change has none), whether the slow gate ran and what it said, how many findings there were by rank and pass and what became of each, the fixes made inside the yes and what the r

### Call 60

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 529
Exit: 1
Output:
    2968 |     assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    2969 |     record = folder / "build" / "land-accept.md"
    2970 |     passed = f"## Attempt 1\n\nVerdict: PASS\nBuild: {first}\n\n- It runs: exit 0, passed\n    three\n"
         |                                                                                                     ^^^
    2971 |     assert record.read_text(encoding="utf-8") == f"ACCEPT: PASS\n\n{passed}"
    2972 |     (folder / "checks.md").write_text(
         |

    E501 Line too long (135 > 100)
        --> tests/test_modules.py:2514:101
         |
    2512 | …_alike(tmp_path, text) -> None:
    2513 | …tempt's command, scope (321 R7), the checks
    2514 | … `factory.py`'s `read_gate_file()` does, so the board's badge says what the factory
         |                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2515 | …
    2516 | …
         |

    Found 5 errors.

### Call 61

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    import re
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,s.count(a),a)
        open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
    sub('plugins/factory/scripts/landing.py',"""511 R7), its person's steps, its cases and their cap,
        the host's probe's""","""511 R7), its person's steps, its cases and
        their cap, the host's probe's""")
    sub('scripts/run_records.py',"""`read_gate_file()` reads one: the output is indented,
        so a line""","""`read_gate_file()` reads one: the
        output is indented, so a line""")
    sub('tests/test_land.py','''            "Timed out: It hangs (1s), So does it (2s)\\n\\n- It hangs: timed out after 1s\\n")  # fmt: skip
    ''','''            "Timed out: It hangs (1s), So does it (2s)\\n\\n"
                "- It hangs: timed out after 1s\\n")  # fmt: skip
    ''')
    sub('tests/test_land.py','''    passed = f"## Attempt 1\\n\\nVerdict: PASS\\nBuild: {first}\\n\\n- It runs: exit 0, passed\\n    three\\n"
    ''','''    passed = (
            f"## Attempt 1\\n\\nVerdict: PASS\\nBuild: {first}\\n\\n"
            "- It runs: exit 0, passed\\n    three\\n"
        )
    ''')
    s=open('tests/test_modules.py',encoding='utf-8').read()
    i=s.index('    """187 R19: `read_gate_attempts()` reads'); j=s.index('"""',i+8)+3
    s=s[:i]+'''    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7), the checks
        that ran out of time (529 R9) and output tail as `factory.py`'s `read_gate_file()` does, so
        the board's badge says what the factory would."""'''+s[j:]
    open('tests/test_modules.py','w',encoding='utf-8',newline='\n').write(s)
    sub('docs/REFERENCE.md','''again as stacked (its own run of them ran out of time, or they changed since the yes) or a refused push, recording the stop and the way on in the change's
    ''','''again as stacked (its own run of them ran out of time, or they changed since the yes) or a
    refused push, recording the stop and the way on in the change's
    ''')
    sub('plugins/factory/README.md','''haven't both cleared, a refused push, a deploy that stopped, a command or agent that fails), naming
    ''','''haven't both cleared, a refused push, a deploy that
      stopped, a command or agent that fails), naming
    ''')
    sub('plugins/factory/README.md','''(`its acceptance checks timed out`); one with an acceptance check the read-only list refuses, or with
    ''','''(`its acceptance checks timed out`); one with an acceptance check the read-only
    list refuses, or with
    ''')
    EOF
    uv run --group dev ruff format . && uv run --group dev ruff check .; git status --short | head -40
Exit: 75
Output:
    529-check-timeout-says-so: the machine's slots stayed short for 304.4s, so the command didn't run

### Call 62

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 529 2>&1 | tail -80
Exit: 0
Output:
    2968 |     assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    2969 |     record = folder / "build" / "land-accept.md"
    2970 |     passed = f"## Attempt 1\n\nVerdict: PASS\nBuild: {first}\n\n- It runs: exit 0, passed\n    three\n"
         |                                                                                                     ^^^
    2971 |     assert record.read_text(encoding="utf-8") == f"ACCEPT: PASS\n\n{passed}"
    2972 |     (folder / "checks.md").write_text(
         |

    E501 Line too long (135 > 100)
        --> tests/test_modules.py:2514:101
         |
    2512 | …_alike(tmp_path, text) -> None:
    2513 | …tempt's command, scope (321 R7), the checks
    2514 | … `factory.py`'s `read_gate_file()` does, so the board's badge says what the factory
         |                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2515 | …
    2516 | …
         |

    Found 5 errors.

### Call 63

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,s.count(a),a)
        open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
    sub('plugins/factory/scripts/landing.py',"""511 R7), its person's steps, its cases and their cap,
        the host's probe's""","""511 R7), its person's steps, its cases and
        their cap, the host's probe's""")
    sub('scripts/run_records.py',"""`read_gate_file()` reads one: the output is indented,
        so a line""","""`read_gate_file()` reads one: the
        output is indented, so a line""")
    sub('tests/test_land.py','''            "Timed out: It hangs (1s), So does it (2s)\\n\\n- It hangs: timed out after 1s\\n")  # fmt: skip
    ''','''            "Timed out: It hangs (1s), So does it (2s)\\n\\n"
                "- It hangs: timed out after 1s\\n")  # fmt: skip
    ''')
    sub('tests/test_land.py','''    passed = f"## Attempt 1\\n\\nVerdict: PASS\\nBuild: {first}\\n\\n- It runs: exit 0, passed\\n    three\\n"
    ''','''    passed = (
            f"## Attempt 1\\n\\nVerdict: PASS\\nBuild: {first}\\n\\n"
            "- It runs: exit 0, passed\\n    three\\n"
        )
    ''')
    s=open('tests/test_modules.py',encoding='utf-8').read()
    i=s.index('    """187 R19: `read_gate_attempts()` reads'); j=s.index('"""',i+8)+3
    s=s[:i]+'''    """187 R19: `read_gate_attempts()` reads each attempt's command, scope (321 R7), the checks
        that ran out of time (529 R9) and output tail as `factory.py`'s `read_gate_file()` does, so
        the board's badge says what the factory would."""'''+s[j:]
    open('tests/test_modules.py','w',encoding='utf-8',newline='\n').write(s)
    sub('docs/REFERENCE.md','''again as stacked (its own run of them ran out of time, or they changed since the yes) or a refused push, recording the stop and the way on in the change's
    ''','''again as stacked (its own run of them ran out of time, or they changed since the yes) or a
    refused push, recording the stop and the way on in the change's
    ''')
    sub('plugins/factory/README.md','''haven't both cleared, a refused push, a deploy that stopped, a command or agent that fails), naming
    ''','''haven't both cleared, a refused push, a deploy that
      stopped, a command or agent that fails), naming
    ''')
    sub('plugins/factory/README.md','''(`its acceptance checks timed out`); one with an acceptance check the read-only list refuses, or with
    ''','''(`its acceptance checks timed out`); one with an acceptance check the read-only
    list refuses, or with
    ''')
    EOF
    uv run --group dev ruff format . && uv run --group dev ruff check . && git status --short | wc -l
Exit: 1
Output:
    850 |     has: its checks (one that sets its own limit saying it, 529 R16, each passed one saying so,
    851 |     and a check's `warning` on the line after its command, 511 R7), its person's steps, its cases and
    852 |     their cap, the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's cleanup (448
        |                                                                                                     ^^^^^^
    853 |     R12, 452 R8), each close key its own config sets (`What a close runs, as it sets it:`, 452
    854 |     R6), each undone note with its disposition,
        |

    E501 Line too long (102 > 100)
        --> scripts/run_records.py:2916:101
         |
    2914 |     attempt, `land_rest` for a landing's remainder, else `full`), the acceptance checks that ran
    2915 |     out of time (`timed_out`, as `TIMED_OUT_RE` reads them, else None) and its output's tail,
    2916 |     unindented (`tail`, [] for none), read by line as `factory.py`'s `read_gate_file()` reads one: the
         |                                                                                                     ^^
    2917 |     output is indented, so a line of it never reads as the record's."""
    2918 |     attempts: list[dict] = []
         |

    Found 3 errors.

### Call 64

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,(p,s.count(a),a)
        open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
    sub('plugins/factory/scripts/landing.py',"""its person's steps, its cases and
        their cap, the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's cleanup (448
        R12, 452 R8), each""","""its person's steps, its cases
        and their cap, the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's
        cleanup (448 R12, 452 R8), each""")
    sub('scripts/run_records.py',"""`read_gate_file()` reads one: the
        output is indented, so a line""","""`read_gate_file()` reads one:
        the output is indented, so a line""")
    EOF
    uv run --group dev ruff format . && uv run --group dev ruff check .
Exit: 1
Output:
    449 files left unchanged
    E501 Line too long (107 > 100)
       --> plugins/factory/scripts/landing.py:853:101
        |
    851 |     and a check's `warning` on the line after its command, 511 R7), its person's steps, its cases
    852 |     and their cap, the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's
    853 |     cleanup (448 R12, 452 R8), each close key its own config sets (`What a close runs, as it sets it:`, 452
        |                                                                                                     ^^^^^^^
    854 |     R6), each undone note with its disposition,
    855 |     each assumed decision with what the build assumed and the approver's reason
        |

    Found 1 error.

### Call 65

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 529 > "$TMPDIR/check529.log" 2>&1; echo "exit $?"; tail -60 "$TMPDIR/check529.log" | cut -c1-240
Exit: 0
Output:
    exit 1
    E501 Line too long (107 > 100)
       --> plugins/factory/scripts/landing.py:853:101
        |
    851 |     and a check's `warning` on the line after its command, 511 R7), its person's steps, its cases
    852 |     and their cap, the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's
    853 |     cleanup (448 R12, 452 R8), each close key its own config sets (`What a close runs, as it sets it:`, 452
        |                                                                                                     ^^^^^^^
    854 |     R6), each undone note with its disposition,
    855 |     each assumed decision with what the build assumed and the approver's reason
        |

    Found 1 error.

### Call 66

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p,encoding='utf-8').read(); a="""(`What a close runs, as it sets it:`, 452
        R6), each undone note with its disposition,
    """; assert s.count(a)==1
    s=s.replace(a,"""(`What a close runs, as it
        sets it:`, 452 R6), each undone note with its disposition,
    """)
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    449 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 67

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 529 > "$TMPDIR/check529.log" 2>&1; echo "exit $?"; grep -E "^FAILED|passed|failed|^ERROR" "$TMPDIR/check529.log" | cut -c1-240; tail -5 "$TMPDIR/check529.log" | cut -c1-240
Exit: 0
Output:
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_skills.py::test_ship_s_skill_stays_under_its_budget - Asser...
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    FAILED tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - asser...
    FAILED tests/test_machine.py::test_each_kind_of_step_waits_for_its_weight[accept]
    FAILED tests/test_machine.py::test_each_kind_of_step_waits_for_its_weight[precheck]
    FAILED tests/test_machine.py::test_each_step_is_told_its_share[accept] - Type...
    FAILED tests/test_machine.py::test_each_step_is_told_its_share[precheck] - Ty...
    FAILED tests/test_machine.py::test_a_prechecks_wait_is_not_in_its_ready_wait
    FAILED tests/test_machine.py::test_each_heavy_step_records_its_wait[accept]
    FAILED tests/test_machine.py::test_each_heavy_step_records_its_wait[precheck]
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[accept]
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[precheck]
    14 failed, 7936 passed, 108 skipped in 491.48s (0:08:11)
    FAILED tests/test_machine.py::test_each_heavy_step_records_its_wait[accept]
    FAILED tests/test_machine.py::test_each_heavy_step_records_its_wait[precheck]
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[accept]
    FAILED tests/test_machine.py::test_each_step_kind_writes_one_use_row[precheck]
    14 failed, 7936 passed, 108 skipped in 491.48s (0:08:11)

### Call 68

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; grep -E "^E  " "$TMPDIR/check529.log" | cut -c1-420 | uniq | head -70; grep -n "cpus: int | None = None\|cpus=None\|def .*cpus" tests/test_machine.py; grep -n "BUDGET\|budget" tests/test_skills.py | head -20; grep -n "def test_only_a_kept_change_goes_back" -A60 tests/test_land.py | grep -n "ship it by hand" ; sed -n 120,175p tests/test_modules.py
Exit: 0
Output:
        # 456 R9, R10, R21: what the patch round reads of a landing: the kept lines it is offered, a
        # fix a landing from before it carried and that fix's words.
        "kept_at_landing",
        "carried_fix",
        "read_fix_words",
    }

    # 500 R2: the train: its command, state, reading, tip gate and build, ejection, run loop and
    # resolve, every entry `landing.py` held for them before 500, and the names the spec adds.
    TRAIN_NAMES = {
        "cmd_train",
        "_train_fail",
        "_train_took_part",
        "_train_begin",
        "_train_reading",
        "_train_command",
        "_train_waits",
        "train_gating",
        "_train_gate",
        "_train_eject",

### Call 69

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    def sub(p,*pairs):
        s=open(p,encoding='utf-8').read()
        for a,b in pairs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    sub('plugins/factory/scripts/landing.py',('''    ran = (_accept_last(root, folder, settled) or {}) if has_checks else {"verdict": "PASS"}
        accept, timed_out = ran.get("verdict"), ran.get("timed_out")
        where = factory''','''    accept = _accept_state(root, folder, settled) if has_checks else "PASS"
        late = accept == "FAIL" and _accept_last(root, folder, settled)
        timed_out = late["timed_out"] if late else None
        where = factory'''),('''    if accept == "FAIL" and timed_out:
    ''','''    if timed_out:
    '''))
    sub('tests/test_modules.py',('''    "checks_sha",
        # 308 R7''','''    "checks_sha",
        # 529 R15: a check's own limit in the landing's words, which the approver's prompt gives too.
        "limit_said",
        # 308 R7'''))
    sub('tests/test_machine.py',('''    def sdlc(args, cwd, *, pinned=False, cpus=None):
    ''','''    def sdlc(args, cwd, *, pinned=False, cpus=None, timeout=None):
    '''))
    s=open('skills/ship/SKILL.md',encoding='utf-8').read()
    i=s.index('With none listed, say "no acceptance checks"'); j=s.index("**Then the skills' own cases,**")
    s=s[:i]+'''With none listed, say "no acceptance checks" and go on. Otherwise show each check's name and its
    command, as listed, with its limit when its own line sets it (`timeout_set`: `limit <timeout>s`) and each line of the part's `warnings` naming it, and only then run `sdlc.py accept <NNN> --shipping`, the same way (in the background when their `timeout`s add up past ten minutes). It has no rule here on
    purpose: an agent may have written those commands, so the person sees them above and answers the
    prompt it raises. It runs each from the checkout root and must exit 0. A check fails when its
    command exits non-zero or leaves the working tree changed (`left`). **A failure stops
    here, as a failing gate does:** report each failing check's name, `output` and `left`. A problem in
    `checks.md` itself, which the `checks` part reports, stops here too. **So does a check with `timed_out` true, reported as timed out at its limit, never as failed,** with its two ways on: run `accept` again, never unasked (a check can be a paid build), or raise the limit, by a `Timeout: <seconds>` line in its section or `checks.timeout` in the base branch's config (at most 1800).

    '''+s[j:]
    open('skills/ship/SKILL.md','w',encoding='utf-8',newline='\n').write(s)
    sub('plugins/factory/skills/land/SKILL.md',('''its `timeout` in seconds when it sets its own limit, and `passed`''','''its own `timeout` if it sets one, and `passed`'''),
    ('''as written, with its limit when it sets one, and that''','''as written, its limit if it sets one, and that'''),
    ('''One that only ran
      out of time stops the loop there too, worded as that, for the person to run again (`resume.md`).
    ''','''One only
      out of time stops there too, for the person to run again (`resume.md`).
    '''))
    EOF
    wc -l skills/ship/SKILL.md; wc -c plugins/factory/skills/land/SKILL.md plugins/factory/skills/build/SKILL.md
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
    uv run --group dev pytest -q -n 6 tests/test_modules.py tests/test_skills.py tests/test_land.py tests/test_feature_map.py tests/test_machine.py tests/test_defaults.py 2>&1 | tail -6
Exit: 0
Output:
         488 skills/ship/SKILL.md
       32978 plugins/factory/skills/land/SKILL.md
       50976 plugins/factory/skills/build/SKILL.md
       83954 total
    All checks passed!
    449 files already formatted

    tests/test_machine.py:1069: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_each_step_is_told_its_share[accept] - Asse...
    FAILED tests/test_machine.py::test_each_step_is_told_its_share[precheck] - As...
    2 failed, 1611 passed in 78.55s (0:01:18)
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 70

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; sed -n 975,1080p tests/test_machine.py
Exit: 0
Output:
    def test_each_step_is_told_its_share(tmp_path, capfd, monkeypatch, kind) -> None:
        """R11: each step's `SDLC_CPUS` is the usable cores times its weight over the pool, over any
        value already set."""
        root, told, seen = _step_change(tmp_path, monkeypatch, kind)
        monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
        monkeypatch.setattr(factory, "landed_build", lambda root: "abc")
        monkeypatch.setenv("SDLC_CPUS", "77")
        STEPS[kind](root)
        assert _ran(told, seen) == [SHARES[kind]], capfd.readouterr()


    def test_the_agents_session_is_told_its_share(tmp_path, monkeypatch) -> None:
        """R11: the real `_claude()` sets `SDLC_CPUS` from the weight its hold took: 3 for an agent
        and 6 for a UI reviewer, on 18 cores in a pool of 6."""
        root = _agent_change(tmp_path, monkeypatch, 6)
        monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 18)
        monkeypatch.setenv("SDLC_CPUS", "77")
        seen, real = [], factory.subprocess.run

        def run(argv, *a, **k):

### Call 71

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    p='tests/test_machine.py'; s=open(p,encoding='utf-8').read()
    a='''            return 0, {"checks": {"checks": [{"name": "It holds", "command": "true"}]}}, ""
            told.append(str(cpus))
    '''
    assert s.count(a)==1
    s=s.replace(a,'''            return 0, {"checks": {"checks": [{"name": "It holds", "command": "true"}]}}, ""
            if args[0] == "checks":  # what the checks may take (529 R14), read before they run
                return 0, {"checks": [{"name": "It holds", "command": "true", "timeout": 300}]}, ""
            told.append(str(cpus))
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 529 > "$TMPDIR/check529.log" 2>&1; echo "exit $?"; grep -E "^FAILED|passed|failed|^ERROR" "$TMPDIR/check529.log" | cut -c1-240; tail -5 "$TMPDIR/check529.log" | cut -c1-240
Exit: 0
Output:
    exit 0
    All checks passed!
    7950 passed, 108 skipped in 461.54s (0:07:41)
    ✔ Validation passed
    ✔ Validation passed
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 72

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; git grep -n "cases\.scope\|\[cases\]\|cases\.run\b" -- skills docs guide defaults README.md plugins/factory/README.md | cut -c1-150 | head -20; git grep -n -i "300 seconds\|300s\|CHECK_TIMEOUT\|times out" -- docs README.md plugins skills guide templates defaults scripts | cut -c1-170; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/resume.md
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M templates/checks.md
     M tests/in_process.py
     M tests/test_acceptance.py
     M tests/test_autopilot.py
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/529-check-timeout-says-so/

### Call 73

Command:
    uv run --group dev pytest -q tests/test_train.py -n 4 -k "out_of_time or another_fault" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-180
Exit: 0
Output:
    E       KeyError: 'timed_out'
            limit and the record, never that it failed or to ship it by hand; its way on is that rerun
    E           AssertionError: its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand
    E           assert 'ran out of time' in 'its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand'
            limit and the record, never that it failed or to ship it by hand; its way on is that rerun
    E           AssertionError: its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand
    E           assert 'ran out of time' in 'its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand'
    FAILED tests/test_train.py::test_a_timeout_beside_another_fault_isnt_only_a_rerun
    FAILED tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train[run it again]
    FAILED tests/test_train.py::test_a_stacked_check_out_of_time_pauses_the_train[leave it out]
    3 failed in 42.02s

### Call 74

Command:
    cd <path-to-clone>/.claude/worktrees/529-check-timeout-says-so; python3 - <<'EOF'
    p='.sdlc/work/529-check-timeout-says-so/plan.md'; s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,a; s=s.replace(a,b)
    r('''- `plugins/factory/scripts/landing.py`: `_accept_last()`, the attempt `_accept_state()` reads its
      verdict from; `land_verdict()`'s words and `timed_out`; `_checks_now()`, `checks_clearance()`,
      `land_parts()` and `land_blocks()` carry a check's own limit.
    ''','''- `plugins/factory/scripts/landing.py`: `_accept_last()`, the attempt `_accept_state()` reads its
      verdict from; `land_verdict()`'s words and `timed_out`; `_checks_now()`, `checks_clearance()`,
      `land_parts()` and `land_blocks()` carry a check's own limit, by `own_limit()` and `limit_said()`,
      the second read by `factory.py`'s `land-checks` prompt too (named in `LANDING_NAMES`).
    ''')
    r('''- `plugins/factory/scripts/autopilot.py`: `land_batch()` holds a timed-out change, never rerun.
    ''','''- `plugins/factory/scripts/autopilot.py`: `land_batch()` holds a timed-out change, never rerun,
      whether its own `accept` ran out or `precheck`'s record on the same build already says so.
    ''')
    r('''(`READS_CONFIG`), and `tests/in_process.py` (its `_sdlc()` stand-in takes `timeout`).
    ''','''(`READS_CONFIG`), and the `_sdlc()` stand-ins in `tests/in_process.py` and `tests/test_machine.py`,
    which take `timeout`; the second also answers `checks`, which `accept` now asks before it runs.
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    git log --oneline -1
Exit: 0
Output:
    2e006de7 File 2026-12-22-18

### Call 75

Command:
    uv run --group dev pytest -q tests/test_acceptance.py tests/test_config_resolution.py tests/test_modules.py tests/test_land.py tests/test_train.py tests/test_autopilot.py -n 6 --dist worksteal
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 19%]
    ........................................................................ [ 25%]
    ........................................................................ [ 31%]
    ........................................................................ [ 38%]
    ........................................................................ [ 44%]
    ........................................................................ [ 51%]
    ........................................................................ [ 57%]
    ........................................................................ [ 63%]
    ........................................................................ [ 70%]
    ........................................................................ [ 76%]
    ........................................................................ [ 82%]
    ........................................................................ [ 89%]
    ........................................................................ [ 95%]
    ....................................s............                        [100%]
    1128 passed, 1 skipped in 193.19s (0:03:13)

### Call 76

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_defaults.py tests/test_machine.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_prompts.py -n 6 --dist worksteal
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 23%]
    ........................................................................ [ 29%]
    ........................................................................ [ 35%]
    ........................................................................ [ 41%]
    ........................................................................ [ 47%]
    ........................................................................ [ 53%]
    ........................................................................ [ 59%]
    ........................................................................ [ 64%]
    ........................................................................ [ 70%]
    ........................................................................ [ 76%]
    ........................................................................ [ 82%]
    ........................................................................ [ 88%]
    ........................................................................ [ 94%]
    ...................................................................      [100%]
    1219 passed in 16.72s

### Call 77

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    449 files already formatted

### Call 78

Command:
    uv run --quiet --script scripts/sdlc.py accept 529
Exit: 0
Output:
        },
        {
          "name": "The skills name a timeout",
          "command": "grep -q 'timed_out' skills/ship/SKILL.md && grep -q 'timeout_set' skills/ship/SKILL.md && grep -q 'timed_out' plugins/factory/skills/land/resume.md && grep -q 'timed_out' plugins/factory/skills/build/SKILL.md && grep -q 't
          "exit": 0,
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
      "base": "2e006de77b5790d2fb83cb1d97549b7e37edd7b8",
      "problems": [],
      "warnings": []
    }

### Call 79

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/529-check-timeout-says-so/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ]
          }
        }
      }
    }

### Call 80

Command:
    ! git grep -n "within 300 seconds" -- docs README.md plugins skills templates guide
Exit: 0
Output:
    (Bash completed with no output)

### Call 81

Command:
    ! git grep -n "CHECK_TIMEOUT" -- scripts plugins tests docs
Exit: 0
Output:
    (Bash completed with no output)

