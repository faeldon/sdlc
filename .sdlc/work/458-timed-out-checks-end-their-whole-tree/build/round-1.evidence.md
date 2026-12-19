# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e09c802e-dab3-4258-b736-1006c896bc70
Task: build

### Call 1

Command:
    ls .sdlc/work/458-timed-out-checks-end-their-whole-tree && cat .sdlc/work/458-timed-out-checks-end-their-whole-tree/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Should the agent's own per-command wrapper (`command-run`, the `CLAUDE_CODE_SHELL_PREFIX`
      wrapper) get the same group kill, or does the Bash tool's own timeout already end its tree?

    ## Approach

    Give `factory.py` a copy of `sdlc.py`'s `_kill_group()` (pinned by `tests/test_modules.py`, as
    `landing.py`'s is), and run `_run_check()` and `_run_setup()` through `Popen` with the
    process-group start `landing.py`'s probe uses: `communicate(timeout=GATE_TIMEOUT)`, and on
    `TimeoutExpired` (or `KeyboardInterrupt`) `_kill_group(proc)` before re-raising, so callers that
    catch `subprocess.TimeoutExpired` today keep working. Do the same in `sdlc.py`'s `cmd_accept()` and
    `cmd_gate()` with its own `_kill_group()`. Add a portable-where-possible test that times out a
    command whose grandchild sleeps, and asserts the grandchild is gone. In
    `test_measuring_never_changes_a_step`, scope the first half's patches with `monkeypatch.context()`
    (or set `memory_pressure` back to `lambda: None` after the `undo()`), and add a guard test that
    fails when a test in `tests/test_machine.py` calls `monkeypatch.undo()` without re-stubbing memory.
    ?? .sdlc/work/458-timed-out-checks-end-their-whole-tree/
    7ab5f3ff Close 456-answers-built-before-landing
    6b74a86a Answers are built before landing, and the landing never edits code
    d09130b2 File 2026-12-19-16

### Call 2

Command:
    ls .sdlc/work/458-timed-out-checks-end-their-whole-tree/runs; grep -n "_kill_group\|start_new_session\|CREATE_NEW_PROCESS_GROUP" scripts/*.py plugins/factory/scripts/*.py tests/*.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1112:def _kill_group(proc: subprocess.Popen) -> None:
    plugins/factory/scripts/landing.py:1180:        {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)}
    plugins/factory/scripts/landing.py:1182:        else {"start_new_session": True}
    plugins/factory/scripts/landing.py:1202:            _kill_group(proc)
    plugins/factory/scripts/landing.py:1207:            _kill_group(proc)
    tests/conftest.py:31:        "start_new_session",
    tests/test_factory_gate.py:1098:    `check` with `start_new_session` and cleans up with `killpg`, which Windows has neither of."""
    tests/test_factory_gate.py:1105:        [sys.executable, str(FACTORY_PY), "check", "008"], cwd=root, start_new_session=True,
    tests/test_git_reads.py:208:    ("landing.py", "_kill_group"): "`taskkill`, ending a timed-out probe",
    tests/test_host_cases.py:629:    flag = getattr(sdlc.subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)
    tests/test_host_cases.py:630:    assert started[0].get("creationflags") == flag and not started[0].get("start_new_session")
    tests/test_host_cases.py:656:    monkeypatch.setattr(sdlc, "_kill_group", killed.append)
    tests/test_modules.py:937:# `_kill_group` runs `taskkill` on Windows, a fixed tool, to end the landing probe's tree (365).
    tests/test_modules.py:939:    "memory_pressure", "_stop", "_sdlc", "run_step", "_run_one", "_run_group", "_kill_group",
    tests/test_spawn_git.py:135:    ({"start_new_session": True}, "start_new_session"),
    tests/test_train.py:3568:        start_new_session=True,
    tests/test_train.py:3663:        {"start_new_session": True},
    tests/test_train.py:3687:        tmp_path, capsys, {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}, kill
    tests/test_windows.py:620:    imported only inside `_kill_group()`, since `os.killpg` and `SIGKILL` are POSIX's."""
    tests/test_windows.py:622:    for name in ("_base_tree", "_git_env", "_remove_workspace", "_kill_group", "_their_words",

### Call 3

Command:
    sed -n 5530,5620p scripts/sdlc.py; echo ----; sed -n 1100,1220p plugins/factory/scripts/landing.py
Exit: 0
Output:
            except subprocess.TimeoutExpired:
                _kill_group(proc)
                return "unread", f"timed out after {PROBE_TIMEOUT}s"
            except BaseException:
                # In a session of its own, a Ctrl-C never reaches the probe: end it here, before
                # `_base_tree()` removes its working directory.
                _kill_group(proc)
                raise
            finally:
                factory._git_forget()
        return probe_answer(proc.returncode, stdout, stderr)


    def unbuilt_signals(root: Path, folder: Path) -> list[str]:
        """What the build doesn't follow yet, each an `unbuilt` signal (456 R7), so a batch holding
        one never passes itself: the answers `unbuilt_answers()` returns; the newest landing round's
        kept lines (`kept_at_landing()`) while no patch round opened since names that round; a fix
        carried from an earlier landing (`carried_fix()`) while no done patch round names it as its
        direction; and a newest patch round that stopped. Each names the patch round as the way on."""
        build = f"/sdlc-factory:build {folder.name.split('-', 1)[0]}"

### Call 4

Command:
    grep -n "def _run_check\|def _run_setup\|def cmd_accept\|def cmd_gate\|GATE_TIMEOUT\|CHECK_TIMEOUT\|TimeoutExpired" scripts/sdlc.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:441:SLOT_WAIT = 2 * GATE_TIMEOUT
    plugins/factory/scripts/factory.py:6225:URGENT_AFTER = GATE_TIMEOUT
    plugins/factory/scripts/factory.py:7521:def _run_check(
    plugins/factory/scripts/factory.py:7524:    """Run the base branch's `[commands] check` in `root`, within `GATE_TIMEOUT`, with `cpus`, the
    plugins/factory/scripts/factory.py:7537:            stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
    plugins/factory/scripts/factory.py:7541:        _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
    plugins/factory/scripts/factory.py:7627:            except subprocess.TimeoutExpired:
    plugins/factory/scripts/factory.py:7628:                print(f"{folder.name}: timed out after {GATE_TIMEOUT}s", file=sys.stderr,
    plugins/factory/scripts/factory.py:7741:            except subprocess.TimeoutExpired as e:
    plugins/factory/scripts/factory.py:7745:                code, output = None, "".join(partial) + f"\ntimed out after {GATE_TIMEOUT}s"
    plugins/factory/scripts/factory.py:7816:def cmd_gate(
    plugins/factory/scripts/factory.py:7826:    `check`). PASS only on exit 0, within `GATE_TIMEOUT`, with
    plugins/factory/scripts/factory.py:9866:    except subprocess.TimeoutExpired:
    plugins/factory/scripts/factory.py:12039:    except (OSError, subprocess.TimeoutExpired) as e:
    plugins/factory/scripts/factory.py:12314:def cmd_accept(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:13802:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    plugins/factory/scripts/factory.py:13815:    except subprocess.TimeoutExpired:
    plugins/factory/scripts/factory.py:14040:        with suppress(subprocess.TimeoutExpired):
    plugins/factory/scripts/factory.py:14047:    with suppress(subprocess.TimeoutExpired):
    plugins/factory/scripts/factory.py:14253:                except subprocess.TimeoutExpired:

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; sed -n 7515,7560p $F; echo ----; sed -n 7600,7640p $F; echo -----; sed -n 7715,7760p $F; echo ----; sed -n 13795,13830p $F; echo ---; sed -n 12314,12340p $F
Exit: 0
Output:
        train. A loop's attempt carries its `By:` line (`_accept_by()`), so only a person's is counted
        as a stop. Before
        the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
        after, `recheck`, its own step after the gate. Both after it holds an accept's weight in the
        machine's pool at `land` (355 R4): past the wait, a refusal with no attempt recorded (R8),
        only the wait's own row (359 R10)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        path = accept_path(folder)
        if why := _unvouched_refusal(root, folder, path):
            return emit({"change": folder.name, "refusals": [why]}, 1)
        build = accept_build(root, folder)
        machine = load_config(root)[0]["machine"]
        try:
            with machine_slots(
                root, machine, folder.name, "accept", "land", step="accept", record=folder
            ):
                _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
                cpus = accept_share(machine)

### Call 6

Command:
    sed -n 3834,3880p scripts/sdlc.py; echo ----; sed -n 4925,4965p scripts/sdlc.py; grep -n "^CASE_KILL_GRACE\|^def _sh\b\|^def _sh(" scripts/sdlc.py plugins/factory/scripts/*.py
Exit: 0
Output:
                except subprocess.TimeoutExpired as e:
                    # A timeout's partial output is bytes even in text mode.
                    partial = [o.decode("utf-8", "replace") if isinstance(o, bytes) else o or ""
                               for o in (e.stdout, e.stderr)]  # fmt: skip
                    code, output = None, "".join(partial) + f"\ntimed out after {GATE_TIMEOUT}s"
                    exit_text = "timeout"
                except OSError as e:
                    code, output, exit_text = None, f"didn't run: {e}", "didn't run"
                seconds = round(time.monotonic() - start, 1)
                after = _hand_digests(checkout, _hand_paths(checkout, trunk)[1])
        except MemoryTimeout:
            return _refused(
                f"the machine stayed short of memory for {_wait_text(SLOT_WAIT)}: nothing was "
                "judged, run it again"
            )
        except SlotTimeout:
    scripts/sdlc.py:1145:def _sh(command: str) -> list[str]:
    scripts/sdlc.py:5094:CASE_KILL_GRACE = 2
    plugins/factory/scripts/factory.py:818:def _sh(command: str) -> list[str]:
    plugins/factory/scripts/landing.py:1049:CASE_KILL_GRACE = 2

### Call 7

Command:
    sed -n 920,960p tests/test_modules.py; grep -n "_kill_group\|_their_words" tests/test_modules.py; echo ----; sed -n 195,225p tests/test_git_reads.py; echo ----; sed -n 605,650p tests/test_windows.py; grep -n "def _run_group\|_run_group" plugins/factory/scripts/*.py | head
Exit: 0
Output:
            top = {a.name for n in tree.body if isinstance(n, ast.Import) for a in n.names}
            assert "signal" not in top, path.name
        assert values["landing.py"] == values["sdlc.py"], values


    def test_paths_shown_are_posix(tmp_path: Path) -> None:
        """R9: a repo path is what git prints, forward slashes, whatever the platform's separator."""
        root = tmp_path / "r"
        assert sdlc._shown(root / "scripts" / "ci.sh", root) == "scripts/ci.sh"


    # 332: a host's commands run without the plugin's own environment.
    ENV = "/x/env"
    ENV_BIN = "/x/env/bin"


    plugins/factory/scripts/landing.py:4264:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    plugins/factory/scripts/landing.py:4453:    """`_run_group()`, then each command that failed on git's lock run again on its own, after
    plugins/factory/scripts/landing.py:4456:    results = _run_group(main, group)
    plugins/factory/scripts/landing.py:4464:            results[i] = _run_group(main, [(argv, cwd)])[0]

### Call 8

Command:
    sed -n 960,1080p tests/test_modules.py
Exit: 0
Output:
            for fn in tops:
                for node in ast.walk(fn):
                    if (
                        isinstance(node, ast.Call)
                        and isinstance(node.func, ast.Attribute)
                        and node.func.attr in ("run", "Popen")
                        and isinstance(node.func.value, ast.Name)
                        and node.func.value.id == "subprocess"
                    ):
                        yield getattr(fn, "name", "<module>"), node


    def test_every_core_host_command_gets_host_env() -> None:
        """332 R4, R5: every child of `scripts/` whose argv is `_sh(...)` is given `host_env()`, and
        so are the script's re-runs of itself, `_handoff()` and `_run_own()`; fewer host commands
        than `CORE_HOST_CHILDREN` names means the check lost sight of one."""
        paths = [
            *sorted((ROOT / "scripts").glob("*.py")),
            *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
        ]

### Call 9

Command:
    grep -n "_run_check\b\|_run_check(" plugins/factory/scripts/*.py tests/*.py | grep -v "def _run_check" | head -30; grep -ln "TimeoutExpired" tests/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7501:    `ROUND_ENV` either, which only `_run_check()` sets, for a round check (321 R5). It starts
    plugins/factory/scripts/factory.py:7626:                done = _run_check(root, command, catch, cpus)
    plugins/factory/scripts/factory.py:7738:                done = _run_check(root, command, True, cpus, extra)
    plugins/factory/scripts/factory.py:13805:    command, after build's yes alone, kept apart from `_run_check()`, whose slots, CPU share and
    plugins/factory/scripts/landing.py:14:included, the one place the factory runs `claude`), `gate` and `check` (`_run_check()`, the one
    tests/test_factory_gate.py:209:    full round gate and a landing gate see neither, and `_run_check()` sets them only when told."""
    tests/test_factory_gate.py:215:    assert factory._run_check(tmp_path, show, True, 1).stdout == "unset|unset"
    tests/test_factory_gate.py:216:    told = factory._run_check(tmp_path, show, True, 1, {"SDLC_CHANGED": "a", "SDLC_FORK": "b"})
    tests/test_factory_gate.py:1275:    done = factory._run_check(tmp_path, f'printf "%s %s" "${{{name}-unset}}" "$SDLC_CPUS"', True, 9)
    tests/test_machine.py:871:    done = factory._run_check(tmp_path, f'printf %s "${{{name}-unset}}"', True, 1)
    tests/test_modules.py:945:SHARED_CHILDREN = {"_run_check", "_claude", "cmd_command_run"}
    tests/test_train.py:5114:    """326 R4: `_run_check()` empties an open memo before the host's command runs, which may move
    tests/test_train.py:5121:        assert factory._run_check(root, "true", True, 1).returncode == 0
    tests/test_train.py:5134:    real_slot, real_check = factory.machine_slots, factory._run_check
    tests/test_train.py:5150:    monkeypatch.setattr(factory, "_run_check", check)
    tests/test_train.py:5161:    real_slot, real_check = factory.machine_slots, factory._run_check
    tests/test_train.py:5181:    monkeypatch.setattr(factory, "_run_check", check)
    tests/test_host_cases.py
    tests/test_retro_hosts.py
    tests/test_retro.py

### Call 10

Command:
    grep -n "GATE_TIMEOUT\|CHECK_TIMEOUT\|SETUP_TIMEOUT\|timed out after" tests/*.py | head -30
Exit: 0
Output:
    tests/test_acceptance.py:212:    monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 1)
    tests/test_acceptance.py:266:    monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 1)
    tests/test_acceptance.py:274:    monkeypatch.setattr(sdlc, "CHECK_TIMEOUT", 2)
    tests/test_cleanup.py:151:    assert code == 0 and out["cleanup_failed"] == "timed out after 1s"
    tests/test_deploy.py:212:    assert out["deploy"] == {"state": "failed", "exit": None, "line": "timed out after 1s"}
    tests/test_evidence_record.py:1527:TIMED_OUT = "Command timed out after 2m 0.0s"
    tests/test_factory_gate.py:561:    monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
    tests/test_factory_gate.py:1128:    """155 R4: past `GATE_TIMEOUT` the command is killed, said on stderr, and `check` fails. Not
    tests/test_factory_gate.py:1133:    monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.5)
    tests/test_factory_gate.py:1135:    assert code != 0 and "timed out after 0.5s" in capfd.readouterr().err
    tests/test_hand_gate.py:347:    for name in ("GATE_TAIL", "GATE_TIMEOUT"):
    tests/test_hand_gate.py:460:    monkeypatch.setattr(sdlc, "GATE_TIMEOUT", 0.5)
    tests/test_hand_gate.py:710:    assert sdlc.SLOT_WAIT == sdlc.GATE_TIMEOUT
    tests/test_hand_gate.py:870:    assert sdlc._wait_text(sdlc.GATE_TIMEOUT) == "30 minutes"
    tests/test_land.py:6310:    assert got == ("unread", "timed out after 2s"), got
    tests/test_machine.py:1455:    monkeypatch.setattr(factory, "GATE_TIMEOUT", 1.5)
    tests/test_modules.py:1478:    "FACTORY_STOP_NEEDS", "hand_gate", "hand_build", "cmd_gate", "GATE_TIMEOUT", "GATE_TAIL",
    tests/test_retro.py:1818:    assert slow["exit"] is None and "timed out after 0.5s" in slow["error"]
    tests/test_retro.py:1882:    assert "timed out after 0.2s" in row["error"], "evidence keeps its own limits"

### Call 11

Command:
    sed -n 545,590p tests/test_factory_gate.py; sed -n 1095,1140p tests/test_factory_gate.py; sed -n 200,230p tests/test_acceptance.py; sed -n 450,480p tests/test_hand_gate.py; grep -n "_run_setup\|SETUP_TIMEOUT" tests/*.py | head
Exit: 0
Output:
        assert (out["verdict"], out["exit"], out["tree"], out["attempt"]) == (verdict, exit_, tree, 1)
        assert out["change"] == NAME and out["to"] == f".sdlc/work/{NAME}/build/gate.md"
        assert isinstance(out["seconds"], float)
        record = _record(repo)
        assert record.startswith(f"GATE: {verdict}\n")
        assert f"\nExit: {exit_}\n" in record and f"\nTree: {tree}\n" in record


    def test_a_check_that_cannot_start_is_recorded(repo, capsys, monkeypatch) -> None:
        """R4: `didn't run`, its reason as the output."""

        def no_shell(command: str) -> list[str]:
            raise OSError("no sh on PATH")

        monkeypatch.setattr(sdlc, "_sh", no_shell)
        code, out = _gate(repo, capsys)
        assert code == 1 and (out["verdict"], out["exit"]) == ("FAIL", "didn't run")
        assert "    didn't run: no sh on PATH\n" in _record(repo)
    tests/test_factory_seed.py:1163:    out = factory._run_setup(tmp_path, command, tmp_path)
    tests/test_modules.py:946:UNSHARED_CHILDREN = {"_run_setup", "_serve", "shots"}

### Call 12

Command:
    sed -n 1,120p tests/conftest.py; grep -n "no_memory_reading\|undo()" tests/test_machine.py tests/conftest.py
Exit: 0
Output:
            return
        import round_gate

        kept, dropped = round_gate.deselect(items, os.environ.get("SDLC_CHANGED"), config.rootpath)
        if dropped:
            config.hook.pytest_deselected(items=dropped)
            items[:] = kept


    @pytest.fixture(scope="session", autouse=True)
    def git_identity(tmp_path_factory):
        """`close` commits on main, so the git it runs needs an author, as a host's git has one. And
        git, in every test and in every child it starts, reads no global or system config (353): a
        person's `commit.gpgsign` or `init.defaultBranch` never reaches a test, and a test that needs
        a setting sets it itself. Set once a session on a `MonkeyPatch` of its own, so a test's own
        `monkeypatch.undo()` never takes any of it away; a test's own patch still lasts that test.
        Nor does git's default global ignore or attributes file, which it reads whatever config it
    tests/test_machine.py:1520:    monkeypatch.undo()
    tests/conftest.py:119:    `monkeypatch.undo()` never takes any of it away; a test's own patch still lasts that test.
    tests/conftest.py:214:def no_memory_reading(request, monkeypatch) -> None:

### Call 13

Command:
    sed -n 205,240p tests/conftest.py; sed -n 1440,1545p tests/test_machine.py
Exit: 0
Output:
        _every_slot_free(root, 6)


    def _every_slot_free(root: Path, slots: int) -> None:
        """Assert every slot of the pool can be taken now: none was kept by a step gone."""
        with ExitStack() as stack:
            _hold_all(stack, root, slots)


    @pytest.mark.parametrize("pooled", [True, False])
    def test_a_step_that_raises_is_still_measured(tmp_path, monkeypatch, pooled) -> None:
        """360 R3: an exception leaving the block still writes its row, on the pooled path and on the
        path that takes nothing (a check inside an agent whose weight covers it), and is raised as
        it was."""
        root = _repo(tmp_path)
        record = tmp_path / "change"
        (record / "runs").mkdir(parents=True)
        _fake_resource(monkeypatch, [_Usage(1.0, 1), _Usage(3.0, 1)])
        machine = factory.machine_of(4)
        held = 0 if pooled else machine["gate_weight"]

### Call 14

Command:
    grep -n "\.undo()" tests/*.py; grep -n "^def _burning_change" -A25 tests/test_machine.py; sed -n 1150,1175p tests/test_factory_seed.py
Exit: 0
Output:
    def test_setup_sees_no_marker_and_no_share(tmp_path, monkeypatch) -> None:
        """293 R10: the worktree setup runs with no loop's marker, even one set in this process's
        environment, and with no `SDLC_CPUS` of the script's."""
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "held")
        monkeypatch.delenv("SDLC_CPUS", raising=False)
        name = factory.AUTOPILOT_RUN_ENV
        command = f'printf "%s %s" "${{{name}-unset}}" "${{SDLC_CPUS-unset}}"'
        out = factory._run_setup(tmp_path, command, tmp_path)
        assert (out["exit"], out["output"]) == (0, "unset unset"), out


    @needs_uv
    def test_open_seed_refuses_under_autopilot(tmp_path, capsys, monkeypatch) -> None:
        """285 R11: under a live autopilot run `open-seed` refuses and runs nothing."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(common / factory.AUTOPILOT_RUN_LOCK))
        spy = SdlcSpy()
        monkeypatch.setattr(factory, "_sdlc", spy)
        with factory.autopilot.autopilot_lock(root):

### Call 15

Command:
    sed -n 100,175p tests/test_suite_shape.py; sed -n 120,140p tests/conftest.py
Exit: 0
Output:
        is given (413): the config names empty ones. Nor does a scratch repo run git's automatic gc or
        maintenance (420), which detaches after a commit and repacks while the test's next git call
        reads `HEAD`."""
        folder = tmp_path_factory.mktemp("git")
        for name in ("ignore", "attributes"):
            (folder / name).write_text("", encoding="utf-8", newline="\n")
        path = folder / "gitconfig"
        path.write_text(
            f"[core]\n\texcludesFile = {(folder / 'ignore').as_posix()}\n"
            f"\tattributesFile = {(folder / 'attributes').as_posix()}\n"
            "[gc]\n\tauto = 0\n[maintenance]\n\tauto = false\n",
            encoding="utf-8",
            newline="\n",
        )
        with pytest.MonkeyPatch.context() as patched:
            patched.setenv("GIT_CONFIG_GLOBAL", str(path))
            patched.setenv("GIT_CONFIG_NOSYSTEM", "1")
            for role in ("AUTHOR", "COMMITTER"):
                patched.setenv(f"GIT_{role}_NAME", "t")
                patched.setenv(f"GIT_{role}_EMAIL", "t@t")

### Call 16

Command:
    grep -n "NO_MEMORY_READING" scripts/*.py plugins/factory/scripts/*.py | head; grep -n "def memory_pressure" -A15 plugins/factory/scripts/factory.py | head -30; grep -rn "real_memory" tests/*.py | head
Exit: 0
Output:
    7395-    while `NO_MEMORY_READING` is `1`, the test suite's switch."""
    7396-    try:
    7397-        if os.environ.get(NO_MEMORY_READING) == "1":
    7398-            return None
    7399-        if sys.platform == "darwin":
    7400-            done = subprocess.run(
    7401-                list(MACOS_PRESSURE), capture_output=True, encoding="utf-8", errors="replace",
    7402-                stdin=subprocess.DEVNULL, timeout=10,
    7403-            )  # fmt: skip
    7404-            return pressure_of("darwin", done.stdout) if done.returncode == 0 else None
    7405-        if sys.platform.startswith("linux"):
    7406-            try:
    7407-                text = Path("/proc/pressure/memory").read_text(encoding="utf-8")
    tests/conftest.py:218:    in every child process a test starts (239); a test marked `real_memory` reads the machine, and
    tests/conftest.py:220:    if request.node.get_closest_marker("real_memory"):
    tests/test_factory_gate.py:1288:@pytest.mark.real_memory
    tests/test_factory_gate.py:1303:@pytest.mark.real_memory
    tests/test_factory_gate.py:1312:    `real_memory`, so the suite's own gates never wait on the machine it runs on."""
    tests/test_factory_gate.py:1317:@pytest.mark.real_memory
    tests/test_hand_gate.py:1252:@pytest.mark.real_memory

### Call 17

Command:
    ls tests | head -80; sed -n 1,40p tests/test_suite_shape.py | grep -n "import\|factory"
Exit: 0
Output:
    test_readiness.py
    test_records_ledger.py
    test_register_lands.py
    test_registry.py
    test_release_units.py
    test_release.py
    test_resolve.py
    test_retro_hosts.py
    test_retro.py
    test_risk.py
    test_round_gate.py
    test_sdlc.py
    test_session_temp.py
    5:from __future__ import annotations
    7:import ast
    8:import os
    9:import subprocess
    10:from pathlib import Path
    12:import pytest
    17:BUILT_IN = {"tmp_path", "tmp_path_factory", "capsys", "capfd", "caplog", "monkeypatch"}

### Call 18

Command:
    sed -n 1,60p tests/test_acceptance.py; sed -n 1,80p tests/test_hand_gate.py | grep -n "import\|^def \|^NAME\|fixture" 
Exit: 0
Output:
    10:import hashlib
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import subprocess
    16:import sys
    17:import tempfile
    18:import threading
    19:import time
    20:from pathlib import Path
    22:import pytest
    23:from factory_helpers import PRESSURE_SAMPLES
    28:def _load(name: str, path: Path):
    29:    spec = importlib.util.spec_from_file_location(name, path)
    30:    mod = importlib.util.module_from_spec(spec)
    38:NAME = "008-reopen-drafts"
    58:def _git(root: Path, *args: str) -> str:
    65:def _write(path: Path, text: str) -> None:
    70:def _base_check(root: Path, command: str | None) -> None:

### Call 19

Command:
    sed -n 1,40p tests/factory_helpers.py; grep -n "^pytestmark\|portable" tests/test_hand_gate.py tests/test_factory_seed.py | head; grep -n "^def \|^@pytest.fixture" tests/test_acceptance.py | head -20
Exit: 0
Output:
    24:def _load():
    62:def _check(name: str, command: str, why: str = "Only a revert could fail it.") -> str:
    66:def _checks(*sections: str) -> str:
    70:def _git(root: Path, *args: str) -> str:
    77:@pytest.fixture
    78:def repo(tmp_path: Path) -> Path:
    90:def _write(repo: Path, text: str) -> None:
    96:def _read(repo: Path) -> dict:
    100:def _cmd(capsys, fn, repo: Path) -> tuple[int, dict]:
    108:def test_config_lists_the_checks_template(repo: Path, capsys) -> None:
    114:def test_the_template_itself_is_unfilled(repo: Path) -> None:
    124:def test_no_checks_file_is_no_checks(repo: Path) -> None:
    128:def test_a_good_file_lists_each_check_in_order(repo: Path) -> None:
    160:def test_checks_problem(repo: Path, text: str, why: str) -> None:
    166:def test_an_unreadable_file_is_a_problem(repo: Path) -> None:
    171:def test_check_strict_reports_them(repo: Path, monkeypatch) -> None:
    183:def test_checks_lists_and_runs_nothing(repo: Path, capsys) -> None:
    191:def test_checks_is_allowed_and_accept_never_is() -> None:
    201:def test_accept_passes_and_fails_by_exit_code(repo: Path, capsys) -> None:
    211:def test_accept_times_out(repo: Path, capsys, monkeypatch) -> None:

### Call 20

Command:
    sed -n 1,60p tests/test_factory_gate.py | grep -n "import\|^from\|^[A-Z_]* =" ; grep -n "def _gate\b\|def _gate(\|def _change(\|def _gate_config\|def _build_report" tests/test_factory_gate.py tests/factory_helpers.py; grep -n "^from\|^import" tests/test_factory_seed.py tests/test_hand_gate.py
Exit: 0
Output:
    tests/test_hand_gate.py:9:import ast
    tests/test_hand_gate.py:10:import hashlib
    tests/test_hand_gate.py:11:import importlib.util
    tests/test_hand_gate.py:12:import json
    tests/test_hand_gate.py:13:import os
    tests/test_hand_gate.py:14:import re
    tests/test_hand_gate.py:15:import subprocess
    tests/test_hand_gate.py:16:import sys
    tests/test_hand_gate.py:17:import tempfile
    tests/test_hand_gate.py:18:import threading
    tests/test_hand_gate.py:19:import time
    tests/test_hand_gate.py:20:from pathlib import Path
    tests/test_hand_gate.py:22:import pytest
    tests/test_hand_gate.py:23:from factory_helpers import PRESSURE_SAMPLES
    tests/test_hand_gate.py:603:import importlib.util, sys, time
    tests/test_hand_gate.py:604:from pathlib import Path
    tests/test_hand_gate.py:616:import importlib.util, sys, time
    tests/test_hand_gate.py:617:from pathlib import Path
    tests/test_hand_gate.py:1283:import importlib.util, sys, time
    tests/test_hand_gate.py:1284:from pathlib import Path

### Call 21

Command:
    sed -n 17,45p tests/test_factory_gate.py
Exit: 0
Output:
        ROOT,
        _build_report,
        _change,
        _commit_on_main,
        _escalated,
        _files,
        _fixed,
        _from_main,
        _gate,
        _gate_config,
        _git,
        _load,
        _main_moves,
        _on_main,
        _round,
        _run,
        _verdicts,
        _verified,
        factory,
        needs_uv,

### Call 22

Command:
    sed -n 20,24p tests/test_factory_seed.py; grep -n "pytestmark" tests/test_factory_seed.py tests/test_factory_gate.py
Exit: 0
Output:
    from pathlib import Path

    import pytest
    from factory_helpers import (
        FACTORY_PY,

### Call 23

Command:
    sed -n 75,90p tests/test_acceptance.py; sed -n 440,450p tests/test_hand_gate.py; grep -n "^def _gate\|^def _record\|^def repo\|^@pytest.fixture" tests/test_hand_gate.py | head
Exit: 0
Output:
        return root


    def _write(repo: Path, text: str) -> None:
        assert "work/<046>*, /Users/<name>/x, /home/<name>/x and ~/<dir>/x" in ours
        assert "built for <term>\n" in ours and sdlc.factory_records.TERM_MARK == factory.TERM_MARK
        assert sdlc.factory_records.TERMS_FILE == factory.TERMS_FILE
        shapes = [shape for shape, _ in sdlc.factory_records.DEFUSE]
        assert shapes == [shape for shape, _ in factory.DEFUSE]


    @pytest.mark.parametrize(
        ("command", "verdict", "exit_", "tree"),
        [
            ("true", "PASS", "0", "unchanged"),
    85:@pytest.fixture
    86:def repo(tmp_path: Path) -> Path:
    171:def _gate(root: Path, capsys, ident: str = "008") -> tuple[int, dict | None]:
    177:def _record(root: Path) -> str:
    630:@pytest.fixture(autouse=True)

### Call 24

Command:
    sed -n 86,100p tests/test_hand_gate.py; sed -n 466,482p tests/test_hand_gate.py
Exit: 0
Output:
        _git(root, "checkout", "-q", "-b", NAME)
        _write(root / ".sdlc" / "work" / NAME / "intent.md", INTENT)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "intent")
        _write(root / "src" / "app.py", "x = 2\n")
        record = _record(repo)
        assert record.startswith(f"GATE: {verdict}\n")
        assert f"\nExit: {exit_}\n" in record and f"\nTree: {tree}\n" in record


    def test_a_check_that_cannot_start_is_recorded(repo, capsys, monkeypatch) -> None:
        """R4: `didn't run`, its reason as the output."""

        def no_shell(command: str) -> list[str]:
            raise OSError("no sh on PATH")

        monkeypatch.setattr(sdlc, "_sh", no_shell)
        code, out = _gate(repo, capsys)
        assert code == 1 and (out["verdict"], out["exit"]) == ("FAIL", "didn't run")
        assert "    didn't run: no sh on PATH\n" in _record(repo)

### Call 25

Command:
    python3 - <<'EOF'
    import re
    for f, anchor in (("tests/test_hand_gate.py", "import pytest\nfrom factory_helpers import PRESSURE_SAMPLES\n"), ("tests/test_acceptance.py", "import intents\nimport pytest\n")):
        t = open(f).read()
        assert anchor in t, f
        new = anchor.replace("import pytest\n", "import orphans\nimport pytest\n", 1)
        t = t.replace(anchor, new, 1)
        open(f, "w", newline="\n").write(t)
    EOF
    uv run --group dev ruff check tests/ && uv run --group dev ruff format --check tests/
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 31ms
    All checks passed!
    178 files already formatted
    [This command modified 2 files you've previously read: tests/test_acceptance.py, tests/test_hand_gate.py. Call Read before editing.]

### Call 26

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "whole_tree or tail_and_frees" tests/test_factory_seed.py::test_a_timed_out_setup_ends_its_whole_tree tests/test_acceptance.py::test_accept_timing_out_ends_its_whole_tree tests/test_hand_gate.py::test_a_timed_out_hand_gate_ends_its_whole_tree 2>&1 | tail -15
Exit: 0
Output:
            if alive(pid):
                os.kill(pid, 9)
    >           raise AssertionError(f"the timed-out command's grandchild {pid} outlived it")
    E           AssertionError: the timed-out command's grandchild 13829 outlived it

    tests/orphans.py:41: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_timed_out_check_ends_its_whole_tree[gate]
    FAILED tests/test_factory_gate.py::test_a_timed_out_check_ends_its_whole_tree[check]
    FAILED tests/test_factory_gate.py::test_a_timed_out_gate_records_its_tail_and_frees_its_slots
    FAILED tests/test_factory_gate.py::test_a_ctrl_c_ends_the_whole_tree - Attrib...
    FAILED tests/test_factory_seed.py::test_a_timed_out_setup_ends_its_whole_tree
    FAILED tests/test_acceptance.py::test_accept_timing_out_ends_its_whole_tree
    FAILED tests/test_hand_gate.py::test_a_timed_out_hand_gate_ends_its_whole_tree
    7 failed, 98 deselected in 100.00s (0:01:39)

### Call 27

Command:
    python3 - <<'EOF'
    p = "scripts/sdlc.py"
    t = open(p).read()
    old_kill = '''def _kill_group(proc: subprocess.Popen) -> None:
        """End a timed-out scope and everything it started (325 R8): its process group, by `killpg`
        on POSIX, by `taskkill /T` on Windows; then wait at most `CASE_KILL_GRACE` for its output, and
        stop waiting if a process outside the group still holds the pipes. POSIX closes them; Windows
        leaves them to `communicate()`'s daemon reader threads, since closing a pipe another thread is
        reading blocks until that read ends."""'''
    new_kill = '''def _kill_group(proc: subprocess.Popen) -> tuple | None:
        """End a timed-out scope and everything it started (325 R8): its process group, by `killpg`
        on POSIX, by `taskkill /T` on Windows; then wait at most `CASE_KILL_GRACE` for its output, and
        stop waiting if a process outside the group still holds the pipes. POSIX closes them; Windows
        leaves them to `communicate()`'s daemon reader threads, since closing a pipe another thread is
        reading blocks until that read ends. Returns that last read, `(stdout, stderr)`, or None when
        the wait ran out (458)."""'''
    assert old_kill in t
    t = t.replace(old_kill, new_kill)
    old_tail = '''    with suppress(OSError):
            proc.kill()
        try:
            proc.communicate(timeout=CASE_KILL_GRACE)
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                return
            for pipe in (proc.stdout, proc.stderr):
                if pipe is not None:
                    with suppress(OSError):
                        pipe.close()


    def _host_scope('''
    new_tail = '''    with suppress(OSError):
            proc.kill()
        try:
            return proc.communicate(timeout=CASE_KILL_GRACE)
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                return None
            for pipe in (proc.stdout, proc.stderr):
                if pipe is not None:
                    with suppress(OSError):
                        pipe.close()
        return None


    def _own_group() -> dict:
        """`Popen`'s arguments that start a host's command in a process group of its own, so
        `_kill_group()` can end everything it starts: a new session on POSIX, a new process group on
        Windows (458). A copy in `factory.py`, pinned by a test."""
        if os.name == "nt":
            return {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)}
        return {"start_new_session": True}


    def _communicate_whole(proc: subprocess.Popen, timeout: float) -> tuple:
        """`proc.communicate(timeout=timeout)` for a host's command started with `_own_group()`: on a
        timeout, or a Ctrl-C, which a session of its own never receives, its whole group is ended
        (`_kill_group()`), not only the `sh` (458), and the exception raised on, a timeout carrying the
        output read before the group ended, as `subprocess.run`'s does. A copy in `factory.py`,
        pinned by a test."""
        try:
            return proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired as e:
            read = _kill_group(proc)
            if read is not None:
                e.stdout, e.stderr = read
            raise
        except BaseException:
            _kill_group(proc)
            raise


    def _host_scope('''
    assert old_tail in t
    t = t.replace(old_tail, new_tail, 1)
    old_grp = '''    group = (
            {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)}
            if os.name == "nt"
            else {"start_new_session": True}
        )
        argv = _fill(command, base=merge_base, checkout=checkout.as_posix())
        try:
            proc = subprocess.Popen(
                _sh(argv), cwd=tree, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, encoding="utf-8", errors="replace", env=host_env(), **group,
            )  # fmt: skip'''
    new_grp = '''    argv = _fill(command, base=merge_base, checkout=checkout.as_posix())
        try:
            proc = subprocess.Popen(
                _sh(argv), cwd=tree, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, encoding="utf-8", errors="replace", env=host_env(),
                **_own_group(),
            )  # fmt: skip'''
    assert old_grp in t
    t = t.replace(old_grp, new_grp)
    old_acc = '''        try:
                run = subprocess.run(
                    _sh(check["command"]),
                    cwd=checkout,
                    capture_output=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=CHECK_TIMEOUT,
                    stdin=subprocess.DEVNULL,
                    env=host_env(),
                )
                code, output = run.returncode, run.stdout + run.stderr
            except subprocess.TimeoutExpired as e:'''
    new_acc = '''        try:
                # In a process group of its own, so a timeout ends all it started (458).
                proc = subprocess.Popen(
                    _sh(check["command"]),
                    cwd=checkout,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    encoding="utf-8",
                    errors="replace",
                    stdin=subprocess.DEVNULL,
                    env=host_env(),
                    **_own_group(),
                )
                stdout, stderr = _communicate_whole(proc, CHECK_TIMEOUT)
                code, output = proc.returncode, (stdout or "") + (stderr or "")
            except subprocess.TimeoutExpired as e:'''
    assert old_acc in t
    t = t.replace(old_acc, new_acc)
    old_gate = '''                done = subprocess.run(
                        _sh(command), cwd=checkout, capture_output=True, encoding="utf-8",
                        errors="replace", stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
                        env={**host_env(), SDLC_CPUS: str(cpus)},
                    )  # fmt: skip
                    code, output = done.returncode, done.stdout + done.stderr
                    exit_text = str(code)'''
    new_gate = '''                # In a process group of its own, so a timeout ends all it started (458).
                    proc = subprocess.Popen(
                        _sh(command), cwd=checkout, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                        encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                        env={**host_env(), SDLC_CPUS: str(cpus)}, **_own_group(),
                    )  # fmt: skip
                    stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
                    code, output = proc.returncode, (stdout or "") + (stderr or "")
                    exit_text = str(code)'''
    assert old_gate in t
    t = t.replace(old_gate, new_gate)
    open(p, "w", newline="\n").write(t)
    EOF
    grep -n "CASE_KILL_GRACE = \|^def _kill_group\|^def cmd_accept\|^def cmd_gate" scripts/sdlc.py
Exit: 0
Output:
    3834:def cmd_accept(root: Path, ident: str) -> int:
    4893:def cmd_gate(root: Path, ident: str) -> int:
    5099:CASE_KILL_GRACE = 2
    5545:def _kill_group(proc: subprocess.Popen) -> tuple | None:

### Call 28

Command:
    awk 'NR>=4893 && NR<=5060' scripts/sdlc.py | grep -n "done\b\|done\.\|stdout\|stderr\|proc\b" ; awk 'NR>=3834 && NR<=3900' scripts/sdlc.py | grep -n "run\.\|stdout\|proc"
Exit: 0
Output:
    55:                proc = subprocess.Popen(
    56:                    _sh(command), cwd=checkout, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    60:                stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
    61:                code, output = proc.returncode, (stdout or "") + (stderr or "")
    66:                           for o in (e.stdout, e.stderr)]  # fmt: skip
    22:            # In a process group of its own, so a timeout ends all it started (458).
    23:            proc = subprocess.Popen(
    26:                stdout=subprocess.PIPE,
    27:                stderr=subprocess.PIPE,
    30:                stdin=subprocess.DEVNULL,
    34:            stdout, stderr = _communicate_whole(proc, CHECK_TIMEOUT)
    35:            code, output = proc.returncode, (stdout or "") + (stderr or "")
    36:        except subprocess.TimeoutExpired as e:
    38:            output = f"{text(e.stdout)}{text(e.stderr)}\ntimed out after {CHECK_TIMEOUT}s"

### Call 29

Command:
    grep -n "^from contextlib\|^import signal\|^import os" plugins/factory/scripts/factory.py; sed -n 434,442p plugins/factory/scripts/factory.py; sed -n 5095,5100p scripts/sdlc.py
Exit: 0
Output:
    118:import os
    133:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    # The gate, the base branch's `[commands] check`, which this script runs on each build before any
    # reviewer, into `build/round-<N>.gate.md`: its first line the latest attempt's verdict, then one
    # `## Attempt <k>` section each. A red gate sends the builder back at most `GATE_FIXES` times a
    # round; one more red is a stop. A fix never counts as a round, which stays a reviewed one.
    GATE_TIMEOUT = 30 * 60
    # The longest a gate or `check` waits for a slot before giving up (222 R12): a gate past it parks
    # on the slot, a check exits 1. Two gates' worth, so a wait behind one full gate never parks.
    SLOT_WAIT = 2 * GATE_TIMEOUT
    GATE_FIXES = 2
    CASE_CAP = {"change": ("1", "5"), "full": ("3", "20")}  # runs per case, and the USD ceiling
    # How long a host's `[cases] scope` may run, offline and free by its contract (313 R6).
    CASE_SCOPE_TIMEOUT = 60
    # How long a timed-out scope's output is waited for once its process group is killed (325 R8).
    CASE_KILL_GRACE = 2
    # Why a host's `[cases]` command that can't reach the change runs nothing (325 R4).

### Call 30

Command:
    python3 - <<'EOF'
    import re
    sd = open("scripts/sdlc.py").read()
    def fn(src, name):
        m = re.search(rf"^def {name}\(.*?(?=^\S)", src, re.S | re.M)
        return m.group(0).rstrip() + "\n"
    copies = "".join(fn(sd, n) + "\n\n" for n in ("_kill_group", "_own_group", "_communicate_whole"))
    p = "plugins/factory/scripts/factory.py"
    t = open(p).read()
    old_c = "GATE_TIMEOUT = 30 * 60\n"
    assert t.count(old_c) == 1
    t = t.replace(old_c, old_c + "# How long a timed-out host command's output is waited for once its process group is killed\n# (458), as `sdlc.py`'s, pinned by a test.\nCASE_KILL_GRACE = 2\n")
    old_run = '''    _git_forget()
        if capture:
            return subprocess.run(
                _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
                env={**child_env(cpus), **(extra or {})},
            )  # fmt: skip
        return subprocess.run(
            _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
            env={**child_env(cpus), **(extra or {})},
        )  # fmt: skip
    '''
    new_run = '''    _git_forget()
        pipe = subprocess.PIPE if capture else None
        argv = _sh(command)
        proc = subprocess.Popen(
            argv, cwd=root, stdout=pipe, stderr=pipe, encoding="utf-8", errors="replace",
            stdin=subprocess.DEVNULL, env={**child_env(cpus), **(extra or {})}, **_own_group(),
        )  # fmt: skip
        stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
        return subprocess.CompletedProcess(argv, proc.returncode, stdout, stderr)
    '''
    assert old_run in t
    t = t.replace(old_run, new_run)
    t = t.replace("git hook it fires, may move a ref (326). Raises what `subprocess.run` raises.\"\"\"",
     "git hook it fires, may move a ref (326). It runs in a process group of its own, which a timeout\n    or a Ctrl-C ends whole (`_communicate_whole()`, 458). Raises what `subprocess.run` raises.\"\"\"")
    assert "458). Raises what" in t
    old_setup = '''    try:
            done = subprocess.run(
                _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT, env=child_env(),
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
        except OSError as e:
            return {"command": command, "exit": None, "output": f"couldn't run: {e}"}
        output = (done.stdout or "") + (done.stderr or "")
        return {"command": command, "exit": done.returncode, "output": output[-300:]}
    '''
    new_setup = '''    try:
            # In a process group of its own, so a timeout ends all it started (458).
            proc = subprocess.Popen(
                _sh(filled), cwd=main, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, env=child_env(),
                **_own_group(),
            )  # fmt: skip
            stdout, stderr = _communicate_whole(proc, SETUP_TIMEOUT)
        except subprocess.TimeoutExpired:
            return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
        except OSError as e:
            return {"command": command, "exit": None, "output": f"couldn't run: {e}"}
        output = (stdout or "") + (stderr or "")
        return {"command": command, "exit": proc.returncode, "output": output[-300:]}
    '''
    assert old_setup in t
    t = t.replace(old_setup, new_setup)
    anchor = "def _run_check(\n"
    assert t.count(anchor) == 1
    t = t.replace(anchor, copies + anchor)
    open(p, "w", newline="\n").write(t)
    EOF
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    All checks passed!
    239 files already formatted

### Call 31

Command:
    grep -n "^def _function" -A15 tests/test_windows.py
Exit: 0
Output:
    586:def _function(path: Path, name: str) -> str:
    587-    """Top-level function `name` in `path`, without its docstring, so each copy of a function can
    588-    say which one it is."""
    589-    tree = ast.parse(path.read_text(encoding="utf-8"))
    590-    (fn,) = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name]
    591-    if ast.get_docstring(fn) is not None:
    592-        fn.body = fn.body[1:]
    593-    return ast.unparse(fn)
    594-
    595-
    596-def test_the_command_tracker_s_shell_is_sdlc_s() -> None:
    597-    """R7: `trackers/command.py` can't import `sdlc.py`, so it keeps a copy, pinned here."""
    598-    tracker = REPO / "scripts" / "trackers" / "command.py"
    599-    assert _function(tracker, "_sh") == _function(SDLC_PY, "_sh")
    600-
    601-

### Call 32

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/factory.py"
    t = open(p).read()
    n = t.count("A copy in `factory.py`, pinned by a test.")
    assert n == 2, n
    t = t.replace("Windows (458). A copy in `factory.py`, pinned by a test.", "Windows (458). A copy of `sdlc.py`'s, pinned by a test.")
    t = t.replace("as `subprocess.run`'s does. A copy in `factory.py`,\n    pinned by a test.", "as `subprocess.run`'s does. A copy of `sdlc.py`'s,\n    pinned by a test.")
    old = '''    """End a timed-out scope and everything it started (325 R8): its process group, by `killpg`
        on POSIX, by `taskkill /T` on Windows; then wait at most `CASE_KILL_GRACE` for its output, and
        stop waiting if a process outside the group still holds the pipes. POSIX closes them; Windows
        leaves them to `communicate()`'s daemon reader threads, since closing a pipe another thread is
        reading blocks until that read ends. Returns that last read, `(stdout, stderr)`, or None when
        the wait ran out (458)."""'''
    new = '''    """End a timed-out host command and everything it started (458): its process group, by
        `killpg` on POSIX, by `taskkill /T` on Windows, then a bounded wait for its output, returned as
        `(stdout, stderr)`, or None when the wait ran out. A copy of `sdlc.py`'s, pinned by a test."""'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    assert "A copy in `factory.py`" not in t
    open(p, "w", newline="\n").write(t)
    p = "plugins/factory/scripts/landing.py"
    t = open(p).read()
    old = '''    with suppress(OSError):
            proc.kill()
        try:
            proc.communicate(timeout=CASE_KILL_GRACE)
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                return
            for pipe in (proc.stdout, proc.stderr):
                if pipe is not None:
                    with suppress(OSError):
                        pipe.close()
    '''
    new = '''    with suppress(OSError):
            proc.kill()
        try:
            return proc.communicate(timeout=CASE_KILL_GRACE)
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                return None
            for pipe in (proc.stdout, proc.stderr):
                if pipe is not None:
                    with suppress(OSError):
                        pipe.close()
        return None
    '''
    assert t.count(old) == 1
    t = t.replace(old, new).replace("def _kill_group(proc: subprocess.Popen) -> None:", "def _kill_group(proc: subprocess.Popen) -> tuple | None:")
    open(p, "w", newline="\n").write(t)
    EOF
    grep -n "def _kill_group" plugins/factory/scripts/*.py scripts/sdlc.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 4, in <module>
    AssertionError: 1
    plugins/factory/scripts/factory.py:7524:def _kill_group(proc: subprocess.Popen) -> tuple | None:
    plugins/factory/scripts/landing.py:1112:def _kill_group(proc: subprocess.Popen) -> None:
    scripts/sdlc.py:5545:def _kill_group(proc: subprocess.Popen) -> tuple | None:

### Call 33

Command:
    grep -n "A copy in" plugins/factory/scripts/factory.py scripts/sdlc.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7560:    Windows (458). A copy in `factory.py`, pinned by a test."""
    plugins/factory/scripts/factory.py:7570:    output read before the group ended, as `subprocess.run`'s does. A copy in `factory.py`,
    scripts/sdlc.py:5581:    Windows (458). A copy in `factory.py`, pinned by a test."""
    scripts/sdlc.py:5591:    output read before the group ended, as `subprocess.run`'s does. A copy in `factory.py`,

### Call 34

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/factory.py"
    t = open(p).read()
    a = "Windows (458). A copy in `factory.py`, pinned by a test."
    b = "as `subprocess.run`'s does. A copy in `factory.py`,\n    pinned by a test."
    assert t.count(a) == 1 and t.count(b) == 1
    t = t.replace(a, "Windows (458). A copy of `sdlc.py`'s, pinned by a test.")
    t = t.replace(b, "as `subprocess.run`'s does. A copy of `sdlc.py`'s,\n    pinned by a test.")
    old = '''    """End a timed-out scope and everything it started (325 R8): its process group, by `killpg`
        on POSIX, by `taskkill /T` on Windows; then wait at most `CASE_KILL_GRACE` for its output, and
        stop waiting if a process outside the group still holds the pipes. POSIX closes them; Windows
        leaves them to `communicate()`'s daemon reader threads, since closing a pipe another thread is
        reading blocks until that read ends. Returns that last read, `(stdout, stderr)`, or None when
        the wait ran out (458)."""'''
    new = '''    """End a timed-out host command and everything it started (458): its process group, by
        `killpg` on POSIX, by `taskkill /T` on Windows, then a bounded wait for its output, returned as
        `(stdout, stderr)`, or None when the wait ran out. A copy of `sdlc.py`'s, pinned by a test."""'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    open(p, "w", newline="\n").write(t)
    p = "plugins/factory/scripts/landing.py"
    t = open(p).read()
    old = '''    with suppress(OSError):
            proc.kill()
        try:
            proc.communicate(timeout=CASE_KILL_GRACE)
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                return
            for pipe in (proc.stdout, proc.stderr):
                if pipe is not None:
                    with suppress(OSError):
                        pipe.close()
    '''
    new = '''    with suppress(OSError):
            proc.kill()
        try:
            return proc.communicate(timeout=CASE_KILL_GRACE)
        except subprocess.TimeoutExpired:
            if os.name == "nt":
                return None
            for pipe in (proc.stdout, proc.stderr):
                if pipe is not None:
                    with suppress(OSError):
                        pipe.close()
        return None
    '''
    assert t.count(old) == 1
    t = t.replace(old, new).replace("def _kill_group(proc: subprocess.Popen) -> None:", "def _kill_group(proc: subprocess.Popen) -> tuple | None:")
    open(p, "w", newline="\n").write(t)
    EOF
    uv run --group dev ruff check scripts plugins && uv run --group dev ruff format --check scripts plugins
Exit: 0
Output:
    All checks passed!
    61 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 35

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "whole_tree or tail_and_frees" tests/test_factory_seed.py::test_a_timed_out_setup_ends_its_whole_tree tests/test_acceptance.py::test_accept_timing_out_ends_its_whole_tree tests/test_hand_gate.py::test_a_timed_out_hand_gate_ends_its_whole_tree tests/test_windows.py::test_the_factory_s_group_kill_is_sdlc_s
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 99 deselected in 4.75s

### Call 36

Command:
    uv run --group dev pytest -q -n 4 tests/test_windows.py tests/test_modules.py tests/test_git_reads.py tests/test_host_cases.py tests/test_acceptance.py tests/test_hand_gate.py tests/test_factory_gate.py tests/test_factory_seed.py
Exit: 1
Output:
                and not _forgets(calls)
                and (file, name) not in RUNNERS | set(NO_REF_MOVES)
            ]
            assert wrong == [], f"a child process the memo isn't emptied for: {wrong}"
            stale = [k for k in RUNNERS | set(NO_REF_MOVES) if not functions.get(k, set()) & starts]
            assert stale == [], f"named, but starts no process: {stale}"
            # A child that runs beside this process (`Popen`) empties it again once it has ended: a forget
            # after the start in the same function, and right after each `_stop()` of `shots`' server.
            late = _forget_after_popen()
    >       assert late == [], f"a Popen child the memo isn't emptied after: {late}"
    E       AssertionError: a Popen child the memo isn't emptied after: ['factory.py:_run_check', 'factory.py:_run_setup']
    E       assert ['factory.py:...y:_run_setup'] == []
    E
    E         Left contains 2 more items, first extra item: 'factory.py:_run_check'
    E         Use -v to get more diff

    tests/test_git_reads.py:318: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - A...
    1 failed, 834 passed in 61.72s (0:01:01)

### Call 37

Command:
    grep -n "def _forget_after_popen" -A30 tests/test_git_reads.py
Exit: 0
Output:
    292-            forgets = [n.lineno for n in calls if _is_call(n, FORGETS)]
    293-            if starts and not (forgets and max(forgets) > max(starts)):
    294-                wrong.append(f"{path.name}:{fn.name}")
    295-    return wrong
    296-
    297-
    298-@pytest.mark.portable
    299-def test_every_child_process_empties_the_memo() -> None:
    300-    """385 R2: every function in the factory's scripts that starts a process empties the memo,
    301-    but the memo's runners and those `NO_REF_MOVES` names with the reason its process can't move
    302-    a ref; each of those still starts one."""
    303-    functions = _functions()
    304-    starts = {"subprocess.run", "subprocess.Popen"}
    305-    wrong = [
    306-        f"{file}:{name}"
    307-        for (file, name), calls in functions.items()
    308-        if calls & starts
    309-        and not _forgets(calls)
    310-        and (file, name) not in RUNNERS | set(NO_REF_MOVES)
    311-    ]

### Call 38

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/factory.py"
    t = open(p).read()
    a = '''    stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
        return subprocess.CompletedProcess(argv, proc.returncode, stdout, stderr)
    '''
    b = '''    try:
            stdout, stderr = _communicate_whole(proc, GATE_TIMEOUT)
        finally:
            # Beside this process until it ends, it may have moved a ref the memo holds (385 R2).
            _git_forget()
        return subprocess.CompletedProcess(argv, proc.returncode, stdout, stderr)
    '''
    assert t.count(a) == 1
    t = t.replace(a, b)
    a = '''        stdout, stderr = _communicate_whole(proc, SETUP_TIMEOUT)
        except subprocess.TimeoutExpired:
            return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
        except OSError as e:
            return {"command": command, "exit": None, "output": f"couldn't run: {e}"}
    '''
    b = '''        stdout, stderr = _communicate_whole(proc, SETUP_TIMEOUT)
        except subprocess.TimeoutExpired:
            return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
        except OSError as e:
            return {"command": command, "exit": None, "output": f"couldn't run: {e}"}
        finally:
            # Beside this process until it ends, it may have moved a ref the memo holds (385 R2).
            _git_forget()
    '''
    assert t.count(a) == 1
    t = t.replace(a, b)
    open(p, "w", newline="\n").write(t)
    EOF
    uv run --group dev ruff check plugins && uv run --group dev ruff format --check plugins
Exit: 0
Output:
    All checks passed!
    49 files already formatted

### Call 39

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_a_tests_own_undo_keeps_the_memory_reading_off 2>&1 | tail -5
Exit: 0
Output:
    tests/test_suite_shape.py:158: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_a_tests_own_undo_keeps_the_memory_reading_off
    1 failed in 0.24s

### Call 40

Command:
    sed -n 140,150p tests/conftest.py
Exit: 0
Output:
                patched.setenv(f"GIT_{role}_EMAIL", "t@t")
            yield


    def _said(output) -> str:
        """A process's captured output as text: bytes decoded, None as empty."""
        if isinstance(output, bytes):
            return output.decode("utf-8", errors="replace")
        return output or ""

### Call 41

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_a_tests_own_undo_keeps_the_memory_reading_off
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.07s

### Call 42

Command:
    uv run --group dev pytest -q -n 4 tests/test_machine.py tests/test_suite_shape.py tests/test_git_reads.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_hand_gate.py tests/test_modules.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 24%]
    ........................................................................ [ 31%]
    ........................................................................ [ 37%]
    ........................................................................ [ 43%]
    ........................................................................ [ 49%]
    ........................................................................ [ 56%]
    ........................................................................ [ 62%]
    ........................................................................ [ 68%]
    ........................................................................ [ 74%]
    ........................................................................ [ 81%]
    ........................................................................ [ 87%]
    ........................................................................ [ 93%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    1154 passed in 90.31s (0:01:30)

### Call 43

Command:
    grep -n "def cmd_command_run" -A60 plugins/factory/scripts/factory.py | grep -n "subprocess\|timeout\|os.exec\|Popen" 
Exit: 0
Output:
    34:10521-                done = subprocess.run(

### Call 44

Command:
    sed -n 10515,10530p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    finally:
                        sink.close()
                sys.stdout.flush()
                sys.stderr.flush()
                _git_forget()
                try:
                    done = subprocess.run(
                        _agent_shell(command),
                        env={**child_env(machine_share(weight, machine["slots"])),
                             MACHINE_HELD: str(weight), **session_marker()},
                    )  # fmt: skip
                except OSError as e:
                    print(f"{change}: the command couldn't be run: {e}", file=sys.stderr, flush=True)
                    return 127
        except SlotWaitExpired as e:
            what = ROOM_WHAT[1] if isinstance(e, MemoryWaitExpired) else ROOM_WHAT[0]

### Call 45

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 458 2>&1 | tail -15
Exit: 0
Output:
    E501 Line too long (101 > 100)
       --> tests/conftest.py:149:101
        |
    147 |     `MonkeyPatch` of its own, as `git_identity` sets git's config (458): a test's own
    148 |     `monkeypatch.undo()` takes `no_memory_reading`'s stub away, and with it the switch, so a gate it
    149 |     runs after would read this machine's memory and wait in `machine_slots()` under pressure. Beneath
        |                                                                                                     ^
    150 |     the test's patches, `memory_pressure()` still gives no reading; a `real_memory` test still
    151 |     removes it on its own monkeypatch."""
        |

    Found 1 error.

### Call 46

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 458 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/458-timed-out-checks-end-their-whole-tree/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 47

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 458 > /tmp/458-check.log 2>&1; echo "exit $?"; grep -E "passed|failed|error" /tmp/458-check.log | tail -5
Exit: 0
Output:
    exit 0
    All checks passed!
    7069 passed, 87 skipped in 423.69s (0:07:03)
    ✔ Validation passed
    ✔ Validation passed

### Call 48

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_timed_out_check_ends_its_whole_tree tests/test_factory_gate.py::test_a_timed_out_gate_records_its_tail_and_frees_its_slots tests/test_factory_gate.py::test_a_ctrl_c_ends_the_whole_tree tests/test_factory_gate.py::test_a_check_past_the_timeout_is_killed tests/test_factory_seed.py::test_a_timed_out_setup_ends_its_whole_tree tests/test_acceptance.py::test_accept_timing_out_ends_its_whole_tree tests/test_acceptance.py::test_accept_times_out tests/test_hand_gate.py::test_a_timed_out_hand_gate_ends_its_whole_tree tests/test_hand_gate.py::test_each_outcome_is_recorded tests/test_windows.py::test_the_factory_s_group_kill_is_sdlc_s tests/test_windows.py::test_the_landing_probe_s_copies_are_sdlc_s tests/test_suite_shape.py::test_a_tests_own_undo_keeps_the_memory_reading_off tests/test_machine.py::test_measuring_never_changes_a_step tests/test_git_reads.py::test_every_child_process_empties_the_memo tests/test_modules.py::test_every_host_command_gets_child_env tests/test_modules.py::test_every_core_host_command_gets_host_env
Exit: 0
Output:
    ....................                                                     [100%]
    20 passed in 46.51s

### Call 49

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    425 files already formatted

### Call 50

Command:
    python3 - <<'EOF'
    p = ".sdlc/work/458-timed-out-checks-end-their-whole-tree/plan.md"
    t = open(p).read()
    a = "- Copies: `test_the_factory_s_group_kill_is_sdlc_s`."
    assert a in t
    t = t.replace(a, "- Copies: `tests/test_windows.py::test_the_factory_s_group_kill_is_sdlc_s`, and\n  `test_the_landing_probe_s_copies_are_sdlc_s` for landing's `_kill_group()`.")
    open(p, "w", newline="\n").write(t)
    EOF
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/sdlc.py
     M tests/conftest.py
     M tests/test_acceptance.py
     M tests/test_factory_gate.py
     M tests/test_factory_seed.py
     M tests/test_git_reads.py
     M tests/test_hand_gate.py
     M tests/test_machine.py
     M tests/test_suite_shape.py
     M tests/test_windows.py
    ?? .sdlc/work/458-timed-out-checks-end-their-whole-tree/
    ?? tests/orphans.py

