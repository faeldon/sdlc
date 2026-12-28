# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ac2ea7c6-31da-40cc-97a8-1b4b0c5b35a9
Task: build

### Call 1

Command:
    ls .sdlc/work/644-gate-fresh-while-code-unchanged && cat .sdlc/work/644-gate-fresh-while-code-unchanged/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - The landing's gate, the bisect and a patch round's gate keep their own freshness rules unchanged.
    - Old gate records keep reading: a `Build:` hashed the old way is simply not current.

    ## Open questions

    - Is the gate keyed on a fresh hash of the landable paths (`_landing_hashes()`, as the snapshot
      writes them) taken at each `verdicts`, or on the `Changed:` digest the round check already
      records? Whichever covers an edit made after the last snapshot.

    ## Approach

    Change `build_hash()` to hash the change's landable paths as they stand now (the same
    `_landing_hashes()` the snapshot uses), not the report and the stored snapshot, so `_gate_state()`,
    `cmd_gate()` and `take_check()` all key on the code. Keep its name, or rename it with its three
    callers. Update the docstring and the factory README's account of when a round gate runs again.
    Test the two cases in the Outcome with the gate stand-ins the gate tests already use.
    ?? .sdlc/work/644-gate-fresh-while-code-unchanged/
    9244ebd3 File 2026-12-28-4
    8ab62d49 Close 640-stop-names-its-own-way-on
    256457a3 A train's stop names its own way on when a change's edits won't go back

### Call 2

Command:
    grep -n "build_hash\|def _landing_hashes\|def take_check\|def cmd_gate\b\|def _gate_state" plugins/factory/scripts/*.py scripts/*.py | head -50
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:5546:def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    plugins/factory/scripts/factory.py:5597:def build_hash(folder: Path, n: int) -> str:
    plugins/factory/scripts/factory.py:6276:def take_check(root: Path, folder: Path, n: int, base: str) -> dict | None:
    plugins/factory/scripts/factory.py:6300:        f"Build: {build_hash(folder, n)}\nExit: {row['exit']}\nPython: {row['python']}\n"
    plugins/factory/scripts/factory.py:7924:        path, built = gate_path(folder, n), build_hash(folder, n)
    plugins/factory/scripts/factory.py:8092:def cmd_gate(
    plugins/factory/scripts/run_state.py:751:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:
    plugins/factory/scripts/run_state.py:761:    now = factory.build_hash(folder, built)
    scripts/sdlc.py:6184:def cmd_gate(root: Path, ident: str) -> int:

### Call 3

Command:
    sed -n 5500,5640p plugins/factory/scripts/factory.py; echo ----; sed -n 6230,6320p plugins/factory/scripts/factory.py; echo ----; sed -n 7900,7960p plugins/factory/scripts/factory.py; echo ---; sed -n 740,800p plugins/factory/scripts/run_state.py
Exit: 0
Output:
    def read_gate(folder: Path, n: int) -> dict | None:
        """`build/round-<N>.gate.md` as its attempts, oldest first, each its verdict and the build it
        ran on, or None when the gate never ran on round `n`."""
        return factory.read_gate_file(factory.gate_path(folder, n))


    def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:
        """The gate as it stands for round `built`'s build, or None and why there is no gate: the
        command, its fails so far this round, and the last attempt's verdict when it ran on this
        build exactly (`current`), else None, which calls for a fresh attempt."""
        base = factory._base(root)
        command = factory._base_check(root, base) if base else None
        if command is None:
            return None, "the base branch's .sdlc/config.toml has no [commands] check"
        record = read_gate(folder, built) or {"attempts": [], "fails": 0}
        last = record["attempts"][-1] if record["attempts"] else None
        now = factory.build_hash(folder, built)
        current = last["verdict"] if last and last["build"] == now else None
        out = {"command": command, "round": built, "fails": record["fails"], "current": current}
        return out | {"exit": last["exit"] if last else None}, None

### Call 4

Command:
    grep -n "\"current\"\|\[.current.\]\|built\b" plugins/factory/scripts/run_state.py | head -40; grep -n "\bbuilt\b" plugins/factory/scripts/factory.py | sed -n 1,80p | grep -n "79[0-9][0-9]\|8[0-9][0-9][0-9]:" 
Exit: 0
Stages: 0 0 0
Output:
    468:    elif unreviewed and gate and gate["current"] == "FAIL":
    469:        out["next"], out["round"] = "fix", built
    472:        expected = (_docs_at(docs, built) or run["answered"].get(built) or run)["reviewers"]
    473:        out["next"], out["round"], out["missing"] = "review", built, list(expected)
    515:    return docs if docs and docs["built"] and docs["round"] == n else None
    518:def _reanswered(root: Path, folder: Path, ledger: list[dict], built: int) -> list[dict]:
    519:    """Each decided line the builder raised again in round `built`'s report (273 R6), as
    522:    record = factory.directed_path(folder, built)
    523:    told = set(factory.read_directed(folder, built) or [])
    525:    source, found = f"builder round {built}", {}
    644:    root: Path, folder: Path, cfg: dict, built: int, waiting: bool, now: datetime
    646:    """The park in front of round `built`'s gate (222 R6, R8), as `(park, problem, stale)`: no
    666:    if park["round"] != built or not waiting:
    751:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:
    752:    """The gate as it stands for round `built`'s build, or None and why there is no gate: the
    759:    record = read_gate(folder, built) or {"attempts": [], "fails": 0}
    24:7915:        built = landed_build(root)
    25:7924:        path, built = gate_path(folder, n), build_hash(folder, n)
    26:8063:        f"Command: {command}\n{said}Build: {built}\nExit: {exit_text}\nPython: {python}\n"
    27:8420:    `build/round-<P>.upgraded.md`, `P` one past the newest round built or reviewed, then runs

### Call 5

Command:
    grep -n "GATE_FIXES\|\"fix\"" plugins/factory/scripts/*.py | head -30; sed -n 8040,8075p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # 572 R7: where it ran, apart from what part of the check ran, the last line before `Build:`.
        if decided is not None:
            said += f"Remote: {decided}\n"
        # 600: a remote's 75 says why it couldn't run, where `Remote:` would stand.
        if reason is not None:
            said += f"Fallback: {reason}\n"
        lines = (
            f"Command: {command}\n{said}Build: {built}\nExit: {exit_text}\nPython: {python}\n"
            f"Seconds: {seconds}\nWaited: {waited}\nTree: {tree}\n"
        )
        head = "BUILD" if build else "GATE"
        attempt, why = _add_attempt(root, folder, path, head, verdict, lines, tail)
        if why:
            return emit({"change": folder.name, "refusals": [why]}, 1)
        if not land and not patch:
            # An attempt that wasn't busy ends a build round's park (R5), never an agent's (475 R7).
            parking.drop_gate_park(folder)
        out = {"change": folder.name, "round": n, "attempt": attempt, "verdict": verdict}
        if patch:
            out.update(round=None, patch=n)

### Call 6

Command:
    grep -n "def _changed_paths" -A30 plugins/factory/scripts/factory.py; grep -n "tree = \|Tree: \|tree_after\|unchanged\" if" plugins/factory/scripts/factory.py | sed -n 1,30p
Exit: 0
Stages: 0 0
Output:
    1787-        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    1788-    return check, "full", f"ran [commands] check: {why}", None
    1789-
    1790-
    1791-def _patch_command(
    1792-    root: Path, base: str, check: str, base_tree: str
    1793-) -> tuple[str, str, str | None, dict | None]:
    1794-    """`_round_command()` for a patch round (456 R12): `round_check`, told in `ROUND_ENV` the paths
    6301:        f"From: check, {row['seconds']}s, ended {row['at']}\nTree: unchanged\n"
    7593:            tree = unseen = before = after = None
    8036:    tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
    8064:        f"Seconds: {seconds}\nWaited: {waited}\nTree: {tree}\n"
    8211:        tree = Path(r["worktree"])
    14965:    tree = next((p for p, b in worktrees(main) if b == name), None)
    15283:        tree = main / worktree
    15301:    state, tree = _spike_state(main, seed), _spike_listed(main, seed)
    15352:    state, tree = _spike_state(main, seed), _spike_listed(main, seed)
    15508:    tree = (main / worktree).resolve()
    16047:    tree = None
    16050:            tree = Path(line[len("worktree ") :])

### Call 7

Command:
    sed -n 7990,8040p plugins/factory/scripts/factory.py; grep -n "def _changed_with_fork" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1752-    tracked = _git_z(root, "diff", "--name-only", "-z", "--no-renames", fork) if fork else None
    1753-    untracked = _git_z(root, "ls-files", "-z", "--others", "--exclude-standard")
    1754-    paths = (tracked or []) + (untracked or [])
    1755-    return fork or None, sorted({p for p in paths if p and not p.startswith(work_rel(root) + "/")})
    1756-
    1757-
    1758-def changed_digest(changed: str) -> str:
    1759-    """The sha256 of a round check's exact `SDLC_CHANGED` text (484 R1): what its attempt's
    1760-    `Changed:` line holds, and what a landing's own list must match to run `land_rest` (R4)."""
    1761-    return hashlib.sha256(changed.encode("utf-8")).hexdigest()
    1762-
    1763-
    1764-def _changed_paths(root: Path, base: str) -> list[str]:
    1765-    """The paths `_changed_with_fork()` gives."""
    1766-    return _changed_with_fork(root, base)[1]
    1767-
    1768-
    1769-def _round_command(root: Path, base: str, check: str) -> tuple[str, str, str | None, dict | None]:
    1770-    """What a build round's gate runs (321): the base branch's `[commands] round_check`, told the
    1771-    round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else

### Call 8

Command:
    grep -rn "\[\"build\"\] ==\|\[\"build\"\]==\|\.get(\"build\")\|build_hash" plugins/factory/scripts scripts | grep -v "^.*#" | head; grep -rln "build_hash" tests plugins/factory/tests 2>/dev/null; grep -n "def read_gate_file" -A60 plugins/factory/scripts/factory.py | grep -n "Build\|build" 
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/run_state.py:761:    now = factory.build_hash(folder, built)
    plugins/factory/scripts/run_state.py:762:    current = last["verdict"] if last and last["build"] == now else None
    plugins/factory/scripts/landing.py:202:    ran_on = last and (settled or last["build"] == factory.landed_build(root))
    plugins/factory/scripts/landing.py:1887:    if any(c.get("build") for c in batch):
    plugins/factory/scripts/landing.py:2527:    ran_on = last and (settled or last["build"] == factory.accept_build(root, folder))
    plugins/factory/scripts/factory.py:5597:def build_hash(folder: Path, n: int) -> str:
    plugins/factory/scripts/factory.py:6300:        f"Build: {build_hash(folder, n)}\nExit: {row['exit']}\nPython: {row['python']}\n"
    plugins/factory/scripts/factory.py:6654:        and last["build"] == hand_build(root, base)
    plugins/factory/scripts/factory.py:7924:        path, built = gate_path(folder, n), build_hash(folder, n)
    tests/factory_helpers.py
    tests/test_records_ledger.py
    tests/test_hand_gate.py
    tests/test_factory_gate.py
    tests/test_land.py
    2:5626-    """A gate file's attempts, oldest first, or None when there is none: each its verdict, build,
    19:5643-            attempts.append({"verdict": None, "build": None, "exit": None, "command": None,
    49:5673-            attempts[-1]["build"] = m.group(1)
    59:5683-    "build/round-*.gate.md",
    60:5684-    "build/land-*.gate.md",
    61:5685-    "build/land-*.build.md",

### Call 9

Command:
    sed -n 150,175p plugins/factory/scripts/run_state.py; sed -n 6630,6665p plugins/factory/scripts/factory.py; grep -n "def hand_build\|def accept_build\|def landed_build" -A14 plugins/factory/scripts/factory.py | head -60; grep -n "build_hash" tests/*.py
Exit: 0
Output:
    13019-    path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
    13020-    its `checks.md`, so the record, in the folder, never changes the identity it records; after,
    13021-    its commit (`landed_build()`). A change ship stamped whose commit failed (`_commit_failed()`)
    13022-    keeps the digest: ship writes only in its folder, so a rerun matches the `PASS` it shipped
    13023-    on, and an edit since doesn't (308 R12)."""
    13024-    meta = run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    13025-    stage = meta.get("stage")
    13026-    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    13027-    if stage not in ("build", "test") and not uncommitted:
    13028-        return landed_build(root)
    13029-    base = _base(root)
    13030-    digest = hashlib.sha256()
    tests/factory_helpers.py:342:    """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
    tests/test_factory_gate.py:2192:    assert attempt["build"] == factory.build_hash(folder, 1)
    tests/test_hand_gate.py:113:def test_the_build_hash_is_stable_and_survives_committing_the_work(repo) -> None:
    tests/test_hand_gate.py:123:def test_the_build_hash_moves_with_the_code_never_the_change_folder(repo) -> None:
    tests/test_hand_gate.py:137:def test_the_build_hash_moves_on_a_rebase_onto_a_moved_base(repo) -> None:
    tests/test_hand_gate.py:152:def test_the_build_hash_survives_a_crlf_checkout(repo) -> None:
    tests/test_land.py:3689:        _forge(folder / rel, "GATE", factory.build_hash(folder, 1))
    tests/test_records_ledger.py:162:    forged = FORGED.format(build=factory.build_hash(folder, 1))

### Call 10

Command:
    sed -n 13029,13045p plugins/factory/scripts/factory.py; sed -n 330,360p tests/factory_helpers.py; grep -n "fix_report\|def gate_stub\|def _gate_stub\|def stub_gate\|round_check\b" tests/factory_helpers.py | head -20
Exit: 0
Stages: 1 0
Output:
    def _fixed(root: Path, n: int = 1) -> None:
        """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
        snapshot together, reads the build as a new one."""
        report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
        report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")


    # ---------------------------------------------------------------- the step record (088)


    def _step(root: Path) -> Path:
        return root / ".sdlc" / "work" / NAME / factory.run_records.STEP


    def _fields(root: Path) -> dict:
        return factory.run_records.read_step(_step(root).read_text(encoding="utf-8"))


    # ---------------------------------------------------------------- an escalated change sent back

### Call 11

Command:
    sed -n 5625,5682p plugins/factory/scripts/factory.py; grep -n "GATE_FIELD\|_RE = re.compile(r\"\^Build" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 1 0
Output:
                attempts[-1]["bisects"] = m.group(1)
            elif attempts and (m := run_records.TIMED_OUT_RE.match(line)):
                attempts[-1]["timed_out"] = m.group(1)
            elif attempts and (m := run_records.FROM_CHECK_RE.match(line)):
                attempts[-1]["source"] = m.group(1)
            elif attempts and run_records.TAIL_RE.match(line):
                in_tail = True
            elif attempts and (m := run_records.ATTEMPT_VERDICT_RE.match(line)):
                attempts[-1]["verdict"] = m.group(1)
            elif attempts and (m := run_records.BUILD_RE.match(line)):
                attempts[-1]["build"] = m.group(1)
            elif attempts and line.startswith("Exit: "):
                attempts[-1]["exit"] = line[len("Exit: ") :].strip()
        fails = sum(a["verdict"] == "FAIL" for a in attempts)
        return {"attempts": attempts, "fails": fails}


    RECORDS_LOCK_WAIT = 30.0
    # Every record the ledger vouches for, as globs from the change's folder.
    RECORD_GLOBS = (

### Call 12

Command:
    grep -n "^WORKTREE_RE\|^CHANGED_RE\|^UNTRACKED_RE" plugins/factory/scripts/factory.py; grep -n "^BUILD_RE" plugins/factory/scripts/run_records.py; sed -n 2150,2200p tests/test_factory_gate.py; grep -n "^def test.*fix\|^def test.*report\|^def test.*current\|^def test.*again" tests/test_factory_gate.py | head -30
Exit: 0
Stages: 0 0
Output:
        assert _verdicts(root, capfd)["next"] == "review"
        assert _times(ran) == 1, "the check ran once, and no gate ran it again"
        assert factory.vouched(root, folder, record)

        [row] = _check_rows(root)
        [attempt] = _attempts(root)
        assert (attempt["verdict"], attempt["exit"], attempt["command"]) == ("PASS", "0", command)
        assert attempt["build"] == factory.build_hash(folder, 1)
        assert (attempt["scope"], attempt["worktree"]) == ("full", row["tree"])
        assert (attempt["untracked"], attempt["source"]) == (1, "check")
        text = record.read_text(encoding="utf-8")
        assert text.startswith("GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\n"), text
        assert f"\nFrom: check, {row['seconds']}s, ended {row['at']}\n" in text, text
        assert "Seconds:" not in text and "Waited:" not in text, text
        assert len(attempt["tail"]) == 1 and "the session that ran the check" in attempt["tail"][0]

    1174:def test_a_path_right_after_a_mark_is_not_marked_again(tmp_path, monkeypatch) -> None:
    1276:def test_a_record_quoting_the_tests_fixtures_is_filed_in_a_form_the_scan_accepts(
    1461:def test_a_fix_is_refused_unless_the_gate_is_red(tmp_path, capsys, claude) -> None:
    2352:def test_a_report_that_claims_a_check_counts_for_nothing(tmp_path, capfd) -> None:

### Call 13

Command:
    grep -rn "^BUILD_RE" scripts/ plugins/ ; grep -rln "_fixed(\|gate_red\|def _gated" tests | head; grep -n "^def test" tests/test_factory_gate.py | sed -n 1,60p
Exit: 0
Stages: 0 0
Output:
    1098:def test_the_gate_records_no_temp_path_or_user_name(tmp_path, capsys, monkeypatch) -> None:
    1130:def test_a_path_under_home_is_filed_in_a_form_the_scan_accepts(tmp_path, monkeypatch) -> None:
    1147:def test_a_path_is_marked_only_as_a_whole_path(tmp_path, monkeypatch) -> None:
    1174:def test_a_path_right_after_a_mark_is_not_marked_again(tmp_path, monkeypatch) -> None:
    1185:def test_a_temp_folder_with_two_spellings_is_marked_once(tmp_path, monkeypatch) -> None:
    1193:def test_a_redirect_s_path_is_still_marked(tmp_path, monkeypatch) -> None:
    1203:def test_every_reply_is_filed_without_this_machine_s_paths(
    1236:def test_a_reply_citing_its_own_change_by_number_is_filed_by_its_full_name(
    1269:def test_the_shapes_the_factory_defuses_are_the_scan_s() -> None:
    1276:def test_a_record_quoting_the_tests_fixtures_is_filed_in_a_form_the_scan_accepts(
    1307:def test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder(
    1333:def test_an_approver_s_decision_stops_on_a_folder_the_scan_would_refuse(
    1357:def test_a_third_red_gate_in_a_round_is_a_stop(tmp_path, capsys) -> None:
    1372:def test_a_gate_that_changes_the_tree_or_runs_too_long_fails(tmp_path, capsys, monkeypatch):
    1385:def test_a_gate_leaves_out_what_the_base_ignores(tmp_path, capsys) -> None:
    1405:def test_with_no_gate_the_build_goes_to_review(tmp_path, capsys) -> None:
    1416:def test_the_light_depth_is_gated_too(tmp_path, capsys) -> None:
    1425:def test_a_reviewed_round_is_never_gated_after_the_fact(tmp_path, capsys) -> None:
    1434:def test_close_counts_the_red_gates_only_for_a_run_that_had_one(tmp_path, capsys) -> None:
    1461:def test_a_fix_is_refused_unless_the_gate_is_red(tmp_path, capsys, claude) -> None:

### Call 14

Command:
    sed -n 1,57p tests/test_factory_gate.py; sed -n 58,116p tests/test_factory_gate.py; sed -n 1357,1372p tests/test_factory_gate.py
Exit: 0
Output:
    def _attempt_lines(folder: Path, name: str = "round-1.gate.md") -> list[str]:
        return (folder / "build" / name).read_text(encoding="utf-8").splitlines()


    def test_a_third_red_gate_in_a_round_is_a_stop(tmp_path, capsys) -> None:
        """R5: two fixes a round; the third red gate stops the change, never a review."""
        root = _change(tmp_path)
        _gate_config(root, "exit 3")
        _build_report(root, 1)
        for fix in range(factory.GATE_FIXES):
            _gate(root, capsys)
            assert _verdicts(root, capsys)["next"] == "fix", fix
            _fixed(root)
        _gate(root, capsys)
        out = _verdicts(root, capsys)
        assert out["next"] == "stop"
        assert any("the gate failed 3 times in round 1: exit 3" in p for p in out["problems"])


    def test_a_gate_that_changes_the_tree_or_runs_too_long_fails(tmp_path, capsys, monkeypatch):

### Call 15

Command:
    grep -rn "BUILD_RE" scripts plugins | grep -v "^.*:.*BUILD_RE = "; grep -n "build_hash" -B3 -A3 tests/test_land.py tests/test_records_ledger.py | head -40; grep -n "def _snapped" -A6 tests/test_factory_gate.py
Exit: 0
Output:
    tests/test_land.py-3687-    else:
    tests/test_land.py-3688-        rel = "build/round-1.gate.md"
    tests/test_land.py:3689:        _forge(folder / rel, "GATE", factory.build_hash(folder, 1))
    tests/test_land.py-3690-    head = _git(tree, "rev-parse", "HEAD")
    tests/test_land.py-3691-    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    tests/test_land.py-3692-    assert (code, out["state"]) == (1, "refused"), out
    tests/test_records_ledger.py-159-    folder = root / ".sdlc" / "work" / NAME
    tests/test_records_ledger.py-160-    record = folder / "build" / "round-1.gate.md"
    tests/test_records_ledger.py-161-    record.parent.mkdir(exist_ok=True)
    tests/test_records_ledger.py:162:    forged = FORGED.format(build=factory.build_hash(folder, 1))
    tests/test_records_ledger.py-163-    record.write_text(forged, encoding="utf-8", newline="\n")
    tests/test_records_ledger.py-164-    code, out = _gate(root, capsys)
    tests/test_records_ledger.py-165-    assert (
    2072:def _snapped(root: Path, capfd, n: int = 1) -> dict:
    2073-    code, out = _run(capfd, factory.cmd_snapshot, root, "008", n)
    2074-    assert code == 0 and (root / out["snapshot"]).is_file(), out
    2075-    return out
    2076-
    2077-
    2078-def _ledger(root: Path) -> Path:

### Call 16

Command:
    sed -n 3385,3400p scripts/run_records.py; grep -n "\"build\"\]" scripts/run_records.py scripts/board.py scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
        one taken from a `factory.py check`, 559, else None) and its output's tail,
        unindented (`tail`, [] for none), read by line as `factory.py`'s `read_gate_file()` reads one:
        the output is indented, so a line of it never reads as the record's."""
        attempts: list[dict] = []
        in_tail = False
        for line in text.splitlines():
            if line.startswith("## Attempt "):
                attempts.append(
                    {"verdict": None, "build": None, "exit": None, "seconds": None, "waited": None,
                     "command": None, "scope": "full", "remote": None, "timed_out": None,
                     "source": None, "tail": []}
                )  # fmt: skip
                in_tail = False
            elif in_tail and line.startswith("    "):
                attempts[-1]["tail"].append(line[4:])
            elif attempts and line.startswith("Command: "):
    scripts/run_records.py:2611:            mends["build"] += 1
    scripts/run_records.py:3415:            attempts[-1]["build"] = m.group(1)
    scripts/board.py:1380:            out["rework" if built else "build"].append(seconds)
    scripts/sdlc.py:6370:        trunk and on_branch and last["build"] and last["build"] == hand_build(checkout, trunk)

### Call 17

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "folder_moves or unsnapshotted or edits_no_code" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            out = _verdicts(root, capsys)
    >       assert out["next"] == "gate" and out["gate"]["current"] is None, out
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': 'e5841c1', ...}
    E       assert ('review' == 'gate'
    E
    E         - gate
    E         + review)

    tests/test_factory_gate.py:1407: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_passed_gate_stays_current_while_only_the_change_folder_moves
    FAILED tests/test_factory_gate.py::test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted[edited]
    FAILED tests/test_factory_gate.py::test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted[added]
    FAILED tests/test_factory_gate.py::test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted[removed]
    4 failed, 1 passed, 240 deselected in 2.14s

### Call 18

Command:
    python3 - <<'EOF'
    import re,pathlib
    p=pathlib.Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    reps=[
    ('"bisects": None, "source": None, "tail": []})  # fmt: skip',
     '"bisects": None, "source": None, "report": None,\n                             "tail": []})  # fmt: skip'),
    ('''        elif attempts and (m := run_records.BUILD_RE.match(line)):
                attempts[-1]["build"] = m.group(1)
    ''','''        elif attempts and (m := run_records.BUILD_RE.match(line)):
                attempts[-1]["build"] = m.group(1)
            elif attempts and (m := REPORT_RE.match(line)):
                attempts[-1]["report"] = m.group(1)
    '''),
    ('''        f"Build: {build_hash(folder, n)}\\nExit: {row['exit']}\\nPython: {row['python']}\\n"''',
     '''        f"Build: {build_hash(root)}\\nReport: {report_hash(folder, n)}\\n"
            f"Exit: {row['exit']}\\nPython: {row['python']}\\n"'''),
    ('path, built = gate_path(folder, n), build_hash(folder, n)',
     'path, built = gate_path(folder, n), build_hash(root)\n        report = report_hash(folder, n)'),
    ('''        f"Command: {command}\\n{said}Build: {built}\\nExit: {exit_text}\\nPython: {python}\\n"''',
     '''        f"Command: {command}\\n{said}Build: {built}\\n{report}Exit: {exit_text}\\nPython: {python}\\n"'''),
    ]
    for a,b in reps:
        assert t.count(a)==1,a
        t=t.replace(a,b)
    p.write_text(t)
    EOF
    grep -n "report = report_hash\|{report}Exit" plugins/factory/scripts/factory.py; grep -n "^def cmd_gate" -A40 plugins/factory/scripts/factory.py | grep -n "built\|bisects = \|scope = " | head
Exit: 0
Stages: 0 1 0
Output:
    7939:        report = report_hash(folder, n)
    8078:        f"Command: {command}\n{said}Build: {built}\n{report}Exit: {exit_text}\nPython: {python}\n"

### Call 19

Command:
    sed -n 8106,8135p plugins/factory/scripts/factory.py; sed -n 7890,7942p plugins/factory/scripts/factory.py
Exit: 0
Output:
                # branch's `bisect_check`, told the tip's red record.
                if cut := train.bisect_for(root, named[0], folder.name):
                    (command, extra, bisects), scope = cut, "bisect"
            path = (land_build_path if build else land_gate_path)(folder, n)
            if why := _unvouched_refusal(root, folder, path):
                return emit({"change": folder.name, "refusals": [why]}, 1)
            built = landed_build(root)
            # Before the tree is hashed, so the gate finds it as the record leaves it. The slow gate
            # is a step of its own (470), and in a train the changes under this one show it too.
            _record_land(root, folder, "build" if build else "gate")
            train.train_gating(root, folder, "build" if build else "gate")
        elif not patch:
            n = build_round(folder)
            if n == 0:
                return emit({"refusals": ["no builder report yet: build/round-1.md comes first"]}, 1)
            path, built = gate_path(folder, n), build_hash(root)
            report = report_hash(folder, n)
            if why := _unvouched_refusal(root, folder, path):
                return emit({"change": folder.name, "refusals": [why]}, 1)
        cfg = load_config(root)[0]

### Call 20

Command:
    sed -n 7860,7890p plugins/factory/scripts/factory.py | grep -n "= None\|rest\b"
Exit: 0
Stages: 0 0
Output:
    21:    scope, fallback, extra, rest, ran_on, unseen, leaks = "full", None, None, None, None, 0, []
    22:    bisects = None

### Call 21

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "folder_moves or unsnapshotted or edits_no_code or third_red" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ......                                                                   [100%]
    6 passed, 239 deselected in 2.23s

### Call 22

Command:
    grep -n "build_hash" tests/*.py; sed -n 3675,3690p tests/test_land.py; sed -n 150,160p tests/test_records_ledger.py
Exit: 0
Output:
        if record == "accept":
            (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
            rel = "build/land-accept.md"
            _forge(folder / rel, "ACCEPT", factory.accept_build(tree, folder))
            assert factory.landing._accept_state(tree, folder) == "PASS", "it reads as green"
        else:
            rel = "build/round-1.gate.md"
            _forge(folder / rel, "GATE", factory.build_hash(folder, 1))
        head = _git(tree, "rev-parse", "HEAD")

    def test_no_writer_appends_to_an_unvouched_record(tmp_path, capsys) -> None:
        """R7: `factory.py gate` refuses to append to a round's record it didn't write: nothing runs
        (the marker is never left), the record is unchanged and the ledger holds no line for it. A
        landing's hand-written record is a stop: `test_land_verdict_stops_on_a_hand_written_record`."""
        root = _change(tmp_path)
        marker = tmp_path / "ran"
        _gate_config(root, f"touch {marker}")
        _build_report(root, 1)
        folder = root / ".sdlc" / "work" / NAME
        record = folder / "build" / "round-1.gate.md"

### Call 23

Command:
    for f in tests/test_factory_gate.py:2243:"factory.build_hash(folder, 1)":"factory.build_hash(root)" ; do :; done; grep -n "def _forge" -A12 tests/test_land.py | head -15
Exit: 0
Output:
    3664:def _forge(path: Path, head: str, build: str) -> None:
    3665-    path.parent.mkdir(parents=True, exist_ok=True)
    3666-    path.write_text(
    3667-        f"{head}: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: {build}\nExit: 0\n",
    3668-        encoding="utf-8",
    3669-        newline="\n",
    3670-    )
    3671-
    3672-
    3673-@needs_uv
    3674-@pytest.mark.parametrize("record", ["accept", "round gate"])
    3675-def test_land_refuses_a_hand_written_record(tmp_path, capsys, record) -> None:
    3676-    """199 R3: a well-formed green `build/land-accept.md` with the right `Build:`, or a green

### Call 24

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_factory_gate.py tests/test_records_ledger.py tests/test_land.py tests/test_factory_loop.py tests/test_factory_agent.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    >       assert factory.read_gate_file(record)["attempts"] == [
                {"verdict": "PASS", "build": build, "exit": None, "command": None, "scope": "full",
                 "worktree": None, "changed": None, "untracked": 0, "reused": None, "timed_out": None,
                 "bisects": None, "source": None, "tail": []}
            ]  # fmt: skip
    E       AssertionError: assert [{'verdict': ...': None, ...}] == [{'verdict': ...': None, ...}]
    E
    E         At index 0 diff: {'verdict': 'PASS', 'build': '4682424d35651262', 'exit': None, 'command': None, 'scope': 'full', 'worktree': None, 'changed': None, 'untracked': 0, 'reused': None, 'timed_out': None, 'bisects': None, 'source': Non
    E         Use -v to get more diff

    tests/test_land.py:3019: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_check_is_taken_once - AssertionErro...
    FAILED tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict
    2 failed, 1024 passed in 318.32s (0:05:18)

### Call 25

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_check_is_taken_once 2>&1 | grep -E "^E|test_factory_gate.py:[0-9]+" | head; grep -n "def test_a_check_is_taken_once" -A25 tests/test_factory_gate.py
Exit: 0
Output:
    2354-    assert _snapped(root, capfd)["gate"]["taken"] is True
    2355-    _fixed(root)
    2356-    assert _snapped(root, capfd)["gate"]["taken"] is False
    2357-    assert len(_attempts(root)) == 1 and _verdicts(root, capfd)["next"] == "gate"
    2358-
    2359-
    2360-def test_a_check_after_a_red_gate_is_the_next_attempt(tmp_path, capfd) -> None:
    2361-    """559 R4, R9: a check run after the round's red gate, on the fix, is the round's second
    2362-    attempt, the first left as it was."""
    2363-    root = _change(tmp_path)
    2364-    red = tmp_path / "red"
    2365-    red.touch()
    2366-    _gate_config(root, f'test ! -e "{red.as_posix()}"')
    2367-    _build_report(root, 1)
    2368-    assert _gate(root, capfd)[0] == 1
    2369-    red.unlink()
    2370-    _checked(root, capfd)
    2371-    _fixed(root)
    2372-    assert _snapped(root, capfd)["gate"]["attempt"] == 2
    2373-    assert [(a["verdict"], a["source"]) for a in _attempts(root)] == [

### Call 26

Command:
    sed -n 3008,3022p tests/test_land.py
Exit: 0
Output:
        stands, in the gate file's shape; the record never changes the build it records."""
        root = _repo(tmp_path)
        tree = _ready(root, "checked", "checked's one")
        folder = _folder(tree)
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        build = factory.accept_build(tree, folder)
        code, out = _run(capsys, factory.cmd_accept, tree, "001")
        assert (code, out["verdict"]) == (0, "PASS") and out["to"].endswith("build/land-accept.md")
        assert out["passed"] is True, "accept's own JSON passes through"
        record = folder / "build" / "land-accept.md"
        assert record.read_text(encoding="utf-8").startswith("ACCEPT: PASS\n")
        assert factory.read_gate_file(record)["attempts"] == [
            {"verdict": "PASS", "build": build, "exit": None, "command": None, "scope": "full",
             "worktree": None, "changed": None, "untracked": 0, "reused": None, "timed_out": None,
             "bisects": None, "source": None, "tail": []}

### Call 27

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_check_is_taken_once tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict 2>&1 | tail -2; sed -n 5623,5640p plugins/factory/scripts/factory.py
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.64s
    def land_build_path(folder: Path, n: int) -> Path:
        """The base branch's `[commands] build` on a landing train's tip, landing round `n`, in the gate
        file's shape (`gate --land --build`): beside the gate's record."""
        return folder / "build" / f"land-{n}.build.md"


    def land_checks_path(folder: Path, n: int) -> Path:
        """The approver's judgement of a `checks.md` changed since the person's yes, landing round
        `n` (`agent --task land-checks`): never under `reviews/land-<n>/`, read there as a review."""
        return folder / "build" / f"land-{n}.checks.md"


    def read_gate_file(path: Path) -> dict | None:
        """A gate file's attempts, oldest first, or None when there is none: each its verdict, build,
        exit, the command it ran (None before the `Command:` line), its `scope` (`round` for a round
        check's attempt, `land_rest` for a landing's remainder, `bisect` for a bisected train prefix's
        `bisect_check`, else `full`), the tree it ran on (`worktree`), its changed paths' digest
        (`changed`), the attempt it stands on (`reused`), each None when absent (484 R1), the red

### Call 28

Command:
    git grep -n -i "report and.*snapshot\|snapshot.*report\|gated again\|gate.*runs again\|round-<N>.files\|new build" -- plugins/factory/README.md docs README.md plugins/factory/skills plugins/factory/agents plugins/factory/prompts 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    docs/FEATURES.md:249:- **`harness snapshot`**: what this Claude Code install offers, recorded by `sdlc.py harness` in the main checkout's `.sdlc/reports/harness-<date>.json`, never committed: its version, commands, flags and plugins, and, w
    docs/REFERENCE.md:1874:is amended into its landing commit before the train moves on; the tip is gated again. Up to 3
    plugins/factory/README.md:279:  train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
    plugins/factory/README.md:339:  moves; what is above re-stacks, and the tip is gated again with the whole check. Where the
    plugins/factory/README.md:487:  since: `factory.py snapshot`, run after every builder report, takes it as the attempt, vouched as
    plugins/factory/README.md:996:| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop` | `AGENT_TIMEOUT`, twice a round |
    plugins/factory/README.md:1007:| `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    plugins/factory/README.md:1008:| `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
    plugins/factory/README.md:1066:| `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    plugins/factory/README.md:1355:agent's session and under autopilot) records it, and only that run's new builder sessions start on
    plugins/factory/README.md:1376:  build/round-<N>.files         what each round's build left, hashed by path
    plugins/factory/README.md:1474:                                by factory.py fable alone, vouched; its new builder sessions run
    plugins/factory/agents/builder.md:251:tests the kept changes touch, by name; the gate runs again on the rework. A test a kept change adds
    plugins/factory/agents/builder.md:264:Your report is added to the round's, and the gate runs again. Two fixes a round; a third red gate
    plugins/factory/agents/marshal.md:55:  the live changes it depends on, no more than the batch limit. They re-stack and are gated again
    plugins/factory/agents/marshal.md:58:  pre-train commit, for its builder and a later landing; the rest re-stack and are gated again.
    plugins/factory/skills/build/park.md:9:before the first `verdicts`, so the build is gated again rather than stopped on the old deadline:
    plugins/factory/skills/land/steps.md:66:  `patch-end`, amending it in: `land <NNN> --patched`); the rest re-stack and are gated again.
    plugins/factory/skills/land/steps.md:77:  commit; the rest re-stack and the new tip is gated again. When the first change is at fault
    plugins/factory/skills/land/steps.md:95:  not landed re-stacks and is gated again, up to `land.moves` times, but past a move that touches

### Call 29

Command:
    git grep -n "Build:\|the build as it stands\|gate.*current\|current.*gate" -- plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills plugins/factory/agents | head -20; sed -n 478,495p plugins/factory/README.md; sed -n 1003,1010p plugins/factory/README.md
Exit: 0
Output:
      which the output's `why` ends with too (600). Each round attempt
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
    | `amend` | `build` | `factory.py amend`, run on your `add a requirement: <words>` answer, then the builder resumed with it | you |
    | `rewrite` | `build` | `factory.py rewrite`, run on your `change R<n> to: <words>` or `drop R<n>` answer, then the builder resumed with it | you |
    | `upgrade` | `build` | `factory.py upgrade`, run on your `upgrade to Tier 2` answer | you |
    | `spec` | `plan` or `design` | your yes to the upgraded change's spec | you |
    | `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    | `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
    | `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read-only list, else held, an atte
    | `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in; like every `stage`, it makes only a move `STAGE_LIFECYCLE` declares, never one back from `shipped` or `dropped` | the ne

### Call 30

Command:
    sed -n 455,470p plugins/factory/README.md; git grep -n "round-<N>.gate.md\|round-N.gate.md" -- plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    no plan is read by you in plan mode first**: the builder writes a `plan.md` only if it helps, and
    your approval of the run accepts it unseen. That is the trade this layer makes; the reviewers check the
    build against the spec, and against the plan when there is one.

    ## Rounds that converge

    - **Built on current code.** Before its spec-writer or its question, `/sdlc-factory:build NNN`
      runs `factory.py fresh`, which brings the change's branch up to the base branch through `sdlc`'s
      own `base` (and its `resolve` when the base changed what the change's uncommitted work changes),
      and shows what moved and the undo, or, for a run it holds, how far behind the base it is. Only the
      change's own branch moves; never a stash, a merge of the base or a force. A
      real conflict is aborted and left for you (`/sdlc:ship` resolves it), and a run that stopped part
      way at `stage: build` is held where it was: its rounds were reviewed on that base, and landing
      rebases and gates it again.
    - **Gated by the script, before any reviewer.** After each builder report, `factory.py gate` runs
    docs/REFERENCE.md:2976:each factory run left in its change's own commit (the gate records `build/round-<N>.gate.md`,
    docs/REFERENCE.md:3606:`build/round-<N>.gate.md` for the rounds up to the one that made it ready), `idle_slot` (their
    plugins/factory/README.md:472:  records each attempt in `build/round-<N>.gate.md`. With `[commands] round_check` set beside
    plugins/factory/README.md:554:  (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,
    plugins/factory/README.md:1386:  build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;

### Call 31

Command:
    sed -n 470,478p plugins/factory/README.md; sed -n 495,505p plugins/factory/README.md
Exit: 0
Output:
    - **Gated by the script, before any reviewer.** After each builder report, `factory.py gate` runs
      the base branch's `[commands] check` in the change's worktree, never the change's own config, and
      records each attempt in `build/round-<N>.gate.md`. With `[commands] round_check` set beside
      `check` on the base branch, a build round runs that instead, a narrower check told the round's
      changed paths (`SDLC_CHANGED`) and merge base (`SDLC_FORK`), its attempt marked `Scope: round`;
      a path holding a newline, a list past 16 KB or no merge base runs `check`. With `[commands]
      round_remote` beside `round_check`, that round check run elsewhere runs first when it pays (below),
      told the same, holding one agent slot (`step: remote-gate`) while it pushes and waits, and its exit decides the
      attempt but for exit 75, it couldn't run: then `round_check` runs here in the same attempt, on a
      that called it, so a variable that session set reached the host's command; the `From:` line says
      where the pass came from. `factory.py check` runs `check`, but where a round gate would run
      `round_remote` first, so does it when it pays by `check`'s own time (saying so on stderr), one
      agent slot held less its session's own, the remote's
      output printed and its exit returned: a pass is taken as a `Scope: round` attempt naming
      `round_remote`, with its `Changed:` digest, voided too by a new `round_remote`, and on its clean
      exit 75 `check` runs here as it would have. The landing's tip gate runs `check`, but
      for a change alone on the base whose round gate passed on the tree that lands, but for the
      register and its own folder (the base moved by the register alone, no conflict resolved, no
      `[commands] build` due, and no path outside the change folders untracked as the round ran,
      `Untracked:`, which a check reading `git ls-files` couldn't see): its gate is reused, a PASS with `Exit: reused` and a `Reused:` line

### Call 32

Command:
    sed -n 1384,1395p plugins/factory/README.md; sed -n 850,860p docs/REFERENCE.md; git grep -n "Report:" -- docs plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
      build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again
                                    (D<k>) sent to the builder in round N; read only while the
                                    records ledger vouches for it
      build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;
                                    read only while the records ledger vouches for it, as every
                                    landing gate, build and accept record is
      build/gate.md                 the gate run by hand (sdlc.py gate), in a round gate's shape, its
                                    line in the records ledger; read only while it vouches for it
    somewhere else, as `round_remote` is `round_check`: where a landing's gate would run `check` in
    full (no reuse, no `land_rest`, no bisect, no leak), `land_remote` runs first, and where a prefix
    would run `bisect_check`, `bisect_remote` runs first, told the same red record; neither runs
    anywhere else, nor `round_remote` at a landing. Each holds one agent slot at the landing's place
    in line, and its exit decides, but for 75, on which its local command runs here in the same
    attempt, on a gate's share. An attempt a remote decided says so, after its `Scope:` and
    `Bisects:` lines and right before `Build:`, in a line of its own, `Remote: round_remote`,
    `Remote: land_remote` or `Remote: bisect_remote`; a fallback's says none, and in its place
    `Fallback: <why>`, the text after `The remote gate couldn't run: ` on the last such line your
    remote printed (up to ` The gate to run here`), or `no reason printed`. A `land_remote` pass is
    all of `check`, so the change lands `gate=full`. It is your contract that each checks what its
    plugins/factory/README.md:476:  also records the round's report (`Report:`) and stays current only while both hold, so a fix is

### Call 33

Command:
    git grep -n -i "mend.*gate\|gate.*mend\|decided.*gated\|rewrit.*report" -- plugins/factory/README.md plugins/factory/skills plugins/factory/agents docs/REFERENCE.md | head -15
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1655:each `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `rewrite`, `upgrade`,
    docs/REFERENCE.md:1874:is amended into its landing commit before the train moves on; the tip is gated again. Up to 3
    docs/REFERENCE.md:2937:`purpose`: `spec`, `build`, `rework` (a round after the run's first), `gate-fix`, `mend`,
    docs/REFERENCE.md:2942:`gate-fix`, `mend`, `rerun`, `ejected` and `dropped` are waste. `per_change` gives each tier's
    plugins/factory/README.md:474:  that holds, so a mend, an answer or a direction that rewrites the builder's report but edits no
    plugins/factory/README.md:880:  longer matches the report (a gate fix or a mend added to it), a snapshot is missing, round
    plugins/factory/README.md:1013:| `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again when it edits a landable path | `AGENT_TIMEOUT` |
    plugins/factory/README.md:1076:| `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, an agent's edit of `decisions.md` or `spec.md`, a record th
    plugins/factory/README.md:1554:                                agent, gate, check, precheck, tell, move, amend, rewrite,
    plugins/factory/agents/builder.md:60:   still passes with the code broken is rewritten until it fails. The report gives one line per
    plugins/factory/skills/land/resume.md:9:`cause` the loop doesn't take itself, as it takes `gate` in autopilot's train and `marshal` (`review`: a reply still unreadable after its one mend, acceptance checks failing or
    plugins/factory/skills/land/resume.md:70:  Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
    plugins/factory/skills/land/steps.md:66:  `patch-end`, amending it in: `land <NNN> --patched`); the rest re-stack and are gated again.
    plugins/factory/skills/land/steps.md:76:  the `undo` is kept in the loop's output), with the reason and the gate file amended into its

### Call 34

Command:
    sed -n 876,884p plugins/factory/README.md
Exit: 0
Output:
      round is reviewed by the code, test and behaviour reviewers, the docs reviewer when the paths
      the answer changed since round `N-1`'s snapshot call it in, and the UI reviewers when they touch
      `[ui] paths`: never security, and each is told the answer and those paths. The run's whole list
      returns, its `why` in `verdicts`' `answered`, whenever the record is missing, unvouched or no
      longer matches the report (a gate fix or a mend added to it), a snapshot is missing, round
      `N-1` isn't settled in this run or kept a change, the delta touches a `[review] sensitive`
      path, it changes more than `ANSWER_DELTA_PATHS` (5) paths, or no reviewer is left. A restart's
      round, a fresh build, is always reviewed in full. The run's depth and rounds never change.
    - **At the cap, step back.** When the rounds run out with changes still kept, the approver must

### Call 35

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "folder_moves or taken_once" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    _____ test_a_passed_gate_stays_current_while_only_the_change_folder_moves ______
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2786/test_a_passed_gate_stays_curre0')
        def test_a_passed_gate_stays_current_while_only_the_change_folder_moves(tmp_path, capsys) -> None:
            """644: rewriting the round's report, or any file in the change's own folder, leaves a passed
    E       AssertionError: assert 'gate' == 'review'
    E       AssertionError: assert (1 == 1 and 'gate' == 'review'
    FAILED tests/test_factory_gate.py::test_a_passed_gate_stays_current_while_only_the_change_folder_moves
    2 failed, 243 deselected in 1.21s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "unsnapshotted or taken_once" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    ____ test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted[edited] ____
        def test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted(tmp_path, capsys, edit):
    E       assert ('review' == 'gate'
    ____ test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted[added] _____
        def test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted(tmp_path, capsys, edit):
    E       assert ('review' == 'gate'
    ___ test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted[removed] ____
        def test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted(tmp_path, capsys, edit):
    E       assert ('review' == 'gate'
    E       AssertionError: assert 'review' == 'gate'

### Call 37

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "edits_no_code or third_red or records_each_attempt" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
            assert "The gate failed on round 1" in argv[1] and argv[-2:] == ["--resume", "builder-1"]
    E       assert 'fix' == 'gate'
    E       assert ('fix' == 'gate'
    2 failed, 1 passed, 242 deselected in 10.61s

### Call 38

Command:
    git diff --stat && uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests && uv run --group dev pytest -q tests/test_factory_gate.py -k "folder_moves or unsnapshotted or edits_no_code or taken_once or taken_as_the_rounds_gate or records_each_attempt"
Exit: 0
Output:
     plugins/factory/README.md            |  9 ++++--
     plugins/factory/scripts/factory.py   | 40 ++++++++++++++++-------
     plugins/factory/scripts/run_state.py | 11 +++++--
     tests/factory_helpers.py             |  4 +--
     tests/test_factory_gate.py           | 61 ++++++++++++++++++++++++++++++++++--
     tests/test_land.py                   |  4 +--
     tests/test_records_ledger.py         |  2 +-
     7 files changed, 106 insertions(+), 25 deletions(-)
    All checks passed!
    226 files already formatted
    ........                                                                 [100%]
    8 passed, 237 deselected in 2.81s

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 644 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 143.798 tests/test_register_github.py
    remote-gate-time 6.567 tests/test_register_lands.py
    remote-gate-time 1.112 tests/test_ship_ledger.py
    remote-gate-time 3.967 tests/test_ship_rounds.py
    remote-gate-time 4.500 tests/test_status.py
    remote-gate-time 7.511 tests/test_supervisor.py
    remote-gate-time 19.738 tests/test_train_lifecycle.py
    remote-gate-time 4.758 tests/test_tune.py
    remote-gate-time 4.653 tests/test_unrun.py
    remote-gate-time 41.647 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line - assert ['GATE: PASS'...E_FAIL"', ...] == ['GATE: PASS'...E_FAIL"', ...]
    Remote gate red (red at gate (4): pytest): run 52189090354
    644-gate-fresh-while-code-unchanged: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $152 would carry it there

### Call 40

Command:
    grep -n "def test_the_record_is_the_factorys_shape_line_for_line" -A40 tests/test_hand_gate.py
Exit: 0
Output:
    283-    """332 R9: each attempt, the factory's and the hand gate's, says after `Exit:` which `python`
    284-    the check's `PATH` finds first, written as the record's other paths are: from the environment
    285-    given to the check, so with this process as if started in a plugin environment whose `python`
    286-    is first on `PATH`, the person's, behind it, is the one named."""
    287-    exe = "python.exe" if os.name == "nt" else "python"
    288-    env = tmp_path / "env"
    289-    own = env / ("Scripts" if os.name == "nt" else "bin")
    290-    bin_dir = tmp_path / "fakebin"
    291-    for folder in (own, bin_dir):
    292-        folder.mkdir(parents=True)
    293-        (folder / exe).write_text("#!/bin/sh\n", encoding="utf-8")
    294-        (folder / exe).chmod(0o755)
    295-    fake = bin_dir / exe
    296-    monkeypatch.setattr(sys, "prefix", str(env))
    297-    monkeypatch.setattr(sys, "base_prefix", str(tmp_path / "base"))
    298-    monkeypatch.setenv("VIRTUAL_ENV", str(env))
    299-    monkeypatch.setenv("PATH", os.pathsep.join([str(own), str(bin_dir), os.environ["PATH"]]))
    300-    _base_check(repo, "echo ran")
    301-    _write(_folder(repo) / "build" / "round-1.md", "Built slice 1.\n")
    302-    assert factory.cmd_gate(repo, "008") == 0

### Call 41

Command:
    git diff plugins/factory/scripts/
Exit: 0
Output:
         command, its fails so far this round, and the last attempt's verdict when it ran on this
    -    build exactly (`current`), else None, which calls for a fresh attempt."""
    +    build exactly (`current`), else None, which calls for a fresh attempt: the code as it stands
    +    (`factory.build_hash()`, 644), and for a red one the round's report too, so a fix is always
    +    gated again."""
         base = factory._base(root)
         command = factory._base_check(root, base) if base else None
         if command is None:
             return None, "the base branch's .sdlc/config.toml has no [commands] check"
         record = read_gate(folder, built) or {"attempts": [], "fails": 0}
         last = record["attempts"][-1] if record["attempts"] else None
    -    now = factory.build_hash(folder, built)
    -    current = last["verdict"] if last and last["build"] == now else None
    +    current = None
    +    if last and last["build"] == factory.build_hash(root):
    +        red = last["verdict"] != "PASS"
    +        if not red or last["report"] == factory.report_hash(folder, built):
    +            current = last["verdict"]
         out = {"command": command, "round": built, "fails": record["fails"], "current": current}
         return out | {"exit": last["exit"] if last else None}, None

### Call 42

Command:
    sed -n 470,478p plugins/factory/README.md; uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_factory_gate.py tests/test_hand_gate.py tests/test_records_ledger.py tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_land.py::test_land_refuses_a_hand_written_record 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
      path the change can land, as it stands, never its own folder: a passed gate stays current while
      that holds, so a mend, an answer or a direction that rewrites the builder's report but edits no
      code is not gated again, and any edit to a landable path is, snapshotted or not. A red
      attempt's `Build:` takes in the builder's report as well, so a fix is always gated again (644). With `[commands] round_check` set beside
      `check` on the base branch, a build round runs that instead, a narrower check told the round's
      changed paths (`SDLC_CHANGED`) and merge base (`SDLC_FORK`), its attempt marked `Scope: round`;
    E501 Line too long (102 > 100)
       --> tests/factory_helpers.py:342:101
        |
    341 | def _fixed(root: Path, n: int = 1) -> None:
    342 |     """What a fix does to the round's report: added to, so a red attempt's `build_hash()`, which takes
        |                                                                                                     ^^
    343 |     the report in, no longer matches and the fix is gated again, even with no code edit (644)."""
    344 |     report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
        |

    Found 1 error.
    ........................................................................ [ 83%]
    ..........................................................               [100%]
    346 passed in 91.37s (0:01:31)

### Call 43

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "edits_no_code or records_each_attempt" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('gate', 1) == ('fix', 1)
    E       AssertionError: assert 'gate' == 'fix'
    2 failed, 243 deselected in 1.98s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "edits_no_code or records_each_attempt or third_red" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
            leaves a passed gate current while an edit no snapshot followed still makes it due. A red
            leaves a passed gate current while an edit no snapshot followed still makes it due. A red
            leaves a passed gate current while an edit no snapshot followed still makes it due. A red
    3 failed, 242 deselected in 1.62s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "edits_no_code or records_each_attempt" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
            assert "The gate failed on round 1" in argv[1] and argv[-2:] == ["--resume", "builder-1"]
    E       assert 'fix' == 'gate'
    E       assert ('fix' == 'gate'
    2 failed, 243 deselected in 1.05s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "unsnapshotted" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    ____ test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted[edited] ____
        def test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted(tmp_path, capsys, edit):
    E       assert ('review' == 'gate'
    ____ test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted[added] _____

### Call 47

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "folder_moves or taken_once" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    _____ test_a_passed_gate_stays_current_while_only_the_change_folder_moves ______
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2804/test_a_passed_gate_stays_curre0')
        def test_a_passed_gate_stays_current_while_only_the_change_folder_moves(tmp_path, capsys) -> None:
            """644: rewriting the round's report, or any file in the change's own folder, leaves a passed

### Call 48

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "folder_moves or taken_once" 2>&1 | grep -E "^E   |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    _____ test_a_passed_gate_stays_current_while_only_the_change_folder_moves ______
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2805/test_a_passed_gate_stays_curre0')
        def test_a_passed_gate_stays_current_while_only_the_change_folder_moves(tmp_path, capsys) -> None:
            """644: rewriting the round's report, or any file in the change's own folder, leaves a passed
    E       AssertionError: assert 'gate' == 'review'
    E

### Call 49

Command:
    git diff plugins/factory/scripts/ && uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1
Exit: 0
Stages: 0 0
Output:
    +    (`factory.build_hash()`, 644), and for a red one the round's report too, so a fix is always
    +    gated again."""
         base = factory._base(root)
         command = factory._base_check(root, base) if base else None
         if command is None:
             return None, "the base branch's .sdlc/config.toml has no [commands] check"
         record = read_gate(folder, built) or {"attempts": [], "fails": 0}
         last = record["attempts"][-1] if record["attempts"] else None
    -    now = factory.build_hash(folder, built)
    -    current = last["verdict"] if last and last["build"] == now else None
    +    current = None
    +    if last:
    +        red = last["verdict"] != "PASS"
    +        report = factory.round_report(folder, built) if red else None
    +        if last["build"] == factory.build_hash(root, report):
    +            current = last["verdict"]
         out = {"command": command, "round": built, "fails": record["fails"], "current": current}
         return out | {"exit": last["exit"] if last else None}, None
    All checks passed!
    518 files already formatted

### Call 50

Command:
    grep -n "def test_a_gate_that_changes_the_tree_or_runs_too_long_fails" -A13 tests/test_factory_gate.py
Exit: 0
Output:
    1423:def test_a_gate_that_changes_the_tree_or_runs_too_long_fails(tmp_path, capsys, monkeypatch):
    1424-    """R2: PASS only on exit 0, within the timeout, with the tree as the gate found it."""
    1425-    root = _change(tmp_path)
    1426-    _gate_config(root, "printf more >> README.md")
    1427-    _build_report(root, 1)
    1428-    code, out = _gate(root, capsys)
    1429-    assert code == 1 and out["exit"] == "0" and out["tree"] == "changed: README.md"
    1430-    _gate_config(root, "exec sleep 5")
    1431-    monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
    1432-    code, out = _gate(root, capsys)
    1433-    assert code == 1 and out["exit"] == "timeout" and out["attempt"] == 2
    1434-
    1435-
    1436-def test_a_gate_leaves_out_what_the_base_ignores(tmp_path, capsys) -> None:

### Call 51

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "fix_not_a_rerun" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': '24fd115', ...}
    E       assert ('gate' == 'fix'
    E
    E         - fix

### Call 52

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "fix_not_a_rerun or edits_no_code or folder_moves or unsnapshotted or third_red or records_each_attempt or taken" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...............                                                          [100%]
    15 passed, 231 deselected in 5.13s

### Call 53

Command:
    grep -n "red_built" plugins/factory/scripts/factory.py
Exit: 0
Output:
    7876:    bisects, red_built = None, None
    7934:        red_built = round_report(folder, n)
    8036:    if verdict == "FAIL" and red_built is not None:
    8038:        built = build_hash(root, red_built)

### Call 54

Command:
    grep -n "\breport\b" plugins/factory/scripts/factory.py | awk -F: '$1>7870 && $1<8100' 
Exit: 0
Stages: 0 0
Output:
    7876:    bisects, report = None, None
    7932:            return emit({"refusals": ["no builder report yet: build/round-1.md comes first"]}, 1)
    7934:        report = round_report(folder, n)
    8036:    if verdict == "FAIL" and report is not None:
    8038:        built = build_hash(root, report)

### Call 55

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && git status --short
Exit: 0
Output:
    All checks passed!
    518 files already formatted
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M tests/factory_helpers.py
     M tests/test_factory_gate.py
     M tests/test_land.py
     M tests/test_records_ledger.py
    ?? .sdlc/work/644-gate-fresh-while-code-unchanged/

### Call 56

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 644 2>&1 | grep -vE "^remote-gate-time|^(tests|scripts)/" | tail -15
Exit: 0
Stages: 0 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/644-gate-fresh-while-code-unchanged/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    644-gate-fresh-while-code-unchanged: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $152 would carry it there

### Call 57

Command:
    tail -5 "$(ls -t .sdlc/work/644-gate-fresh-while-code-unchanged/runs/* 2>/dev/null | head -1)" 2>/dev/null; ls .sdlc/work/644-gate-fresh-while-code-unchanged/runs/
Exit: 0
Output:
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-27T23:47:56Z", "until": "2026-12-27T23:48:01Z", "wall": 5.246, "cpu": 4.779, "peak_kb": 105552}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-27T23:48:10Z", "until": "2026-12-27T23:48:10Z", "wall": 0.019, "cpu": 0.015, "peak_kb": 14128}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-27T23:48:14Z", "until": "2026-12-27T23:48:14Z", "wall": 0.093, "cpu": 0.152, "peak_kb": 49872}
    {"step": "remote-gate", "kind": "agent", "level": "normal", "share": 1, "weight": 0, "nested": 1, "pool": 18, "admitted": "weight", "since": "2026-12-27T23:48:17Z", "until": "2026-12-27T23:57:02Z", "wall": 524.317, "cpu": 4.448, "peak_kb":
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-27T23:48:17Z", "until": "2026-12-27T23:57:02Z", "wall": 524.684, "cpu": 5.14, "peak_kb": 174176}
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    session-start.jsonl

