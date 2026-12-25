# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6500e9dc-680a-42ec-9886-40df6049de95
Task: build

### Call 1

Command:
    cd .sdlc/work/571-builder-check-runs-remote-first && ls -R && cat intent.md spec.md plan.md 2>/dev/null; cat decisions.md 2>/dev/null; git -C . log --oneline -3
Exit: 0
Output:
    - Should a fallback after exit 75 run `round_check` here, as `gate` does, or the full `check`, as
      `check` does today? Running `check` keeps a builder's local full run what it was; running
      `round_check` keeps the two paths identical.

    ## Approach

    In `cmd_check()`, read `round_remote` and, when set, `_round_command()`'s env; run it first through
    `_held_run()` with `kind: "agent"` and one slot's share, as `cmd_gate()` does, then on
    `REMOTE_FALLBACK_EXIT` with the tree unchanged run today's local path. Record in the ledger row the
    command that decided and a `scope` (`round` for the remote, `full` for `check`). In
    `_check_stale()`, accept a row whose command is the base branch's `check` or, with scope `round`,
    its `round_remote`; in `take_check()`, write the row's command and a `Scope: round` line when it
    has one. Update builder.md's paragraph on the `check` command and the factory README's line on what
    `check` runs. Tests: a fake `round_remote` that passes is taken as the round's gate with `Scope:
    round` and holds one agent slot; one exiting 75 falls back and runs the local command; none set
    runs as today; a remote pass on a tree changed since is not taken.
    8d11c8b1 File 2026-12-25-17
    1a26bf2f File 2026-12-25-16
    2dfe62a8 Close 567-remote-gate-holds-one-core

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/571-builder-check-runs-remote-first && F=plugins/factory/scripts/factory.py && grep -n "def cmd_check\|def _record_check\|def _check_stale\|def take_check\|def _held_run\|REMOTE_FALLBACK_EXIT\|def _round_command\|ROUND_ENV\|def cmd_gate\|round_remote" $F | head -60
Exit: 0
Output:
    1700:        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    1707:    """`_round_command()` for a patch round (456 R12): `round_check`, told in `ROUND_ENV` the paths
    1722:        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    5835:def _check_stale(root: Path, folder: Path, n: int, base: str, row: dict, gated: bool) -> str | None:
    5872:def take_check(root: Path, folder: Path, n: int, base: str) -> dict | None:
    6738:    `ROUND_ENV` either, which only `_run_check()` sets, for a round check (321 R5), nor
    6746:        AUTOPILOT_RUN_ENV, train.TRAIN_RUN_ENV, *ROUND_ENV, *BISECT_ENV, MACHINE_HELD,
    6824:    the base branch names one, `[commands] round_remote` (567). The host's other
    6827:    `ROUND_ENV`, given by `gate` alone. An open memo is emptied first: the host's command, or a
    6865:def _record_check(root: Path, folder: Path, ran: dict) -> None:
    6879:def cmd_check(root: Path, ident: str) -> int:
    6966:# What `[commands] round_remote` exits when it couldn't run (567): the round check then runs here.
    6968:REMOTE_FALLBACK_EXIT = 75
    6971:def _held_run(
    7098:    remote = _base_command(root, base, "round_remote") if scope == "round" else None
    7117:                if runs[0]["code"] == REMOTE_FALLBACK_EXIT and not runs[0]["changed"]:
    7121:                        f"[commands] round_remote couldn't run (exit {REMOTE_FALLBACK_EXIT}), so "
    7211:def cmd_gate(
    7221:    `check`). Where the base branch also names `[commands] round_remote`, the round check run off
    7223:    decides the attempt on any exit but `REMOTE_FALLBACK_EXIT`; on that, with the tree as it found

### Call 3

Command:
    F=plugins/factory/scripts/factory.py && sed -n 1675,1730p $F && sed -n 5780,5960p $F
Exit: 0
Output:
                "was run")  # fmt: skip


    # The person's word that a run's new builder sessions run on Fable (454 R11): `FABLE: <round>`, the
    # first round of the run, a line each, written by `fable` alone and vouched.
    FABLE_RECORD = Path("runs") / "fable.md"
    FABLE_LINE_RE = re.compile(r"^FABLE: (\d+)\s*$")


    def record_session_start(root: Path, folder: Path, row: dict) -> None:
        """Append `row` to `folder`'s `SESSION_STARTS`, vouched as the whole file it makes. Raises
        OSError when the ledger can't take it, writing nothing, which the callers let pass: that
        session then resumes as one with no row. The caller refuses an unvouched file first
        (`_unvouched_refusal()`), so an edited row is never vouched by the next."""
        path = folder / run_records.SESSION_STARTS
        before = path.read_text(encoding="utf-8") if path.is_file() else ""
        text = before + ("\n" if before and not before.endswith("\n") else "") + json.dumps(row) + "\n"
        _vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

### Call 4

Command:
    F=plugins/factory/scripts/factory.py && sed -n 6810,7300p $F
Exit: 0
Output:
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
        """Set change `ident`'s `stage:` line to `stage`, in place, by a move `STAGE_LIFECYCLE`
        declares for `stage`; any other is refused, writing nothing. At `test`, the handback, it also
        notes the time in `runs/ready-waits.jsonl` and prints what the run cost."""
        folder, refusal = find_change(root, ident)

### Call 5

Command:
    grep -rn "changed_digest\|def reusable_gate\|def land_rest_for\|\"Changed\"\|Changed:" plugins/factory/scripts/*.py scripts/run_records.py | head -30; grep -n "def machine_slots\|def held_weight\|def machine_share" -A25 plugins/factory/scripts/machine_pool.py | head -120
Exit: 0
Output:
    809-
    810-def _row_cores(row: object) -> float | None:
    811-    """A history row's cores: its `cores`, else its `cpu / wall` with `wall` above 0; None for a
    812-    row that gives neither as a finite number of 0 or more."""
    813-    if not isinstance(row, dict):
    814-        return None
    815-    value = row.get("cores")
    816-    if value is None:
    817-        cpu, wall = row.get("cpu"), row.get("wall")
    818-        numbers = all(isinstance(v, int | float) and not isinstance(v, bool) for v in (cpu, wall))
    819-        if not numbers or wall <= 0:
    820-            return None
    821-        value = cpu / wall
    822-    if isinstance(value, bool) or not isinstance(value, int | float):
    823-        return None
    824-    value = float(value)
    825-    return value if value >= 0 and value != float("inf") and value == value else None
    826-
    827-
    828-def measured_cores(rows: list, step: str, level: str, size: str | None = None) -> float | None:

### Call 6

Command:
    sed -n 1165,1250p plugins/factory/scripts/train.py; grep -n "def step_weight" -A20 plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
        and the `ROUND_ENV` it is told, the landing's own changed paths and fork
        (`_changed_with_fork()`), only when those paths' digest is the attempt's `Changed:`, so it is
        told what the round check was. None otherwise, which runs `check`."""
        if not found or found["scope"] != "round" or not found.get("changed"):
            return None
        command = factory._base_command(tree, base, "land_rest")
        if command is None:
            return None
        fork, paths = factory._changed_with_fork(tree, base)
        joined = "\n".join(paths)
        if fork is None or factory.changed_digest(joined) != found["changed"]:
            return None
        return command, dict(zip(factory.ROUND_ENV, (joined, fork), strict=True))


    def covers(gate: dict) -> bool:
        """Whether a train's gate entry is a PASS that covers what it gated (564 R9): any PASS but a
        bisect's, which only settles the bisect, never a tip or a landing. The one rule every reader
        that takes a train's PASS as a change's gate asks."""
        return gate["verdict"] == "PASS" and gate.get("scope") != "bisect"

### Call 7

Command:
    grep -rn "remote-gate\|\"check\"" plugins/factory/scripts/*.py scripts/run_records.py | grep -v "^.*#" | head -30; grep -rln "round_remote" tests/ plugins/factory/README.md plugins/factory/agents docs README.md
Exit: 0
Output:
    plugins/factory/scripts/factory.py:8006:           "rank": ranked, "check": check or None, "name": name or None,
    plugins/factory/scripts/factory.py:8015:    return emit({"id": row["id"], "words": words, "rank": ranked, "check": check or None,
    plugins/factory/scripts/factory.py:8038:    given = ({"rank": ranked} if rank is not None else {}) | ({"check": check} if check else {})
    plugins/factory/scripts/factory.py:8040:    read = {"check": INSTRUCTION_CHECK_FILE, "name": INSTRUCTION_NAME_FILE}
    plugins/factory/scripts/factory.py:8149:    arg("--clear", action="append", choices=("check", "name"), help="with --set, the part to set "
    plugins/factory/scripts/factory.py:8413:    "agent", "gate", "check", "precheck", "tell", "move", "amend", "rewrite", "upgrade",
    plugins/factory/scripts/factory.py:8473:        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
    plugins/factory/scripts/factory.py:9615:        if name == "factory.py" and words[i + 1 : i + 2] == ["check"]:
    plugins/factory/scripts/factory.py:9885:    return prompt_part("common", "check", script=script, ident=folder.name.split("-", 1)[0])
    scripts/run_records.py:547:        ) or kind == "set" and not {"rank", "check", "name"} & set(row) or not (
    scripts/run_records.py:549:            and all(row.get(k) is None or isinstance(row[k], str) for k in ("check", "name"))
    scripts/run_records.py:586:            given.update({k: row[k] for k in ("rank", "check", "name") if k in row})
    scripts/run_records.py:592:        given = {k: row.get(k) for k in ("rank", "check", "name")}
    tests/remote_gate.py
    tests/test_train.py
    tests/test_config_resolution.py
    tests/test_factory_gate.py
    plugins/factory/README.md
    docs/CONTRIBUTING.md
    docs/REFERENCE.md

### Call 8

Command:
    cat tests/remote_gate.py | head -80; grep -n "round_remote\|def test.*remote" tests/test_factory_gate.py | head -40; grep -rn "def test.*take_check\|def test.*check_.*round\|take_check" tests/*.py | head -20
Exit: 0
Output:
    403:    extra = f"round_check = {json.dumps(fast)}\nround_remote = {json.dumps(remote)}\n"
    427:def test_a_remote_round_gate_holds_one_agent_slot(tmp_path, capsys, monkeypatch) -> None:
    429:    `round_remote`, the remote runs first, holding one agent slot (`step: remote-gate`, weight 1)
    445:def test_a_remote_round_gate_decides_on_its_own_exit(tmp_path, capsys, exit_code) -> None:
    446:    """567 R3: any exit of `round_remote` but 75 decides the attempt, `round_check` never running:
    466:def test_a_remote_fallback_runs_the_round_check_on_a_gates_share(
    494:def test_a_remote_fallback_is_one_attempt(tmp_path, capsys, monkeypatch) -> None:
    513:    assert "round_remote" in out["why"] and "75" in out["why"] and "round_check" in out["why"]
    539:def test_a_remote_75_falls_back_even_where_75_is_busy(tmp_path, capsys) -> None:
    552:                 f"round_remote = {json.dumps(busy)}\n")  # fmt: skip
    558:def test_a_remote_round_gate_that_edits_the_tree_fails(tmp_path, capsys) -> None:
    571:def test_a_remote_fallback_that_waits_past_the_slot_wait_parks(
    595:def test_a_remote_round_gate_never_teaches_the_gate_history(tmp_path, capsys, monkeypatch):
    614:                 'round_remote = "echo remote-ran; exit 75"\n')  # fmt: skip
    620:def test_round_remote_never_runs_outside_a_round_check(tmp_path, capsys, monkeypatch, case):
    621:    """567 R10: `round_remote` runs only where `round_check` would: never at a landing, nor in a
    tests/test_factory_gate.py:133:def test_without_round_check_the_round_gate_is_unchanged(tmp_path, capsys) -> None:
    tests/test_factory_gate.py:1716:def test_a_green_check_is_taken_as_the_rounds_gate(tmp_path, capfd) -> None:
    tests/test_factory_gate.py:1889:def test_a_whole_check_satisfies_a_round_check_round(tmp_path, capfd) -> None:
    tests/test_round_gate.py:286:def test_check_round_reaches_pytest_alone(tmp_path: Path) -> None:

### Call 9

Command:
    T=tests/test_factory_gate.py && sed -n 1,60p $T; sed -n 395,470p $T; sed -n 1640,1920p $T
Exit: 0
Output:
    def test_a_report_that_claims_a_check_counts_for_nothing(tmp_path, capfd) -> None:
        """559 R12: a report saying the check passed, and citing it, with no check the script ran."""
        root = _change(tmp_path)
        _gate_config(root, "true")
        line = f"uv run --quiet --script {factory.FACTORY_SCRIPT.as_posix()} check 008"
        folder = root / ".sdlc" / "work" / NAME / "build"
        folder.mkdir()
        text = f"The whole check passed.\nFrom: check, 9.0s, ended now\n\n## Evidence\n\n$ {line}\n"
        (folder / "round-1.md").write_text(text, encoding="utf-8")
        _recorded(folder / "round-1.md")
        assert "gate" not in _snapped(root, capfd), "R13: no check row, no key"
        assert _verdicts(root, capfd)["next"] == "gate"


    def test_a_landing_gate_and_a_reviewed_round_take_no_check(tmp_path, capfd) -> None:
        """559 R14: after a green check on the same tree, `gate --land` still runs its command, and a
        snapshot of a round that has a review, or of an older round, takes nothing."""
        root = _change(tmp_path)

### Call 10

Command:
    grep -n "check\b.*command\|factory.py check\|\`check\`" plugins/factory/agents/builder.md | head; grep -n "round_remote\|\`check\`" plugins/factory/README.md docs/REFERENCE.md docs/CONTRIBUTING.md | head -40; grep -n "def _checked\|def _check_rows\|def _snapped\|def _round_config\|def _cores\|def _counted\|def _attempt_lines" -A12 tests/test_factory_gate.py tests/factory_helpers.py | head -120
Exit: 0
Output:
    tests/test_factory_gate.py-1641-    path = root / ".sdlc" / "work" / NAME / "build" / name
    tests/test_factory_gate.py-1642-    return (factory.read_gate_file(path) or {"attempts": []})["attempts"]
    tests/test_factory_gate.py-1643-
    tests/test_factory_gate.py-1644-
    tests/test_factory_gate.py-1645-def test_a_check_records_what_it_ran_in_the_ledger(tmp_path, capfd) -> None:
    tests/test_factory_gate.py-1646-    """559 R1: a green and a red `check` each append one ledger row, with what it ran, on which
    --
    tests/test_factory_gate.py:1990:def _cores(monkeypatch, count: int | None) -> None:
    tests/test_factory_gate.py-1991-    """Stand in `count` usable cores, whichever way the running Python would count them."""
    tests/test_factory_gate.py-1992-    monkeypatch.setattr(os, "process_cpu_count", lambda: count, raising=False)
    tests/test_factory_gate.py-1993-    monkeypatch.delattr(os, "sched_getaffinity", raising=False)
    tests/test_factory_gate.py-1994-    monkeypatch.setattr(os, "cpu_count", lambda: count)
    tests/test_factory_gate.py-1995-
    tests/test_factory_gate.py-1996-
    tests/test_factory_gate.py-1997-@pytest.mark.portable
    tests/test_factory_gate.py-1998-@pytest.mark.parametrize(
    tests/test_factory_gate.py-1999-    ("cores", "weight", "slots", "share"),
    tests/test_factory_gate.py-2000-    [(18, 9, 18, 9), (18, 1, 1, 18), (18, 4, 6, 12), (3, 1, 4, 1), (None, 1, 1, 1),
    tests/test_factory_gate.py-2001-     (None, 3, 4, 1)],
    tests/test_factory_gate.py-2002-)  # fmt: skip

### Call 11

Command:
    T=tests/test_factory_gate.py && sed -n 466,540p $T; sed -n 1920,1990p $T; grep -n "def read_gate_file" -A40 plugins/factory/scripts/factory.py | grep -n "scope\|changed\|source" 
Exit: 0
Output:
            (where / "verified.md").write_text(
                "- KEPT: code: C9: made up\n- KEPT: code: src/b.py:1: reworded\n", encoding="utf-8"
            )
            _, problems = factory.read_verified(where / "verified.md", 1, reviews)
            assert f"C9, which no change of {label} is" in problems[1], problems
            assert f"reworded, which no review of {label} asks for" in problems[2], problems


    # ---------------------------------------------------------- the machine's share (237)


    def _cores(monkeypatch, count: int | None) -> None:
    3:5345-    exit, the command it ran (None before the `Command:` line), its `scope` (`round` for a round
    5:5347-    `bisect_check`, else `full`), the tree it ran on (`worktree`), its changed paths' digest
    6:5348-    (`changed`), the attempt it stands on (`reused`), each None when absent (484 R1), the red
    9:5351-    that ran out of time (`timed_out`, None when absent, 529), its `source` (`check` for a round's
    20:5362-                             "scope": "full", "worktree": None, "changed": None,
    22:5364-                             "bisects": None, "source": None, "tail": []})  # fmt: skip
    29:5371-            attempts[-1]["scope"] = m.group(1)
    33:5375-            attempts[-1]["changed"] = m.group(1)

### Call 12

Command:
    grep -n "def _gate_config\|def _on_main" -A16 tests/factory_helpers.py; grep -rn "MACHINE_HELD" tests/conftest.py tests/factory_helpers.py | head
Exit: 0
Output:
    295-
    296:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    297-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    298-    whose own checkout then has no config of its own."""
    299-    _git(root, "checkout", "-q", "main")
    300-    (root / ".sdlc").mkdir(exist_ok=True)
    301-    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    302-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    303-    _git(root, "add", ".sdlc/config.toml")
    304-    _git(root, "commit", "-q", "-m", "gate")
    305-    _git(root, "checkout", "-q", NAME)
    306-
    307-
    308-def _gate(root, capsys) -> tuple[int, dict]:
    309-    return _run(capsys, factory.cmd_gate, root, "008")
    310-
    311-
    312-def _fixed(root: Path, n: int = 1) -> None:
    tests/conftest.py:257:    agent it starts `SDLC_MACHINE_HELD`, and a `check` a test runs would count it. A test that
    tests/conftest.py:259:    monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)

### Call 13

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_check or remote_first or says_75_runs or remote_decides or records_what_it_ran" 2>&1 | grep -E "passed|failed|Error|assert" | head -20
Exit: 75
Output:
    571-builder-check-runs-remote-first: the machine's slots stayed short for 304s, so the command didn't run

### Call 14

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_check or remote_first or says_75_runs or remote_decides or records_what_it_ran" 2>&1 | grep -E "passed|failed|Error|assert" | head -20
Exit: 75
Output:
    571-builder-check-runs-remote-first: the machine's slots stayed short for 304s, so the command didn't run

### Call 15

Command:
    grep -n "class MemoryWaitExpired\|class SlotWaitExpired\|^MemoryWaitExpired\|^SlotWaitExpired" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6619:class SlotWaitExpired(Exception):
    plugins/factory/scripts/factory.py:6628:class MemoryWaitExpired(SlotWaitExpired):

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    old='''    is the newest build round, unreviewed; the check passed, by the base branch's `[commands]
        check` as it is now, with no round gate recorded since;'''
    new='''    is the newest build round, unreviewed; the check passed, by the base branch's `[commands]
        check` as it is now (its `round_remote`, for a row of scope `round`, 571), with no round gate
        recorded since;'''
    assert old in t; t=t.replace(old,new)
    old='''    script's own row, never from a reply. The attempt is the gate's, with a `From: check` line in'''
    new='''    script's own row, never from a reply. The attempt is the gate's, `Scope: round` and its
        `Changed:` digest for a row `round_remote` decided (571), with a `From: check` line in'''
    assert old in t; t=t.replace(old,new)
    old='''    ends, so a busy answer's lines can be read: its code is returned unchanged, with one
        `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12)."""'''
    new='''    ends, so a busy answer's lines can be read: its code is returned unchanged, with one
        `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12). Where a
        round gate would run `round_check` and the base branch names `round_remote`, that runs first
        (`_remote_check()`, 571), and runs alone but on its clean `REMOTE_FALLBACK_EXIT`."""'''
    assert old in t; t=t.replace(old,new)
    # the ledger row comment
    old='''# `{"change", "check": "PASS"|"FAIL", "exit", "command", "tree", "untracked", "seconds",
    # "python", "at"}`.'''
    assert old in t
    t=t.replace(old,'''# `{"change", "check": "PASS"|"FAIL", "exit", "command", "scope": "full"|"round", "tree",
    # "untracked", "seconds", "python", "at"}`, a `round` row, `round_remote`'s (571), with the
    # `changed` digest of the paths it was told.''')
    p.write_text(t)
    EOF
    grep -n "^# The ledger's fourth row" -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5790:# The ledger's fourth row (559): what `check` ran, once its command ended (`_record_check()`), as
    5791-# `{"change", "check": "PASS"|"FAIL", "exit", "command", "scope": "full"|"round", "tree",
    5792-# "untracked", "seconds", "python", "at"}`, a `round` row, `round_remote`'s (571), with the
    5793-# `changed` digest of the paths it was told. With no `record` or `sha256` it vouches for nothing, and is no verdict of its
    5794-# own: `take_check()` alone reads it, for the round's gate attempt. The factory's alone.
    5795-
    5796-

### Call 17

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_check or remote_first or says_75_runs or remote_decides or records_what_it_ran" 2>&1 | grep -E "passed|failed|Error|assert" | head -20
Exit: 0
Output:
            CalledProcessError. The CalledProcessError object will have the return code
                    raise ValueError('stdin and input arguments may not both be used.')
                    raise ValueError('stdout and stderr arguments may not be used '
    >               raise CalledProcessError(retcode, process.args,
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-89/test_a_remote_check_is_not_tak1/repo', 'commit', '-q', '-m', 'factory']' returned
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
            CalledProcessError. The CalledProcessError object will have the return code
                    raise ValueError('stdin and input arguments may not both be used.')
                    raise ValueError('stdout and stderr arguments may not be used '
    >               raise CalledProcessError(retcode, process.args,
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-89/test_a_remote_check_is_not_tak2/repo', 'commit', '-q', '-m', 'factory']' returned
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
    2 failed, 6 passed, 159 deselected in 54.76s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_factory_gate.py"); t=p.read_text()
    old='''    elif since == "remote":
            _remote_config(root, "true", "echo remote-ran again")
        else:
            _remote_config(root, "true", "echo remote-ran", check="echo another")'''
    new='''    else:
            remote = "echo remote-ran" + (" again" if since == "remote" else "")
            check = "echo another" if since == "check" else "echo full-ran"
            extra = f"round_check = \\"true\\"\\nround_remote = {json.dumps(remote)}\\n"
            _gate_config(root, check, extra=extra)'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "not_taken_on_a_changed" 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 164 deselected in 1.51s

### Call 19

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_first" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: assert 'remote-ran' in ''
    E        +  where '' = CaptureResult(out='', err='').out
    E        +    where CaptureResult(out='', err='') = readouterr()
    E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x10706af60>.readouterr
    1 failed, 166 deselected in 0.68s

### Call 20

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_first" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert [('gate', 'remote-gate', 4)] == [('agent', 'remote-gate', 1)]
    E
    E         At index 0 diff: ('gate', 'remote-gate', 4) != ('agent', 'remote-gate', 1)

### Call 21

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_first" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
            assert not full.exists() and not fast.exists(), "nothing ran here after a remote that passed"
    E       AssertionError: assert ('full', 'for...ran', 'check') == ('round', 'fo...ran', 'check')
    E

### Call 22

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "says_75_runs" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert 75 == 0
    E        +  where 75 = <function cmd_check at 0x106ced3a0>(PosixPath('<tmp>/pytest-of-<user>/pytest-108/test_a_check_whose_remote_says0/repo'), '008')
    E        +    where <function cmd_check at 0x106ced3a0> = factory.cmd_check

### Call 23

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_decides" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert 0 == 75
    E        +  where 0 = <function cmd_check at 0x1072bd3a0>(PosixPath('<tmp>/pytest-of-<user>/pytest-112/test_a_check_whose_remote_deci1/repo'), '008')
    E        +    where <function cmd_check at 0x1072bd3a0> = factory.cmd_check

### Call 24

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "not_taken_on_a_changed" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'taken': False, 'why': "the base branch's [commands] round_check isn't the command the check ran"}
    E       assert 'README.md' in "the base branch's [commands] round_check isn't the command the check ran"
    E       AssertionError: {'taken': False, 'why': "the base branch's [commands] round_check isn't the command the check ran"}
    E       assert 'round_remote' in "the base branch's [commands] round_check isn't the command the check ran"

### Call 25

Command:
    git diff --stat && uv run --group dev pytest -q -n 4 tests/test_factory_gate.py 2>&1 | tail -3; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_gate.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_gate.py
Exit: 1
Output:
     plugins/factory/scripts/factory.py |  79 ++++++++++++++++++++++++----
     tests/test_factory_gate.py         | 104 ++++++++++++++++++++++++++++++++++++-
     2 files changed, 171 insertions(+), 12 deletions(-)
    ........................................................................ [ 86%]
    .......................                                                  [100%]
    167 passed in 15.54s
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_factory_gate.py:2025:18
         |
    2024 |         check = "echo another" if since == "check" else "echo full-ran"
         -         extra = f"round_check = \"true\"\nround_remote = {json.dumps(remote)}\n"
    2025 +         extra = f'round_check = "true"\nround_remote = {json.dumps(remote)}\n'
    2026 |         _gate_config(root, check, extra=extra)
         |

    1 file would be reformatted, 1 file already formatted

### Call 26

Command:
    sed -n 68,92p plugins/factory/agents/builder.md; sed -n 355,400p plugins/factory/README.md; sed -n 628,640p docs/REFERENCE.md; sed -n 744,772p docs/REFERENCE.md
Exit: 0
Output:
    the attempt, but for exit 75, which says it couldn't run. Then `round_check` runs here in the same
    attempt, on a gate's share, waiting its turn as any gate does; the attempt's `Command:` and
    `Exit:` are `round_check`'s, its time and wait the two runs' together, its output both. It is your
    contract that `round_remote` checks what `round_check` does, and never exits 75 having judged the
    build. They are read from the base branch alone, and ship, the hand gate and `factory.py check`
    still run `check`. A green `factory.py check` with nothing edited since stands for the round's gate,
    whichever of the two it would run, its attempt marked `From: check`. A factory landing's gate runs
    `check` too, but for a change alone on the base whose
    round gate passed on the tree that lands, but for the register and its own folder (the base moved
    by the register alone, no conflict resolved while stacking, no `[commands] build` due, and no path
    outside the change folders untracked as the round ran, since a check reading `git ls-files`
    never saw it): that gate is
    reused and nothing runs, or, where the round ran `round_check` (or passed on `round_remote`),
    `commands.land_rest` runs in
    `check`'s place, told the same `SDLC_CHANGED` (checked by digest) and `SDLC_FORK`. `land_rest` is
    your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
    and paths; without it a round check's gate is never reused. So nothing lands unless `check`, or
    `round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
    reused one included, first scans the change folders it covers for a home path, a change cited by
    its bare number and a term in the main checkout's `.sdlc/terms.local`, and is red on a hit, with

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p=Path(path); t=p.read_text(); assert old in t, (path, old); p.write_text(t.replace(old,new,1))
    rep("plugins/factory/agents/builder.md",
    """gate with a gate's share of the machine, waiting its turn, and counts the share your own session
    already holds. Run it""",
    """gate with a gate's share of the machine, waiting its turn, and counts the share your own session
    already holds. Where the repo sets `[commands] round_remote`, it runs that first, off this
    machine, holding no more than your session's share, and runs the check here only when the remote
    couldn't run. Run it""")
    rep("plugins/factory/README.md",
    """  where the pass came from. `factory.py check` always runs `check`, and so does the landing's tip gate, but""",
    """  where the pass came from. `factory.py check` runs `check`, but where a round gate would run
      `round_remote` first, so does it, one agent slot held less its session's own, the remote's
      output printed and its exit returned: a pass is taken as a `Scope: round` attempt naming
      `round_remote`, with its `Changed:` digest, voided too by a new `round_remote`, and on its clean
      exit 75 `check` runs here as it would have. The landing's tip gate runs `check`, but""")
    rep("docs/REFERENCE.md",
    """build. They are read from the base branch alone, and ship, the hand gate and `factory.py check`
    still run `check`. A green `factory.py check` with nothing edited since stands for the round's gate,
    whichever of the two it would run, its attempt marked `From: check`.""",
    """build. They are read from the base branch alone, and ship and the hand gate still run `check`.
    `factory.py check`, a builder's full run, tries `round_remote` first wherever a round gate would,
    holding no more than its session's agent slot, and on its exit 75 runs `check` here. A green
    `factory.py check` with nothing edited since stands for the round's gate, whichever of the two it
    would run, its attempt marked `From: check`, and `Scope: round` when `round_remote` passed it.""")
    EOF
    git grep -n "factory.py check\` always\|always runs \`check\`" -- docs README.md plugins | head
Exit: 75
Output:
    571-builder-check-runs-remote-first: the machine's slots stayed short for 303.5s, so the command didn't run

### Call 28

Command:
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py |  79 ++++++++++++++++++++++++----
     tests/test_factory_gate.py         | 104 ++++++++++++++++++++++++++++++++++++-
     2 files changed, 171 insertions(+), 12 deletions(-)

### Call 29

Command:
    git grep -n "factory.py check" -- docs README.md plugins/factory/README.md plugins/factory/agents CONTRIBUTING.md | head -20; git grep -n "round_remote" -- docs/CONTRIBUTING.md | head
Exit: 75
Output:
    571-builder-check-runs-remote-first: the machine's slots stayed short for 303.3s, so the command didn't run

### Call 30

Command:
    git grep -n "factory.py check" -- docs README.md plugins/factory/README.md plugins/factory/agents | head -20; git grep -n "round_remote" -- docs/CONTRIBUTING.md | head
Exit: 0
Output:
    docs/CONTRIBUTING.md:92:a gate gives it one (the factory's gate, `factory.py check`, `sdlc.py gate`: a gate's share of
    docs/CONTRIBUTING.md:140:`./check.sh` run plainly (CI, the landing's gate, ship, the hand gate, `factory.py check`) leaves
    docs/REFERENCE.md:633:`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), a build
    docs/REFERENCE.md:667:processes`), a landing's gate stops the train naming memory, and `factory.py check` exits 1 with
    docs/REFERENCE.md:701:holder. A landing gate answered busy stops the train, never ejecting a change. `factory.py check`
    docs/REFERENCE.md:758:`factory.py check`, a builder's full run, tries `round_remote` first wherever a round gate would,
    docs/REFERENCE.md:760:`factory.py check` with nothing edited since stands for the round's gate, whichever of the two it
    docs/REFERENCE.md:2659:counts the attempts taken from a `factory.py check` (their `From: check` line, *Configuration*),
    plugins/factory/README.md:371:  (`Changed:`). A green `factory.py check` stands for the round's gate when nothing has changed
    plugins/factory/README.md:381:  where the pass came from. `factory.py check` runs `check`, but where a round gate would run
    plugins/factory/README.md:506:  used (`command_kind()`): a `suite` (`check.sh`, `factory.py check`, or `pytest` given no test path
    plugins/factory/README.md:665:  wants goes through `factory.py check NNN`, which its prompt names: the base branch's `[commands]
    plugins/factory/agents/reviewer-docs.md:33:run the gate yourself, the whole suite, `factory.py check`, or anything that writes; a command
    docs/CONTRIBUTING.md:81:./check.sh --round --remote                   # this repo's round_remote: that gate on GitHub Actions, the validates here; 75 if it couldn't run
    docs/CONTRIBUTING.md:131:round_remote`, which runs `./check.sh --round` off this machine (565, *The round gate off this
    docs/CONTRIBUTING.md:189:  remote's never reads as a red build. The factory, reading `round_remote` beside `round_check`

### Call 31

Command:
    sed -n 630,636p docs/REFERENCE.md; sed -n 88,94p docs/CONTRIBUTING.md; sed -n 128,142p docs/CONTRIBUTING.md; sed -n 186,194p docs/CONTRIBUTING.md; sed -n 662,670p plugins/factory/README.md
Exit: 0
Output:
    nothing out, so a fault only those tests find is found at the landing, never missed. This repo
    sets no `[commands] land_rest`, so no landing stands on a round's gate: every one runs
      dispatch refused, the mirror's `gate.yml` not this tree's, a run that never reached its gate
      steps, as when the minutes run out, or 15 minutes spent): it says why, names `./check.sh
      --round` as the gate to run here, and exits 75 with nothing else run, so a fault of the
      remote's never reads as a red build. The factory, reading `round_remote` beside `round_check`
      (567), then runs `./check.sh --round` itself in the same attempt, on a gate's share, waiting its
      turn as any gate does; run by hand, run `./check.sh --round` yourself.

    While the remote runs, the factory's gate holds one agent slot of the machine's pool, not a
    gate's share, so other changes' gates and agents start beside it, and its rows of the machine's
      pressure holds; the name stays in the git common dir's reading, never in a committed file.
    - **Agents leave the whole suite to the gate.** The builder runs each slice's tests by name, and
      the reviewers read the gate's record rather than run the suite again. A full run an agent still
      wants goes through `factory.py check NNN`, which its prompt names: the base branch's `[commands]
      check` in the change's worktree, holding a gate's weight in the machine's pool less what the
      agent's own session (or, per command, the command that runs it) holds, its output and exit the
      command's. Once it ends, the script adds one row to the records ledger: its verdict by the gate's
      own rule, and the tree it ran on. A green one with nothing edited since is taken as the round's
      gate (`From: check`, above), so a run made last costs no second one.

### Call 32

Command:
    sed -n 125,140p docs/CONTRIBUTING.md | head -3; git grep -n "fourth row\|\"untracked\", \"seconds\"" -- docs plugins/factory/README.md scripts | head
Exit: 0
Output:
    kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    `REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone. A new
    module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts

### Call 33

Command:
    git grep -n "remote-gate" -- docs plugins/factory/README.md | head; git diff --stat
Exit: 0
Output:
    docs/CONTRIBUTING.md:195:use (`step: remote-gate`) never size a gate that runs here.
    docs/REFERENCE.md:3279:`[commands] round_remote` a `remote-gate` row, never a `gate` one, so no gate's fit reads its
    plugins/factory/README.md:366:  holding one agent slot (`step: remote-gate`) while it pushes and waits, and its exit decides the
    plugins/factory/README.md:618:  `shots` row, a round gate's `round_remote` a `remote-gate` row (never a `gate` one, so it never
     docs/CONTRIBUTING.md               |   4 +-
     docs/REFERENCE.md                  |  13 +++--
     plugins/factory/README.md          |  14 +++--
     plugins/factory/agents/builder.md  |   4 +-
     plugins/factory/scripts/factory.py |  79 ++++++++++++++++++++++++----
     tests/test_factory_gate.py         | 104 ++++++++++++++++++++++++++++++++++++-
     6 files changed, 194 insertions(+), 24 deletions(-)

### Call 34

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 571 2>&1 | tail -15
Exit: 0
Output:
                    and node.func.id.startswith("cmd_")
                    and node.func.id in defined
                }
                if len(called) == 1:
                    (handler,) = called
                    if after.get(handler) != adapter.name:
                        misplaced.append((name, handler, after.get(handler)))
    >       assert not misplaced, f"{path.name}: adapters not beside their handler: {misplaced}"
    E       AssertionError: factory.py: adapters not beside their handler: [('check', 'cmd_check', '_remote_check')]
    E       assert not [('check', 'cmd_check', '_remote_check')]

    tests/test_registry.py:112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[factory]
    1 failed, 9911 passed, 89 skipped in 614.13s (0:10:14)

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); t=p.read_text()
    start=t.index("\n\ndef _remote_check(")
    end=t.index("\n\n\n@command(\n    \"check\",")
    fn=t[start:end]
    t=t[:start]+t[end:]
    anchor="\n\n\n@memo_call\ndef cmd_check("
    i=t.index(anchor)
    t=t[:i]+fn.rstrip("\n").replace("\n\ndef _remote_check(","\n\n\ndef _remote_check(",1)+t[i:]
    p.write_text(t)
    EOF
    grep -n "^def _remote_check\|^def cmd_check\|^def cli_check\|^def _record_check" plugins/factory/scripts/factory.py; uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_gate.py && uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev pytest -q -n 4 tests/test_registry.py tests/test_factory_gate.py 2>&1 | tail -2
Exit: 1
Output:
    6875:def _record_check(root: Path, folder: Path, ran: dict) -> None:
    6888:def _remote_check(
    6929:def cmd_check(root: Path, ident: str) -> int:
    7022:def cli_check(root: Path, args) -> int:
    unformatted: File would be reformatted
        --> plugins/factory/scripts/factory.py:7016:1
         |
    7015 |
         -
    7016 | @command(
         |

    1 file would be reformatted, 1 file already formatted

### Call 36

Command:
    sed -n 6920,6930p plugins/factory/scripts/factory.py; sed -n 7008,7018p plugins/factory/scripts/factory.py
Exit: 0
Output:
            "scope": "round", "changed": changed_digest(extra["SDLC_CHANGED"]),
            "tree": ran["ran_on"], "untracked": ran["unseen"], "seconds": ran["seconds"],
        })  # fmt: skip
        return 1 if code is None else code


    @memo_call
    def cmd_check(root: Path, ident: str) -> int:
        """Run the base branch's `[commands] check` in the change's worktree, as `gate` does, holding
        _record_check(root, folder, {
            "check": "PASS" if passed else "FAIL",
            "exit": "timeout" if done is None else str(done.returncode), "command": command,
            "scope": "full", "tree": tree, "untracked": unseen, "seconds": seconds,
        })  # fmt: skip
        return 1 if done is None else done.returncode



    @command(
        "check",

### Call 37

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_gate.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_gate.py && uv run --group dev pytest -q -n 4 tests/test_registry.py tests/test_factory_gate.py 2>&1 | tail -2
Exit: 0
Output:
    2 files already formatted
    All checks passed!
    ........................................                                 [100%]
    184 passed in 15.14s

## Run 2

Session: 6500e9dc-680a-42ec-9886-40df6049de95
Task: mend
Replaced: bfa1b70277c81657

### Call 1

Command:
    uv run --group dev pytest -q -n 4 tests/test_registry.py tests/test_factory_gate.py
Exit: 75
Output:
    571-builder-check-runs-remote-first: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 2

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "not_taken_on_a_changed"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 164 deselected in 1.06s

### Call 3

Command:
    git grep -n "factory.py check" -- docs README.md plugins/factory/README.md plugins/factory/agents
Exit: 0
Output:
    docs/CONTRIBUTING.md:92:a gate gives it one (the factory's gate, `factory.py check`, `sdlc.py gate`: a gate's share of
    docs/CONTRIBUTING.md:140:`./check.sh` run plainly (CI, the landing's gate, ship, the hand gate, and `factory.py check` once
    docs/REFERENCE.md:633:`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), a build
    docs/REFERENCE.md:634:round's `[commands] round_remote`, and `factory.py check`'s, with an agent's share, since it runs
    docs/REFERENCE.md:635:elsewhere (on its exit 75, `round_check`, or `factory.py check`'s `check`, runs here on a gate's
    docs/REFERENCE.md:668:processes`), a landing's gate stops the train naming memory, and `factory.py check` exits 1 with
    docs/REFERENCE.md:702:holder. A landing gate answered busy stops the train, never ejecting a change. `factory.py check`
    docs/REFERENCE.md:759:`factory.py check`, a builder's full run, tries `round_remote` first wherever a round gate would,
    docs/REFERENCE.md:761:`factory.py check` with nothing edited since stands for the round's gate, whichever of the two it
    docs/REFERENCE.md:2660:counts the attempts taken from a `factory.py check` (their `From: check` line, *Configuration*),
    plugins/factory/README.md:371:  (`Changed:`). A green `factory.py check` stands for the round's gate when nothing has changed
    plugins/factory/README.md:381:  where the pass came from. `factory.py check` runs `check`, but where a round gate would run
    plugins/factory/README.md:506:  used (`command_kind()`): a `suite` (`check.sh`, `factory.py check`, or `pytest` given no test path
    plugins/factory/README.md:665:  wants goes through `factory.py check NNN`, which its prompt names: the base branch's `[commands]
    plugins/factory/agents/reviewer-docs.md:33:run the gate yourself, the whole suite, `factory.py check`, or anything that writes; a command

### Call 4

Command:
    git grep -n "remote-gate" -- docs plugins/factory/README.md
Exit: 0
Output:
    docs/CONTRIBUTING.md:195:use (`step: remote-gate`) never size a gate that runs here.
    docs/REFERENCE.md:3279:`[commands] round_remote` a `remote-gate` row, never a `gate` one, so no gate's fit reads its
    plugins/factory/README.md:366:  holding one agent slot (`step: remote-gate`) while it pushes and waits, and its exit decides the
    plugins/factory/README.md:618:  `shots` row, a round gate's `round_remote` a `remote-gate` row (never a `gate` one, so it never

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_registry.py tests/test_factory_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 39%]
    ........................................................................ [ 78%]
    ........................................                                 [100%]
    184 passed in 15.43s

### Call 6

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_gate.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_gate.py
Exit: 0
Output:
    2 files already formatted
    All checks passed!

