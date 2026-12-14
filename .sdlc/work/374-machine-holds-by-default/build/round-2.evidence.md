# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 46e6121a-0007-4dee-84b7-78becd3eb868
Task: rework

### Call 1

Command:
    n=$(grep -n "^def _hook_of" tests/test_machine.py | cut -d: -f1); sed -n "$n,$((n+42))p" tests/test_machine.py
Exit: 0
Output:
            return hook, prefix, os.access(hook, os.X_OK), done

        calls = _real_session(monkeypatch, during=during)
        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
            factory._claude(["claude", "-p", "x"], root)
        hook, prefix, executable, done = calls[0]["during"]
        assert hook.parent == prefix.parent == _common(root) and executable
        assert factory.COMMAND_TIMEOUT_HOOK_RE.match(hook.name), hook.name
        assert hook.name.split("-")[-1] == prefix.name.split("-")[-1], "one key for both"
        assert done.returncode == 0, done.stderr
        raised = json.loads(done.stdout)["hookSpecificOutput"]["updatedInput"]
        assert raised == {"command": "make", "timeout": 1000 + factory.COMMAND_WAIT * 1000}
        assert not hook.exists() and not prefix.exists()


    def test_a_fallback_session_has_no_timeout_hook(tmp_path, monkeypatch) -> None:
        """374 R7: a session under the fallback gets no `--settings` hook and no hook wrapper."""
        root = _pool(tmp_path, monkeypatch)
        seen = []
        calls = _real_session(

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py"); s = p.read_text()
    start = s.index("def _hook_of(argv: list[str]) -> Path:")
    end = s.index("def test_a_fallback_session_has_no_timeout_hook(")
    new = '''def _hook_of(argv: list[str]) -> str:
        """The one `PreToolUse` hook's command a session's `--settings` names, matcher `Bash`, as the
        harness hands it to a shell."""
        settings = json.loads(argv[argv.index("--settings") + 1])
        [entry] = settings["hooks"]["PreToolUse"]
        [hook] = entry["hooks"]
        assert entry["matcher"] == "Bash" and hook["type"] == "command"
        return hook["command"]


    @pytest.mark.parametrize(
        ("timeout", "raised"), [(1000, 1000 + factory.COMMAND_WAIT * 1000),
                                (800_000, 700_000 + factory.COMMAND_WAIT * 1000)],
    )  # fmt: skip
    def test_a_per_command_session_raises_its_calls_timeouts(
        tmp_path, monkeypatch, slots_on, timeout, raised
    ) -> None:
        """374 R7, R8: a per-command session is started with `--settings` holding one `PreToolUse`
        hook, matcher `Bash`, naming a wrapper of its own beside its prefix that runs this very
        script's `command-timeout`, its cap the session's raised `BASH_MAX_TIMEOUT_MS`. Run as the
        harness runs a hook, through a shell, from a repo whose path holds a space, it raises a call's
        timeout, capped. The wrapper is gone once the session ends."""
        root = _pool(tmp_path / "a repo (x)", monkeypatch)
        monkeypatch.setenv("BASH_MAX_TIMEOUT_MS", "700000")
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
        call = {"tool_name": "Bash", "tool_input": {"command": "make", "timeout": timeout}}

        def during(session_env):
            command = _hook_of(calls[-1]["argv"])
            [hook] = _common(root).glob("sdlc-factory-command-timeout-*")
            prefix = Path(session_env[factory.SHELL_PREFIX_ENV])
            done = subprocess.run(["sh", "-c", command], input=json.dumps(call), capture_output=True,
                                  encoding="utf-8", timeout=120, env=env)  # fmt: skip
            return hook, prefix, os.access(hook, os.X_OK), done

        calls = _real_session(monkeypatch, during=during)
        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
            factory._claude(["claude", "-p", "x"], root)
        hook, prefix, executable, done = calls[0]["during"]
        assert hook.parent == prefix.parent == _common(root) and executable
        assert " " in str(hook), "the hook's path holds a space"
        assert factory.COMMAND_TIMEOUT_HOOK_RE.match(hook.name), hook.name
        assert hook.name.split("-")[-1] == prefix.name.split("-")[-1], "one key for both"
        assert done.returncode == 0, done.stderr
        out = json.loads(done.stdout)["hookSpecificOutput"]["updatedInput"]
        assert out == {"command": "make", "timeout": raised}
        assert not hook.exists() and not prefix.exists()


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "raises_its_calls_timeouts"
Exit: 1
Output:
            calls = _real_session(monkeypatch, during=during)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            hook, prefix, executable, done = calls[0]["during"]
            assert hook.parent == prefix.parent == _common(root) and executable
            assert " " in str(hook), "the hook's path holds a space"
            assert factory.COMMAND_TIMEOUT_HOOK_RE.match(hook.name), hook.name
            assert hook.name.split("-")[-1] == prefix.name.split("-")[-1], "one key for both"
    >       assert done.returncode == 0, done.stderr
    E       AssertionError: sh: -c: line 0: syntax error near unexpected token `('
    E         sh: -c: line 0: `<tmp>/pytest-of-<user>/pytest-899/test_a_per_command_session_rai1/a repo (x)/repo/.git/sdlc-factory-command-timeout-83514ff2eb0741e987af9256bd385b92.sh'
    E
    E       assert 2 == 0
    E        +  where 2 = CompletedProcess(args=['sh', '-c', '<tmp>/pytest-of-<user>/pytes...t_a_per_command_session_rai1/a repo (x)/repo/.git/sdlc-factory-command-timeout-83514ff2eb0741e987

    tests/test_machine.py:2307: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_per_command_session_raises_its_calls_timeouts[1000-301000]
    FAILED tests/test_machine.py::test_a_per_command_session_raises_its_calls_timeouts[800000-1000000]
    2 failed, 331 deselected in 0.82s

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    old = '''    """The `--settings` a per-command session is started with (374 R7): one `PreToolUse` hook,
        matcher `Bash`, running `hook`."""
        entry = {"matcher": "Bash", "hooks": [{"type": "command", "command": str(hook)}]}'''
    new = '''    """The `--settings` a per-command session is started with (374 R7): one `PreToolUse` hook,
        matcher `Bash`, running `hook`. A `command` hook is run by a shell, so the path is quoted: a
        git common dir whose path holds a space or `(` still runs it."""
        entry = {"matcher": "Bash", "hooks": [{"type": "command", "command": shlex.quote(str(hook))}]}'''
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "raises_its_calls_timeouts or fallback_session_has_no_timeout_hook"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 330 deselected in 2.03s

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py"); s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    hold = {"change": NAME, "kind": "gate", "step": "gate", "weight": 3, "slots": [0, 1, 2],
                "since": time.time(), "admitted": "weight", "cores": 6}  # fmt: skip
        assert set(hold) == set(theirs)
    ''', '''    with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60):
            [path] = common.glob(factory.HOLD_GLOB)
            hold = json.loads(path.read_text(encoding="utf-8"))
        assert set(hold) == set(theirs), "the hand gate's hold has the factory's fields"
    ''')
    rep('''    read = factory.read_hold((common / factory.HOLD_NAME.format(token)).read_text("utf-8"))
        assert read == sdlc.factory_records.read_hold(json.dumps(hold)) and read["weight"] == 3''',
    '''    read = factory.read_hold((common / factory.HOLD_NAME.format(token)).read_text("utf-8"))
        assert read == sdlc.factory_records.read_hold(json.dumps(hold)) and read["weight"] == 3
        assert (read["kind"], read["step"], read["admitted"]) == ("gate", "gate", "weight")''')
    s += '''

    def test_a_hold_that_cant_be_kept_never_fails_the_gate(repo, monkeypatch) -> None:
        """374 R14: a hold whose write fails leaves neither its lock nor its content, and the hand
        gate still takes its slots and runs its block."""
        real = sdlc._replace_json

        def refuse(common, path, data):
            if path.name.startswith("sdlc-factory-gate-hold-"):
                raise OSError("read-only")
            real(common, path, data)

        monkeypatch.setattr(sdlc, "_replace_json", refuse)
        with sdlc._hand_slot(repo, HAND_FOUR, NAME, 60) as (slot, waited):
            assert (slot, waited) == (0, 0.0)
            assert _hold_files(repo) == [], "a hold that couldn't be kept left a file"
        assert _hold_files(repo) == [] and _ticket_count(repo) == 0


    def test_a_cause_for_a_ticket_gone_or_unread_is_dropped(repo) -> None:
        """374 R15: noting a cause on a ticket that is gone, or that won't read as an object, raises
        nothing and writes nothing."""
        common = _common(repo)
        sdlc._note_cause(common, "1-gone", "slots")
        assert not (common / factory.TICKET_NAME.format("1-gone")).exists()
        for text in ("{not json", "[1]"):
            path = common / factory.TICKET_NAME.format("1-odd")
            path.write_text(text, encoding="utf-8")
            sdlc._note_cause(common, "1-odd", "memory")
            assert path.read_text(encoding="utf-8") == text
            path.unlink()
        assert not list(common.glob(".sdlc-factory-tmp-*"))
    '''
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k "hold_copies or cant_be_kept or gone_or_unread or count_as_used or shows_its_cause"
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 86 deselected in 1.10s

### Call 5

Command:
    sed -n 1078,1095p docs/REFERENCE.md; echo ----; grep -n "unless it had to wait for the machine" docs/REFERENCE.md plugins/factory/README.md; echo ----; grep -n "A step with a change folder that waited\|its session holds slots for it" plugins/factory/README.md
Exit: 0
Output:
    for 7 gate slots (normal; 0 open changes wait on it; waited 12s)`), and `/sdlc:status` lists the
    whole line under `Gate queue`, each step's kind and weight with it, and why it waits (`slots
    full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say, a hand
    gate's), while any step waits (`plugins/factory/README.md`, *The gate queue*). While any step holds
    slots, `status` also prints `Machine: <used> of <slots> slots in use (…); by measured fit <n>, by
    fixed weight <n>`. The board shows the same line as a
    strip above its columns, headed by the pool in use: `8 of 10 slots in use (gate 7, agent 1);
    by measured fit 0, by fixed weight 8 · memory: no pressure at <time>`, from the holds the factory's running steps keep and the memory
    reading the last wait decided on. A card whose change has a step in the line says `waiting for
    the machine: place 2 · agent · 3m · slots full`. The board and `status` only read the queue, the
    holds and the reading: they make, take or remove none (a hand gate holds slots without a hold, so
    the strip's count leaves it out).

    A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a
    deliberate revert could break, which the suite shouldn't carry forever. Each `## ` section is one
    ----
    docs/REFERENCE.md:2239:unless it had to wait for the machine, when its wait row has already made `runs/`), and where the
    ----
    349:  for them, nor does a check inside an agent's session (its session holds slots for it), and the
    419:  factory removes a dead hold. A step with a change folder that waited (a gate, a `check`, a

### Call 6

Command:
    sed -n 2236,2241p docs/REFERENCE.md; echo ---; sed -n 346,350p plugins/factory/README.md; echo ---; sed -n 417,445p plugins/factory/README.md
Exit: 0
Output:
      `idle_pool` and `idle_memory`, and the retrospective reports them by step and by cause. None of
      this changes when a step starts: a record that can't be written is left unwritten.
      Every step with a change folder, whether it waited or not, also adds a row to the change's
      `runs/machine-use.jsonl` as it lets its slots go, failed or timed out included: what it used, its children's CPU seconds and
      their peak memory over its wall time, from the operating system's own accounting
      (`getrusage(RUSAGE_CHILDREN)`), beside the share it was given (`SDLC_CPUS`), the weight it took
      and the weight its caller held. A landing's build is its own step, `build`. The CPU is a lower
      bound (a process orphaned by a timeout, or left in the background, isn't counted), the peak is
      the largest single process's, never a sum across workers, and an agent session's row covers the
      commands it ran. Per command, each Bash call adds a `command` row and a UI review's screenshots a
      `shots` row, and the session's own `agent` row records weight 0, with the weight its commands
      take as the weight its caller held; its CPU still includes its commands', which their rows count
      again. Where the platform has no such accounting (Windows) no row is written, nor in
      a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was, unless
      it had to wait for the machine, when its wait row has already made `runs/`. Close
      sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
      used against the share given and the slots held: the evidence for sizing `[machine] slots`.
      To put a change's waiting steps (its gates and agent sessions, or per command its agents'
      commands) ahead of other changes' `normal`
      ones, run this from a terminal in the repo (its main checkout or the change's worktree), and the

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, (path, old, s.count(old))
            s = s.replace(old, new)
        p.write_text(s)
    edit("docs/REFERENCE.md", [
    ("full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say, a hand\ngate's), while any step waits",
     "full`, `memory pressure`, `cores busy`, or `cause unknown` for a step that doesn't say), while\nany step waits"),
    ("from the holds the factory's running steps keep and the memory",
     "from the holds the running steps keep, a hand gate's among them, and the memory"),
    ("holds and the reading: they make, take or remove none (a hand gate holds slots without a hold, so\nthe strip's count leaves it out).",
     "holds and the reading: they make, take or remove none."),
    ("(a `check` on a change built by hand leaves it as it was,\nunless it had to wait for the machine, when its wait row has already made `runs/`), and where the",
     "(a `check` on a change built by hand leaves it as it was), and where the"),
    ])
    edit("plugins/factory/README.md", [
    ("nor does a check inside an agent's session (its session holds slots for it), and the",
     "nor does a check inside an agent's session (its session, or per command the command that runs\n  it, holds a slot for it), and the"),
    ("factory removes a dead hold. A step with a change folder that waited (a gate,",
     "factory removes a dead hold. A step that waited, in a change whose folder has `runs/`, (a gate,"),
    ("a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was, unless\n  it had to wait for the machine, when its wait row has already made `runs/`. Close",
     "a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was. Close"),
    ])
    EOF
    git diff -U0 docs/REFERENCE.md plugins/factory/README.md | grep '^[+-]' | grep -v '^+++\|^---' | cut -c1-140 | tail -20
Exit: 0
Output:
    +  other. A command whose slot doesn't come free in 5 minutes never runs: it
    -  defaults) are raised by those 5 minutes, so a command never has less time to run. A UI reviewer
    +  defaults) are raised by those 5 minutes, so a command never has less time to run. A call's own
    +  timeout, which the model sets on the call, is raised by the wait too: the session is started
    +  with `--settings` holding one `PreToolUse` hook, matcher `Bash`, naming a second wrapper of its
    +  own (`sdlc-factory-command-timeout-<key>.sh`), which runs `factory.py command-timeout`; it
    +  raises the call's `timeout` by those 5 minutes, capped at the raised `BASH_MAX_TIMEOUT_MS`,
    +  changes nothing else and decides no permission. A UI reviewer
    -  its own; where the base branch's `mode` is neither `bypassPermissions` nor `auto`, or any
    -  settings file the session reads (the user's, the project's or a managed one) holds a Bash
    -  permission rule; with a `claude` older than 2.1.346; or once a session's audit found a Bash call
    +  its own, in the environment or in any settings file's `env`; where the base branch's `mode` is
    +  neither `bypassPermissions` nor `auto`, or any settings file the session reads (the user's, the
    +  project's, from a linked worktree the main checkout's, or a managed one) holds a Bash permission
    +  rule; with a `claude` older than 2.1.346; or once a session's audit found a Bash call
    -  factory removes a dead hold. A step with a change folder that waited (a gate, a `check`, a
    +  factory removes a dead hold. A step that waited, in a change whose folder has `runs/`, (a gate, a `check`, a
    -  a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was, unless
    -  it had to wait for the machine, when its wait row has already made `runs/`. Close
    +  a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was. Close

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); s = p.read_text()
    old = """  factory removes a dead hold. A step that waited, in a change whose folder has `runs/`, (a gate, a `check`, a
      `precheck`, an `accept`, an agent session or, per command, an agent's command, a UI review's
      screenshots) adds a row to the change's
      `runs/machine-waits.jsonl`:"""
    new = """  factory removes a dead hold. A step that waited (a gate, a `check`, a `precheck`, an `accept`,
      an agent session or, per command, an agent's command, a UI review's screenshots), in a change
      whose folder has `runs/`, adds a row to the change's `runs/machine-waits.jsonl`:"""
    assert s.count(old) == 1
    p.write_text(s.replace(old, new))
    EOF
    git grep -n "unless it had to wait for the machine\|holds slots without a hold\|a hand$" -- docs plugins/factory/README.md; echo "grep done"
Exit: 0
Output:
    docs/REFERENCE.md:341:`SDLC_CPUS` only as the factory's own environment has it), and not ship's commands, a hand
    grep done

### Call 9

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    410 files already formatted

### Call 10

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py tests/test_feature_map.py tests/test_suite_shape.py tests/test_round_tests.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 13%]
    ........................................................................ [ 27%]
    ........................................................................ [ 41%]
    ........................................................................ [ 55%]
    ........................................................................ [ 69%]
    ........................................................................ [ 83%]
    ........................................................................ [ 97%]
    ...........                                                              [100%]
    515 passed in 214.15s (0:03:34)

### Call 11

Command:
    for f in plugins/factory/README.md docs/REFERENCE.md AGENTS.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'per command by default' || exit 1; done && for f in plugins/factory/README.md docs/REFERENCE.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF "own timeout" || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qF "the hand gate's hold counts on the board" || exit 1; done && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "the hand gate's hold there while it holds its slots" && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the three files core writes for the factory'
Exit: 0
Output:
    (Bash completed with no output)

