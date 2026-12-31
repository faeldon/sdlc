# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bffb3fde-f094-4d56-82c9-66f20fd1663c
Task: build

### Call 1

Command:
    ls .sdlc/work/786-*/ && cat .sdlc/work/786-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    lock. There, and in `--run`, a run not yet ended whose cancel file is waiting is ended through
    `end_stopped()`, before `still_working()` is asked.

    **Starting the loop.** `start_loop()` appends one stamped line saying the start failed, then raises as
    now. On Windows `_detached()` adds `CREATE_BREAKAWAY_FROM_JOB` (`0x01000000`), and a start refused with
    it is tried once more without it, with the answer's `said` adding that the loop may end with the task.
    Other systems are unchanged.

    **The skill and docs.** Step 0's stopped-run paragraph names `--resume` as the other way on. The lines
    after Step 3 recommend the exact allow rule. README and FEATURES are corrected only where this makes
    them false.

    **Tests.** The lost cancel, with the lock held by a probe that then lets go. A cancel while a real loop
    holds it. A waiting cancel found by `--resume` and by `--run` with an old step working. A run ended
    between the two reads. A failed start's log line. The Windows flags and their fallback with `Popen`
    stood in, and one `portable` test that starts a real child.
    ?? .sdlc/work/
    82fb5255 Close 782-setup-applies-pull-request-defaults
    cb96cea3 A yes to pull requests at setup brings direct landing for admins and working auto-merge
    89bfc118 Close 780-a-landing-names-every-edit-it-finds

### Call 2

Command:
    wc -l plugins/factory/scripts/autopilot.py && grep -n "def \|CANCEL\|_detached\|still_working\|end_stopped\|LOCK" plugins/factory/scripts/autopilot.py | head -200
Exit: 0
Stages: 0 0
Output:
    2234:def _detached() -> dict:
    2244:def start_loop(main: Path, state: dict) -> Path:
    2248:    runs `still_working()` again under it. The log's path; `OSError` when it can't start."""
    2262:            **_detached(),
    2268:def resume(main: Path) -> int:
    2283:        if names := still_working(main, state):
    2294:def resume_hint(main: Path) -> dict:
    2307:def register_moved(main: Path, state: dict) -> dict | None:
    2323:def summary(main: Path, state: dict) -> dict:
    2353:def plan_lines(plans: list[dict]) -> list[str]:
    2370:def write_summary(main: Path, state: dict) -> Path:
    2461:def preview_question(
    2511:def own_line(main: Path) -> str:
    2520:def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    2612:def begin_refusals(main: Path, bounds: dict, cfg: dict) -> list[str]:
    2644:def cmd_autopilot(
    2682:            (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
    2696:                return end_stopped(main, state)
    2699:        (where / AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
    2716:        if names := still_working(main, state):

### Call 3

Command:
    sed -n 1,70p plugins/factory/scripts/autopilot.py && sed -n 180,210p plugins/factory/scripts/autopilot.py && sed -n 337,360p plugins/factory/scripts/autopilot.py && sed -n 2060,2310p plugins/factory/scripts/autopilot.py && sed -n 2640,2718p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
            (where / AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
            return factory.emit({"state": "cancelling", "after": "the steps in flight"})
        state = read_state(main)
        if mode == "summary":
            if state is None:
                return factory.emit({"refusals": ["no autopilot run to summarise"]}, 1)
            with autopilot_lock(main) as held:
                return factory.emit({"running": not held, **summary(main, state)})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"refusals": [UNDER_WAY]}, 1)
            if state is None:
                return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
            if state.get("ended"):
                # An ended run, a cancelled one included, is never run again (729 D5): its bounds were
                # approved for it alone, and a train it left is the person's, never its own to land.
                return factory.emit({"refusals": [ENDED_RUN]}, 1)
            if names := still_working(main, state):
                return factory.emit({"refusals": [f"{STILL_WORKING}: {', '.join(names)}"]}, 1)
            return run_loop(main)

### Call 4

Command:
    ls plugins/factory/tests/ 2>/dev/null | head -50; grep -rln "resume\b\|--resume\|start_loop" plugins/factory/tests tests 2>/dev/null | head
Exit: 0
Stages: 2 0
Output:
    tests/test_train_marshal.py
    tests/test_train_resolve.py
    tests/test_factory_depth.py
    tests/test_retro.py
    tests/test_register_github.py
    tests/test_factory_agent.py
    tests/test_land_base.py
    tests/test_factory_decisions.py
    tests/test_machine.py
    tests/test_skills.py

### Call 5

Command:
    ls tests | grep -i auto; grep -ln "start_loop\|_detached\|still_working" tests/*.py
Exit: 0
Output:
    test_autopilot.py
    tests/test_autopilot.py
    tests/test_modules.py

### Call 6

Command:
    wc -l tests/test_autopilot.py && grep -n "cancel\|resume\|start_loop\|_detached\|still_working\|busy\|^def \|^@pytest.fixture" tests/test_autopilot.py | grep -in "cancel\|resume\|start_loop\|detached\|still_working\|busy\|fixture" | head -100; grep -n "start_loop\|_detached\|still_working" tests/test_modules.py
Exit: 0
Output:
    278:5073:    assert code == 0 and out["state"] == "resumed" and len(started.calls) == 1, out
    279:5077:def test_resume_starts_the_loop_detached_and_returns(tmp_path, capsys, monkeypatch) -> None:
    280:5078:    """R5: `--resume` starts `factory.py autopilot --run` in the main checkout, from a worktree
    281:5080:    nothing and says `resumed` with the run's id and the log's path. A start that fails exits 1."""
    282:5088:    code, out = _resume(tree, capsys)
    283:5090:    assert code == 0 and out["state"] == "resumed", out
    284:5096:    for key, value in ap._detached().items():
    285:5103:    code, out = _resume(root, capsys)
    287:5112:    assert ap._detached() == {"start_new_session": True}
    288:5116:    assert ap._detached() == {"creationflags": 0x8 | 0x200}
    289:5119:def test_each_resume_appends_to_the_runs_loop_log(tmp_path, capsys, monkeypatch, no_env) -> None:
    290:5120:    """R6: each resume adds one stamped line to `loop.log` in the run's ignored folder, after
    291:5126:        code, out = _resume(root, capsys)
    292:5127:        assert code == 0 and out["state"] == "resumed", out
    293:5130:    lines = [x for x in text.splitlines() if x.endswith(" resumed by autopilot --resume")]
    294:5132:    assert all(re.fullmatch(r"- \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ resumed by autopilot --resume", x)
    295:5138:def test_resume_keeps_the_approved_bounds(tmp_path, capsys, monkeypatch) -> None:
    296:5139:    """R7: `--resume` never writes the run's state: what `--begin` fixed reaches the loop it
    1766:# `process_list` runs `ps` (468), and `start_loop` starts autopilot's loop, with no marker (755).
    1769:    "_run_group", "_kill_group", "start_loop",

### Call 7

Command:
    sed -n 1,80p tests/test_autopilot.py; sed -n 4900,5221p tests/test_autopilot.py; grep -n "RESUME\|RESUMED" plugins/factory/scripts/autopilot.py | head
Exit: 0
Stages: 0 0
Output:
        for path in docs:
            text = path.read_text(encoding="utf-8")
            tools = fm.loads(text).get("allowed-tools") if path.name == "SKILL.md" else None
            rules = tools if isinstance(tools, list) else str(tools or "").split(",")
            wrong += [f"{path}: {r}" for r in rules if "--resume" in str(r)]
            for block in re.findall(r"```(?:bash|sh)\n(.*?)```", text, re.S):
                if re.search(r"autopilot\s+--resume", block):
                    wrong.append(f"{path}: a bash block runs it")
        wrong += [r for r in sdlc.ALLOW_RULES if "--resume" in r]
        assert not wrong, wrong
    71:RESUME_NONE = "no autopilot run to resume: a run is begun only behind the skill's question"
    72:RESUME_ENDED = "nothing resumed: run {id} has ended ({reason}); a new run is a new --begin"
    73:RESUME_RUNNING = "nothing resumed: the run's loop is running"
    74:RESUME_WORKING = "nothing resumed: {still} {names}; a later --resume carries the run on"
    75:RESUMED = "resumed run {id}: its loop writes to {log}"
    76:RESUME_FAILED = "the loop couldn't be started"
    77:RESUME_LINE = "- {stamp} resumed by autopilot --resume\n"
    79:RESUME_PROMPT = (
    2251:        f.write(RESUME_LINE.format(stamp=_stamp()))
    2276:        return factory.emit({"state": "none", "said": RESUME_NONE})

### Call 8

Command:
    grep -n "^def _loop\|^def _repo\|^def _ready_state" -A8 tests/test_autopilot.py | head -40; grep -n "def _try_lock\|def _unlock" -A10 plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    7567-    A lock taken empties the memo (`_git_forget()`, 385 R3): another process may have moved a
    7568-    ref while this one waited for it. Not with `forget` false, for a probe alone that lets the
    7569-    lock go at once, reading nothing under it (`landing.train_running()`)."""
    7570-    if os.name == "nt":
    7571-        import errno
    7572-        import msvcrt
    7573-
    7574-        os.lseek(fd, 0, os.SEEK_SET)
    --
    7593:def _unlock(fd: int) -> None:
    7594-    """Let go of `_try_lock()`'s lock on `fd`, which stays open: a gate waiting its turn lets a
    7595-    slot go and tries it again on the same descriptor (309), so a flock is unlocked here too, not
    7596-    left to the descriptor's close."""
    7597-    if os.name == "nt":
    7598-        import msvcrt
    7599-
    7600-        os.lseek(fd, 0, os.SEEK_SET)
    7601-        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    7602-        return
    7603-    import fcntl

### Call 9

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    # ---------------------------------------------------------------- 786: a cancel always ends the run
    #
    # A `--cancel` that finds the run lock taken writes the cancel file, then tries the lock again for
    # at most `CANCEL_WAIT` seconds, each pause through `_cancel_pause()`, which the tests stand in for.


    def _held_by_probe(root: Path):
        """The run lock held as a momentary probe holds it, on a descriptor of its own: `let_go()`."""
        import contextlib

        stack = contextlib.ExitStack()
        assert stack.enter_context(ap.autopilot_lock(root)), "the probe takes the lock"
        return stack.close


    def test_a_cancel_beside_a_momentary_holder_ends_the_run(
        tmp_path, capsys, monkeypatch, no_env
    ) -> None:
        """786: while a probe (`--resume`'s, `--run`'s) holds the lock for a moment, `--cancel` writes
        the file and tries again: once the probe lets go it ends the run as cancelled, never answering
        `cancelling` for a run no loop holds, and no cancel file is left behind."""
        root = _repo(tmp_path)
        _a_run(root)
        let_go = _held_by_probe(root)
        pauses: list[float] = []
        monkeypatch.setattr(ap, "_cancel_pause", lambda s: pauses.append(s) or let_go())
        cancel = _common(root) / ap.AUTOPILOT_CANCEL
        code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
        assert code == 0 and out["state"] == "ended", out
        assert out["reason"] == "cancelled by autopilot --cancel", out
        assert pauses and ap.read_state(root)["ended"]["reason"].startswith("cancelled")
        assert not cancel.exists()


    def test_a_cancel_beside_a_running_loop_is_left_for_it(
        tmp_path, capsys, monkeypatch, no_env
    ) -> None:
        """786: while a loop holds the lock throughout, `--cancel` tries again for at most
        `CANCEL_WAIT` seconds, then answers `cancelling` and leaves the file for the loop, the run's
        state untouched."""
        root = _repo(tmp_path)
        _a_run(root)
        monkeypatch.setattr(ap, "CANCEL_WAIT", 0.3)
        pauses: list[float] = []
        monkeypatch.setattr(ap, "_cancel_pause", pauses.append)
        before = ap.state_path(root).read_bytes()
        with ap.autopilot_lock(root) as held:
            assert held
            code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
        assert code == 0 and out == {"state": "cancelling", "after": "the steps in flight"}, out
        assert pauses and sum(pauses) <= 0.3 + 1e-9, pauses
        assert (_common(root) / ap.AUTOPILOT_CANCEL).is_file()
        assert ap.state_path(root).read_bytes() == before


    def test_a_cancel_finding_the_run_ended_meanwhile_says_so(
        tmp_path, capsys, monkeypatch, no_env
    ) -> None:
        """786: a loop that ends the run while `--cancel` tries the lock again: the cancel removes its
        file and says the run had ended, with its reason, ending nothing twice."""
        root = _repo(tmp_path)
        state = _a_run(root)
        let_go = _held_by_probe(root)
        cancel = _common(root) / ap.AUTOPILOT_CANCEL

        def loop_ends(seconds: float) -> None:
            ap.end_run(root, ap.state_copy(state))
            cancel.write_text("cancel\n", encoding="utf-8")  # as a cancel the loop never read
            let_go()

        monkeypatch.setattr(ap, "_cancel_pause", loop_ends)
        code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
        ended = ap.read_state(root)["ended"]
        assert code == 0 and out["state"] == "ended" and out["id"] == state["id"], out
        assert out["reason"] == ended["reason"] and "had ended" in out["said"], out
        assert not ended["reason"].startswith("cancelled"), "the loop's end is kept"
        assert not cancel.exists()


    def test_resume_and_run_end_a_run_whose_cancel_waits(tmp_path, capsys, monkeypatch, no_env) -> None:
        """786: a cancel file waiting for a run with no end: `--resume` and `--run` end it cancelled
        under the lock, even while a step the stopped loop started still works, and start no loop."""
        root = _change(tmp_path)
        mine = {"name": NAME, "place": "building", "worktree": str(root)}
        cancel = _common(root) / ap.AUTOPILOT_CANCEL
        started = Started(monkeypatch)
        loops: list[Path] = []
        monkeypatch.setattr(ap, "run_loop", lambda main: loops.append(main) or factory.emit({}))
        for mode in ("resume", "run"):
            _a_run(root, changes={NAME: mine})
            cancel.write_text("cancel\n", encoding="utf-8")
            with factory._busy(root, "008"):
                code, out = _run(capsys, ap.cmd_autopilot, root, mode)
            assert code == 0 and out["state"] == "ended", (mode, out)
            assert out["reason"] == "cancelled by autopilot --cancel", (mode, out)
            assert ap.read_state(root)["ended"]["reason"].startswith("cancelled"), mode
            assert not cancel.exists(), mode
        assert not loops and not started.calls


    @pytest.mark.parametrize("mode", ["resume", "run"])
    def test_resume_and_run_read_the_state_again_under_the_lock(
        tmp_path, capsys, monkeypatch, no_env, mode
    ) -> None:
        """786: a loop that ends the run between the first read and the lock: `--resume` says `ended`,
        never `resumed`, and `--run` refuses the ended run; neither starts a loop."""
        root = _repo(tmp_path)
        state = _a_run(root)
        started = Started(monkeypatch)
        loops: list[Path] = []
        monkeypatch.setattr(ap, "run_loop", lambda main: loops.append(main) or factory.emit({}))
        real = ap.autopilot_lock

        def ended_first(where):
            ap.end_run(root, ap.state_copy(state))
            return real(where)

        monkeypatch.setattr(ap, "autopilot_lock", ended_first)
        code, out = _run(capsys, ap.cmd_autopilot, root, mode)
        if mode == "resume":
            assert code == 0 and out["state"] == "ended" and out["id"] == state["id"], out
        else:
            assert code == 1 and out["refusals"] == [ap.ENDED_RUN], out
        assert not loops and not started.calls


    def test_a_start_that_fails_is_said_in_the_loop_log(tmp_path, capsys, monkeypatch, no_env) -> None:
        """786: a loop that couldn't be started is said in `loop.log`, after the resume's line, with
        the error, as well as in the refusal."""
        root = _repo(tmp_path)
        state = _a_run(root)
        Started(monkeypatch, fail=OSError("no such interpreter"))
        code, out = _resume(root, capsys)
        assert code == 1 and "no such interpreter" in out["refusals"][0], out
        lines = (ap.run_path(root, state) / "loop.log").read_text(encoding="utf-8").splitlines()
        assert lines[-1].endswith("resumed by autopilot --resume") is False, lines
        assert re.fullmatch(r"- \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ .+: no such interpreter", lines[-1])
        assert ap.START_FAILED.split("{")[0] in lines[-1], lines


    def test_windows_breaks_away_from_the_job_or_says_it_may_not(
        tmp_path, capsys, monkeypatch, no_env
    ) -> None:
        """786: on Windows the loop is started with `CREATE_BREAKAWAY_FROM_JOB`; a start refused with
        it is tried once more without it, and `resumed`'s line adds that the loop may end with the
        task. Allowed, the line is as before."""
        root = _repo(tmp_path)
        state = _a_run(root)
        monkeypatch.setattr(ap.os, "name", "nt")
        for flag, value in (("DETACHED_PROCESS", 0x8), ("CREATE_NEW_PROCESS_GROUP", 0x200),
                            ("CREATE_BREAKAWAY_FROM_JOB", 0x01000000)):  # fmt: skip
            monkeypatch.setattr(ap.subprocess, flag, value, raising=False)
        tries: list[int] = []

        def popen(argv, *args, refuse: bool, **kwargs):
            tries.append(kwargs["creationflags"])
            if refuse and kwargs["creationflags"] & 0x01000000:
                raise PermissionError(5, "Access is denied")
            return object()

        for refuse in (False, True):
            tries.clear()
            monkeypatch.setattr(ap.subprocess, "Popen", lambda *a, r=refuse, **k: popen(*a, refuse=r, **k))
            code, out = _resume(root, capsys)
            assert code == 0 and out["state"] == "resumed", out
            if refuse:
                assert tries == [0x8 | 0x200 | 0x01000000, 0x8 | 0x200], tries
                assert out["said"].startswith(RESUMED_ := ap.RESUMED.format(id=state["id"], log=out["log"]))
                assert ap.MAY_END_WITH_TASK in out["said"] and out["said"] != RESUMED_, out
            else:
                assert tries == [0x8 | 0x200 | 0x01000000], tries
                assert out["said"] == ap.RESUMED.format(id=state["id"], log=out["log"]), out


    @pytest.mark.portable
    def test_the_detached_start_runs_a_real_child(tmp_path) -> None:
        """786: `_start_detached()` starts a real process with this platform's flags, the Windows
        fallback included where the job refuses a breakaway, and hands it back unwaited."""
        out = tmp_path / "out.log"
        with out.open("ab") as f:
            proc, alone = ap._start_detached(
                [sys.executable, "-c", "print('child ran')"], tmp_path, f, dict(os.environ)
            )
        assert proc.wait(60) == 0
        assert "child ran" in out.read_text(encoding="utf-8")
        assert alone is True or os.name == "nt", "only Windows can be refused its breakaway"
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "momentary or running_loop_is_left or ended_meanwhile or cancel_waits or again_under_the_lock or fails_is_said or breaks_away or real_child or detach_flags" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
            out = tmp_path / "out.log"
            with out.open("ab") as f:
    >           proc, alone = ap._start_detached(
                              ^^^^^^^^^^^^^^^^^^
                    [sys.executable, "-c", "print('child ran')"], tmp_path, f, dict(os.environ)
                )
    E           AttributeError: module 'factory_autopilot' has no attribute '_start_detached'

    tests/test_autopilot.py:5404: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_a_cancel_beside_a_momentary_holder_ends_the_run
    FAILED tests/test_autopilot.py::test_a_cancel_beside_a_running_loop_is_left_for_it
    FAILED tests/test_autopilot.py::test_a_cancel_finding_the_run_ended_meanwhile_says_so
    FAILED tests/test_autopilot.py::test_resume_and_run_end_a_run_whose_cancel_waits
    FAILED tests/test_autopilot.py::test_resume_and_run_read_the_state_again_under_the_lock[resume]
    FAILED tests/test_autopilot.py::test_resume_and_run_read_the_state_again_under_the_lock[run]
    FAILED tests/test_autopilot.py::test_a_start_that_fails_is_said_in_the_loop_log
    FAILED tests/test_autopilot.py::test_windows_breaks_away_from_the_job_or_says_it_may_not
    FAILED tests/test_autopilot.py::test_the_detached_start_runs_a_real_child - A...
    9 failed, 1 passed, 224 deselected in 5.04s

### Call 10

Command:
    sed -n 66,100p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        "Then report the `said` line of its output, word for word, and stop."
    )


    # The base branch's `[autopilot]` (R28), fixed in the state at `--begin`: off until a host turns
    # it on; at most `parallel` changes take a step at once; a batch waits up to `wait` minutes for a
    # change nearly ready; `debt` and `risk` are the budgets' limits. `guards` unset is the policy and
    # review docs, `[review] irreversible` and `[review] sensitive`.
    CONFIG = {"enabled": False, "parallel": 3, "wait": 30, "debt": 40, "risk": 30, "guards": None}


    # Review debt's weight for each kind of call autopilot makes (R24): `[autopilot.debt_weights]`.
    # Not `[autopilot.debt]`, which TOML can't hold beside the limit `[autopilot] debt`. `look` stays
    # readable, but no call of autopilot's carries it since 465 R12: it never answers a look.
    DEBT_WEIGHTS = {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}


    # Change risk's weight for each signal kind (R26), every other kind 1, and the factors a landing
    # is multiplied by when its close pushed and when its train held more than one change:
    # `[autopilot.risk_weights]`. `impact` weighs 3 only for a breaking impact.

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)

    rep('''RESUME_LINE = "- {stamp} resumed by autopilot --resume\\n"
    ''', '''RESUME_LINE = "- {stamp} resumed by autopilot --resume\\n"
    # `loop.log`'s line for a loop that never started, after `RESUME_LINE` (786).
    START_FAILED = "- {stamp} the loop wasn't started: {error}\\n"
    # Added to `RESUMED` where Windows refused the loop its breakaway from the job it was started in
    # (786): whatever ends that job may end the loop with it.
    MAY_END_WITH_TASK = "; it couldn't leave the job of the task that started it, so may end with it"
    ''')

    rep('''AUTOPILOT_CANCEL = "sdlc-factory-autopilot.cancel"
    ''', '''AUTOPILOT_CANCEL = "sdlc-factory-autopilot.cancel"


    # How long `--cancel` tries the run lock again after writing the file (786), in slices: a holder
    # gone within it was a probe, so the cancel ends the run itself; one still there is the loop.
    CANCEL_WAIT = 2.0
    CANCEL_SLICE = 0.1
    # `--cancel`'s line for a run a loop ended while it tried the lock again (786).
    CANCEL_ENDED = "nothing cancelled: run {id} had ended ({reason})"
    ''')

    rep('''def resume(main: Path) -> int:''', '''def _start_detached(
        argv: list[str], cwd: Path, out: object, env: dict[str, str]
    ) -> tuple[subprocess.Popen, bool]:
        """`argv` started with `_detached()`'s arguments, never waited on, and whether it left its
        parent's job: on Windows a start the job refuses `CREATE_BREAKAWAY_FROM_JOB` is tried once
        more without it (786), and False says so. `OSError` when it can't start."""
        kwargs = _detached()
        start = {"cwd": cwd, "stdin": subprocess.DEVNULL, "stdout": out, "stderr": subprocess.STDOUT,
                 "env": env}  # fmt: skip
        try:
            return subprocess.Popen(argv, **start, **kwargs), True
        except OSError:
            away = _BREAKAWAY()
            if "creationflags" not in kwargs or not kwargs["creationflags"] & away:
                raise
        kwargs["creationflags"] &= ~away
        return subprocess.Popen(argv, **start, **kwargs), False


    def resume(main: Path) -> int:''')

    rep('''    if os.name == "nt":
            flags = getattr(subprocess, "DETACHED_PROCESS", 0x8)
            return {"creationflags": flags | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)}
        return {"start_new_session": True}
    ''', '''    if os.name == "nt":
            flags = getattr(subprocess, "DETACHED_PROCESS", 0x8)
            flags |= getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)
            return {"creationflags": flags | _BREAKAWAY()}
        return {"start_new_session": True}


    def _BREAKAWAY() -> int:  # noqa: N802
        """Windows' `CREATE_BREAKAWAY_FROM_JOB`: the loop left out of the job its parent runs in,
        where the job allows it (786)."""
        return getattr(subprocess, "CREATE_BREAKAWAY_FROM_JOB", 0x01000000)
    ''')
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()
    s = s.replace("_BREAKAWAY()", "_breakaway()").replace("def _breakaway() -> int:  # noqa: N802", "def _breakaway() -> int:")
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)

    rep('''def start_loop(main: Path, state: dict) -> Path:
        """`factory.py autopilot --run`, started in the main checkout as a process of its own and
        never waited on, its output appended to the run's `loop.log` after one stamped line (R5,
        R6), and its environment without either loop's marker: it takes the run lock itself, and so
        runs `still_working()` again under it. The log's path; `OSError` when it can't start."""
        log = run_dir(main, state) / "loop.log"
        with log.open("a", encoding="utf-8", newline="\\n") as f:
            f.write(RESUME_LINE.format(stamp=_stamp()))
        env = {
            k: v
            for k, v in os.environ.items()
            if k not in (factory.AUTOPILOT_RUN_ENV, factory.train.TRAIN_RUN_ENV)
        }
        factory._git_forget()
        with log.open("ab") as out:
            subprocess.Popen(
                [sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", "--run"], cwd=main,
                stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, env=env,
                **_detached(),
            )  # fmt: skip
        factory._git_forget()
        return log
    ''', '''def start_loop(main: Path, state: dict) -> tuple[Path, bool]:
        """`factory.py autopilot --run`, started in the main checkout as a process of its own and
        never waited on (`_start_detached()`), its output appended to the run's `loop.log` after one
        stamped line (R5, R6), and its environment without either loop's marker: it takes the run
        lock itself, and so runs `still_working()` again under it. The log's path and whether the
        loop left its parent's job; `OSError` when it can't start, after a line in the log saying so
        (786)."""
        log = run_dir(main, state) / "loop.log"
        with log.open("a", encoding="utf-8", newline="\\n") as f:
            f.write(RESUME_LINE.format(stamp=_stamp()))
        env = {
            k: v
            for k, v in os.environ.items()
            if k not in (factory.AUTOPILOT_RUN_ENV, factory.train.TRAIN_RUN_ENV)
        }
        factory._git_forget()
        argv = [sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", "--run"]
        try:
            with log.open("ab") as out:
                _, alone = _start_detached(argv, main, out, env)
        except OSError as e:
            with log.open("a", encoding="utf-8", newline="\\n") as f:
                f.write(START_FAILED.format(stamp=_stamp(), error=e))
            raise
        finally:
            factory._git_forget()
        return log, alone
    ''')

    rep('''    if (state := read_state(main)) is None:
            return factory.emit({"state": "none", "said": RESUME_NONE})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"state": "running", "said": RESUME_RUNNING})
            if ended := state.get("ended"):
                said = RESUME_ENDED.format(id=state["id"], reason=ended.get("reason"))
                return factory.emit({"state": "ended", "id": state["id"], "said": said})
            if names := still_working(main, state):
                said = RESUME_WORKING.format(still=STILL_WORKING, names=", ".join(names))
                return factory.emit({"state": "working", "working": names, "said": said})
        try:
            log = start_loop(main, state).relative_to(main).as_posix()
        except OSError as e:
            return factory.emit({"refusals": [f"{RESUME_FAILED}: {e}"]}, 1)
        return factory.emit({"state": "resumed", "id": state["id"], "log": log,
                             "said": RESUMED.format(id=state["id"], log=log)})  # fmt: skip
    ''', '''    if read_state(main) is None:
            return factory.emit({"state": "none", "said": RESUME_NONE})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"state": "running", "said": RESUME_RUNNING})
            state = read_state(main)  # again, under the lock: a loop may have ended it since (786)
            if state is None:
                return factory.emit({"state": "none", "said": RESUME_NONE})
            if ended := state.get("ended"):
                said = RESUME_ENDED.format(id=state["id"], reason=ended.get("reason"))
                return factory.emit({"state": "ended", "id": state["id"], "said": said})
            if cancelled(main):
                return end_stopped(main, state)
            if names := still_working(main, state):
                said = RESUME_WORKING.format(still=STILL_WORKING, names=", ".join(names))
                return factory.emit({"state": "working", "working": names, "said": said})
        try:
            path, alone = start_loop(main, state)
        except OSError as e:
            return factory.emit({"refusals": [f"{RESUME_FAILED}: {e}"]}, 1)
        log = path.relative_to(main).as_posix()
        said = RESUMED.format(id=state["id"], log=log) + ("" if alone else MAY_END_WITH_TASK)
        return factory.emit({"state": "resumed", "id": state["id"], "log": log, "said": said})
    ''')

    rep('''        (where / AUTOPILOT_CANCEL).write_text("cancel\\n", encoding="utf-8", newline="\\n")
            return factory.emit({"state": "cancelling", "after": "the steps in flight"})
    ''', '''        # Written before the lock is tried again, so a holder that lets go meanwhile, a probe or
            # a loop ending, can't leave it unread by a run no loop holds (786).
            (where / AUTOPILOT_CANCEL).write_text("cancel\\n", encoding="utf-8", newline="\\n")
            return cancel_after_probe(main, where)
    ''')

    rep('''    with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"refusals": [UNDER_WAY]}, 1)
            if state is None:
                return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
            if state.get("ended"):
                # An ended run, a cancelled one included, is never run again (729 D5): its bounds were
                # approved for it alone, and a train it left is the person's, never its own to land.
                return factory.emit({"refusals": [ENDED_RUN]}, 1)
            if names := still_working(main, state):''', '''    with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"refusals": [UNDER_WAY]}, 1)
            state = read_state(main)  # again, under the lock: a loop may have ended it since (786)
            if state is None:
                return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
            if state.get("ended"):
                # An ended run, a cancelled one included, is never run again (729 D5): its bounds were
                # approved for it alone, and a train it left is the person's, never its own to land.
                return factory.emit({"refusals": [ENDED_RUN]}, 1)
            if cancelled(main):
                return end_stopped(main, state)
            if names := still_working(main, state):''')

    rep('''def end_stopped(main: Path, state: dict) -> int:''', '''def _cancel_pause(seconds: float) -> None:
        """`--cancel`'s one sleep between its tries of the lock: the tests stand in for it."""
        time.sleep(max(0.0, seconds))


    def cancel_after_probe(main: Path, where: Path) -> int:
        """`--cancel` once it found the lock taken and wrote the file (786): the lock tried again
        every `CANCEL_SLICE` seconds for at most `CANCEL_WAIT`. Taken, no loop holds the run: it is
        ended through `end_stopped()`, or, ended meanwhile, the file is removed and that said. Never
        taken, a loop holds it and reads the file between steps: `cancelling`."""
        waited = 0.0
        while waited < CANCEL_WAIT:
            pause = min(CANCEL_SLICE, CANCEL_WAIT - waited)
            _cancel_pause(pause)
            waited += pause
            with autopilot_lock(main) as held:
                if not held:
                    continue
                state = read_state(main)
                if state is not None and not state.get("ended"):
                    return end_stopped(main, state)
                (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
                if state is None:
                    return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
                reason = state["ended"].get("reason")
                return factory.emit({"state": "ended", "id": state["id"], "reason": reason,
                                     "said": CANCEL_ENDED.format(id=state["id"], reason=reason)})  # fmt: skip
        return factory.emit({"state": "cancelling", "after": "the steps in flight"})


    def end_stopped(main: Path, state: dict) -> int:''')
    p.write_text(s)
    EOF
    grep -n 'state = read_state(main)$' plugins/factory/scripts/autopilot.py | tail -3; sed -n '/if mode == "resume":/,/^    if mode == "summary"/p' plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    2237:            state = read_state(main)
    2718:    state = read_state(main)
    2783:    state = read_state(main)
        if mode == "resume":
            return resume(main)
        if mode == "cancel":
            where = factory._slot_dir(main)
            with autopilot_lock(main) as held:
                state = read_state(main) if held and where is not None else None
                if state is not None and not state.get("ended"):
                    return end_stopped(main, state)
                if held or where is None:
                    return factory.emit({"refusals": ["no autopilot --run is under way"]}, 1)
            # Written before the lock is tried again, so a holder that lets go meanwhile, a probe or
            # a loop ending, can't leave it unread by a run no loop holds (786).
            (where / AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
            return cancel_after_probe(main, where)
        state = read_state(main)
        if mode == "summary":

### Call 13

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "cancel or resume or detach or fails_is_said or breaks_away or real_child or still_works or again_under" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
                                                                              ^^^^^^^^^^^^^^^^^^^^^^^^
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    argv = ['git', '-C', '<tmp>/pytest-of-<user>/pytest-7337/test_windows_breaks_away_from_0/main', 'worktree', 'list', '--porcelain']
    refuse = False, args = ()
    kwargs = {'stdout': -1, 'stderr': -3, 'encoding': 'utf-8', 'env': {'AI_AGENT': 'claude-code_2-1-352_agent', 'BASH_DEFAULT_TIMEOUT_MS': '420000', 'BASH_MAX_TIMEOUT_MS': '900000', 'CLAUDECODE': '1', ...}}

        def popen(argv, *args, refuse: bool, **kwargs):
    >       tries.append(kwargs["creationflags"])
                         ^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'creationflags'

    <path-to-clone>/.claude/worktrees/786-autopilot-cancel-and-resume-say-what-happened/tests/test_autopilot.py:5379: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_the_detach_flags_by_platform - Assertion...
    FAILED tests/test_autopilot.py::test_a_cancel_finding_the_run_ended_meanwhile_says_so
    FAILED tests/test_autopilot.py::test_resume_and_run_read_the_state_again_under_the_lock[resume]
    FAILED tests/test_autopilot.py::test_resume_and_run_read_the_state_again_under_the_lock[run]
    FAILED tests/test_autopilot.py::test_windows_breaks_away_from_the_job_or_says_it_may_not
    5 failed, 26 passed, 203 deselected in 4.67s

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old = '''    tries: list[int] = []

        def popen(argv, *args, refuse: bool, **kwargs):
            tries.append(kwargs["creationflags"])
    '''
    new = '''    tries: list[int] = []
        real = subprocess.Popen

        def popen(argv, *args, refuse: bool, **kwargs):
            if list(argv)[2:] != ["autopilot", "--run"]:
                return real(argv, *args, **kwargs)
            tries.append(kwargs["creationflags"])
    '''
    assert old in s; s = s.replace(old, new)
    old = '''    monkeypatch.setattr(ap.subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200, raising=False)
        assert ap._detached() == {"creationflags": 0x8 | 0x200}
    '''
    new = '''    monkeypatch.setattr(ap.subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200, raising=False)
        monkeypatch.setattr(ap.subprocess, "CREATE_BREAKAWAY_FROM_JOB", 0x01000000, raising=False)
        assert ap._detached() == {"creationflags": 0x8 | 0x200 | 0x01000000}
    '''
    assert old in s; s = s.replace(old, new)
    s = s.replace('''def test_the_detach_flags_by_platform(monkeypatch) -> None:
        """R5: a new session on POSIX; on Windows, off the parent's console in a group of its own,
        each constant read with `getattr`."""''', '''def test_the_detach_flags_by_platform(monkeypatch) -> None:
        """R5: a new session on POSIX; on Windows, off the parent's console in a group of its own and
        out of its parent's job (786), each constant read with `getattr`."""''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "ended_meanwhile or again_under or breaks_away or detach_flags" 2>&1 | grep -E "^E |Error|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    >           raise JSONDecodeError("Extra data", s, end)
    E           json.decoder.JSONDecodeError: Extra data: line 32 column 1 (char 576)
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/json/decoder.py:341: JSONDecodeError
    >           raise JSONDecodeError("Extra data", s, end)
    E           json.decoder.JSONDecodeError: Extra data: line 32 column 1 (char 576)
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/json/decoder.py:341: JSONDecodeError
    >           raise JSONDecodeError("Extra data", s, end)
    E           json.decoder.JSONDecodeError: Extra data: line 32 column 1 (char 576)
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/json/decoder.py:341: JSONDecodeError
                    raise PermissionError(5, "Access is denied")
    E           ModuleNotFoundError: No module named 'msvcrt'
    <path-to-clone>/.claude/worktrees/786-autopilot-cancel-and-resume-say-what-happened/plugins/factory/scripts/factory.py:7572: ModuleNotFoundError
    4 failed, 1 passed, 229 deselected in 0.93s

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    rep('''    def loop_ends(seconds: float) -> None:
            ap.end_run(root, ap.state_copy(state))
    ''', '''    def loop_ends(seconds: float) -> None:
            ap.end_run(root, ap.state_copy(state))
            capsys.readouterr()  # the loop's own answer, not the cancel's
    ''')
    rep('''    def ended_first(where):
            ap.end_run(root, ap.state_copy(state))
            return real(where)
    ''', '''    def ended_first(where):
            ap.end_run(root, ap.state_copy(state))
            capsys.readouterr()  # the loop's own answer
            return real(where)
    ''')
    rep('''    task. Allowed, the line is as before."""
        root = _repo(tmp_path)
        state = _a_run(root)
        monkeypatch.setattr(ap.os, "name", "nt")
        for flag, value in (("DETACHED_PROCESS", 0x8), ("CREATE_NEW_PROCESS_GROUP", 0x200),
                            ("CREATE_BREAKAWAY_FROM_JOB", 0x01000000)):  # fmt: skip
            monkeypatch.setattr(ap.subprocess, flag, value, raising=False)
    ''', '''    task. Allowed, the line is as before. Windows' own flags are `_detached()`'s, stood in here:
        the run lock under `os.name` "nt" would want `msvcrt`."""
        root = _repo(tmp_path)
        state = _a_run(root)
        monkeypatch.setattr(ap.subprocess, "CREATE_BREAKAWAY_FROM_JOB", 0x01000000, raising=False)
        monkeypatch.setattr(ap, "_detached", lambda: {"creationflags": 0x8 | 0x200 | 0x01000000})
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "ended_meanwhile or again_under or breaks_away or detach_flags" 2>&1 | grep -E "^E |Error|passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    5 passed, 229 deselected in 0.65s

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old='''    assert lines[-1].endswith("resumed by autopilot --resume") is False, lines
        assert re.fullmatch'''
    new='''    assert lines[-2].endswith(" resumed by autopilot --resume"), lines
        assert re.fullmatch'''
    assert old in s; p.write_text(s.replace(old,new))
    EOF
    uv run --group dev ruff format tests/test_autopilot.py plugins/factory/scripts/autopilot.py; uv run --group dev ruff check tests/test_autopilot.py plugins/factory/scripts/autopilot.py; uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_autopilot.py tests/test_modules.py tests/test_windows.py 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    1 file reformatted, 1 file left unchanged
    E501 Line too long (106 > 100)
        --> plugins/factory/scripts/autopilot.py:2245:101
         |
    2243 |             reason = state["ended"].get("reason")
    2244 |             return factory.emit({"state": "ended", "id": state["id"], "reason": reason,
    2245 |                                  "said": CANCEL_ENDED.format(id=state["id"], reason=reason)})  # fmt: skip
         |                                                                                                     ^^^^^^
    2246 |     return factory.emit({"state": "cancelling", "after": "the steps in flight"})
         |

    Found 1 error.
    >       assert not wrong, f"these start a child without child_env(): {wrong}"
    E       AssertionError: these start a child without child_env(): ['autopilot.py:2339 in _start_detached', 'autopilot.py:2333 in _start_detached']
    E       assert not ['autopilot.py:2339 in _start_detached', 'autopilot.py:2333 in _start_detached']

    tests/test_modules.py:1843: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_every_host_command_gets_child_env - Assert...
    1 failed, 931 passed in 64.78s (0:01:04)

### Call 17

Command:
    sed -n 1755,1845p tests/test_modules.py
Exit: 0
Output:
    def test_every_host_command_gets_child_env() -> None:
        """293 R9, R10: every child the factory starts is git's, one of `OWN_ENV`'s, or given
        `child_env()`; and each host command and `claude` takes `child_env()`, so a fifth host
        command added without it fails here. The check, the build and `claude` pass it the share, one
        argument; the setup and the UI commands pass none, so they are never given an
        `SDLC_CPUS` of the script's."""
        wrong, given, shares = [], set(), {}
        for path in FACTORY_SCRIPTS:
            for function, call in _children(path):
                env = _given_child_env(call)
                if env is not None:
                    given.add(function)
                    shares.setdefault(function, []).append(len(env.args) + len(env.keywords))
                elif not _git_call(call) and function not in OWN_ENV:
                    wrong.append(f"{path.name}:{call.lineno} in {function}")
        assert not wrong, f"these start a child without child_env(): {wrong}"
        assert given >= HOST_CHILDREN, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
        shared = sorted(f for f in SHARED_CHILDREN if set(shares[f]) != {1})

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    old='''# `process_list` runs `ps` (468), and `start_loop` starts autopilot's loop, with no marker (755).
    OWN_ENV = {
        "memory_pressure", "memory_figures", "process_list", "_stop", "_sdlc", "run_step", "_run_one",
        "_run_group", "_kill_group", "start_loop",
    }  # fmt: skip'''
    new='''# `process_list` runs `ps` (468), and `start_loop` starts autopilot's loop, with no marker (755),
    # through `_start_detached` (786).
    OWN_ENV = {
        "memory_pressure", "memory_figures", "process_list", "_stop", "_sdlc", "run_step", "_run_one",
        "_run_group", "_kill_group", "start_loop", "_start_detached",
    }  # fmt: skip'''
    assert old in s; p.write_text(s.replace(old,new))
    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()
    old='''            reason = state["ended"].get("reason")
                return factory.emit({"state": "ended", "id": state["id"], "reason": reason,
                                     "said": CANCEL_ENDED.format(id=state["id"], reason=reason)})  # fmt: skip'''
    new='''            reason = state["ended"].get("reason")
                said = CANCEL_ENDED.format(id=state["id"], reason=reason)
                return factory.emit({"state": "ended", "id": state["id"], "reason": reason,
                                     "said": said})  # fmt: skip'''
    assert old in s; p.write_text(s.replace(old,new))
    EOF
    uv run --group dev ruff check tests/ plugins/factory/scripts/autopilot.py && uv run --group dev ruff format --check tests plugins; uv run --group dev pytest -q tests/test_modules.py -k child_env 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    314 files already formatted
    .                                                                        [100%]
    1 passed, 243 deselected in 1.15s
    [This command modified 2 files you've previously read: plugins/factory/scripts/autopilot.py, tests/test_modules.py. Call Read before editing.]

### Call 19

Command:
    grep -n -i "cancel\|resume\|permission\|allow rule" plugins/factory/skills/autopilot/SKILL.md | head -40; echo ---; grep -n -i "\-\-cancel\|\-\-resume\|resumed\|cancelling" plugins/factory/README.md docs/FEATURES.md docs/REFERENCE.md | head -40
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1409:It resumes once a round, recorded in `runs/failed-builds`: if the resumed session fails too, the
    plugins/factory/README.md:1451:begun one, through `autopilot --resume` (755): a Claude Desktop scheduled task, set from the lines
    plugins/factory/README.md:1504:the base branch's `[effort]` (below), fixed when the session starts: a resumed session keeps the
    plugins/factory/README.md:1522:Fable; a resumed builder never switches. Only the builder runs on Fable by your word; a role the
    plugins/factory/README.md:1673:                                and <session> <round> resumed once the next build resumed it,
    plugins/factory/README.md:1825:subscription it shows where the spend went, not a bill. A resumed builder's session reports its
    plugins/factory/README.md:2024:**Resuming after a crash** (755). `autopilot --resume` is safe to call at any time, as often as you
    plugins/factory/README.md:2027:holds the lock), `working` (the changes a step of the stopped loop still works on), or `resumed`.
    plugins/factory/README.md:2028:On `resumed` it starts `--run` as a process of its own, detached from whatever called it, and
    plugins/factory/README.md:2030:line a resume. It never writes the run's state, so the resumed loop keeps the goal, cap, hours,
    plugins/factory/README.md:2031:budgets and guards the yes approved, and `--begin` alone starts a run. Neither `--resume` nor
    plugins/factory/README.md:2036:shows it after the loop starts. No skill or allow rule of the plugin's grants `--resume`: letting
    plugins/factory/README.md:2039:Each pass of the loop reads the off switch (`autopilot --cancel` writes
    plugins/factory/README.md:2173:hours spent while a train runs, or a cancel, sends `train --cancel` once: the train stops after its
    plugins/factory/README.md:2177:`--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    plugins/factory/README.md:2272:loop that takes each step, under the run lock, and `--cancel`; the marshal's rulings on it,
    plugins/factory/README.md:2323:round's session is never stopped this way: a landing's loop has `train --cancel`.
    docs/FEATURES.md:128:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans
    docs/REFERENCE.md:2126:(`sdlc-factory-train-run.lock`), and `train --cancel` stops it after the step in flight. While
    docs/REFERENCE.md:3236:the change in its session's running total, so a resumed builder counts once. Each row lands in one

### Call 20

Command:
    sed -n 80,96p plugins/factory/skills/autopilot/SKILL.md; echo ----; sed -n 215,228p plugins/factory/skills/autopilot/SKILL.md; echo ---; sed -n 2020,2045p plugins/factory/README.md; sed -n 2172,2182p plugins/factory/README.md
Exit: 0
Output:
    the task run it unasked is your setting to make.

    Each pass of the loop reads the off switch (`autopilot --cancel` writes
    `sdlc-factory-autopilot.cancel`, read between steps and as a loop starts, so a cancel sent while a
    resume is starting still ends the run; `--begin` removes one left from before), the clock, the dollars spent and both
    budgets, and while a train runs it wakes at least every `PARK_SLICE` seconds to read them; takes one step for each change in flight, at most `parallel` at once, each as a
    subprocess of `factory.py`: `verdicts`' next step, through the same commands the build skill runs
    (`AUTOPILOT_STEPS`), a change waiting at `stage: plan` until every change it `depends_on` has its
    `Close` commit, a Tier 2's spec drafted and copied (`write-spec --by autopilot`); asks the planner
    included, so a change whose folder its close removed still counts. A budget, the dollars or the
    hours spent while a train runs, or a cancel, sends `train --cancel` once: the train stops after its
    step in flight, its unlanded changes put back at `stage: test` and held naming the budget, and the
    run never runs it again; where a change in it is already proposed, it is left under way instead,
    never `train --stop`. A budget's stop is no cancel, so builds in flight still reach `stage: test`.
    `--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    with its summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
    ways on; `--begin` then works. `--begin` keeps a digest of every file of the code the
    run runs, wherever the plugin is read from, and the loop ends the run, starting nothing more, once
    one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    The run ends then, or when no candidate is left, or on a

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/autopilot/SKILL.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    rep('''summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the ways on;
    it starts, stops and lands nothing itself:''', '''summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the ways on;
    it starts, stops and lands nothing itself. Offer both ways on for a stopped run: `--cancel`, or
    carrying it on with `--resume`, which the person's own scheduled task runs, or they do in a
    terminal, never this session:''')
    rep('''and permission to run that one command, granted by the task's permission mode or an allow rule of
    their own, since the plugin proposes none.''', '''and permission to run that one command, the plugin proposing none: recommend an allow rule of
    their own naming `resume.command` exactly, as `Bash(<resume.command>)`, over a broad permission
    mode for the task, which lets it run anything.''')
    p.write_text(s)

    p = Path("plugins/factory/README.md")
    s = p.read_text()
    rep('''budgets and guards the yes approved, and `--begin` alone starts a run. Neither `--resume` nor
    `--run` starts a loop while another process holds a live busy lock on a change of the run that is
    neither landed nor held: an orphaned builder of the dead loop is left to finish, and a later tick
    carries on.''', '''budgets and guards the yes approved, and `--begin` alone starts a run. Each reads the state again
    under the lock, so a run a loop ended meanwhile is `ended`, never `resumed` (786). Neither
    `--resume` nor `--run` starts a loop while another process holds a live busy lock on a change of
    the run that is neither landed nor held: an orphaned builder of the dead loop is left to finish,
    and a later tick carries on. A cancel file waiting for the run ends it as cancelled first, the
    busy lock or not. A start that fails is said in `loop.log` too. On Windows the loop is started out
    of its parent's job (`CREATE_BREAKAWAY_FROM_JOB`) where the job allows it; where it doesn't, it is
    started without, and `said` adds that it may end with the task that started it.''')
    rep('''`--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    with its summary,''', '''`--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    with its summary; one that finds the lock taken writes the file, then tries the lock again for up
    to `CANCEL_WAIT` seconds, so a holder that lets go meanwhile (a `--resume`'s probe) can't leave the
    cancel unread: it answers `cancelling` only while a loop still holds the run (786). It''')
    p.write_text(s)
    EOF
    sed -n '/one that finds the lock taken/,/ways on; `--begin` then works/p' plugins/factory/README.md
Exit: 0
Output:
    with its summary; one that finds the lock taken writes the file, then tries the lock again for up
    to `CANCEL_WAIT` seconds, so a holder that lets go meanwhile (a `--resume`'s probe) can't leave the
    cancel unread: it answers `cancelling` only while a loop still holds the run (786). It and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
    ways on; `--begin` then works. `--begin` keeps a digest of every file of the code the

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''still holds the run (786). It and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
    ways on;'''
    new = '''still holds the run (786). A crashed run's cancel names any train it left, with
    `/sdlc-factory:land` and `train --stop` as the ways on;'''
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    grep -n "cancel" plugins/factory/skills/autopilot/SKILL.md | sed -n 1,3p; sed -n 1,14p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    13:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --cancel)'
    69:budget runs out, or when you cancel, stops after its step in flight. Then it writes
    86:budget) and offer to stop it, which writes only the cancel file the loop reads between steps, as
    """autopilot — the factory running from seed to landing while the person is away (216).

    What lives here is `factory.py autopilot` (`cmd_autopilot()`): `--preview`, which words the one WAIT
    and writes nothing but the ignored `.sdlc/reports/` a ranking goes in (520); `--begin`, which fixes
    the run's bounds, the ranking the preview showed (`RANKING_FILE`, the supervisor's draft, taken by
    its hash and removed, 513) and the base branch's `[autopilot]` in `AUTOPILOT_STATE`, in the git
    common dir, never in a tree; `--run`, the loop, under `run_records.AUTOPILOT_RUN_LOCK`; `--cancel`,
    which writes `AUTOPILOT_CANCEL`, read between steps and as a loop starts, or ends a run no loop
    holds (`end_stopped()`, 729); `--summary`, read-only; and `--resume` (`resume()`, 755), which a
    timer may call at any time: it starts `--run` detached for a run whose loop's process ended, and
    otherwise says why not and exits 0, never while a step the stopped loop started still works
    (`still_working()`, which `--run` checks too). This repo lists the file in `[review] sensitive`
    beside `landing.py`.

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()
    old = '''which writes `AUTOPILOT_CANCEL`, read between steps and as a loop starts, or ends a run no loop
    holds (`end_stopped()`, 729); `--summary`, read-only; and `--resume` (`resume()`, 755), which a
    timer may call at any time: it starts `--run` detached for a run whose loop's process ended, and
    otherwise says why not and exits 0, never while a step the stopped loop started still works
    (`still_working()`, which `--run` checks too).'''
    new = '''which writes `AUTOPILOT_CANCEL`, read between steps and as a loop starts, or ends a run no loop
    holds (`end_stopped()`, 729), the lock tried again after the file is written
    (`cancel_after_probe()`, 786); `--summary`, read-only; and `--resume` (`resume()`, 755), which a
    timer may call at any time: it starts `--run` detached for a run whose loop's process ended, and
    otherwise says why not and exits 0, never while a step the stopped loop started still works
    (`still_working()`, which `--run` checks too). Both read the state again under the lock and end a
    run whose cancel file waits before anything else (786).'''
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    git grep -n "CANCEL_WAIT\|cancel_after_probe\|five states" -- docs plugins README.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:2025:like, which is what a timer needs. It answers in one `said` line, exit 0, with one of five states:
    plugins/factory/README.md:2183:to `CANCEL_WAIT` seconds, so a holder that lets go meanwhile (a `--resume`'s probe) can't leave the
    plugins/factory/scripts/autopilot.py:10:(`cancel_after_probe()`, 786); `--summary`, read-only; and `--resume` (`resume()`, 755), which a
    plugins/factory/scripts/autopilot.py:65:CANCEL_WAIT = 2.0
    plugins/factory/scripts/autopilot.py:2226:def cancel_after_probe(main: Path, where: Path) -> int:
    plugins/factory/scripts/autopilot.py:2228:    every `CANCEL_SLICE` seconds for at most `CANCEL_WAIT`. Taken, no loop holds the run: it is
    plugins/factory/scripts/autopilot.py:2232:    while waited < CANCEL_WAIT:
    plugins/factory/scripts/autopilot.py:2233:        pause = min(CANCEL_SLICE, CANCEL_WAIT - waited)
    plugins/factory/scripts/autopilot.py:2785:        return cancel_after_probe(main, where)

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    rep('''def end_stopped(main: Path, state: dict) -> int:
        """`--cancel` on a run no loop holds, as a crashed one leaves it (729): ended as cancelled,
        through `end_run()`, which writes the summary. A train the run left is named with the two
        ways on, never touched."""
        state["cancel"] = True
        train = factory.read_train(main)
        extra = None
        if train is not None:''', '''def end_stopped(main: Path, state: dict, said: str | None = None) -> int:
        """`--cancel` on a run no loop holds, as a crashed one leaves it (729): ended as cancelled,
        through `end_run()`, which writes the summary, its answer carrying `said` when given. A train
        the run left is named with the two ways on, never touched."""
        state["cancel"] = True
        train = factory.read_train(main)
        extra = {"said": said} if said else None
        if train is not None:''')
    rep('''        extra = {"train": {''', '''        extra = {**(extra or {}), "train": {''')
    rep('''        if cancelled(main):
                return end_stopped(main, state)
            if names := still_working(main, state):
                said = RESUME_WORKING''', '''        if cancelled(main):
                said = RESUME_ENDED.format(id=state["id"], reason="cancelled by autopilot --cancel")
                return end_stopped(main, state, said)
            if names := still_working(main, state):
                said = RESUME_WORKING''')
    p.write_text(s)
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    rep('''        assert ap.read_state(root)["ended"]["reason"].startswith("cancelled"), mode
            assert not cancel.exists(), mode''', '''        assert ap.read_state(root)["ended"]["reason"].startswith("cancelled"), mode
            assert mode == "run" or "has ended (cancelled" in out["said"], out
            assert not cancel.exists(), mode''')
    p.write_text(s)
    EOF
    grep -n 'extra = {\*\*' -B2 -A3 plugins/factory/scripts/autopilot.py; uv run --group dev ruff format plugins tests >/dev/null; uv run --group dev ruff check plugins tests && uv run --group dev pytest -q tests/test_autopilot.py -k "cancel or resume or detach or fails_is_said or breaks_away or real_child or still_works or again_under" 2>&1 | tail -2
Exit: 1
Stages: 1
Output:
    2258-    extra = {"said": said} if said else None
    2259-    if train is not None:
    2260:        extra = {**(extra or {}), "train": {"order": list(train["order"]), "by": train.get("by"),
    2261-                           "ways_on": TRAIN_WAYS_ON}}  # fmt: skip
    2262-    return end_run(main, state, extra)
    2263-
    E501 Line too long (104 > 100)
      --> plugins/factory/scripts/autopilot.py:14:101
       |
    12 | otherwise says why not and exits 0, never while a step the stopped loop started still works
    13 | (`still_working()`, which `--run` checks too). Both read the state again under the lock and end a
    14 | run whose cancel file waits before anything else (786). This repo lists the file in `[review] sensitive`
       |                                                                                                     ^^^^
    15 | beside `landing.py`.
       |

    Found 1 error.

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    s = p.read_text()
    old='''run whose cancel file waits before anything else (786). This repo lists the file in `[review] sensitive`
    beside `landing.py`.'''
    new='''run whose cancel file waits before anything else (786). This repo lists the file in
    `[review] sensitive` beside `landing.py`.'''
    assert old in s
    s = s.replace(old,new)
    old='''        extra = {**(extra or {}), "train": {"order": list(train["order"]), "by": train.get("by"),
                               "ways_on": TRAIN_WAYS_ON}}  # fmt: skip'''
    new='''        extra = {**(extra or {}),
                     "train": {"order": list(train["order"]), "by": train.get("by"),
                               "ways_on": TRAIN_WAYS_ON}}  # fmt: skip'''
    assert old in s
    p.write_text(s.replace(old,new))
    EOF
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests | tail -1 && uv run --group dev pytest -q tests/test_autopilot.py -k "cancel or resume or detach or fails_is_said or breaks_away or real_child or still_works or again_under" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    314 files already formatted
    ...............................                                          [100%]
    31 passed, 203 deselected in 3.47s
    [This command modified 1 file you've previously read: plugins/factory/scripts/autopilot.py. Call Read before editing.]

### Call 26

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_cancel_beside_a_momentary_holder_ends_the_run tests/test_autopilot.py::test_a_cancel_finding_the_run_ended_meanwhile_says_so 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'cancelling', 'after': 'the steps in flight'}
    E       assert (0 == 0 and 'cancelling' == 'ended'
    E
    E         - ended
    E         + cancelling)
    E       AssertionError: {'state': 'cancelling', 'after': 'the steps in flight'}
    E       assert (0 == 0 and 'cancelling' == 'ended'
    E
    E         - ended
    E         + cancelling)

### Call 27

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_cancel_beside_a_momentary_holder_ends_the_run tests/test_autopilot.py::test_a_cancel_finding_the_run_ended_meanwhile_says_so 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert not True
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-7348/test_a_cancel_finding_the_run_0/main/.git/sdlc-factory-autopilot.cancel').exists
    1 failed, 1 passed in 0.18s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_resume_and_run_end_a_run_whose_cancel_waits 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('resume', {'state': 'working', 'working': ['008-reopen-drafts'], 'said': 'nothing resumed: a step the stopped loop started still works on 008-reopen-drafts; a later --resume carries the run on'})
    E           assert (0 == 0 and 'working' == 'ended'
    E

### Call 29

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_resume_and_run_end_a_run_whose_cancel_waits 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('run', {'refusals': ['a step the stopped loop started still works on: 008-reopen-drafts']})
    E           assert (1 == 0)
    1 failed in 0.17s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k again_under_the_lock 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'state': 'resumed', 'id': '20261231T020000Z', 'log': '.sdlc/reports/autopilot/20261231T020000Z/loop.log', 'said': 'resumed run 20261231T020000Z: its loop writes to .sdlc/reports/autopilot/20261231T020000Z/loop.l
    E           assert (0 == 0 and 'resumed' == 'ended'
    E
    E             - ended
    E             + resumed)
    E           AssertionError: {}

### Call 31

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "fails_is_said or breaks_away" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       IndexError: list index out of range
    E           AssertionError: {'refusals': ["the loop couldn't be started: [Errno 5] Access is denied"]}
    E           assert (1 == 0)
    2 failed, 232 deselected in 0.21s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "fails_is_said" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['- 2026-12-31T03:57:25Z resumed by autopilot --resume']
    E       assert (1 == 2)
    E        +  where 1 = len(['- 2026-12-31T03:57:25Z resumed by autopilot --resume'])

### Call 33

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_the_detach_flags_by_platform 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'creationflags': 520} == {'creationflags': 16777736}
    E
    E         Differing items:

### Call 34

Command:
    git diff | grep -nE "False and|held or not held|f.write\(\"\"\)" ; cat > .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
    > limit and leaves the working tree as it found it, so any command failing outside an `if` or
    > `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## Step 0 names --resume as the other way on for a stopped run

    Only a revert of the skill's sentence could remove it; no test reads the skill's prose.

    ```sh
    grep -qzE 'Offer[[:space:]]+both[[:space:]]+ways[[:space:]]+on[[:space:]]+for[[:space:]]+a[[:space:]]+stopped[[:space:]]+run' plugins/factory/skills/autopilot/SKILL.md
    ```

    ## The skill recommends an allow rule naming resume.command exactly

    Only a revert of the skill's sentence could remove it; no test reads the skill's prose.

    ```sh
    grep -qzE 'recommend[[:space:]]+an[[:space:]]+allow[[:space:]]+rule[[:space:]]+of[[:space:]]+their[[:space:]]+own[[:space:]]+naming[[:space:]]+`resume.command`[[:space:]]+exactly' plugins/factory/skills/autopilot/SKILL.md
    ```
    EOF
    for s in 'Offer[[:space:]]+both[[:space:]]+ways[[:space:]]+on[[:space:]]+for[[:space:]]+a[[:space:]]+stopped[[:space:]]+run' 'recommend[[:space:]]+an[[:space:]]+allow[[:space:]]+rule[[:space:]]+of[[:space:]]+their[[:space:]]+own[[:space:]]+naming[[:space:]]+`resume.command`[[:space:]]+exactly'; do grep -qzE "$s" plugins/factory/skills/autopilot/SKILL.md && echo ok; done
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests | tail -1
Exit: 0
Output:
    ok
    ok
    All checks passed!
    314 files already formatted

### Call 35

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 786 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    2 failed, 1676 passed, 87 skipped in 111.33s (0:01:51)
    remote-gate-time 73.331 tests/test_board.py
    remote-gate-time 2.721 tests/test_evidence_record.py
    remote-gate-time 4.623 tests/test_factory_tune.py
    remote-gate-time 6.177 tests/test_git_reads.py
    remote-gate-time 27.253 tests/test_modules.py
    remote-gate-time 20.317 tests/test_stage_lifecycle.py
    remote-gate-time 8.851 tests/test_trial.py
    remote-gate-time 17.342 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - AssertionError: a child process the memo isn't emptied for: ['autopilot.py:_start_detached']
    FAILED tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo - AssertionError: a sleep with no forget right after it: ['autopilot.py:2223']
    Remote gate red (red at gate (4): pytest): run 52897685756
    786-autopilot-cancel-and-resume-say-what-happened: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

### Call 36

Command:
    grep -n "def test_every_child_process_empties_the_memo\|def test_a_lock_or_a_wait_empties_the_memo" -A40 tests/test_git_reads.py | grep -n "FORGOTTEN\|EXEMPT\|_start\|start_loop\|=\s*{" | head -20
Exit: 0
Stages: 0 0 0
Output:
    6:310-    starts = {"subprocess.run", "subprocess.Popen"}

### Call 37

Command:
    sed -n 260,400p tests/test_git_reads.py
Exit: 0
Output:
                return real(args, *rest, **kwargs)
            children.append(_Child(root))
            return children[-1]

        monkeypatch.setattr(subprocess, "Popen", popen)
        return children


    @pytest.mark.portable
    def test_a_read_after_a_popen_child_ends_is_gits(tmp_path, monkeypatch) -> None:
        """385 R2: a `Popen` child runs beside the parent, so the memo is emptied again once it has
        ended: a tip the parent read while `_run_group()`'s or `run_probe()`'s child ran, and the child
        then moved, is read anew once the call returns."""
        root = _repo(tmp_path)
        tree = _change(root, "001-aa")
        children = _stand_in_children(monkeypatch, root)
        for call in (
            lambda: RUN_GROUP(root, [(["train"], root)]),
            lambda: factory.landing.run_probe(tree, "probe {checkout}"),
        ):

### Call 38

Command:
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests | tail -1 && uv run --group dev pytest -q tests/test_git_reads.py -k "empties_the_memo" tests/test_autopilot.py -k "empties_the_memo or cancel or resume or detach or fails_is_said or breaks_away or real_child or again_under" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    314 files already formatted
    ................................                                         [100%]
    32 passed, 247 deselected in 4.79s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_git_reads.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .............................................                            [100%]
    45 passed in 6.45s

### Call 40

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 786 2>&1 | grep -vE "^remote-gate-time" | tail -8
Exit: 0
Stages: 0 0 0
Output:
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    786-autopilot-cancel-and-resume-say-what-happened: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

