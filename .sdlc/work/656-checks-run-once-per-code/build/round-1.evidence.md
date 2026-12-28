# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 07f612c6-6916-477a-84e8-e8ca6266cb3a
Task: build

### Call 1

Command:
    ls .sdlc/work/656-checks-run-once-per-code/ && cat .sdlc/work/656-checks-run-once-per-code/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Approach

    Test first. `_record_check()` adds `build: build_hash(root)`, taken before the command runs.
    `cmd_check()`, before weighing `remote_pays()` or running anything: when `run_state._gate_state()`
    for the newest build round gives a current PASS, or `newest_check()` gives an unspent PASS row
    whose `build` equals `build_hash(root)` and whose command is the current one, print the reason and
    exit 0. `_check_stale()` replaces its tree diff and folder exemptions with a comparison of the
    row's `build` to `build_hash(root)` when the row has one (falling back to today's diff when it
    doesn't), and keeps the untracked-count rule. Update builder.md's paragraph and the README and
    REFERENCE lines that list `plan.md`, `notes.md` and `checks.md` as voiding a check. In
    `cmd_open_seed()`, vouch the trusted rows under the change before the `SEED_MOVES` loop, skip
    moving `run_records.SESSION_STARTS` when that vouch fails or the seed's copy wasn't vouched, and
    remove the vouch after the loop.

    Nits taken in: 2026-12-28-21.
    ?? .sdlc/work/656-checks-run-once-per-code/
    b19b9cd0 Close 653-chromium-on-the-browser-shard
    5f59c54c Only the shard that runs the browser tests installs Chromium
    82a93312 Close 652-checks-written-to-run-unattended

### Call 2

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def cmd_check\|def _record_check\|def _remote_check\|def newest_check\|def _check_stale\|def take_check\|def cmd_open_seed\|def build_hash\|def _gate_state\|SEED_MOVES\b" $F plugins/factory/scripts/run_state.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5703:def build_hash(root: Path, report: Path | None = None) -> str:
    plugins/factory/scripts/factory.py:6326:def newest_check(root: Path, folder: Path) -> tuple[dict | None, bool]:
    plugins/factory/scripts/factory.py:6365:def _check_stale(root: Path, folder: Path, n: int, base: str, row: dict, gated: bool) -> str | None:
    plugins/factory/scripts/factory.py:6405:def take_check(root: Path, folder: Path, n: int, base: str) -> dict | None:
    plugins/factory/scripts/factory.py:7606:def _record_check(root: Path, folder: Path, ran: dict) -> None:
    plugins/factory/scripts/factory.py:7619:def _remote_check(
    plugins/factory/scripts/factory.py:7665:def cmd_check(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:13840:SEED_MOVES = (
    plugins/factory/scripts/factory.py:15066:def cmd_open_seed(root: Path, seed: str) -> int:
    plugins/factory/scripts/factory.py:15081:    words moved (`SEED_MOVES`), the design notes moved to the worktree's ignored
    plugins/factory/scripts/factory.py:15166:    for rel in SEED_MOVES:
    plugins/factory/scripts/run_state.py:785:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; sed -n 5690,5760p $F; echo ----; sed -n 6300,6470p $F; echo ----; sed -n 7590,7800p $F
Exit: 0
Output:
    # What a remote prints before why it couldn't run, and after the why (`tests/remote_gate.py`'s
    # `run()`), read into a fallback's `Fallback:` line (600).
    REMOTE_SAID, REMOTE_SAID_END = "The remote gate couldn't run: ", " The gate to run here"


    def remote_reason(output: str) -> str:
        """Why a remote that exited `REMOTE_FALLBACK_EXIT` couldn't run, in its own words: the text
        after `REMOTE_SAID` on the last line holding it, up to `REMOTE_SAID_END`, its closing `.`
        dropped; `no reason printed` where no line holds it, or the reason is empty (600)."""
        said = [line for line in output.splitlines() if REMOTE_SAID in line]
        why = said[-1].split(REMOTE_SAID, 1)[1].split(REMOTE_SAID_END, 1)[0] if said else ""
        return why.strip().removesuffix(".").strip() or "no reason printed"


    # Each gate a remote form may stand in for, by where it runs (an attempt's scope, or `land` for a
    # landing's full `check`): the remote's `[commands]` key, and the local key its 75 falls back to.
    REMOTE_PAIRS = {
        "round": ("round_remote", "round_check"),
        "land": ("land_remote", "check"),
        "bisect": ("bisect_remote", "bisect_check"),

### Call 4

Command:
    sed -n 760,880p plugins/factory/scripts/run_state.py; grep -n "_gate_state\|def build_round" plugins/factory/scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
            red = last["verdict"] != "PASS"
            report = factory.round_report(folder, built) if red else None
            if last["build"] == factory.build_hash(root, report):
                current = last["verdict"]
        out = {"command": command, "round": built, "fails": record["fails"], "current": current}
        return out | {"exit": last["exit"] if last else None}, None
    plugins/factory/scripts/factory.py:3397:def build_round(folder: Path) -> int:
    plugins/factory/scripts/factory.py:4763:    current decision, whether a green hand gate cleared it (`hand_gate_state()`), and the record's
    plugins/factory/scripts/factory.py:6767:def hand_gate_state(root: Path, folder: Path) -> dict:
    plugins/factory/scripts/factory.py:6804:    state = hand_gate_state(root, folder)
    plugins/factory/scripts/landing.py:177:def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
    plugins/factory/scripts/landing.py:178:    """The gate on landing round `n`'s rebased change, as `_gate_state` reads a build's: None when
    plugins/factory/scripts/landing.py:847:        state = factory.hand_gate_state(root, folder)
    plugins/factory/scripts/landing.py:2522:    stands, else None. `settled` reads a landing round already reviewed, as `_land_gate_state()`
    plugins/factory/scripts/landing.py:4267:    `resolution_signals()` asks too, `settled` (see `_land_gate_state()`). Its `timed_out` names
    plugins/factory/scripts/landing.py:4340:    gate = _land_gate_state(root, folder, n, settled)
    plugins/factory/scripts/run_state.py:9:(`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`), read with
    plugins/factory/scripts/run_state.py:302:    gate, out["gate_why"] = _gate_state(root, folder, built) if built else (None, None)
    plugins/factory/scripts/run_state.py:785:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:
    plugins/factory/scripts/train.py:1363:    write_train(main, state)  # the gates read, for `_land_gate_state()` under `land_verdict()`

### Call 5

Command:
    sed -n 3390,3415p plugins/factory/scripts/factory.py; grep -n "run_state\b\|^run_state\|run_state =" plugins/factory/scripts/factory.py | head -5; grep -n "def test.*check" tests/test_factory_gate.py | head -80
Exit: 0
Stages: 0 0
Output:
    2228:def test_a_green_check_is_taken_as_the_rounds_gate(tmp_path, capfd) -> None:
    2265:def test_a_check_is_never_added_to_a_record_the_script_didnt_write(tmp_path, capfd) -> None:
    2293:def test_an_edit_after_the_check_voids_it(tmp_path, capfd, path) -> None:
    2323:def test_a_file_staged_since_the_check_voids_it(tmp_path, capfd) -> None:
    2359:def test_a_check_is_taken_once(tmp_path, capfd) -> None:
    2374:def test_a_check_after_a_red_gate_is_the_next_attempt(tmp_path, capfd) -> None:
    2392:def test_a_check_of_another_command_is_not_taken(tmp_path, capfd) -> None:
    2404:def test_a_whole_check_satisfies_a_round_check_round(tmp_path, capfd) -> None:
    2418:def test_a_report_that_claims_a_check_counts_for_nothing(tmp_path, capfd) -> None:
    2432:def test_a_landing_gate_and_a_reviewed_round_take_no_check(tmp_path, capfd) -> None:
    2455:def test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate(
    2489:def test_a_check_whose_remote_says_75_runs_the_check_here(tmp_path, capfd) -> None:
    2509:def test_a_checks_fallback_holds_the_gates_cores(tmp_path, capfd, monkeypatch) -> None:
    2527:def test_a_check_whose_remote_decides_returns_its_exit(tmp_path, capfd, case) -> None:
    2545:def test_a_remote_check_is_not_taken_on_a_changed_tree_or_command(tmp_path, capfd, since) -> None:
    2568:def test_the_builders_prompts_name_the_check_command(tmp_path, capsys) -> None:
    2653:def test_the_gate_gives_its_check_the_share(tmp_path, capfd, monkeypatch, how) -> None:
    2680:def test_check_sees_no_marker(tmp_path, monkeypatch) -> None:
    3159:def test_check_runs_here_by_the_rule(tmp_path, capfd) -> None:
    3307:def test_gate_and_check_say_the_remote_warning(tmp_path, capfd) -> None:

### Call 6

Command:
    sed -n 1,57p tests/test_factory_gate.py; sed -n 1900,1950p tests/test_factory_gate.py; sed -n 2140,2470p tests/test_factory_gate.py
Exit: 0
Output:
    # ------------------------------------------- a builder's check run off this machine first (571)


    def test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate(
        tmp_path, capfd, monkeypatch
    ) -> None:
        """571: where the base branch names `round_check` and `round_remote`, `check` runs the remote
        first, holding one agent slot (`step: remote-gate`), told the round's `ROUND_ENV` and an
        agent's share; on its pass nothing runs here, its row names the remote and `scope: round`, and
        the snapshot takes it as a `Scope: round` attempt with the remote's command and `Changed:`."""
        root = _change(tmp_path)
        seen, full, fast = tmp_path / "remote", tmp_path / "full-ran", tmp_path / "fast-ran"
        told = tmp_path / "told"
        remote = (f"{_seen_holds(root, seen)}; printf %s \"$SDLC_CHANGED\" > "
                  f"{shlex.quote(str(told))}; echo remote-ran")  # fmt: skip
        _remote_config(root, _marker(fast), remote, check=_marker(full))
        (root / "new.txt").write_text("new\n", encoding="utf-8")
        _cores(monkeypatch, 18)
        assert factory.cmd_check(root, "008") == 0

### Call 7

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def _landing_hashes" $F; sed -n "$(grep -n 'def _landing_hashes' $F | cut -d: -f1),+30p" $F; grep -n "^def _checked\|^def _counted\|^def _snapped\|^def _times\|^def _round_config\|^def _remote_config\|^def _marker" tests/test_factory_gate.py
Exit: 0
Output:
        read-only list are recorded then, named in `off_list` (`record_off_list()`, 652 R4)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if n < 1:
            return emit({"refusals": ["a round is 1 or more"]}, 1)
        base = _base(root)
        if base is None:
            return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
        lines = [f"{digest}  {p}\n" for p, digest in _landing_hashes(root, base).items()]
        path = snapshot_path(folder, n)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(lines), encoding="utf-8", newline="\n")
    106:def _round_config(root: Path, check: str, fast: str | None, build: str | None = None) -> None:
    421:def _remote_config(root: Path, fast: str, remote: str, check: str = "echo full-ran") -> None:
    444:def _marker(path: Path) -> str:
    2119:def _counted(tmp_path: Path, then: str = "true") -> tuple[str, Path]:
    2126:def _times(ran: Path) -> int:
    2130:def _checked(root: Path, capfd, code: int = 0) -> None:
    2135:def _snapped(root: Path, capfd, n: int = 1) -> dict:

### Call 8

Command:
    sed -n 2115,2140p tests/test_factory_gate.py; sed -n 2540,2570p tests/test_factory_gate.py
Exit: 0
Output:
        if since == "tree":
            _edit(root, "README.md")
        else:
            remote = "echo remote-ran" + (" again" if since == "remote" else "")
            check = "echo another" if since == "check" else "echo full-ran"
            extra = f'round_check = "true"\nround_remote = {json.dumps(remote)}\n'
            _gate_config(root, check, extra=extra)
        _build_report(root, 1)
        gate = _snapped(root, capfd)["gate"]
        if since == "check":
            assert gate["taken"] is True, gate
            return
        assert gate["taken"] is False, gate
        assert {"tree": "README.md", "remote": "round_remote"}[since] in gate["why"], gate
        assert _verdicts(root, capfd)["next"] == "gate"


    def test_the_builders_prompts_name_the_check_command(tmp_path, capsys) -> None:
        """155 R6: every prompt the builder is sent names the full `check` command, this factory's
        own script by its absolute path; no reviewer's, arbiter's or approver's does."""

### Call 9

Command:
    grep -n "def _unlanded" -A25 plugins/factory/scripts/landing.py | head -40; grep -n "def _tree_hashes" -A20 plugins/factory/scripts/factory.py | head -25
Exit: 0
Stages: 0 0
Output:
    5566-    """Every path the change touches, as path → its content's sha256, or `deleted`. A snapshot,
    5567-    the gate's compare and the acceptance digest read it less what can never land
    5568-    (`_landing_hashes()`, 422)."""
    5569-    found = {}
    5570-    for p in _changed_paths(root, base):
    5571-        file = root / p
    5572-        found[p] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else "deleted"
    5573-    return found
    5574-
    5575-
    5576-def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    5577-    """`_tree_hashes()` less every path that can never land (`landing._unlanded()`, 415), a
    5578-    gate's output the base ignores: the one rule a round's snapshot, the gate's before/after
    5579-    compare and `accept_build()`'s digest share, so ignored output never moves any of them (422).
    5580-    Nothing is deleted: such a path is only not counted."""
    5581-    hashes = _tree_hashes(root, base)
    5582-    never = landing._unlanded(root, base, list(hashes))
    5583-    return {p: digest for p, digest in hashes.items() if p not in never}
    5584-
    5585-

### Call 10

Command:
    grep -n "def _changed_paths" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1769-    """What a build round's gate runs (321): the base branch's `[commands] round_check`, told the
    1770-    round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else
    1771-    `check`, as `(check, "full", why, None)`, `why` None when no `round_check` is set, and saying
    1772-    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    1773-    there is no merge base."""
    1774-    fast = _base_command(root, base, "round_check")
    1775-    if fast is None:
    1776-        return check, "full", None, None
    1777-    fork, paths = _changed_with_fork(root, base)
    1778-    joined = "\n".join(paths)
    1779-    if fork is None:
    1780-        why = "no merge base with the base branch"
    1781-    elif any("\n" in p for p in paths):
    1782-        why = "a changed path holds a newline"
    1783-    elif len(joined.encode("utf-8")) > CHANGED_MAX:
    1784-        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    1785-    else:
    1786-        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    1787-    return check, "full", f"ran [commands] check: {why}", None
    1788-

### Call 11

Command:
    F=plugins/factory/scripts/factory.py; sed -n 13835,13855p $F; sed -n 15066,15215p $F
Exit: 0
Output:
            out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}; rerun")
            return emit(out, 1)
        code, data, said = _sdlc(["sync", number], main)
        out["sync"] = data if data is not None else {"error": said.strip()[-300:] or f"exit {code}"}
        out["synced"] = code == 0
        out.update(worktree=str(tree), head=_git(tree, "rev-parse", "--short", "HEAD"))
        shutil.rmtree(folder)
        return emit(out)


    @command(
        "open-seed",
        "after the yes, open a seed's change from its shown drafts, through sdlc.py new",
        arg("id", help="the register id, YYYY-MM-DD-N"),
    )
    def cli_open_seed(root: Path, args) -> int:
        return cmd_open_seed(root, args.id)


    # ---------------------------------------------------------------- a spike on a seed (584)

### Call 12

Command:
    grep -n "SESSION_STARTS\|session-start" tests/test_factory_seed.py | head; 
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    grep -rln "SESSION_STARTS\|session-start" tests/ | head; grep -rn "454 R5\|carr.*start" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_run_records.py
    tests/test_factory_agent.py
    tests/test_board.py
    tests/test_autopilot.py
    tests/test_factory_agent.py:303:    """454 R5: a new session's start is a vouched row; a resumed one passes that row's model and
    tests/test_holding.py:1680:    nothing; and a `start` carrying a restart, an upgrade or a reask never starts the hold."""
    tests/test_patch_round.py:714:    """R21: a vouched `runs/land-fix-carried` makes `start` offer a patch round with the fix as its

### Call 14

Command:
    grep -n "SESSION_STARTS\|session-start\|open_seed" tests/test_factory_agent.py | head -30
Exit: 0
Stages: 0 0
Output:
    298:    path = folder / factory.run_records.SESSION_STARTS
    315:    assert factory.vouched(root, folder, folder / factory.run_records.SESSION_STARTS)
    326:    path = folder / factory.run_records.SESSION_STARTS
    340:    assert code == 1 and "session-start.jsonl isn't a record the script wrote" in out["refusals"][0]
    365:    assert factory.vouched(root, folder, folder / factory.run_records.SESSION_STARTS)
    373:    path = folder / factory.run_records.SESSION_STARTS
    391:    path = folder / factory.run_records.SESSION_STARTS

### Call 15

Command:
    grep -rn "spec-writer.sessions\|SEED_MOVES" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_board.py:727:    _write(running / "runs" / "spec-writer.sessions", "s-1\n")
    tests/test_board.py:1120:    _write(folder / "runs" / "spec-writer.sessions", "s-1\n")
    tests/test_board.py:1134:    sessions = Path("runs") / "spec-writer.sessions"
    tests/test_board.py:1226:    _write(folder / "runs" / "spec-writer.sessions", "s-1\n")
    tests/test_board.py:4441:        "097-spec-draft": {"runs/spec-writer.sessions": "s-1\n", "runs/spec-draft.md": "# d\n",
    tests/test_board.py:4443:        "098-spec-running": {"runs/spec-writer.sessions": "s-1\ns-2\n",
    tests/test_board.py:4445:        "099-spec-gone": {"runs/spec-writer.sessions": "s-1\n",
    tests/test_board.py:5628:    _write(running / "runs" / "spec-writer.sessions", "s-1\n")
    tests/test_board.py:5630:    _write(drafted / "runs" / "spec-writer.sessions", "s-1\n")
    tests/test_board.py:5635:    _write(stale / "runs" / "spec-writer.sessions", "s-1\n")

### Call 16

Command:
    ls tests | grep -i seed; grep -rln "cmd_open_seed" tests/ ; grep -rn "session_start\|record_session_start\|vouched(" tests/test_factory_seed*.py 2>/dev/null | head
Exit: 0
Stages: 0 0
Output:
    test_factory_seed.py
    tests/test_factory_seed.py
    tests/test_factory_seed.py:449:    assert factory.session_start(root, folder, sessions[0])["effort"] == "high"

### Call 17

Command:
    sed -n 400,470p tests/test_factory_seed.py
Exit: 0
Output:
        assert (row["role"], row["purpose"], row["cost_usd"]) == ("spec-writer", "spec", 0.5)
        assert _git_state(root) == git, "no branch, worktree, commit or tracked change"

        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
        )
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
        assert code == 0, out
        argv = session.calls[-1]["argv"]
        assert argv[2] == factory.prompt_part("spec", "revise", words="drop the table")
        assert argv[-2:] == ["--resume", sessions[0]]
        assert argv[argv.index("--effort") + 1] == "high", "a resume keeps its start's effort"
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
        assert code == 0 and session.calls[-1]["argv"][2] == factory.prompt_part("spec", "recheck")
        code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R2", False)
        assert code == 1 and "R2" in out["refusals"][0]

        calls = len(session.calls)
        _run(capsys, factory.cmd_seed, root, BUG)
        code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)

### Call 18

Command:
    grep -n "def test.*open\|cmd_open_seed\|spec-writer.sessions\|session_start" tests/test_factory_seed.py | head -40
Exit: 0
Stages: 0 0
Output:
    1088:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1135:def test_open_seed_writes_a_group_on_idea_fixes_and_closes(
    1142:    code, out = _run(capsys, factory.cmd_open_seed, root, ids[0])
    1155:def test_open_seed_leaves_the_taken_issue_off_closes(
    1164:    code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    1182:def test_open_seed_refuses_a_setup_or_group_changed_since_shown(
    1192:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1200:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1206:def test_open_seed_refuses_a_group_member_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    1213:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1244:        factory.cmd_open_seed(root, IDEA)
    1253:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1266:        factory.cmd_open_seed(root, IDEA)
    1270:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1282:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1315:def test_open_seed_refuses_under_autopilot(tmp_path, capsys, monkeypatch) -> None:
    1325:        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1334:def test_a_held_seed_opens_with_depends_on_and_no_builder_run(
    1364:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1437:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)

### Call 19

Command:
    sed -n 940,977p tests/test_factory_seed.py
Exit: 0
Output:
            "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
        )
        _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
        moved = {rel: (folder / rel).read_bytes() for rel in
                 ("runs/spec-writer.sessions", "runs/costs.jsonl", "runs/spec-questions.md",
                  "decisions.md")}  # fmt: skip
        _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0, out
        tree, change = _change_of(root, out["change"])
        assert {rel: (change / rel).read_bytes() for rel in moved} == moved
        _run(capsys, factory.cmd_write_spec, tree, out["change"][:3])
        for stage in ("design", "build"):
            _run(capsys, factory.cmd_stage, tree, out["change"][:3], stage)
        code, staged = _run(capsys, factory.cmd_stage, tree, out["change"][:3], "test")
        assert code == 0 and staged["cost"]["runs"] == 2, staged
        assert staged["cost"]["by_role"] == {"spec-writer": 0.5}


    @needs_uv

### Call 20

Command:
    grep -n "def _append_ledger" -A15 plugins/factory/scripts/factory.py; grep -n "^def _gate\b\|^def _build_report\|^def _fixed" -A12 tests/factory_helpers.py
Exit: 0
Output:
    185-    here it only lets a stand-in reply say what its session ran. What a test's stand-in session
    186-    ran, given to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""
    --
    337:def _gate(root, capsys) -> tuple[int, dict]:
    338-    return _run(capsys, factory.cmd_gate, root, "008")
    339-
    340-
    341:def _fixed(root: Path, n: int = 1) -> None:
    342-    """What a fix does to the round's report: added to, so a red attempt's `build_hash()`, which
    343-    takes the report in, no longer matches and the fix is gated again with no code edit (644)."""
    344-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    345-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    346-
    347-
    348-# ---------------------------------------------------------------- the step record (088)
    349-
    350-
    351-def _step(root: Path) -> Path:
    352-    return root / ".sdlc" / "work" / NAME / factory.run_records.STEP
    353-

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_factory_gate.py'
    s=open(p).read()
    old='''    keys = {"change", "check", "exit", "command", "scope", "tree", "untracked", "seconds",
                "python", "at"}  # fmt: skip
        for row, verdict, code in ((green, "PASS", "0"), (failed, "FAIL", "1")):
            assert set(row) == keys and row["scope"] == "full", row'''
    new='''    keys = {"change", "check", "exit", "command", "scope", "tree", "untracked", "seconds",
                "python", "at", "build"}  # fmt: skip
        for row, verdict, code in ((green, "PASS", "0"), (failed, "FAIL", "1")):
            assert set(row) == keys and row["scope"] == "full", row
            assert row["build"] == factory.build_hash(root), "656: the code it ran on"'''
    assert old in s; s=s.replace(old,new)
    old='''@pytest.mark.parametrize(
        "path",
        ["README.md", "-README.md", "new.txt", f"{OWN}/plan.md", f"{OWN}/notes.md", f"{OWN}/checks.md"],
    )
    def test_an_edit_after_the_check_voids_it(tmp_path, capfd, path) -> None:
        """559 R7, R13: a tracked file edited or deleted, a new untracked file, or an edit to the
        change's own notes after the check, and the gate runs: the snapshot names what differs."""'''
    new='''@pytest.mark.parametrize("path", ["README.md", "-README.md", "new.txt"])
    def test_an_edit_after_the_check_voids_it(tmp_path, capfd, path) -> None:
        """559 R7, R13: a tracked file edited or deleted, or a new untracked file after the check, and
        the gate runs: the snapshot names what differs."""'''
    assert old in s; s=s.replace(old,new)
    old='''def test_what_the_script_writes_since_leaves_it_good(tmp_path, capfd) -> None:
        """559 R7: the change's `build/` and `runs/` and its `decisions.md`, which the script and the
        person write between the check and the snapshot, leave the check good."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _checked(root, capfd)
        for path in ("build/extra.md", "runs/costs.jsonl", "decisions.md"):'''
    new='''def test_what_the_script_writes_since_leaves_it_good(tmp_path, capfd) -> None:
        """559 R7, 656: the change's `build/` and `runs/` and its `decisions.md`, which the script and
        the person write between the check and the snapshot, and the builder's own `plan.md`,
        `notes.md` and `checks.md`, none of them code the gate reads, leave the check good."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        _checked(root, capfd)
        for path in ("build/extra.md", "runs/costs.jsonl", "decisions.md", "plan.md", "notes.md",
                     "checks.md"):  # fmt: skip'''
    assert old in s; s=s.replace(old,new)
    anchor='''def test_a_check_after_a_red_gate_is_the_next_attempt(tmp_path, capfd) -> None:'''
    add='''def _ran_nothing(root: Path, capfd) -> str:
        """`check` on code already passed: exit 0, nothing run, and why on stderr."""
        assert factory.cmd_check(root, "008") == 0
        said = capfd.readouterr()
        assert said.out == "", said
        assert said.err.startswith(f"{NAME}: this code already passed") and "nothing ran" in said.err
        return said.err


    def test_a_check_on_code_whose_round_gate_passed_runs_nothing(tmp_path, capfd) -> None:
        """656: the round's gate passed on this code, and a rewritten report leaves it current, so a
        `check` runs nothing, says so on stderr and writes no ledger row."""
        root = _change(tmp_path)
        command, ran = _counted(tmp_path)
        _gate_config(root, command)
        (root / "README.md").write_text("built\\n", encoding="utf-8")
        _build_report(root, 1)
        assert _gate(root, capfd)[0] == 0 and _times(ran) == 1
        _fixed(root)
        assert "round 1's gate" in _ran_nothing(root, capfd)
        assert _times(ran) == 1 and _check_rows(root) == []
        (root / "README.md").write_text("edited after\\n", encoding="utf-8")
        _checked(root, capfd)
        assert _times(ran) == 2, "an edit to the code runs it"


    def test_a_check_on_code_a_green_check_passed_runs_nothing(tmp_path, capfd) -> None:
        """656: a green check not yet taken, on the same code by the same command: a second `check`,
        after a note edited, runs nothing, and the first is still taken at the snapshot, once."""
        root = _change(tmp_path)
        command, ran = _counted(tmp_path)
        _gate_config(root, command)
        (root / "README.md").write_text("built\\n", encoding="utf-8")
        _checked(root, capfd)
        _edit(root, f"{OWN}/notes.md")
        assert "an earlier check" in _ran_nothing(root, capfd)
        assert _times(ran) == 1 and len(_check_rows(root)) == 1
        _build_report(root, 1)
        assert _snapped(root, capfd)["gate"]["taken"] is True
        assert [a["source"] for a in _attempts(root)] == ["check"]
        assert _verdicts(root, capfd)["next"] == "review"


    @pytest.mark.parametrize("since", ["red", "edit", "command", "staged"])
    def test_a_check_runs_again_on_what_never_passed(tmp_path, capfd, since) -> None:
        """656: a red check never counts as passed, so a second one with no edit runs the command; an
        edit to the code, another command or a file staged since runs it too."""
        root = _change(tmp_path)
        red = tmp_path / "red"
        if since == "red":
            red.touch()
        command, ran = _counted(tmp_path, f'test ! -e "{red.as_posix()}"')
        _gate_config(root, command)
        (root / "new.txt").write_text("new\\n", encoding="utf-8")
        _checked(root, capfd, 1 if since == "red" else 0)
        if since == "edit":
            _edit(root, "README.md")
        elif since == "command":
            command += " && true"
            _gate_config(root, command)
        elif since == "staged":
            _git(root, "add", "new.txt")
        _checked(root, capfd, 1 if since == "red" else 0)
        assert _times(ran) == 2 and len(_check_rows(root)) == 2


    def test_a_check_row_without_its_code_is_read_as_before(tmp_path, capfd) -> None:
        """656: a row written before checks recorded their code (a change in flight) never stands in
        for a run, and a note edited since it still voids it."""
        root = _change(tmp_path)
        command, ran = _counted(tmp_path)
        _gate_config(root, command)
        _checked(root, capfd)
        ledger = _ledger(root)
        rows = [json.loads(x) for x in ledger.read_text(encoding="utf-8").splitlines()]
        for row in rows:
            row.pop("build", None)
        ledger.write_text("".join(json.dumps(r) + "\\n" for r in rows), encoding="utf-8")
        _checked(root, capfd)
        assert _times(ran) == 2
        ledger.write_text("".join(json.dumps(r) + "\\n" for r in rows), encoding="utf-8")
        _edit(root, f"{OWN}/notes.md")
        _build_report(root, 1)
        gate = _snapped(root, capfd)["gate"]
        assert gate["taken"] is False and "notes.md" in gate["why"], gate


    '''
    assert anchor in s; s=s.replace(anchor, add+anchor,1)
    open(p,'w').write(s)
    EOF
    grep -n "^def _edit\|^OWN" tests/test_factory_gate.py
Exit: 0
Output:
    2280:def _edit(root: Path, path: str) -> None:
    2287:OWN = f".sdlc/work/{NAME}"

### Call 22

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    old='''    assert {rel: (change / rel).read_bytes() for rel in moved} == moved
        _run(capsys, factory.cmd_write_spec, tree, out["change"][:3])'''
    new='''    assert {rel: (change / rel).read_bytes() for rel in moved} == moved
        starts = change / factory.run_records.SESSION_STARTS
        assert factory.vouched(tree, change, starts), "656: carried as a record the script wrote"
        _run(capsys, factory.cmd_write_spec, tree, out["change"][:3])'''
    assert old in s; s=s.replace(old,new)
    anchor='''@needs_uv
    def test_open_seed_reports_head_and_removes_the_seed_folder_last('''
    add='''@needs_uv
    def test_open_seed_carries_no_session_rows_it_couldnt_vouch(tmp_path, capsys, monkeypatch) -> None:
        """656: the sessions' start rows are vouched under the change before they move; a vouch that
        fails leaves them behind, so the change starts with none, never with rows it refuses."""
        root, folder = _seeded(tmp_path, capsys)
        monkeypatch.setattr(factory, "_claude", Session())
        _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
        _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert (folder / factory.run_records.SESSION_STARTS).is_file()
        vouch = factory._vouch

        def refused(main, owner, path, text):
            if path.name == factory.run_records.SESSION_STARTS.name:
                raise OSError("ledger full")
            return vouch(main, owner, path, text)

        monkeypatch.setattr(factory, "_vouch", refused)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0, out
        _, change = _change_of(root, out["change"])
        assert not (change / factory.run_records.SESSION_STARTS).exists()
        assert (change / "runs" / "spec-writer.sessions").is_file(), "the rest still moves"


    '''
    assert anchor in s; s=s.replace(anchor, add+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py -k "ran_nothing or runs_nothing or runs_again or without_its_code or records_what_it_ran or leaves_it_good or edit_after" tests/test_factory_seed.py::test_open_seed_carries_no_session_rows_it_couldnt_vouch tests/test_factory_seed.py::test_seed_spend_is_counted_in_the_change 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
            """559 R7, 656: the change's `build/` and `runs/` and its `decisions.md`, which the script and
            the person write between the check and the snapshot, and the builder's own `plan.md`,
            `notes.md` and `checks.md`, none of them code the gate reads, leave the check good."""
            root = _change(tmp_path)
            _gate_config(root, "true")
            _checked(root, capfd)
            for path in ("build/extra.md", "runs/costs.jsonl", "decisions.md", "plan.md", "notes.md",
                         "checks.md"):  # fmt: skip
                _edit(root, f"{OWN}/{path}")
            _build_report(root, 1)
    >       assert _snapped(root, capfd)["gate"]["taken"] is True
    E       assert False is True

    tests/test_factory_gate.py:2320: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_check_records_what_it_ran_in_the_ledger
    FAILED tests/test_factory_gate.py::test_a_check_on_code_a_green_check_passed_runs_nothing
    FAILED tests/test_factory_gate.py::test_a_check_on_code_whose_round_gate_passed_runs_nothing
    FAILED tests/test_factory_gate.py::test_what_the_script_writes_since_leaves_it_good
    4 failed, 14 passed in 2.62s

### Call 23

Command:
    uv run --group dev pytest -q -rs tests/test_factory_seed.py::test_open_seed_carries_no_session_rows_it_couldnt_vouch tests/test_factory_seed.py::test_seed_spend_is_counted_in_the_change 2>&1 | tail -5; grep -n "def needs_uv\|needs_uv =" -A4 tests/factory_helpers.py
Exit: 0
Output:
    E        +      where PosixPath('runs/session-start.jsonl') = <module 'factory_run_records' from '<path-to-clone>/.claude/worktrees/656-checks-run-once-per-code/scripts/run_records.py'>.SESSION_STARTS
    E        +        where <module 'factory_run_records' from '<path-to-clone>/.claude/worktrees/656-checks-run-once-per-code/scripts/run_records.py'> = factory.run_records

    tests/test_factory_seed.py:999: AssertionError
    1 failed, 1 passed in 3.04s
    386:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    387-
    388-
    389-def _commit_on_main(root: Path, name: str, text: str) -> None:
    390-    (root / name).write_text(text, encoding="utf-8")

### Call 24

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)

    rep('''# The ledger's fourth row (559): what `check` ran, once its command ended (`_record_check()`), as
    # `{"change", "check": "PASS"|"FAIL", "exit", "command", "scope": "full"|"round", "tree",
    # "untracked", "seconds", "python", "at"}`, a `round` row, `round_remote`'s (571), with the
    # `changed` digest of the paths it was told. With no `record` or `sha256` it vouches for nothing,
    # and is no verdict of its own: `take_check()` alone reads it, for the round's gate attempt. The
    # factory's alone.''','''# The ledger's fourth row (559): what `check` ran, once its command ended (`_record_check()`), as
    # `{"change", "check": "PASS"|"FAIL", "exit", "command", "scope": "full"|"round", "tree",
    # "untracked", "seconds", "python", "at", "build"}`, a `round` row, `round_remote`'s (571), with
    # the `changed` digest of the paths it was told, and `build` the code it ran on (`build_hash()`,
    # 656), absent from a row written before. With no `record` or `sha256` it vouches for nothing,
    # and is no verdict of its own: `take_check()` reads it, for the round's gate attempt, and
    # `cmd_check()`, so a pass isn't run again (`_passed_already()`). The factory's alone.''')

    rep('''    """Why the check `row` can't stand for round `n`'s gate, or None when it can (559): the round
        is the newest build round, unreviewed; the check passed, by the base branch's `[commands]
        check` as it is now (its `round_remote`, for a row of scope `round`, 571), with no round gate
        recorded since; and the worktree is as it was, but for
        what the script and the person write between a check and the snapshot (the change's own
        `build/` and `runs/`, and its `decisions.md`), nothing untracked then being staged now."""''',
    '''    """Why the check `row` can't stand for round `n`'s gate, or None when it can (559): the round
        is the newest build round, unreviewed; the check passed, by the base branch's `[commands]
        check` as it is now (its `round_remote`, for a row of scope `round`, 571), with no round gate
        recorded since; and the code is as it ran on, by the round gate's own rule (`build_hash()`,
        644, 656), so nothing in the change's folder voids it, nothing untracked then being staged
        now. A row with no `build`, written before 656, is read by the worktree as it was, but for
        what the script and the person write between a check and the snapshot (the change's own
        `build/` and `runs/`, and its `decisions.md`)."""''')

    rep('''    then, now = row.get("tree"), worktree_tree(root)
        moved = None
        if then and now:''','''    built = row.get("build")
        if built is not None and built != build_hash(root):
            return "the code changed since the check"
        then, now = row.get("tree"), worktree_tree(root) if built is None else None
        moved = [] if built is not None else None
        if then and now:''')

    rep('''def _remote_check(
        root: Path, folder: Path, base: str, remote: str, extra: dict | None, cfg: dict
    ) -> int | None:''','''def _remote_check(
        root: Path, folder: Path, base: str, remote: str, extra: dict | None, cfg: dict,
        build: str | None,
    ) -> int | None:''')
    rep('''        "tree": ran["ran_on"], "untracked": ran["unseen"], "seconds": ran["seconds"],
        })  # fmt: skip''','''        "tree": ran["ran_on"], "untracked": ran["unseen"], "seconds": ran["seconds"],
            "build": build,
        })  # fmt: skip''')
    rep('''        decided = _remote_check(root, folder, base, remote, extra, cfg)''','''        decided = _remote_check(root, folder, base, remote, extra, cfg, build)''')
    rep('''        "scope": "full", "tree": tree, "untracked": unseen, "seconds": seconds,
        })  # fmt: skip
        return 1 if done is None else done.returncode''','''        "scope": "full", "tree": tree, "untracked": unseen, "seconds": seconds, "build": build,
        })  # fmt: skip
        return 1 if done is None else done.returncode''')
    rep('''        why = "the base branch's .sdlc/config.toml has no [commands] check"
            return emit({"refusals": [why]}, 1)
        cfg = load_config(root)[0]
        catch = cfg["park"]["exit"] is not None''','''        why = "the base branch's .sdlc/config.toml has no [commands] check"
            return emit({"refusals": [why]}, 1)
        _git_forget()
        build = None
        with suppress(OSError):
            build = build_hash(root)
        already = _passed_already(root, folder, base, build)
        if already:
            print(f"{folder.name}: this code already passed {already}; nothing ran", file=sys.stderr,
                  flush=True)  # fmt: skip
            return 0
        cfg = load_config(root)[0]
        catch = cfg["park"]["exit"] is not None''')

    rep('''@memo_call
    def cmd_check(root: Path, ident: str) -> int:''','''def _passed_already(root: Path, folder: Path, base: str, build: str | None) -> str | None:
        """What already passed the code `build` as it stands, so `check` runs nothing (656), or None:
        the newest build round's gate, its last attempt a PASS on this code (`_gate_state()`); else
        the newest check, a PASS not yet spent on a round's gate, on this code by the command it would
        be taken for, nothing untracked then staged since (`_check_stale()`'s rules). A row with no
        `build` never stands, nor does a red run."""
        built = build_round(folder)
        if built:
            gate, _ = run_state._gate_state(root, folder, built)
            if gate and gate["current"] == "PASS":
                return f"round {built}'s gate"
        row, gated = newest_check(root, folder)
        if row is None or gated or row.get("check") != "PASS" or build is None:
            return None
        if row.get("build") != build:
            return None
        key = "round_remote" if row.get("scope") == "round" else "check"
        if row.get("command") != _base_command(root, base, key):
            return None
        if _untracked_count(root) != row.get("untracked"):
            return None
        return f"an earlier check ({row.get('at')}), which the round's snapshot takes as its gate"


    @memo_call
    def cmd_check(root: Path, ident: str) -> int:''')
    open(p,'w').write(s)
    EOF
    sed -n "$(grep -n 'def _check_stale' plugins/factory/scripts/factory.py | cut -d: -f1),+48p" plugins/factory/scripts/factory.py
Exit: 0
Output:
        if then and now:
            moved = _git_z(root, "diff-tree", "-r", "--name-only", "-z", "--no-renames", then, now)
        if moved is None:
            return "git can't compare the worktree with the tree the check ran on"
        own = f"{work_rel(root)}/{folder.name}/"
        written = (f"{own}build/", f"{own}runs/")
        moved = [p for p in moved if not p.startswith(written) and p != f"{own}decisions.md"]
        if moved:
            more = f" and {len(moved) - 5} more" if len(moved) > 5 else ""
            return f"changed since the check: {', '.join(moved[:5])}{more}"
        unseen = _untracked_count(root)
        if unseen is None or unseen != row.get("untracked"):
            return "what is untracked isn't what was as the check ran"
        return None


    def take_check(root: Path, folder: Path, n: int, base: str) -> dict | None:
        """Take change `folder`'s newest `check` as round `n`'s gate attempt when it can stand for it
        (`_check_stale()`, 559), so the gate doesn't run the same command on the same tree again:
        `{taken, attempt, to}`, or `{taken: False, why}`; None with no check on record. Read from the

### Call 25

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    built = row.get("build")
        if built is not None and built != build_hash(root):
            return "the code changed since the check"
        then, now = row.get("tree"), worktree_tree(root) if built is None else None
        moved = [] if built is not None else None
        if then and now:
            moved = _git_z(root, "diff-tree", "-r", "--name-only", "-z", "--no-renames", then, now)
        if moved is None:
            return "git can't compare the worktree with the tree the check ran on"
        own = f"{work_rel(root)}/{folder.name}/"
        written = (f"{own}build/", f"{own}runs/")
        moved = [p for p in moved if not p.startswith(written) and p != f"{own}decisions.md"]
        if moved:
            more = f" and {len(moved) - 5} more" if len(moved) > 5 else ""
            return f"changed since the check: {', '.join(moved[:5])}{more}"
        unseen'''
    new='''    built = row.get("build")
        if built is None or built != build_hash(root):
            then, now = row.get("tree"), worktree_tree(root)
            moved = None
            if then and now:
                moved = _git_z(root, "diff-tree", "-r", "--name-only", "-z", "--no-renames", then, now)
            if moved is None:
                return "git can't compare the worktree with the tree the check ran on"
            own = f"{work_rel(root)}/{folder.name}/"
            written = (own,) if built else (f"{own}build/", f"{own}runs/")
            moved = [p for p in moved if not p.startswith(written) and p != f"{own}decisions.md"]
            if moved:
                more = f" and {len(moved) - 5} more" if len(moved) > 5 else ""
                return f"changed since the check: {', '.join(moved[:5])}{more}"
            if built:
                return "the code changed since the check"
        unseen'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py -k "check" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            assert factory.cmd_check(root, "008") == 0
            err = capfd.readouterr().err.splitlines()
    >       assert err.count(f"{NAME}: the remote gate warns: the budget runs low") == 1, err
    E       AssertionError: ["008-reopen-drafts: this code already passed round 1's gate; nothing ran"]
    E       assert 0 == 1
    E        +  where 0 = <built-in method count of list object at 0x10b194e00>('008-reopen-drafts: the remote gate warns: the budget runs low')
    E        +    where <built-in method count of list object at 0x10b194e00> = ["008-reopen-drafts: this code already passed round 1's gate; nothing ran"].count

    tests/test_factory_gate.py:3405: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_only_the_newest_run_counts[red check]
    FAILED tests/test_factory_gate.py::test_a_check_records_what_it_ran_in_the_ledger
    FAILED tests/test_factory_gate.py::test_check_runs_here_by_the_rule - Asserti...
    FAILED tests/test_factory_gate.py::test_gate_and_check_say_the_remote_warning
    4 failed, 73 passed in 7.00s

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py -k "newest_run_counts or records_what_it_ran or runs_here_by_the_rule" 2>&1 | grep -E "^E|test_factory_gate.py:[0-9]+:" | head -30; sed -n "$(grep -n 'def test_check_runs_here_by_the_rule' tests/test_factory_gate.py | cut -d: -f1),+45p" tests/test_factory_gate.py
Exit: 0
Output:
            remote_key = factory.REMOTE_PAIRS[at][0]
            _figures(root, at, 30.0, remote_key, 60.0)
        step, level, _ = factory.REMOTE_LOCAL["land"]
        path = Path(factory._slot_dir(root)) / factory.MACHINE_HISTORY
        with path.open("a", encoding="utf-8", newline="\n") as f:
            for scope in ("land_rest", "full"):
                row = {"step": "build" if scope == "full" else step, "level": level, "scope": scope,
                       "seconds": 30.0, "cores": 1.0}  # fmt: skip
                f.write((json.dumps(row) + "\n") * 5)
        folder = root / ".sdlc" / "work" / NAME
        if case == "no key":
            _round_config(root, "echo full-ran", "echo round-ran")
            _build_report(root, 1)
            code, out = _gate(root, capfd)
            name = "round-1.gate.md"
        else:
            extra = 'build = "echo build-ran"\n' if case == "build" else ""
            _land_remote_config(root, "echo remote-ran", extra=extra)
            if case != "build":
                _in_a_train(monkeypatch, rest="echo rest-ran" if case == "land_rest" else None,

### Call 27

Command:
    sed -n "$(grep -n 'def test_gate_and_check_say_the_remote_warning' tests/test_factory_gate.py | cut -d: -f1),+25p" tests/test_factory_gate.py
Exit: 0
Output:
    def test_gate_and_check_say_the_remote_warning(tmp_path, capfd) -> None:
        """602 R13: `gate`'s JSON carries `remote_warning` when its remote printed one, and none when
        it didn't; `check` prints one stderr line, `<change>: the remote gate warns: <text>`."""
        root = _change(tmp_path)
        remote = "echo 'SDLC-REMOTE-WARN: the budget runs low'; exit 75"
        _remote_config(root, "echo round-said", remote)
        _build_report(root, 1)
        code, out = _gate(root, capfd)
        assert code == 0 and out["remote_warning"] == "the budget runs low", out
        assert factory.cmd_check(root, "008") == 0
        err = capfd.readouterr().err.splitlines()
        assert err.count(f"{NAME}: the remote gate warns: the budget runs low") == 1, err
        other = _change(tmp_path / "plain")
        _remote_config(other, "echo round-said", "echo remote-said")
        _build_report(other, 1)
        code, out = _gate(other, capfd)
        assert code == 0 and "remote_warning" not in out, out
        assert factory.cmd_check(other, "008") == 0
        assert "warns" not in capfd.readouterr().err

### Call 28

Command:
    python3 - <<'EOF'
    p='tests/test_factory_gate.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:90]
        s=s.replace(old,new)
    rep('''    code, out = _gate(root, capfd)
        assert code == 0 and out["remote_warning"] == "the budget runs low", out
        assert factory.cmd_check(root, "008") == 0''','''    code, out = _gate(root, capfd)
        assert code == 0 and out["remote_warning"] == "the budget runs low", out
        _edit(root, "README.md")
        assert factory.cmd_check(root, "008") == 0''')
    rep('''    code, out = _gate(other, capfd)
        assert code == 0 and "remote_warning" not in out, out
        assert factory.cmd_check(other, "008") == 0''','''    code, out = _gate(other, capfd)
        assert code == 0 and "remote_warning" not in out, out
        _edit(other, "README.md")
        assert factory.cmd_check(other, "008") == 0''')
    rep('''    # At twice the overhead or more, the remote runs first, as today.
        _figures(root, "check", 900.0, "round_remote", 60.0, n=20)''','''    # At twice the overhead or more, the remote runs first, as today.
        _figures(root, "check", 900.0, "round_remote", 60.0, n=20)
        _edit(root, "README.md")''')
    rep('''    tree = factory.worktree_tree(root)
        red.touch()
        _checked(root, capfd, 1)''','''    tree = factory.worktree_tree(root)
        built = factory.build_hash(root)
        red.touch()
        (root / "new.txt").write_text("newer\\n", encoding="utf-8")
        _checked(root, capfd, 1)''')
    rep('''        assert row["build"] == factory.build_hash(root), "656: the code it ran on"''','''    assert (green["build"], failed["build"]) == (built, factory.build_hash(root)), "656: its code"''')
    rep('''    if since == "red check":
            _checked(root, capfd, 1)
        else:''','''    if since == "red check":
            # 656: a check on code already passed runs nothing, so the red one runs on an edit,
            # undone before the snapshot.
            readme = (root / "README.md").read_text(encoding="utf-8")
            _edit(root, "README.md")
            _checked(root, capfd, 1)
            (root / "README.md").write_text(readme, encoding="utf-8")
        else:''')
    open(p,'w').write(s)
    EOF
    grep -n 'assert (green\["build"\]' -B3 tests/test_factory_gate.py
Exit: 0
Output:
    2175-            "python", "at", "build"}  # fmt: skip
    2176-    for row, verdict, code in ((green, "PASS", "0"), (failed, "FAIL", "1")):
    2177-        assert set(row) == keys and row["scope"] == "full", row
    2178:    assert (green["build"], failed["build"]) == (built, factory.build_hash(root)), "656: its code"

### Call 29

Command:
    sed -n 2170,2190p tests/test_factory_gate.py
Exit: 0
Output:
        rows = _check_rows(root)
        assert len(rows) == 2, rows
        green, failed = rows
        keys = {"change", "check", "exit", "command", "scope", "tree", "untracked", "seconds",
                "python", "at", "build"}  # fmt: skip
        for row, verdict, code in ((green, "PASS", "0"), (failed, "FAIL", "1")):
            assert set(row) == keys and row["scope"] == "full", row
        assert (green["build"], failed["build"]) == (built, factory.build_hash(root)), "656: its code"
            assert (row["change"], row["check"], row["exit"]) == (NAME, verdict, code), row
            assert (row["command"], row["untracked"]) == (command, 1), row
            assert row["seconds"] >= 0 and row["python"], row
            assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", row["at"]), row
        moved = _git(root, "diff-tree", "-r", "--name-only", green["tree"], tree).splitlines()
        assert all(p.startswith(f".sdlc/work/{NAME}/runs/") for p in moved), moved
        assert "new.txt" in _git(root, "ls-tree", "-r", "--name-only", green["tree"]).splitlines()
        record = folder / "build" / "round-1.gate.md"
        record.parent.mkdir()
        for row in rows:
            record.write_text(json.dumps(row) + "\n", encoding="utf-8")
            assert not factory.vouched(root, folder, record)

### Call 30

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py -k "check or remote" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    ........................................................................ [ 59%]
    ..................................................                       [100%]
    122 passed in 10.87s

### Call 31

Command:
    grep -rln "cmd_check\b\|\"check\", \"0\|'check', " tests/ | grep -v test_factory_gate
Exit: 0
Stages: 0 0
Output:
    tests/test_train.py
    tests/test_factory_sweep.py
    tests/test_patch_round.py
    tests/test_factory_park.py
    tests/test_gate_queue.py
    tests/test_machine.py
    tests/test_hand_gate.py

### Call 32

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_seed.py tests/test_factory_agent.py -k "open_seed or seed_spend or session" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    ..........................................                               [100%]
    42 passed in 12.49s

### Call 33

Command:
    git grep -n -E "checks\.md\` included|voids it|plan\.md.{0,40}notes\.md.{0,40}checks\.md" -- '*.md' '*.py' | grep -v "^.sdlc/work" 
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:497:  `round_check` round too, as a full attempt. Any path that differs since voids it, but for the
    plugins/factory/agents/builder.md:81:edit after it voids it, `plan.md`, `notes.md` and `checks.md` included, as does staging a file, and
    plugins/factory/scripts/factory.py:6371:    644, 656), so nothing in the change's folder voids it, nothing untracked then being staged
    scripts/sdlc.py:9636:    "intent.md": 0, "spec.md": 1, "plan.md": 2, "notes.md": 3, "checks.md": 4, "findings.md": 5,
    tests/test_factory_gate.py:2449:    for a run, and a note edited since it still voids it."""

### Call 34

Command:
    sed -n 74,86p plugins/factory/agents/builder.md; echo ----; sed -n 488,506p plugins/factory/README.md; echo ----; git grep -n -i "green check\|a green \`check\`\|\`check\`.*taken\|From: check" docs/REFERENCE.md plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
      records the tree it ran on (`Worktree:`) and a round check's the digest of its changed paths
      (`Changed:`). A green `factory.py check` stands for the round's gate when nothing has changed
      since: `factory.py snapshot`, run after every builder report, takes it as the attempt, vouched as
      any is, with a `From: check, <seconds>s, ended <UTC time>` line where a gate's `Seconds:` and
      `Waited:` stand, so its time, already the builder's, is counted once. It satisfies a
      `round_check` round too, as a full attempt. Any path that differs since voids it, but for the
      change's own `build/`, `runs/` and `decisions.md`, which the script and you write in between; so
      does a file staged since, a later red `check`, a gate run since, or a new `[commands] check` on
      the base branch, and the gate then runs as it would have. What `snapshot` prints says which
      (`gate`). No landing or patch round's gate is ever taken from one. The check ran in the session
      that called it, so a variable that session set reached the host's command; the `From:` line says
      where the pass came from. `factory.py check` runs `check`, but where a round gate would run
      `round_remote` first, so does it when it pays by `check`'s own time (saying so on stderr), one
      agent slot held less its session's own, the remote's
      output printed and its exit returned: a pass is taken as a `Scope: round` attempt naming
    ----
    docs/REFERENCE.md:825:would run, its attempt marked `From: check`, and `Scope: round` when `round_remote` passed it. A factory landing's gate runs
    docs/REFERENCE.md:3001:counts the attempts taken from a `factory.py check` (their `From: check` line, *Configuration*),
    plugins/factory/README.md:495:  any is, with a `From: check, <seconds>s, ended <UTC time>` line where a gate's `Seconds:` and
    plugins/factory/README.md:850:  round's gate (`From: check`, above), so a run made last costs no second one.

### Call 35

Command:
    sed -n 818,830p docs/REFERENCE.md; echo ---; sed -n 844,852p plugins/factory/README.md
Exit: 0
Output:
    build. They are read from the base branch alone, and ship and the hand gate still run `check`.
    `factory.py check`, a builder's full run, tries `round_remote` first wherever a round gate would,
    when it pays by `check`'s own time, holding no more than its session's agent slot, and on its exit 75 runs `check` here. A green
    `factory.py check` with nothing edited since stands for the round's gate, whichever of the two it
    would run, its attempt marked `From: check`, and `Scope: round` when `round_remote` passed it. A factory landing's gate runs
    `check` too, but for a change alone on the base whose
    round gate passed on the tree that lands, but for the register and its own folder (the base moved
    by the register alone, no conflict resolved while stacking, no `[commands] build` due, and no path
    outside the change folders untracked as the round ran, since a check reading `git ls-files`
    never saw it): that gate is
    ---
      agent's own session (or, per command, the command that runs it) holds, its output and exit the
      command's; where a round gate would run `[commands] round_remote` first, so does it, when it
      pays, holding
      an agent's weight less the same, and runs `check` here only on the remote's clean exit 75.
      Once it ends, the script adds one row to the records ledger: its verdict by the gate's own
      rule, the tree it ran on and its scope. A green one with nothing edited since is taken as the
      round's gate (`From: check`, above), so a run made last costs no second one.
    - **Proved before it is handed back.** Before each report the builder breaks the code each new
      requirement's test covers, sees that test fail on its assertion, puts the code back and runs it

### Call 36

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1, (p, old[:60]); open(p,'w').write(s.replace(old,new))
    rep('plugins/factory/agents/builder.md','''A green `check` with no edit after it is taken as the round's gate: once you have reported, the
    script records it in `build/round-N.gate.md` (`From: check`) and the gate doesn't run again. Any
    edit after it voids it, `plan.md`, `notes.md` and `checks.md` included, as does staging a file, and
    the gate then runs as it would have; a red `check` counts for nothing. So when you want a full run,
    run it last, once everything but your report is written.''','''A green `check` with no code edited after it is taken as the round's gate: once you have reported,
    the script records it in `build/round-N.gate.md` (`From: check`) and the gate doesn't run again.
    An edit to the code after it voids it, as does staging a file, and the gate then runs as it would
    have; an edit in the change's folder (`plan.md`, `notes.md`, `checks.md`, your report) leaves it
    good. A red `check` counts for nothing. A `check` on code that a green check or the round's gate
    already passed runs nothing and says so. So when you want a full run, run it once the code is
    done.''')
    rep('plugins/factory/README.md','''`round_check` round too, as a full attempt. Any path that differs since voids it, but for the
      change's own `build/`, `runs/` and `decisions.md`, which the script and you write in between; so
      does a file staged since,''','''`round_check` round too, as a full attempt. Any change since to the code the round's gate judges
      (`build_hash()`, 644) voids it, but nothing in the change's own folder (its `plan.md`, `notes.md`
      and `checks.md` included, 656; a check recorded before 656, by its tree, voids for any path but
      the folder's `build/`, `runs/` and `decisions.md`); so does a file staged since,''')
    rep('plugins/factory/README.md','''  rule, the tree it ran on and its scope. A green one with nothing edited since is taken as the
      round's gate (`From: check`, above), so a run made last costs no second one.''','''  rule, the tree it ran on, the code it ran on (`build_hash()`) and its scope. A green one with
      no code edited since is taken as the round's gate (`From: check`, above), so a run made once the
      code is done costs no second one; and a `check` on code that such a check, or the round's own
      gate, already passed runs nothing, exits 0 and says why on stderr, writing no row (656).''')
    rep('docs/REFERENCE.md','''`factory.py check` with nothing edited since stands for the round's gate, whichever of the two it
    would run, its attempt marked `From: check`, and `Scope: round` when `round_remote` passed it.''','''`factory.py check` with no code edited since (an edit in the change's own folder doesn't count)
    stands for the round's gate, whichever of the two it would run, its attempt marked `From: check`,
    and `Scope: round` when `round_remote` passed it; and a `check` on code that such a check or the
    round's gate already passed runs nothing.''')
    EOF
    git grep -n "nothing edited since\|with no edit after" -- '*.md' ':!.sdlc/work' | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/agents/builder.md:270:`check` command, with nothing edited since, is recorded there in the gate's place (`From: check`);

### Call 37

Command:
    sed -n 266,273p plugins/factory/agents/builder.md; git grep -n "builder.md" tests/ | grep -i "budget\|words\|lines" | head -5
Exit: 0
Stages: 0 1 0
Output:
    Before any reviewer reads your build, `factory.py` runs the repo's gate on it itself, the base
    branch's `[commands] check` (or its `[commands] round_check` when set, the attempt marked
    `Scope: round`), and records each attempt in
    `.sdlc/work/NNN-slug/build/round-N.gate.md`. That file is the gate's record. A green run of the
    `check` command, with nothing edited since, is recorded there in the gate's place (`From: check`);
    any other run of yours is a check along the way. When it is red, the supervisor resumes you naming that file: fix what its
    output shows, in the change's code (never the gate's own config), and report as you would any round.
    Your report is added to the round's, and the gate runs again. Two fixes a round; a third red gate

### Call 38

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_gate.py tests/test_factory_seed.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_gate.py tests/test_factory_seed.py; uv run --group dev pytest -q -n 4 tests/test_factory_static.py tests/test_budgets.py 2>&1 | tail -3; ls tests | grep -i -E "budget|static|prompt" 
Exit: 0
Stages: 0 0
Output:
    7626 | def _remote_check(
         -     root: Path, folder: Path, base: str, remote: str, extra: dict | None, cfg: dict,
    7627 +     root: Path,
    7628 +     folder: Path,
    7629 +     base: str,
    7630 +     remote: str,
    7631 +     extra: dict | None,
    7632 +     cfg: dict,
    7633 |     build: str | None,
         |

    1 file would be reformatted, 2 files already formatted


    no tests ran in 0.76s
    prompts
    static_gate.py
    test_prompt_paths.py
    test_prompts.py
    test_static_gate.py

### Call 39

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py && git diff --stat
Exit: 0
Output:
    1 file reformatted
     docs/REFERENCE.md                  |   6 +-
     plugins/factory/README.md          |  13 +++--
     plugins/factory/agents/builder.md  |  14 +++--
     plugins/factory/scripts/factory.py | 105 ++++++++++++++++++++++++---------
     tests/test_factory_gate.py         | 117 +++++++++++++++++++++++++++++++++----
     tests/test_factory_seed.py         |  26 +++++++++
     6 files changed, 232 insertions(+), 49 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 40

Command:
    grep -n 'gate\["current"\] == "PASS"\|if row is None or gated or row.get("check")\|if row.get("build") != build:\|if _untracked_count(root) != row.get("untracked")\|written = (own,) if built\|if rel == run_records.SESSION_STARTS and not carried' plugins/factory/scripts/factory.py
Exit: 0
Output:
    6399:        written = (own,) if built else (f"{own}build/", f"{own}runs/")
    7687:        if gate and gate["current"] == "PASS":
    7690:    if row is None or gated or row.get("check") != "PASS" or build is None:
    7692:    if row.get("build") != build:
    7697:    if _untracked_count(root) != row.get("untracked"):
    15221:        if rel == run_records.SESSION_STARTS and not carried:

### Call 41

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_check_on_code_whose_round_gate_passed_runs_nothing 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    __________ test_a_check_on_code_whose_round_gate_passed_runs_nothing ___________
        def test_a_check_on_code_whose_round_gate_passed_runs_nothing(tmp_path, capfd) -> None:
            """656: the round's gate passed on this code, and a rewritten report leaves it current, so a
            """`check` on code already passed: exit 0, nothing run, and why on stderr."""

### Call 42

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_check_on_code_whose_round_gate_passed_runs_nothing 2>&1 | grep -E "^E  |AssertionError|[0-9]+ (passed|failed)" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (False)
    E        +  where False = <built-in method startswith of str object at 0x106981718>('008-reopen-drafts: this code already passed')
    E        +    where <built-in method startswith of str object at 0x106981718> = ''.startswith
    E        +      where '' = CaptureResult(out='', err='').err

### Call 43

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py::test_a_check_on_code_a_green_check_passed_runs_nothing tests/test_factory_gate.py::test_a_check_row_without_its_code_is_read_as_before "tests/test_factory_gate.py::test_a_check_runs_again_on_what_never_passed" 2>&1 | grep -E "^E   |^FAILED|[0-9]+ (passed|failed)" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 1 == 2
    E        +  where 1 = _times(PosixPath('<tmp>/pytest-of-<user>/pytest-3179/popen-gw1/test_a_check_row_without_its_c0/ran'))
    E       AssertionError: assert (1 == 2)
    E        +  where 1 = _times(PosixPath('<tmp>/pytest-of-<user>/pytest-3179/popen-gw3/test_a_check_runs_again_on_wha0/ran'))
    E       AssertionError: assert (False)
    E        +  where False = <built-in method startswith of str object at 0x106a5d718>('008-reopen-drafts: this code already passed')
    E        +    where <built-in method startswith of str object at 0x106a5d718> = ''.startswith
    E        +      where '' = CaptureResult(out='', err='').err
    FAILED tests/test_factory_gate.py::test_a_check_row_without_its_code_is_read_as_before
    FAILED tests/test_factory_gate.py::test_a_check_runs_again_on_what_never_passed[edit]
    FAILED tests/test_factory_gate.py::test_a_check_on_code_a_green_check_passed_runs_nothing
    3 failed, 3 passed in 1.07s

### Call 44

Command:
    uv run --group dev pytest -q -n 4 "tests/test_factory_gate.py::test_a_check_runs_again_on_what_never_passed" 2>&1 | grep -E "^E   |^FAILED|[0-9]+ (passed|failed)" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: CaptureResult(out='', err="008-reopen-drafts: this code already passed an earlier check (2026-12-28T04:43:14Z), which the round's snapshot takes as its gate; nothing ran
    E         ")
    E       assert 0 == 1
    E        +  where 0 = <function cmd_check at 0x10b2a84a0>(PosixPath('<tmp>/pytest-of-<user>/pytest-3180/popen-gw0/test_a_check_runs_again_on_wha0/repo'), '008')
    E        +    where <function cmd_check at 0x10b2a84a0> = factory.cmd_check
    FAILED tests/test_factory_gate.py::test_a_check_runs_again_on_what_never_passed[red]

### Call 45

Command:
    uv run --group dev pytest -q -n 4 "tests/test_factory_gate.py::test_a_check_runs_again_on_what_never_passed" 2>&1 | grep -E "^E   |^FAILED|[0-9]+ (passed|failed)" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (1 == 2)
    E        +  where 1 = _times(PosixPath('<tmp>/pytest-of-<user>/pytest-3181/popen-gw3/test_a_check_runs_again_on_wha0/ran'))
    FAILED tests/test_factory_gate.py::test_a_check_runs_again_on_what_never_passed[staged]
    1 failed, 3 passed in 0.77s

### Call 46

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py::test_what_the_script_writes_since_leaves_it_good tests/test_factory_gate.py::test_a_check_on_code_a_green_check_passed_runs_nothing 2>&1 | grep -E "^E   |^FAILED|[0-9]+ (passed|failed)" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert False is True
    E       assert False is True
    FAILED tests/test_factory_gate.py::test_a_check_on_code_a_green_check_passed_runs_nothing
    FAILED tests/test_factory_gate.py::test_what_the_script_writes_since_leaves_it_good
    2 failed in 0.86s

### Call 47

Command:
    grep -n '"build": build' plugins/factory/scripts/factory.py
Exit: 0
Output:
    7673:        "build": build,
    7811:        "scope": "full", "tree": tree, "untracked": unseen, "seconds": seconds, "build": build,

### Call 48

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_gate.py::test_a_check_records_what_it_ran_in_the_ledger 2>&1 | grep -E "^E   |^FAILED|[0-9]+ (passed|failed)" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 656: its code
    E       assert (None, None) == ('6b5b13074ad...ffbd88eb8a60')
    E
    E         At index 0 diff: None != '6b5b13074ad1db8d'

### Call 49

Command:
    sed -n "$(grep -n 'def test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate' tests/test_factory_gate.py | cut -d: -f1),+30p" tests/test_factory_gate.py
Exit: 0
Output:
                  f"{shlex.quote(str(told))}; echo remote-ran")  # fmt: skip
        _remote_config(root, _marker(fast), remote, check=_marker(full))
        (root / "new.txt").write_text("new\n", encoding="utf-8")
        _cores(monkeypatch, 18)
        assert factory.cmd_check(root, "008") == 0
        assert "remote-ran" in capfd.readouterr().out
        holds, cpus = _read_holds(seen)
        assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("agent", "remote-gate", 1)]
        assert cpus == "3", "an agent's share, never a gate's"
        assert "new.txt" in told.read_text(encoding="utf-8").split("\n")
        assert not full.exists() and not fast.exists(), "nothing ran here after a remote that passed"
        [row] = _check_rows(root)
        assert (row["check"], row["scope"], row["command"]) == ("PASS", "round", remote), row
        assert row["changed"] == factory.changed_digest(told.read_text(encoding="utf-8")), row
        _build_report(root, 1)
        assert _snapped(root, capfd)["gate"]["taken"] is True
        [attempt] = _attempts(root)
        assert (attempt["scope"], attempt["command"], attempt["source"]) == ("round", remote, "check")
        assert attempt["changed"] == row["changed"] and attempt["worktree"] == row["tree"], attempt
        assert _verdicts(root, capfd)["next"] == "review"

### Call 50

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate 2>&1 | grep -E "^E   |[0-9]+ (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 656: the code it ran on
    E       assert None == '6b5b13074ad1db8d'
    E        +  where '6b5b13074ad1db8d' = <function build_hash at 0x109a437e0>(PosixPath('<tmp>/pytest-of-<user>/pytest-3185/test_a_check_runs_round_remote0/repo'))

### Call 51

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_open_seed_carries_no_session_rows_it_couldnt_vouch 2>&1 | grep -E "^E   |[0-9]+ (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert not True
    E        +  where True = exists()
    E        +    where exists = (PosixPath('<tmp>/pytest-of-<user>/pytest-3186/test_open_seed_carries_no_sess0/host/.claude/worktrees/001-keep-drafts/.sdlc/work/001-keep-drafts') / PosixPat

### Call 52

Command:
    git diff --stat && uv run --group dev ruff check . -q && uv run --group dev ruff format --check -q . && uv run --group dev pytest -q -n 4 tests/test_factory_gate.py tests/test_factory_seed.py tests/test_factory_agent.py tests/test_hand_gate.py tests/test_patch_round.py tests/test_gate_queue.py tests/test_factory_park.py tests/test_machine.py tests/test_factory_sweep.py 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
     docs/REFERENCE.md                  |   6 +-
     plugins/factory/README.md          |  13 ++--
     plugins/factory/agents/builder.md  |  14 +++--
     plugins/factory/scripts/factory.py | 105 +++++++++++++++++++++++++--------
     tests/test_factory_gate.py         | 118 +++++++++++++++++++++++++++++++++----
     tests/test_factory_seed.py         |  26 ++++++++
     6 files changed, 233 insertions(+), 49 deletions(-)
    FAILED tests/test_machine.py::test_a_check_inside_an_agent_starts_past_a_gate_that_cannot
    FAILED tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first
    2 failed, 1512 passed in 109.27s (0:01:49)

### Call 53

Command:
    uv run --group dev pytest -q -n 2 tests/test_machine.py::test_a_check_inside_an_agent_starts_past_a_gate_that_cannot tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first 2>&1 | grep -E "^E   |[0-9]+ (passed|failed)" | head -8; grep -n "def test_a_second_wait_adds_a_row_and_keeps_the_first" -A30 tests/test_machine.py | grep -n "cmd_check\|check" 
Exit: 0
Stages: 0 0
Output:
    E           AssertionError: assert 0 == 1
    E            +  where 0 = <function cmd_check at 0x107412e80>(PosixPath('<tmp>/pytest-of-<user>/pytest-3188/popen-gw0/test_a_check_inside_an_agent_s0/repo'), '008')
    E            +    where <function cmd_check at 0x107412e80> = factory.cmd_check
    E       AssertionError: {"step": "check", "kind": "gate", "since": "2026-12-28T04:45:51Z", "until": "2026-12-28T04:45:52Z", "pool": 0.8, "memory": 0.0, "took": true}
    E
    E       assert (True and 1 == 2)
    E        +  where True = <built-in method startswith of str object at 0x10770dcb0>('{"step": "check", "kind": "gate", "since": "2026-12-28T04:45:51Z", "until": "2026-12-28T04:45:52Z", "pool": 0.8, "memory": 0.0, "took": true}\n')
    E        +    where <built-in method startswith of str object at 0x10770dcb0> = '{"step": "check", "kind": "gate", "since": "2026-12-28T04:45:51Z", "until": "2026-12-28T04:45:52Z", "pool": 0.8, "memory": 0.0, "took": true}\n'.startswith
    4:1643-    root, _, _ = _step_change(tmp_path, monkeypatch, "check")
    7:1646-        STEPS["check"](root)
    10:1649-        STEPS["check"](root)
    29:1668-    """`_step_change()`, its check and build commands, its agent's session and its `sdlc.py

### Call 54

Command:
    sed -n 1635,1665p tests/test_machine.py; grep -n "def test_a_check_inside_an_agent_starts_past_a_gate_that_cannot" -A40 tests/test_machine.py
Exit: 0
Output:
    1083-        # The same check, its plan made as one outside an agent's makes it, waits behind the gate.
    1084-        monkeypatch.setattr(
    1085-            factory.machine_pool, "_take_place", _not_strict(factory.machine_pool._take_place)
    1086-        )
    1087-        assert factory.cmd_check(root, "008") == 1
    1088-        assert "no 2 gate slots came free" in capfd.readouterr().err
    1089-
    1090-
    1091-def _not_strict(real):
    1092-    """`_take_place()` as a check outside any agent asks it, whatever it is told."""
    1093-
    1094-    def place(fds, queue, mine, slots, strict):
    1095-        return real(fds, queue, mine, slots, False)
    1096-
    1097-    return place
    1098-
    1099-
    1100-def test_the_acceptance_checks_are_told_their_share(tmp_path, monkeypatch) -> None:
    1101-    """R11: the real `_sdlc()` sets `SDLC_CPUS` to the share it is given, over any value set."""
    1102-    monkeypatch.setenv("SDLC_CPUS", "77")

### Call 55

Command:
    python3 - <<'EOF'
    p='tests/test_machine.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]; s=s.replace(old,new)
    rep('''        assert "checked" in capfd.readouterr().out
            # The same check, its plan made as one outside an agent's makes it, waits behind the gate.
    ''','''        assert "checked" in capfd.readouterr().out
            # The same check, its plan made as one outside an agent's makes it, waits behind the gate,
            # on code edited since (656: code already passed runs nothing).
            (root / "README.md").write_text("edited\\n", encoding="utf-8")
    ''')
    rep('''    first = (folder / factory.run_records.MACHINE_WAITS).read_text(encoding="utf-8")
        with _busy_for(root, 6, 0.6):
            STEPS["check"](root)''','''    first = (folder / factory.run_records.MACHINE_WAITS).read_text(encoding="utf-8")
        (root / "README.md").write_text("edited\\n", encoding="utf-8")  # 656: or nothing runs
        with _busy_for(root, 6, 0.6):
            STEPS["check"](root)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 2 tests/test_machine.py::test_a_check_inside_an_agent_starts_past_a_gate_that_cannot tests/test_machine.py::test_a_second_wait_adds_a_row_and_keeps_the_first 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed in 2.43s

### Call 56

Command:
    git grep -n -E "\"seconds\", \"python\"|untracked.{0,20}seconds.{0,20}python|check row|check's row|ledger row" -- '*.md' 'scripts/*.py' 'plugins/factory/scripts/*.py' ':!.sdlc/work' | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1523:  runs/ready-waits.jsonl        what the change waited on once ready, precheck's rows, and a
    plugins/factory/scripts/factory.py:6320:# "untracked", "seconds", "python", "at", "build"}`, a `round` row, `round_remote`'s (571), with
    plugins/factory/scripts/factory.py:6328:    """Change `folder`'s newest check row, None without one, and whether the ledger vouched for a
    plugins/factory/scripts/factory.py:7614:    """Append `check`'s ledger row for change `folder`: what it `ran`, the `python` its command
    plugins/factory/scripts/factory.py:15510:    it writes no gate record, no ledger row and nothing in a change's `runs/`."""

### Call 57

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 656 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/656-checks-run-once-per-code/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    656-checks-run-once-per-code: the remote gate warns: the gate mirror's Actions budget runs out in about 1.0 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $123 would carry it there

### Call 58

Command:
    tail -2 "$(git rev-parse --git-common-dir)/sdlc-factory/$(python3 -c 'print(1)' >/dev/null; echo)" 2>/dev/null; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 656; echo "exit $?"
Exit: 0
Output:
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 81%]
    ........................................................................ [ 82%]
    ........................................................................ [ 83%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 85%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 87%]
    ........................................................................ [ 88%]
    ........................................................................ [ 88%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 90%]
    .......................................
    Command did not complete within its 900s timeout and was moved to the background (ID: bh48dzztl). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-656-checks-run-once-per-code/07f

### Call 59

Command:
    for i in $(seq 120); do grep -q "^exit [0-9]" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-656-checks-run-once-per-code/07f612c6-6916-477a-84e8-e8ca6266cb3a/tasks/bh48dzztl.output && break; sleep 5; done; tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-656-checks-run-once-per-code/07f612c6-6916-477a-84e8-e8ca6266cb3a/tasks/bh48dzztl.output
Exit: 0
Output:
    ✔ Validation passed
    exit 0

    [exited with code 0]

### Call 60

Command:
    grep -E "[0-9]+ passed|failed|All checks|already formatted" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-656-checks-run-once-per-code/07f612c6-6916-477a-84e8-e8ca6266cb3a/tasks/bh48dzztl.output | head; cd <path-to-clone>/.claude/worktrees/656-checks-run-once-per-code && git status --short
Exit: 0
Output:
    8 passed, 724 deselected in 1.30s
    All checks passed!
    518 files already formatted
    8 passed, 724 deselected in 1.36s
    11075 passed, 94 skipped in 562.96s (0:09:22)
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/scripts/factory.py
     M tests/test_factory_gate.py
     M tests/test_factory_seed.py
     M tests/test_machine.py
    ?? .sdlc/work/656-checks-run-once-per-code/

