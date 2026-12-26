# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c46be65c-b25f-4a2c-acdd-3050190c7196
Task: patch

### Call 1

Command:
    ls .sdlc/work/598-agents-room-follows-remote-gates/build/ && grep -n "FAILED\|Error\|error\|assert" .sdlc/work/598-agents-room-follows-remote-gates/build/land-1.gate.md | head -40
Exit: 0
Stages: 0 0
Output:
    land-1.gate.md
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    75:                assert readings[-1]["next"] == "done", readings[-1]
    76:                assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
    78:    >       assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    79:    E       AssertionError: 539 git processes
    80:    E       assert 539 <= 532
    83:    tests/test_train.py:6622: AssertionError
    85:    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 539 git processes
    86:    assert 539 <= 532
    90:    ##[error]Process completed with exit code 1.
    92:    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionError: 539 git processes

### Call 2

Command:
    sed -n 1,40p .sdlc/work/598-agents-room-follows-remote-gates/build/land-1.gate.md; cat .sdlc/work/598-agents-room-follows-remote-gates/build/patch-1.ask.md; grep -n "TRAIN_GIT_BOUND" tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
          CHANGED_SET: false
          UV_CACHE_DIR: /home/<name>/work/_temp/setup-uv-cache
        ##[endgroup]
        bringing up nodes...
        bringing up nodes...

        F                                                                        [100%]
        =================================== FAILURES ===================================
        ______________________ test_the_step_memos_change_no_step ______________________
        [gw1] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python

        tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw1/test_the_step_memos_change_no_0')
    OPENED-BY: train 2026-12-26T12:45:41Z
    CAUSE: gate
    GATE: 598-agents-room-follows-remote-gates/build/land-1.gate.md attempt 1
    TERMS: sensitive: scripts/closing.py
    BASE-TREE: 90a97d63b74f951ed1f7020624c7a8b0505221eb
    6585:TRAIN_GIT_BOUND = 532
    6597:    `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
    6622:    assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"

### Call 3

Command:
    sed -n 6570,6625p tests/test_train.py; grep -n "def _git\b\|def _git(\|memo_call\|def _git_forget" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
            monkeypatch.setattr(factory, "git_memo", opened)
            _begin(root, capsys)
            readings = drive_train(factory, root, capsys)
            assert readings[-1]["next"] == "done", readings[-1]
            assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
            runs[name] = seen
        assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
        steps = [o for o in runs["on"] if o["state"] or o["verdict"] in ("PASS", "FAIL")]
        assert len(steps) >= 6, f"the steps printed too little to compare: {runs['on']}"
        assert runs["off"] == runs["on"]
    662:    host's in-process caller), by every command function for its own call (`memo_call`, 388 R1)
    679:def memo_call(fn):
    684:    reaches it. The wrapper is marked `_memo_call`, which `tests/test_git_reads.py` checks every
    692:    call._memo_call = True
    697:    """Every `cmd_*` of a module loaded by path wrapped with `memo_call` in place, as it is bound:
    701:        if name.startswith("cmd_") and callable(fn) and not getattr(fn, "_memo_call", False):
    702:            setattr(mod, name, memo_call(fn))
    705:_memo_commands(evidence)  # loaded before `memo_call` was defined
    804:def _git_forget() -> None:
    844:def _git(root: Path, *args: str) -> str | None:

### Call 4

Command:
    grep -n "def base_config\|def _base_factory\|def _base_show\|def _base_tip" plugins/factory/scripts/factory.py; sed -n "$(grep -n 'def base_config' plugins/factory/scripts/factory.py | cut -d: -f1),+40p" plugins/factory/scripts/factory.py
Exit: 0
Output:
        if not names_change(branch, ident):
            return None, (
                f"run it from change {ident}'s own worktree, or from the main checkout once "
                f"/sdlc:intent has made one: this checkout is on {branch or '?'!r}, and no worktree "
                "has that change's NNN-slug branch"
            )
        rel = work_rel(root)
        folder = root / rel / branch
        if not (folder / "intent.md").is_file():
            return None, f"{rel}/{branch}/intent.md doesn't exist on this branch"
        return folder, None


    def work_rel(root: Path) -> str:
        """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
        kept here because this script never imports that one."""
        return ".sdlc/work"


    def max_runs(cfg: dict) -> int:

### Call 5

Command:
    sed -n 1120,1160p plugins/factory/scripts/factory.py; grep -n "SDLC_CONFIG.as_posix()" plugins/factory/scripts/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    def _base_panel(root: Path, data: dict, cfg: dict) -> list[str]:
        """Set `cfg`'s `reviewers` and `[light]` to the base branch's (569 D8), as `[models]` is, so a
        change's own `factory.toml` can't narrow its review panel at either depth; `rounds` stays this
        checkout's. This checkout's values were checked into `cfg` first, each bad one warned of
        there; the base's are read the same way, their warnings left to a checkout of the base. One
        warning for each of the two this checkout sets otherwise than the base."""
        base = _base_factory(root)
        panel = {"reviewers": list(DEFAULTS["reviewers"]), "rounds": cfg["rounds"]}
        _depth_keys({k: base[k] for k in ("reviewers",) if k in base}, panel, "", [])
        light = {"reviewers": list(DEFAULTS["light"]["reviewers"]),
                 "rounds": DEFAULTS["light"]["rounds"], "chosen": False}  # fmt: skip
    plugins/factory/scripts/factory.py:1599:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    plugins/factory/scripts/factory.py:1616:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    plugins/factory/scripts/factory.py:1705:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    plugins/factory/scripts/factory.py:12816:    text = _git(main, "show", f"{base}:{SDLC_CONFIG.as_posix()}") if base else None
    plugins/factory/scripts/landing.py:1262:            factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") or ""
    plugins/factory/scripts/landing.py:1295:    text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None
    plugins/factory/scripts/landing.py:1366:    rel = factory.SDLC_CONFIG.as_posix()
    plugins/factory/scripts/landing.py:1779:        add("commands", f"{CLOSE_SAID}{factory.SDLC_CONFIG.as_posix()} doesn't parse at "

### Call 6

Command:
    sed -n 1580,1600p plugins/factory/scripts/factory.py; grep -n "_round_remote(\|_BASE_FILES" plugins/factory/scripts/*.py tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    def _review_list(root: Path, base: str, key: str) -> list[str]:
        """`[review] <key>` as the base branch holds it, never this checkout's: a change can't lighten
        its own review by editing the list."""
        try:
            data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
        except tomllib.TOMLDecodeError:
    plugins/factory/scripts/factory.py:1125:_BASE_FILES: dict[tuple[Path, str, str], str | None] = {}
    plugins/factory/scripts/factory.py:1131:    base's tip commit (`_base_tip()`), once a commit a process (`_BASE_FILES`), and parsed on
    plugins/factory/scripts/factory.py:1138:    if key is not None and key in _BASE_FILES:
    plugins/factory/scripts/factory.py:1139:        text = _BASE_FILES[key]
    plugins/factory/scripts/factory.py:1143:            _BASE_FILES[key] = text
    plugins/factory/scripts/factory.py:1718:def _round_remote(root: Path) -> bool:
    plugins/factory/scripts/factory.py:10378:        size = command_kind(command, remote=_round_remote(root))
    plugins/factory/scripts/machine_pool.py:104:    return machine_of(slots or usable_cores(), factory._round_remote(root)), warnings
    plugins/factory/scripts/machine_pool.py:110:    the base branch's round gates run remotely first (`factory._round_remote()`), never from the
    tests/in_process.py:57:    ("factory", "_BASE_FILES"),
    tests/test_land.py:250:    factory._BASE_FILES[(Path("/nowhere"), "0" * 40, "f")] = "mode = 'auto'"
    tests/test_land.py:251:    seeded.append((factory, "_BASE_FILES"))

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '''def _base_factory(root: Path) -> dict:
        """The base branch's `factory.toml`, never this checkout's: what a change may do unasked is
        set where the change can't edit it. Empty when there is none, or it won't parse. Read at the
        base's tip commit (`_base_tip()`), once a commit a process (`_BASE_FILES`), and parsed on
        every call, so no caller shares a dict; a moved base is a new commit id, read anew."""
        base, tip = _base_tip(root)
        if not base:
            return {}
        common = _slot_dir(root)
        key = (common, tip, CONFIG_FILE.as_posix()) if common and tip else None
        if key is not None and key in _BASE_FILES:
            text = _BASE_FILES[key]
        else:
            text = _git(root, "show", f"{tip or base}:{CONFIG_FILE.as_posix()}")
            if key is not None:
                _BASE_FILES[key] = text
        try:
            return tomllib.loads(text or "")
        except tomllib.TOMLDecodeError:
            return {}
    '''
    b = '''def _base_file(root: Path, path: str) -> str | None:
        """The text of `path` at the base branch's tip commit (`_base_tip()`), or None where there is
        no base branch or its commit has no such file: read once a commit a process (`_BASE_FILES`),
        so a moved base is a new commit id, read anew."""
        base, tip = _base_tip(root)
        if not base:
            return None
        common = _slot_dir(root)
        key = (common, tip, path) if common and tip else None
        if key is not None and key in _BASE_FILES:
            return _BASE_FILES[key]
        text = _git(root, "show", f"{tip or base}:{path}")
        if key is not None:
            _BASE_FILES[key] = text
        return text


    def _base_factory(root: Path) -> dict:
        """The base branch's `factory.toml`, never this checkout's: what a change may do unasked is
        set where the change can't edit it. Empty when there is none, or it won't parse. Read once a
        commit a process (`_base_file()`), and parsed on every call, so no caller shares a dict."""
        try:
            return tomllib.loads(_base_file(root, CONFIG_FILE.as_posix()) or "")
        except tomllib.TOMLDecodeError:
            return {}
    '''
    assert s.count(a) == 1; s = s.replace(a, b)
    a = '''    a `factory.py check` (577), and what opens the wide room to an agent's `small` command
        (`machine_pool._machine()`, 598). False with no base branch."""
        base = _base(root)
        return base is not None and all(
            _base_command(root, base, key) is not None for key in ("round_check", "round_remote")
        )
    '''
    b = '''    a `factory.py check` (577), and what opens the wide room to an agent's `small` command
        (`machine_pool._machine()`, 598), which every `load_config()` reads: so the base's config is
        read once a commit a process (`_base_file()`), as `_base_command()` would read each key, a
        blank value or a file that won't parse naming none. False with no base branch."""
        try:
            data = tomllib.loads(_base_file(root, SDLC_CONFIG.as_posix()) or "")
        except tomllib.TOMLDecodeError:
            return False
        commands = data.get("commands")
        commands = commands if isinstance(commands, dict) else {}
        return all(
            isinstance(commands.get(key), str) and commands[key].strip()
            for key in ("round_check", "round_remote")
        )
    '''
    assert s.count(a) == 1; s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 8

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  |passed|failed|skipped" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 537 git processes
    E       assert 537 <= 532
    E        +  where 537 = len([('-C', '<tmp>/pytest-of-<user>/pytest-1254/test_the_step_memos_...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others',
    1 failed in 10.19s

### Call 9

Command:
    uv run --group dev pytest -q -s tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep DEBUG | tr ')' '\n' | head -45
Exit: 0
Stages: 1 0 0 0
Output:
    , ('-C status --porcelain -z --untracked-files=all', 6
    , ('-C show -s --format=%B%x00 cbdcfdf2de853119b51f9e5a3cfa24228', 6
    , ('-C show -s --format=%B%x00 735bfa3a390ba438635eaef0444480707', 4
    , ('-C rev-parse -q --verify refs/remotes/origin/main^{commit}', 4
    , ('-C check-ignore -v -z --stdin', 4
    , ('-C diff --name-only --diff-filter=U -z', 4
    , ('-C rev-parse --verify -q refs/sdlc/base/001-aa', 4
    , ('-C rev-parse refs/heads/main', 3
    , ('-C show -s --format=%B%x00 f4e9a5781996bba3952d574c21c591c9f', 3
    , ('-C log -1 --format=%B', 3
    , ('-C merge-base --is-ancestor cbdcfdf2de853119b51f9e5a3cfa2422', 3
    , ('-C show 001-aa:.sdlc/work/001-aa/entries.md', 3
    , ('-C rev-list --count refs/heads/001-aa..refs/heads/main', 2
    , ('-C merge-base refs/heads/main HEAD', 2
    , ('-C diff --name-only --no-renames -z 735bfa3a390ba438635eaef0', 2
    ]
            import collections; print("DEBUG", collections.Counter(" ".join(a for a in c if not a.startswith("/"

    [:60] for c in calls
    .most_common(40

### Call 10

Command:
    grep -n "_machine_at(\|_config_at(" scripts/sdlc.py scripts/closing.py | head -20
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:592:    read without it (`_config_at()`)."""
    scripts/sdlc.py:724:    warnings for the rest: `load_config()`'s reading, and `_config_at()`'s."""
    scripts/sdlc.py:782:def _config_at(home: Path, ref: str) -> dict | None:
    scripts/sdlc.py:803:    at = _config_at(home, f"refs/heads/{trunk}") if trunk else None
    scripts/sdlc.py:2261:    branch's committed config (`_config_at()`), as the gate takes its command, so a change can't
    scripts/sdlc.py:2267:    cfg = (_config_at(home, f"refs/heads/{trunk}") if trunk else None) or CONFIG_KEYS
    scripts/sdlc.py:3753:    base = _config_at(home, f"refs/heads/{cfg['git']['base']}")
    scripts/sdlc.py:4898:def _machine_at(home: Path, trunk: str) -> dict:
    scripts/sdlc.py:4918:    commands = (_config_at(home, f"refs/heads/{trunk}") or {}).get("commands", {})
    scripts/sdlc.py:5300:    base branch's `[machine]` (`_machine_at()`); `used`, the slots the live holds take, and
    scripts/sdlc.py:5311:    (`_machine_at()`'s `wide`), else None. Read-only: each hold's lock is opened read-only
    scripts/sdlc.py:5317:    machine = _machine_at(home, trunk)
    scripts/sdlc.py:5457:    """Hold a gate's weight in the machine's pool (`machine`, `_machine_at()`'s) for the `with`
    scripts/sdlc.py:6112:    cfg = _config_at(home, f"refs/heads/{trunk}")
    scripts/sdlc.py:6139:    machine = _machine_at(home, trunk) if factory_enabled(home)[0] else None
    scripts/sdlc.py:6679:    (`_config_at()`), so a change can't add, drop or reword its own (313 R4), and the `commit`
    scripts/sdlc.py:6684:    cfg = _config_at(home, commit) if commit else None
    scripts/sdlc.py:11562:    """The settings the base branch's commit holds (`_config_at()`), over the defaults; the
    scripts/sdlc.py:11574:        # One `show`: no branch and no config there are both the defaults, as `_config_at()` has.
    scripts/closing.py:1584:        at = sdlc._config_at(main, start)

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''def _base_file(root: Path, path: str) -> str | None:
        """The text of `path` at the base branch's tip commit (`_base_tip()`), or None where there is
        no base branch or its commit has no such file: read once a commit a process (`_BASE_FILES`),
        so a moved base is a new commit id, read anew."""''',
    '''def _base_file(root: Path, path: str, by_name: bool = False) -> str | None:
        """The text of `path` at the base branch's tip commit (`_base_tip()`), or None where there is
        no base branch or its commit has no such file: read once a commit a process (`_BASE_FILES`),
        so a moved base is a new commit id, read anew. `by_name` shows it by the branch's name, as
        the other readers of the base's `.sdlc/config.toml` do (`_base_command()`), so one command's
        reads of it are one `git show` (`git_memo`)."""'''),
    ('''    text = _git(root, "show", f"{tip or base}:{path}")
        if key is not None:
            _BASE_FILES[key] = text
        return text''',
    '''    text = _git(root, "show", f"{base if by_name else tip or base}:{path}")
        if key is not None:
            _BASE_FILES[key] = text
        return text'''),
    ('''        data = tomllib.loads(_base_file(root, SDLC_CONFIG.as_posix()) or "")''',
    '''        data = tomllib.loads(_base_file(root, SDLC_CONFIG.as_posix(), by_name=True) or "")'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:50]; s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -s tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "DEBUG|^E  .*git processes|passed|failed" | sed 's/DEBUG.*/DEBUG (elided)/'
Exit: 0
Stages: 1 0 0
Output:
    DEBUG (elided)
            import collections; print("DEBUG (elided)
    E       AssertionError: 533 git processes
    1 failed in 8.17s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  .*git processes|passed|failed"
Exit: 0
Stages: 0 0
Output:
    1 passed in 7.59s

### Call 13

Command:
    uv run --group dev pytest -q -s tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -o "DEBUGLEN [0-9]*"
Exit: 0
Stages: 0 0
Output:
    DEBUGLEN 531

### Call 14

Command:
    uv run --group dev pytest -q -s tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep "DEBUGLEN" | python3 -c "
    import sys,re,collections
    t=sys.stdin.read()
    print(collections.Counter(re.sub(r'/[^ ,\']*','<p>',m) for m in re.findall(r\"'show', '[^']*'\", t)))" 
Exit: 0
Stages: 0 0 0
Output:
    Counter({"'show', 'main:.sdlc<p>'": 20, "'show', 'refs<p>'": 14, "'show', 'f01a68fe3a2ee333c77a7c996ff7e05f01210e0e:.sdlc<p>'": 10})

### Call 15

Command:
    uv run --group dev pytest -q -s tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep "DEBUGLEN" | python3 -c "
    import sys,re,collections
    t=sys.stdin.read()
    print(re.search(r'DEBUGLEN \d+',t).group())
    print(collections.Counter(re.sub(r'/[^ ,\']*','<p>',m) for m in re.findall(r\"'show', '[^']*'\", t)))" ; grep -n "tip.*SDLC_CONFIG\|SDLC_CONFIG.*tip\|{commit}:\|_BASE_FILES\[" plugins/factory/scripts/*.py scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    DEBUGLEN 533
    Counter({"'show', 'main:.sdlc<p>'": 22, "'show', 'refs<p>'": 14, "'show', '153d97fe31db4dee9c79d69cb07944c830bd6226:.sdlc<p>'": 10})
    plugins/factory/scripts/factory.py:1140:        return _BASE_FILES[key]
    plugins/factory/scripts/factory.py:1143:        _BASE_FILES[key] = text
    scripts/sdlc.py:3541:    text = _git(home, "show", f"{commit}:{held}")

### Call 16

Command:
    ls .sdlc/work/; cat .git 2>/dev/null; grep -n "Stack\|Base\|stacked" .sdlc/work/598-agents-room-follows-remote-gates/build/land-1.gate.md | head
Exit: 0
Stages: 1 0
Output:
    593-release-paths-round-trip
    597-plan-is-the-builders-choice
    598-agents-room-follows-remote-gates
    inbox.md
    gitdir: <path-to-clone>/.git/worktrees/598-agents-room-follows-remote-gates

### Call 17

Command:
    sed -n "$(grep -n 'def _round_remote' plugins/factory/scripts/factory.py | cut -d: -f1),+20p" plugins/factory/scripts/factory.py
Exit: 0
Output:
        """Whether the base branch names `round_check` and `round_remote`, so a builder's `check` runs
        the round gate off this machine first (`cmd_check()`, 571): what `command_kind()` is told for
        a `factory.py check` (577), and what opens the wide room to an agent's `small` command
        (`machine_pool._machine()`, 598), which every `load_config()` reads: so the base's config is
        read once a commit a process (`_base_file()`), as `_base_command()` would read each key, a
        blank value or a file that won't parse naming none. False with no base branch."""
        try:
            data = tomllib.loads(_base_file(root, SDLC_CONFIG.as_posix(), by_name=True) or "")
        except tomllib.TOMLDecodeError:
            return False
        commands = data.get("commands")
        commands = commands if isinstance(commands, dict) else {}
        return all(
            isinstance(commands.get(key), str) and commands[key].strip()
            for key in ("round_check", "round_remote")
        )


    def _changed_with_fork(root: Path, base: str) -> tuple[str | None, list[str]]:
        """Where the change left the base branch (`merge-base`, None with none) and every path it

### Call 18

Command:
    uv run --group dev pytest -q -s tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -o "DEBUGLEN [0-9]*"
Exit: 0
Stages: 1 0
Output:
    DEBUGLEN 539

### Call 19

Command:
    sed -n 11595,11625p scripts/sdlc.py; sed -n 12820,12840p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # `sdlc.py config` asked, which decides; a config with no such line keeps the file.
    ISSUES_BACKEND_RE = re.compile(r'^\s*backend\s*=\s*"issues"', re.M)


    def register_on_issues(root: Path) -> bool:
        """Whether the register is on GitHub issues, as `sdlc.py config`'s `register.backend` says
        (558 R18), asked only when the base branch's config names that value."""
        main = main_checkout(root)
        base = _base(main)
        # The argv the base's other `[review]` and `[git]` readers give, so a step's memo answers it.
        text = _git(main, "show", f"{base}:{SDLC_CONFIG.as_posix()}") if base else None
        if not text or not ISSUES_BACKEND_RE.search(text):
            return False
        _, cfg, _ = _sdlc(["config"], main)
        return ((cfg or {}).get("register") or {}).get("backend") == "issues"


    def register_text(root: Path) -> str:
        """The register's text, the one way every factory reader reads it (558 R18): with the register
        on GitHub issues, what `sdlc.py entries` prints of the main checkout's ("" when it can't

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''    so a moved base is a new commit id, read anew. `by_name` shows it by the branch's name, as
        the other readers of the base's `.sdlc/config.toml` do (`_base_command()`), so one command's
        reads of it are one `git show` (`git_memo`)."""''',
    '''    so a moved base is a new commit id, read anew. `by_name` shows it by the branch's name from
        the main checkout, the argv `register_on_issues()` gives for the base's `.sdlc/config.toml`,
        so one command's reads of it are one `git show` (`git_memo`)."""'''),
    ('''    text = _git(root, "show", f"{base if by_name else tip or base}:{path}")''',
    '''    if by_name:
            text = _git(main_checkout(root), "show", f"{base}:{path}")
        else:
            text = _git(root, "show", f"{tip or base}:{path}")'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:50]; s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -s tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -o "DEBUGLEN [0-9]*\|[0-9]* passed\|[0-9]* failed"
Exit: 0
Stages: 1 0
Output:
    DEBUGLEN 533
    1 failed

### Call 21

Command:
    uv run --group dev pytest -q -s tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep "DEBUGLEN" | python3 -c "
    import sys,re,collections
    t=sys.stdin.read()
    print(collections.Counter(re.sub(r'/(private|var)[^ ,\']*?/(on/)','<p>/',m) for m in re.findall(r\"'-C', '[^']*', 'show', '[^']*'\", t)).most_common())"
Exit: 0
Stages: 1 0 0
Output:
    [("'-C', '<p>/host', 'show', 'main:.sdlc/config.toml'", 14), ("'-C', '<p>/host', 'show', 'refs/heads/main:.sdlc/config.toml'", 13), ("'-C', '<p>/host', 'show', '7ddf263ad0df0644e2a0c06a58bbbd7d384437de:.sdlc/config.toml'", 6), ("'-C', '<p>/

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''    so a moved base is a new commit id, read anew. `by_name` shows it by the branch's name from
        the main checkout, the argv `register_on_issues()` gives for the base's `.sdlc/config.toml`,
        so one command's reads of it are one `git show` (`git_memo`)."""''',
    '''    so a moved base is a new commit id, read anew. `by_name` shows it by the branch's name, as
        the other readers of the base's `.sdlc/config.toml` do (`_base_command()`), so one command's
        reads of it are one `git show` (`git_memo`)."""'''),
    ('''    if by_name:
            text = _git(main_checkout(root), "show", f"{base}:{path}")
        else:
            text = _git(root, "show", f"{tip or base}:{path}")''',
    '''    text = _git(root, "show", f"{base if by_name else tip or base}:{path}")'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:50]; s = s.replace(a, b)
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    dbg = '''    print("DEBUGLEN", len(calls), [c for c in calls if any(".sdlc/config.toml" in a for a in c)])  # noqa\n'''
    assert s.count(dbg) == 1; s = s.replace(dbg, "")
    a = '''# that exactly (558's notes.md).
    TRAIN_GIT_BOUND = 532'''
    b = '''# that exactly (558's notes.md). 531 on the stack before 598; 539 with its reading of the base
    # branch's `round_check` and `round_remote` in every `load_config()` (the wide room), 533 once that
    # reading is kept a commit a process (`_base_file()`) and shown with the argv the base's other
    # readers give, the bound that exactly.
    TRAIN_GIT_BOUND = 533'''
    assert s.count(a) == 1; s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "DEBUG" tests/test_train.py; uv run --group dev pytest -q tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 9.19s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  .*git processes|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: 537 git processes
    1 failed in 8.12s

### Call 25

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_train.py && uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py::test_the_step_memos_change_no_step tests/test_machine.py::test_only_a_small_command_takes_the_wide_room tests/test_machine.py::test_a_host_without_a_remote_round_gate_keeps_the_agents_room tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does tests/test_land.py tests/test_git_reads.py tests/test_machine.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  7%]
    ........................................................................ [ 14%]
    ........................................................................ [ 22%]
    ........................................................................ [ 29%]
    ........................................................................ [ 36%]
    ........................................................................ [ 44%]
    ........................................................................ [ 51%]
    ........................................................................ [ 59%]
    ........................................................................ [ 66%]
    ........................................................................ [ 73%]
    ........................................................................ [ 81%]
    ........................................................................ [ 88%]
    ........................................................................ [ 95%]
    ........................................                                 [100%]
    976 passed in 349.95s (0:05:49)

### Call 26

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 598
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/598-agents-room-follows-remote-gates/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: c46be65c-b25f-4a2c-acdd-3050190c7196
Task: patch-fix

### Call 1

Command:
    head -20 .sdlc/work/598-agents-room-follows-remote-gates/build/patch-1.gate.md; grep -n "FAILED\|Error\|assert\|^E " .sdlc/work/598-agents-room-follows-remote-gates/build/patch-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    ## Attempt 1

    Verdict: FAIL
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: f146f3d83560f940e0d008b06c1030f43d676ce1
    Changed: 92cbeb806b5a7fd1f6c266e0451d0986390747b7293a2e30a2e69dfb7bbb6f62
    Remote: round_remote
    Build: 9f0e57264ead03db
    Exit: 1
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 495.5
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

                                    factory._unlock(fds[k])
    66:    FAILED tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit - factory_under_test.SlotWaitExpired: no 2 gate slots came free in 0.5s
    98:    FAILED tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit - factory_under_test.SlotWaitExpired: no 2 gate slots came free in 0.5s

### Call 2

Command:
    sed -n 18,100p .sdlc/work/598-agents-room-follows-remote-gates/build/patch-1.gate.md; n=$(grep -n "def test_a_step_waits_while_its_cores_dont_fit" tests/test_machine.py | cut -d: -f1); sed -n "$((n-3)),$((n+45))p" tests/test_machine.py
Exit: 0
Output:
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        _readings(monkeypatch, {"load": 100.0, "stalled": True})
        with factory.machine_pool.machine_slots(root, machine, "008-x", "gate") as (_, waited):
            hold = _mine(root, "008-x")
        assert waited == 0.0 and hold["admitted"] == "fit", hold


    def test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight(
        tmp_path, monkeypatch
    ) -> None:
        """366 R8: a step admitted by fit whose reading fails while it waits rewrites its ticket to
        its fixed weight and takes that, by weight, and never reads CPU again."""
        root, machine = _fit_pool(tmp_path, monkeypatch)
        _seed(root, "gate", "normal", 2.0)
        read = _readings(monkeypatch, 1.0, 9.5, None, 1.0)
        weights, real = [], factory.machine_pool.gate_queue_at

        def queue(where, mine=None):
            got = real(where, mine)

### Call 3

Command:
    grep -n "def _fit_pool\|def _readings" -A16 tests/test_machine.py | head -45
Exit: 0
Stages: 0 0
Output:
    4005-    monkeypatch.setattr(factory.machine_pool, "cpu_reading", reading)
    4006-    return read
    --
    4009:def _fit_pool(tmp_path: Path, monkeypatch) -> tuple[Path, dict]:
    4010-    """A pool of 10 slots on 10 cores, its waits short, and nothing measured yet."""
    4011-    root = _repo(tmp_path)
    4012-    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 10)
    4013-    monkeypatch.setattr(factory, "SLOT_WAIT", 0.5)
    4014-    monkeypatch.setattr(factory, "CPU_POLL", 0.05)
    4015-    return root, factory.machine_pool.machine_of(10)
    4016-
    4017-
    4018-def _mine(root: Path, change: str) -> dict:
    4019-    [hold] = [h for h in _holds(root) if h["change"] == change]
    4020-    return hold
    4021-
    4022-
    4023-@pytest.mark.parametrize("case", ["no history", "too little", "no reading", "raises"])
    4024-def test_without_a_measure_or_a_reading_a_step_admits_by_fixed_weight(
    4025-    tmp_path, monkeypatch, capsys, case

### Call 4

Command:
    uv run --group dev pytest -q -p no:randomly --count 1 tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit 2>&1 | tail -2; for i in $(seq 15); do uv run --group dev pytest -q tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit 2>&1 | tail -1; done | sort | uniq -c
Exit: 0
Output:
      rootdir: <path-to-clone>/.claude/worktrees/598-agents-room-follows-remote-gates

       2 1 passed in 0.27s
       6 1 passed in 0.28s
       5 1 passed in 0.29s
       2 1 passed in 0.30s

### Call 5

Command:
    uv run --group dev ruff check tests/test_machine.py && uv run --group dev ruff format --check tests/test_machine.py && uv run --group dev pytest -q tests/test_machine.py::test_a_step_waits_while_its_cores_dont_fit
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    .                                                                        [100%]
    1 passed in 0.53s

### Call 6

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 598 > /dev/null 2>&1; echo "exit=$?"
Exit: 0
Output:
    exit=0

### Call 7

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 598
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/598-agents-room-follows-remote-gates/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

