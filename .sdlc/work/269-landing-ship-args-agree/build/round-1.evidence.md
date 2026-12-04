# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ff58b70-927a-4d0f-b7a5-891c8ac9d2c2
Task: build

### Call 1

Command:
    ls .sdlc/work/269-landing-ship-args-agree && cat .sdlc/work/269-landing-ship-args-agree/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ```bash
    uv run --group dev pytest -q tests/test_land.py tests/test_archive.py tests/test_train.py -n auto
    ./check.sh
    ```

    Healthy output:
    - The R1–R4 and R6 tests pass, including the end-to-end R3 test (skipped only without `uv`).
    - The existing own-script tests in `tests/test_archive.py` (R5) and the close handoff test in
      `tests/test_train.py` (R4) pass unchanged.
    - `./check.sh` ends green: ruff, format, the full pytest run and `claude plugin validate --strict`.

    The person's check: watch the next real factory landing of a change that edits `scripts/sdlc.py`'s
    `ship` or `preflight` (this change itself doesn't, so it can't show it). It should reach
    `state: committed` and close with no hand ship. The `land` output should name no "ran the change's
    own code" for `ship`.

    ?? .sdlc/work/269-landing-ship-args-agree/
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal

### Call 2

Command:
    grep -n "UNSET_FOR_SDLC\|def _sdlc\|SDLC_OWN_SCRIPT\|def sdlc_path" -n plugins/factory/scripts/factory.py && grep -n "_sdlc(\|def _preflight\|def cmd_land\b\|def cmd_land(" plugins/factory/scripts/landing.py && grep -n "OWN_SCRIPT_ENV\|OWN_SCRIPT_CMDS\|def _own_script\|def _run_own" scripts/sdlc.py
Exit: 0
Output:
    7179:UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", "SDLC_OWN_SCRIPT", "VIRTUAL_ENV")
    7241:def sdlc_path(factory: Path = FACTORY_ROOT) -> tuple[Path | None, str | None]:
    7261:def _sdlc(args: list[str], cwd: Path) -> tuple[int, dict | None, str]:
    7269:    env = {k: v for k, v in os.environ.items() if k not in UNSET_FOR_SDLC}
    298:def _preflight(folder: Path, worktree: Path) -> tuple[dict | None, str]:
    300:    _, pre, out = factory._sdlc(["preflight", folder.name], worktree)
    398:    _, data, said = factory._sdlc(["bugs"], worktree)
    1371:        code, _, said = factory._sdlc(["next-entry", "--count", str(want)], root)
    1468:def cmd_land(root: Path, ident: str, by: str) -> int:
    1523:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root)
    1543:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root)
    1601:    _, cfg_out, _ = factory._sdlc(["config"], root)
    1867:    code, closed, said = factory._sdlc(["close", ident], main)
    6059:OWN_SCRIPT_ENV = "SDLC_OWN_SCRIPT"
    6060:OWN_SCRIPT_CMDS = (
    6066:def _own_script(root: Path) -> Path | None:
    6072:        if os.environ.get(OWN_SCRIPT_ENV):
    6092:def _run_own(script: Path, argv: list[str]) -> int | None:
    6103:        env=os.environ | {OWN_SCRIPT_ENV: "ran"},
    12075:    if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS and (own := _own_script(repo_root())):

### Call 3

Command:
    sed -n 7165,7300p plugins/factory/scripts/factory.py && sed -n 6050,6115p scripts/sdlc.py && sed -n 290,310p plugins/factory/scripts/landing.py && sed -n 1468,1560p plugins/factory/scripts/landing.py && sed -n 1855,1875p plugins/factory/scripts/landing.py
Exit: 0
Output:
                done = subprocess.run(
                    ["git", "-C", str(root), "rebase", "-q", "--onto", onto, mine["on"]],
                    capture_output=True, encoding="utf-8", env={**os.environ, "GIT_EDITOR": "true"},
                )  # fmt: skip
                if done.returncode:
                    factory._git(root, "rebase", "--abort")
                    said = (done.stderr or done.stdout).strip()[-300:]
                    why = f"rebasing {folder.name} onto {base} past the Close commits failed: {said}"
                    return _close_stopped(root, folder, why)
                mine["on"] = tip
                write_train(root, state)
        code, closed, said = factory._sdlc(["close", ident], main)
        if named is not None:
            # Landed once the base's tip is this change's `Close`; the next change's close expects
            # that tip, and stacks on this change's stacked commit as it did.
            state, mine = named
            tip = factory._git(main, "rev-parse", f"refs/heads/{state['base']}") or ""
            if tip and factory._git(main, "log", "-1", "--format=%s", tip) == f"Close {folder.name}":
                mine["landed"] = state["expected"] = tip
                state["base_tip"] = mine["stacked"]

### Call 4

Command:
    sed -n 1,80p tests/test_land.py && grep -n "^def \|^from\|^import\|needs_uv\|def _ready" tests/test_land.py | head -80
Exit: 0
Output:
    844:@needs_uv
    846:def test_land_check_words_an_ungated_question(tmp_path, capsys, check) -> None:
    892:def test_intent_parts_quote_the_title_problem_and_outcome(tmp_path) -> None:
    905:def test_the_dialog_shows_each_failed_or_skipped_case() -> None:
    929:def test_the_dialog_shows_each_disposition_and_assumed_decision() -> None:
    971:@needs_uv
    972:def test_a_risky_change_is_never_landed_by_auto_whatever_the_skill_says(tmp_path, capsys) -> None:
    990:@needs_uv
    991:def test_land_close_reads_a_modified_first_path_in_the_folder_as_the_folders(
    1012:@needs_uv
    1013:def test_a_hand_shipped_change_is_not_committed_again(tmp_path, capsys) -> None:
    1039:def _hook(root: Path, says: str | None) -> None:
    1052:@needs_uv
    1053:def test_a_failed_landing_commit_carries_git_s_error(tmp_path, capsys) -> None:
    1063:@needs_uv
    1064:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    1099:def test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected(
    1125:def _ship_calls(monkeypatch) -> list[list[str]]:
    1139:def _flags(args: list[str], flag: str) -> list[str]:
    1144:@needs_uv

### Call 5

Command:
    sed -n 99,190p tests/test_land.py && sed -n 1039,1200p tests/test_land.py
Exit: 0
Output:
        """246, F9 at ship: the snapshot is read with `-z`, so a new file whose name git would quote
        (non-ASCII, or starting with `-`) matches `git status -z`'s raw name and is added, joined to
        its flag (`--add=PATH`), never refused as a stray nor read as an option."""
        root = _repo(tmp_path)
        tree = _ready(root, "quoted", "quoted's one")
        for name in ("naïve.py", "-x.py"):
            (tree / name).write_text("x = 1\n", encoding="utf-8")
        _resnap(tree)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        committed = _git(tree, "-c", "core.quotePath=off", "show", "--name-only", "--format=", "HEAD")
        assert {"naïve.py", "-x.py"} <= set(committed.splitlines()), committed


    @needs_uv
    def test_land_without_a_snapshot_refuses_an_untracked_path(tmp_path, capsys) -> None:
        """246 R8: an untracked path outside the change's own files, with no snapshot of the newest
        build round to say whether the build wrote it, refuses the ship step, naming the path:
        nothing staged, nothing stamped."""
        root = _repo(tmp_path)

### Call 6

Command:
    grep -rn "_sdlc\"\|\"_sdlc\|factory._sdlc\b\|, \"_sdlc\"" tests/ | grep -v "factory._sdlc(\[" | head -40; grep -rn "def _own_repo" -A12 scripts/sdlc.py
Exit: 0
Output:
    tests/test_factory_seed.py:6:`factory._sdlc()`, as the skill does; agents are stand-ins for `_claude()`.
    tests/test_factory_seed.py:584:    real_sdlc = factory._sdlc
    tests/test_factory_seed.py:590:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:653:    real_sdlc, real_rm = factory._sdlc, factory.shutil.rmtree
    tests/test_factory_seed.py:659:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:678:    real_sdlc, real_seeded = factory._sdlc, factory.seeded_intent
    tests/test_factory_seed.py:687:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    scripts/sdlc.py:6000:def _own_repo(main: Path) -> bool:
    scripts/sdlc.py-6001-    """Whether the repo being closed is this plugin's own: its main checkout holds the `sdlc`
    scripts/sdlc.py-6002-    manifest and `scripts/sdlc.py`. Read from its files, never guessed from where a script was
    scripts/sdlc.py-6003-    loaded, so a host is never one."""
    scripts/sdlc.py-6004-    try:
    scripts/sdlc.py-6005-        manifest = json.loads((main / ".claude-plugin" / "plugin.json").read_text("utf-8"))
    scripts/sdlc.py-6006-    except (OSError, ValueError):
    scripts/sdlc.py-6007-        return False
    scripts/sdlc.py-6008-    return (
    scripts/sdlc.py-6009-        isinstance(manifest, dict)
    scripts/sdlc.py-6010-        and manifest.get("name") == "sdlc"
    scripts/sdlc.py-6011-        and (main / "scripts" / "sdlc.py").is_file()
    scripts/sdlc.py-6012-    )

### Call 7

Command:
    sed -n 444,456p tests/test_land.py; sed -n 1690,1702p tests/test_land.py; sed -n 1740,1750p tests/test_land.py; sed -n 1830,1840p tests/test_land.py; sed -n 2990,3010p tests/test_land.py; sed -n 594,600p tests/test_factory_gate.py; sed -n 380,392p tests/test_autopilot.py; grep -n "def sdlc(self" -A3 tests/test_autopilot.py; sed -n 2058,2069p tests/test_autopilot.py; sed -n 198,204p tests/test_factory_decisions.py; grep -n "def sdlc_spy" -A2 tests/test_factory_seed.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "_sdlc", run)
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, None, 9.0, 2.0, None)
        out = _verdicts(root, capsys)
        assert (out["next"], out["assumed"], out["pending"]) == ("approve", ["D2"], [])
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 1 and "D1 isn't a decided line" in out["refusals"][0], out

        monkeypatch.setattr(factory, "_sdlc", lambda args, cwd: (0, {}, ""))
        cfg = factory.load_config(root)[0]
    586:    def sdlc_spy(args, cwd):
    587-        ran.append(args[0])
    588-        return real_sdlc(args, cwd)
    --
    655:    def sdlc_spy(args, cwd):
    656-        order.append(args[0])
    657-        return real_sdlc(args, cwd)
    --
    680:    def sdlc_spy(args, cwd):
    681-        news.extend(args[:1] if args[0] == "new" else [])
    682-        return real_sdlc(args, cwd)

### Call 8

Command:
    sed -n 410,436p tests/test_land.py; grep -n "def _cases_report" -A15 scripts/sdlc.py | head -25; grep -n "def _script_cmd" -A8 scripts/sdlc.py
Exit: 0
Output:
    4061-    evals = root / CASES_DIR
    4062-    if not (_own_repo(home) and evals.is_dir()):
    4063-        return {"available": False}
    4064-    tags = case_tags(evals)
    4065-    out: dict = {"available": True, "cases": tags}
    4066-    if path is not None:
    4067-        trunk = load_config(home)[0]["git"]["base"]
    4068-        found = changed_paths(checkout_of(path), trunk) if trunk else None
    4069-        paths = [p for _, p_, to in (found[1] if found else []) for p in (p_, to) if p]
    4070-        out["scope"] = cases_scope(paths, tags)
    4071-    runs = _case_runs(home)
    6015:def _script_cmd() -> list[str]:
    6016-    """How a copy of this script is run, as the skills run it: `uv run --script`, or this
    6017-    interpreter where there is no `uv`."""
    6018-    uv = shutil.which("uv")
    6019-    return [uv, "run", "--quiet", "--script"] if uv else [sys.executable]
    6020-
    6021-
    6022-def landing_reach(paths: list[str]) -> dict:
    6023-    """What a landed change to this plugin asks of the sessions and hosts running it from a clone:

### Call 9

Command:
    sed -n 80,98p tests/test_land.py; grep -rn "mark.portable" tests/test_land.py | head -3
Exit: 0
Output:
        assert factory.sdlc_path(mine) == (theirs / "scripts" / "sdlc.py", None)
        older = cache / "sdlc-factory" / "1.8.0"
        _plugin(older, "sdlc-factory", "1.8.0")
        found, why = factory.sdlc_path(older)
        assert found is None and "no sdlc 1.8.0" in why, "never another version's"
        clone = tmp_path / "clone"
        _plugin(clone, "sdlc", "1.7.0")
        (clone / "scripts").mkdir()
        (clone / "scripts" / "sdlc.py").write_text("", encoding="utf-8")
        _plugin(clone / "plugins" / "factory", "sdlc-factory", "1.8.0")
        found, why = factory.sdlc_path(clone / "plugins" / "factory")
        assert found is None and "version 1.7.0" in why and "one version" in why


    # ---------------------------------------------------------------- the message


    tests/test_land.py:2636:@pytest.mark.portable
    tests/test_land.py:3451:@pytest.mark.portable
    tests/test_land.py:3598:@pytest.mark.portable

### Call 10

Command:
    uv run --group dev pytest -q tests/test_land.py -k "own_script_variable or pinned_sdlc_call" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_land.py:121: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_the_factory_names_the_own_script_variable_as_sdlc_does
    FAILED tests/test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff
    2 failed, 116 deselected in 3.99s

### Call 11

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''# The environment a landing step runs `sdlc.py` in: without a flag that would stop close handing
    # itself to the main checkout's script, or ship to the change's own, and without this session's
    # virtualenv, so `uv` builds the script's own.
    UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", "SDLC_OWN_SCRIPT", "VIRTUAL_ENV")'''
    new='''# The variable that stops `sdlc.py`'s own-script handoff: a copy of its `OWN_SCRIPT_ENV`, pinned.
    OWN_SCRIPT_ENV = "SDLC_OWN_SCRIPT"
    # The environment a landing step runs `sdlc.py` in: without a flag that would stop close handing
    # itself to the main checkout's script and then the merged one, and without this session's
    # virtualenv, so `uv` builds the script's own. The landing's `ship` and `preflight` are pinned
    # (`_sdlc(..., pinned=True)`) to this factory's own version, never the change's, so the half of a
    # landing that calls them and the half that answers always come from one tree (269).
    UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV")'''
    assert old in s; s=s.replace(old,new)
    old='''def _sdlc(args: list[str], cwd: Path) -> tuple[int, dict | None, str]:
        """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
        JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin."""'''
    new='''def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False) -> tuple[int, dict | None, str]:
        """Run `sdlc.py <args>` of this factory's own version from `cwd`, and return its exit, its
        JSON when it printed one, and its output. Text mode in UTF-8, no shell, nothing on stdin.
        `pinned` stops `sdlc.py` handing the command to a change's own `scripts/` (`OWN_SCRIPT_ENV`),
        so this version answers it too."""'''
    assert old in s; s=s.replace(old,new)
    old='''    env = {k: v for k, v in os.environ.items() if k not in UNSET_FOR_SDLC}
        try:
            done = subprocess.run(
                [*argv, str(path), *args]'''
    new='''    env = {k: v for k, v in os.environ.items() if k not in UNSET_FOR_SDLC}
        if pinned:
            env[OWN_SCRIPT_ENV] = "factory"
        try:
            done = subprocess.run(
                [*argv, str(path), *args]'''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "own_script_variable or pinned_sdlc_call" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed, 116 deselected in 1.50s

### Call 12

Command:
    grep -n "def _stack\b\|def _stack(" -A25 tests/test_land.py | head -40
Exit: 0
Output:
    2453-    assert (code, out["state"]) == (0, "committed"), out
    2454-    _train(root, capsys, [tree], by)
    2455-    code, reading = _run(capsys, factory.landing.cmd_train, root)
    2456-    if reading["next"] != "stack":
    2457-        return reading
    2458-    code, out = _run(capsys, factory.landing.cmd_resolve, tree, num, False, onto=reading["onto"])
    2459-    assert code == 0, out
    2460-    return out
    2461-
    2462-
    2463-@needs_uv
    2464-def test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone(
    2465-    tmp_path, capsys
    2466-) -> None:
    2467-    """103 R13: a batch with acceptance checks, an undone note and an irreversible path (two
    2468-    changes: one with the checks and the note, one with the path) lands behind the person's one
    2469-    yes through `factory.py` alone: every change closed on main, the carried seed in the
    2470-    register, `How to recover:` in the commit."""
    2471-    root = _repo(tmp_path)
    2472-    _config(root, '[review]\nirreversible = ["deploy/"]\n')

### Call 13

Command:
    uv run --group dev pytest -q tests/test_land.py -k "pins_every_ship or own_script_command_is_pinned" 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
            the rerun after a failed commit) are pinned to the factory's own version; its `close` is
    E       AssertionError: [('preflight', False), ('ship', False), ('config', False), ('preflight', False), ('ship', False), ('config', False), ...]
    E       assert [False, False] == [True, True]
    E
    E         At index 0 diff: False != True
    E         Use -v to get more diff
    E       AssertionError: ['preflight at line 300', 'ship at line 1523', 'ship at line 1543']
    E       assert ['preflight a...at line 1543'] == []
    E
    E         Left contains 3 more items, first extra item: 'preflight at line 300'

### Call 14

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    a='factory._sdlc(["preflight", folder.name], worktree)'
    assert s.count(a)==1; s=s.replace(a,'factory._sdlc(["preflight", folder.name], worktree, pinned=True)')
    a='factory._sdlc(["ship", folder.name, *flags], root)'
    assert s.count(a)==2; s=s.replace(a,'factory._sdlc(["ship", folder.name, *flags], root, pinned=True)')
    open(p,'w',newline='\n').write(s)
    p='tests/test_land.py'
    s=open(p).read()
    a='''    def fake(args: list[str], cwd: Path):
            code, data, out = real(args, cwd)
            if args[0] == "preflight"'''
    assert a in s; s=s.replace(a,'''    def fake(args: list[str], cwd: Path, **kw):
            code, data, out = real(args, cwd, **kw)
            if args[0] == "preflight"''')
    a='''    def recording(args, cwd):
            if args[:1] == ["ship"]:
                calls.append(list(args))
            return real(args, cwd)'''
    assert a in s; s=s.replace(a,'''    def recording(args, cwd, **kw):
            if args[:1] == ["ship"]:
                calls.append(list(args))
            return real(args, cwd, **kw)''')
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "pinned=True" plugins/factory/scripts/landing.py; uv run --group dev pytest -q tests/test_land.py -k "pins_every_ship or own_script_command_is_pinned" 2>&1 | tail -2
Exit: 0
Output:
    300:    _, pre, out = factory._sdlc(["preflight", folder.name], worktree, pinned=True)
    1523:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
    1543:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
    ..                                                                       [100%]
    2 passed, 118 deselected in 7.89s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_land.py -k "new_flag_lands" 2>&1 | grep -E "^E  |passed|failed" | head; sed -i '' 's/        env\[OWN_SCRIPT_ENV\] = "factory"/        pass  # TEMP/' plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_land.py -k "new_flag_lands" 2>&1 | grep -E "^E  |passed|failed" | head -4; sed -i '' 's/        pass  # TEMP/        env[OWN_SCRIPT_ENV] = "factory"/' plugins/factory/scripts/factory.py && git diff --stat
Exit: 0
Output:
    1 passed, 120 deselected in 3.79s
    E       AssertionError: {'change': '001-new-flag', 'state': 'refused', 'refusals': ["preflight couldn't be read: ran the change's own code: /p...on/pytest-1769/test_a_change_whose_ship_wants0/host/.claude/worktrees/001-new-flag/scripts/sdlc
    E       assert (1, 'refused') == (0, 'committed')
    E
    E         At index 0 diff: 1 != 0
     plugins/factory/scripts/factory.py |  18 ++++--
     plugins/factory/scripts/landing.py |   6 +-
     tests/test_land.py                 | 126 +++++++++++++++++++++++++++++++++++--
     3 files changed, 138 insertions(+), 12 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 16

Command:
    grep -n "runs its own script where it" -A14 docs/CONTRIBUTING.md; grep -n "own \`ship\`\|sdlc\`'s own\|own version" plugins/factory/README.md | head
Exit: 0
Output:
    67-half-built script never blocks a stage; one that runs but is wrong is skipped with
    68-`SDLC_OWN_SCRIPT=off` before the command. Skill text has no handoff: `/reload-plugins` it.
    69-
    70-## The gate
    71-
    72-```bash
    73-./check.sh                                    # ruff, the formatter check, pytest -n "${SDLC_CPUS:-auto}", claude plugin validate --strict
    74-uv run --group dev pytest -q -n auto          # tests only, across the machine's cores
    75-uv run --group dev pytest tests/test_sdlc.py::test_name -q   # one test
    76-uv run --group dev ruff format .              # fix formatting
    77-```
    7:and ship and close stay `sdlc`'s own code, run by the person or, for a batch, by
    100:  `sdlc`'s own `ship` and `close` (`factory.py` runs the `sdlc.py` of its own version, beside it,
    179:commits, through `sdlc`'s own ship, and pushes, through its close. **Under the factory,
    188:  change's branch up to the base branch through `sdlc`'s own `base` (and its `resolve` when the base
    315:  `build/round-<P>.upgraded.md` and has `sdlc`'s own `sdlc.py upgrade` set `tier: 2` and `stage:
    804:or cleared past its deadline (`park --clear`); a Tier 1 change upgraded to Tier 2 on your answer (`upgrade`, through `sdlc`'s own
    811:brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); a seed's private draft
    813:(`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    830:--json`, `new` and `sync`) and autopilot (`new`, `status --json`, `config`) alone it runs the `sdlc.py` of its own version, beside it (`sdlc-path`: the clone's, or

### Call 17

Command:
    sed -n 98,104p plugins/factory/README.md
Exit: 0
Output:
      changes as one batch, in that order, each shipped with the impact its approver proposed and
      the nits on its intent's or spec's `Nits taken in:` line retired, committed, and landed as a **train**, through
      `sdlc`'s own `ship` and `close` (`factory.py` runs the `sdlc.py` of its own version, beside it,
      never a copy). The train stacks each change on the one before it, in order, on the base
      branch; a stack that conflicts goes to the `resolver`, an agent of its own given every change's
      spec and diff, which may edit only the conflicted files, and every reviewer at that change's depth
      checks the resolution before it lands. The base branch's gate runs once, at the stack's tip; a red

### Call 18

Command:
    python3 - <<'EOF'
    p='docs/CONTRIBUTING.md'
    s=open(p).read()
    a="`SDLC_OWN_SCRIPT=off` before the command. Skill text has no handoff: `/reload-plugins` it.\n"
    assert a in s
    s=s.replace(a,"`SDLC_OWN_SCRIPT=off` before the command. A factory landing runs `ship` and `preflight` from\nits own version, never the change's, so the landing and the `ship` it runs always agree; to run\nthe change's own `ship`, ship it by hand. Skill text has no handoff: `/reload-plugins` it.\n")
    open(p,'w',newline='\n').write(s)
    p='plugins/factory/README.md'
    s=open(p).read()
    a="beside it,\n  never a copy). The train"
    assert a in s
    s=s.replace(a,"beside it,\n  never a copy, and pins its `ship` and `preflight` to it: in the plugin's own repo they never hand\n  off to a change's own `scripts/`, so a change to `ship`'s arguments lands like any other). The train")
    open(p,'w',newline='\n').write(s)
    EOF
    git diff docs plugins/factory/README.md | head -30
Exit: 0
Output:
    +`SDLC_OWN_SCRIPT=off` before the command. A factory landing runs `ship` and `preflight` from
    +its own version, never the change's, so the landing and the `ship` it runs always agree; to run
    +the change's own `ship`, ship it by hand. Skill text has no handoff: `/reload-plugins` it.

     ## The gate

    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index fe92384..3e37028 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -98,7 +98,8 @@ reviewing, and deciding whether to escalate.
       changes as one batch, in that order, each shipped with the impact its approver proposed and
       the nits on its intent's or spec's `Nits taken in:` line retired, committed, and landed as a **train**, through
       `sdlc`'s own `ship` and `close` (`factory.py` runs the `sdlc.py` of its own version, beside it,
    -  never a copy). The train stacks each change on the one before it, in order, on the base
    +  never a copy, and pins its `ship` and `preflight` to it: in the plugin's own repo they never hand
    +  off to a change's own `scripts/`, so a change to `ship`'s arguments lands like any other). The train stacks each change on the one before it, in order, on the base
       branch; a stack that conflicts goes to the `resolver`, an agent of its own given every change's
       spec and diff, which may edit only the conflicted files, and every reviewer at that change's depth
       checks the resolution before it lands. The base branch's gate runs once, at the stack's tip; a red

### Call 19

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    a="lands like any other). The train stacks each change on the one before it, in order, on the base\n  branch;"
    assert a in s
    s=s.replace(a,"lands like any other).\n  The train stacks each change on the one before it, in order, on the base branch;")
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    5 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/README.md. Call Read before editing.]

### Call 20

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_archive.py tests/test_factory_gate.py tests/test_factory_decisions.py tests/test_autopilot.py tests/test_factory_seed.py tests/test_modules.py tests/test_feature_map.py 2>&1 | tail -4
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bwcjkk8i1). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-269-landing-ship-args-agree/3ff5

### Call 21

Command:
    for i in $(seq 110); do grep -qE "passed|failed|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-269-landing-ship-args-agree/3ff58b70-927a-4d0f-b7a5-891c8ac9d2c2/tasks/bwcjkk8i1.output 2>/dev/null && break; sleep 5; done; cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-269-landing-ship-args-agree/3ff58b70-927a-4d0f-b7a5-891c8ac9d2c2/tasks/bwcjkk8i1.output | tail -8
Exit: 0
Output:
    plugins/factory/scripts/landing.py:300: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_superseded_default_is_neither_assumed_nor_a_signal_nor_a_decision
    1 failed, 884 passed, 1 skipped in 978.21s (0:16:18)

    [exited with code 0]

### Call 22

Command:
    sed -i '' '203s/lambda args, cwd: (0, {}, "")/lambda args, cwd, **kw: (0, {}, "")/' tests/test_factory_decisions.py && sed -n 203p tests/test_factory_decisions.py && grep -n "^def test_a_superseded_default_is_neither" tests/test_factory_decisions.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (0, {}, ""))
    187:def test_a_superseded_default_is_neither_assumed_nor_a_signal_nor_a_decision(

### Call 23

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py::test_a_superseded_default_is_neither_assumed_nor_a_signal_nor_a_decision
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 6.70s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_factory_names_the_own_script_variable_as_sdlc_does tests/test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff tests/test_land.py::test_the_landing_pins_every_ship_and_preflight_and_never_close tests/test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory tests/test_land.py::test_every_landing_call_to_an_own_script_command_is_pinned tests/test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold tests/test_archive.py::test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it tests/test_archive.py::test_a_change_that_edits_scripts_runs_its_own tests/test_archive.py::test_a_host_never_runs_a_changes_own_script tests/test_land.py::test_land_commits_the_builds_new_file_and_refuses_a_stray
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ................                                                         [100%]
    16 passed in 13.66s

### Call 25

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    361 files already formatted

