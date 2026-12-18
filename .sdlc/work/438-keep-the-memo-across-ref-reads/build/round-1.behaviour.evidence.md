# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3e444fa2-8cbc-4370-b0a4-7674c1635985
Task: review

### Call 1

Command:
    cd .sdlc/work/438-keep-the-memo-across-ref-reads && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md 2>/dev/null; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) HEAD | tail -15
Exit: 0
Output:
       `rev-parse --verify` would read, in practice the scripts' own calls, which pass one), else
       `pass`; with `--cached` or no revision, `pass`.
    2. Copy the same function into `scripts/sdlc.py`'s `_git_class()`, and extend the parametrised
       `test_core_s_git_class_is_the_factory_s` with each new argv, so the two stay equal.
    3. In `scripts/retro.py`, let `_lookback()` take the rows the window already read (passed in by
       its caller, keyed by the change's name) and read `_change_rows()` only for a change the window
       didn't size.
    4. Add a test, in `tests/test_git_reads.py`, that counts a retrospective's git calls over a
       fixture repo and asserts no `keep` read repeats within the run, failing on today's code with
       the eight repeats.
    5. Take in nit 2026-12-18-7: in `factory.py`, wrap each `words_path.unlink()` that follows a
       written row (`tell`'s and `instruct`'s) in `contextlib.suppress(OSError)`, so a failed removal
       can't crash the command after the line is recorded and make the person send it twice.

    Nits taken in: 2026-12-18-7.
    61fb6173 Close 435-flag-a-factory-change-idle-at-a-supervisor-step
    5bccb1f4 Flag a factory change left idle at a supervisor step
    016f6b2c File 2026-12-18-9
    14103100 Close 434-a-ledger-for-the-persons-queue-instructions
    baa1ac14 A durable home for the person's instructions about the factory's queue

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/438-keep-the-memo-across-ref-reads && git status --short | head; cat .sdlc/work/438-*/build/round-1.gate.md | head -20; grep -n "_git_class" -A45 plugins/factory/scripts/factory.py | head -120
Exit: 0
Output:
    744-    try:
    745-        done = subprocess.run(
    746-            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8",
    747-            env=git_env(),
    748-        )  # fmt: skip
    749-        answer = (done.returncode, done.stdout)
    750-    except FileNotFoundError:
    751-        answer = (-1, "")
    752-    if cls == "keep" and memo is not None:
    753-        memo[key] = answer
    754-    return answer
    755-
    756-
    757-def _git(root: Path, *args: str) -> str | None:
    758-    """stdout of a git command run in `root`, or None if git is absent or the command fails."""
    759-    code, out = _git_call(root, args, "text")
    760-    return out.strip() if code == 0 else None
    761-
    762-
    763-def _git_z(root: Path, *args: str) -> list[str] | None:

### Call 3

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_eval.py tests/test_retro.py tests/test_factory_edits.py -k "git_class or lookback or memo or repeat or words" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 57%]
    .....................................................                    [100%]
    125 passed in 50.67s

### Call 4

Command:
    python3 -I - <<'E'
    import importlib.util as u
    s=u.spec_from_file_location("f","plugins/factory/scripts/factory.py");m=u.module_from_spec(s)
    try:
        s.loader.exec_module(m)
    except SystemExit: pass
    for a in [["-c","core.quotePath=false","log","x"],["-c","core.x=1","commit"],["tag","v1"],["tag","-d","v1"],["tag","--list"],["tag","-l","v*"],["tag","--contains","abc"],["tag","--contains","abc","v1"],["tag","-f","--list","x"],["for-each-ref"],["grep","-n","p","HEAD"],["grep","--cached","p"],["grep","p"],["tag","--list","-d","v1"],["tag","--merged","HEAD","--sort=x"]]:
        print(a,m._git_class(a))
    E
Exit: 75
Output:
    438-keep-the-memo-across-ref-reads: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 5

Command:
    python3 -I - <<'E'
    import importlib.util as u
    s=u.spec_from_file_location("f","plugins/factory/scripts/factory.py");m=u.module_from_spec(s)
    try:
        s.loader.exec_module(m)
    except SystemExit: pass
    for a in [["-c","core.quotePath=false","log","x"],["-c","core.x=1","commit"],["tag","v1"],["tag","-d","v1"],["tag","--list"],["tag","-l","v*"],["tag","--contains","abc"],["tag","--contains","abc","v1"],["tag","-f","--list","x"],["for-each-ref"],["grep","-n","p","HEAD"],["grep","--cached","p"],["grep","p"],["tag","--list","-d","v1"],["tag","--merged","HEAD","--sort=x"]]:
        print(a,m._git_class(a))
    E
Exit: 1
Output:
    Traceback (most recent call last):
      File "<stdin>", line 4, in <module>
      File "<frozen importlib._bootstrap_external>", line 850, in exec_module
      File "<frozen importlib._bootstrap>", line 228, in _call_with_frames_removed
      File "plugins/factory/scripts/factory.py", line 127, in <module>
        import tomllib
    ModuleNotFoundError: No module named 'tomllib'

### Call 6

Command:
    cat > /tmp/gc438.py <<'E'
    import importlib.util as u
    s=u.spec_from_file_location("f","plugins/factory/scripts/factory.py");m=u.module_from_spec(s)
    s.loader.exec_module(m)
    for a in [["-c","core.quotePath=false","log","x"],["-c","core.x=1","commit"],["tag","v1"],["tag","-d","v1"],["tag","--list"],["tag","-l","v*"],["tag","--contains","abc"],["tag","--contains","abc","v1"],["tag","-f","--list","x"],["for-each-ref"],["grep","-n","p","HEAD"],["grep","--cached","p"],["grep","p"],["tag","--list","-d","v1"],["tag","--merged","HEAD","--sort=x"]]:
        print(a,m._git_class(a))
    E
    uv run --quiet python /tmp/gc438.py
Exit: 0
Output:
    ['-c', 'core.quotePath=false', 'log', 'x'] keep
    ['-c', 'core.x=1', 'commit'] write
    ['tag', 'v1'] write
    ['tag', '-d', 'v1'] write
    ['tag', '--list'] keep
    ['tag', '-l', 'v*'] keep
    ['tag', '--contains', 'abc'] keep
    ['tag', '--contains', 'abc', 'v1'] keep
    ['tag', '-f', '--list', 'x'] write
    ['for-each-ref'] keep
    ['grep', '-n', 'p', 'HEAD'] keep
    ['grep', '--cached', 'p'] pass
    ['grep', 'p'] pass
    ['tag', '--list', '-d', 'v1'] write
    ['tag', '--merged', 'HEAD', '--sort=x'] keep

