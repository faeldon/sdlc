# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc8ccdf4-cb96-4f20-a257-bd214137ee3d
Task: build

### Call 1

Command:
    ls .sdlc/work/345-surface-supervised-calls/ && cat .sdlc/work/345-surface-supervised-calls/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ```bash
    uv run --group dev pytest tests/test_surface.py -q     # R1–R9: every test passes, the new ones included
    ./check.sh                                             # R10: ruff, format, the full pytest run, plugin validate; exits 0
    ```

    A healthy run shows `test_surface.py` all passed. `check.sh` ends with no failures and `claude plugin validate --strict` reports the plugin valid.

    For the person, on this repo's real history: `uv run --quiet --script scripts/sdlc.py retro` (read-only JSON). Read `surface.retire.items`:
    - `sdlc.py:groups` and `factory.py:write-spec` are absent.
    - `sdlc.py:mark-spec` is absent unless `/sdlc:spec` ran, recorded, in each counted window.
    - `sdlc.py:lookup` is absent unless `/sdlc:spec` or a by-hand `/sdlc:intent` ran recorded in three measured windows.
    - `sdlc:spec`, `sdlc-factory:spec`, `sdlc.py:findings` and `sdlc.py:next` remain if still unused.

    In `surface.items`, each of the five carries its `state` and, when `unmeasured`, its `why`. `surface.share.commands` may rise, because idle commands leave the denominator. That is the intended change in what counts as unused, not in the for

    ?? .sdlc/work/345-surface-supervised-calls/
    b4d62d2a Close 344-rework-spend-by-cause
    dea56d19 A factory change's rework spend is split by what sent the build back
    df058679 Close 343-idle-and-rest-causes

### Call 2

Command:
    grep -n "SKILL_RUNS\|_WHY\|def _callers\|def _states\|def _retire\|def _skill_where\|def _uses\|def _inventory" scripts/retro.py | head -60; ls .sdlc/work/345-surface-supervised-calls/runs
Exit: 0
Output:
    3580:            why = OUTSIDE_WHY
    3582:            why = None if recorded[kind] else UNRECORDED_WHY
    3597:                why = UNRECORDED_WHY if UNRECORDED_WHY in whys else UNSEEN_READ_WHY
    3678:def _retire(
    3684:    nor breaking its run; an item whose use is never recorded (`OUTSIDE_WHY`, `NO_CALLER_WHY`,
    3685:    and a key's `UNSEEN_READ_WHY`) is never a candidate. The walk back stops once every item is
    3691:    never = (OUTSIDE_WHY, NO_CALLER_WHY, UNSEEN_READ_WHY)
    4788:OWN_ONLY_WHY = "read only in the plugin's own repo"
    4789:NO_LIST_WHY = "no host list"
    4881:        *TIERS, "unknown", *WAYS, *UNREADABLE, "read", "unmeasured", OWN_ONLY_WHY, NO_LIST_WHY,
    5110:        return {"state": "unmeasured", "why": OWN_ONLY_WHY}
    5113:        return {"state": "unmeasured", "why": NO_LIST_WHY}
    5176:    if not hosts or hosts.get("why") == OWN_ONLY_WHY:
    5215:        print(f"Hosts are {OWN_ONLY_WHY}; nothing is read here.")
    builder.sessions
    costs.jsonl
    held.md
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 3

Command:
    sed -n 3165,3320p scripts/retro.py && sed -n 3535,3760p scripts/retro.py
Exit: 0
Output:
        """What setup left in the host, on the base branch: the paths `setup.json` says it created,
        the keys the config sets, and the lines of `.sdlc/`'s tracked files but the change folders,
        the reports and the retrospectives. None, with why, without a `setup.json`."""
        text = sdlc._git(home, "show", f"{trunk}:{sdlc.MANIFEST}") if trunk else None
        try:
            manifest = json.loads(text) if text else None
        except ValueError:
            manifest = None
        if not isinstance(manifest, dict):
            return None, f"no {sdlc.MANIFEST} on the base branch"
        left_out = (
            f"{sdlc.work_rel(home)}/",
            f"{sdlc.HOST_DIR}/{RETROS}/",
            f"{sdlc.REPORTS}/",
        )
        lines = _lines_under(home, trunk, [f"{sdlc.HOST_DIR}/"])
        created = manifest.get("created")
        return {
            "created": len(created) if isinstance(created, list) else 0,
            "keys": len(_keys_set(home, trunk) or ()),

### Call 4

Command:
    sed -n 3500,3540p scripts/retro.py; grep -n "def _key_readers" -A30 scripts/retro.py | head -50; wc -l tests/test_surface.py; grep -n "^def \|^    def " tests/test_surface.py | head -80
Exit: 0
Output:
    352:def test_the_scan_tells_every_run_reads_from_branch_reads() -> None:
    371:def test_surface_keys_say_when_they_are_read(tmp_path: Path, monkeypatch) -> None:
    401:def test_git_base_and_push_are_read_by_the_commands_that_load_the_config() -> None:
    412:def test_every_key_has_a_reader() -> None:
    420:def test_a_key_is_used_when_a_reader_of_it_ran(tmp_path: Path) -> None:
    438:def test_an_unrecorded_item_is_never_unused(tmp_path: Path, monkeypatch) -> None:
    459:def test_a_supervised_skills_calls_are_unmeasured(tmp_path: Path, monkeypatch) -> None:
    470:def test_every_skill_says_where_it_runs() -> None:
    486:def test_the_share_leaves_out_the_unmeasured(tmp_path: Path) -> None:
    507:def _windows(root: Path, *closes: tuple[str, ...]) -> None:
    515:def _retire(root: Path) -> tuple[set[str], int]:
    520:def test_retire_needs_n_unused_windows(tmp_path: Path) -> None:
    538:def test_an_item_unmeasured_in_one_of_n_windows_is_not_named(tmp_path: Path) -> None:
    545:def test_the_walk_stops_where_a_kind_was_not_yet_counted(tmp_path: Path) -> None:
    556:def test_a_key_its_readers_use_is_never_a_retire_candidate(tmp_path: Path, monkeypatch) -> None:
    568:def test_retire_with_too_few_windows_names_nothing(tmp_path: Path) -> None:
    580:def test_footprint_counts_what_setup_left(tmp_path: Path) -> None:
    603:def _release(root: Path, version: str, commands: list[str], skills: list[str], keys: int) -> None:
    619:def test_growth_reads_each_release_tag(tmp_path: Path, monkeypatch) -> None:
    652:def test_a_tag_before_the_registry_has_no_commands(tmp_path: Path) -> None:

### Call 5

Command:
    sed -n 1,120p tests/test_surface.py; sed -n 190,222p tests/test_surface.py; sed -n 415,580p tests/test_surface.py
Exit: 0
Output:
        _windows(root, (SKILLS, TOOLS), (SKILLS, TOOLS), (SKILLS, TOOLS))
        names, _ = _retire(root)
        assert "made.up" in names
        assert not {"git.base", "git.push"} & names
        assert "release.after_bump" not in names, "read only where no record shows it"


    def test_retire_with_too_few_windows_names_nothing(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", SKILLS, TOOLS)
        _record(root, "2026-10-05")
        _close(root, "002-keep-one-draft", SKILLS, TOOLS)
        retire = _surface(root)["retire"]
        assert retire["items"] == [] and retire["windows"] == 2


    # ---------------------------------------------------------------- R9: footprint


    def test_footprint_counts_what_setup_left(tmp_path: Path) -> None:

### Call 6

Command:
    uv run --quiet --group dev python -c "
    import importlib.util,sys
    s=importlib.util.spec_from_file_location('s','scripts/sdlc.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    c=m.retro._callers(True)
    for k in ['sdlc.py:status','sdlc.py:groups','sdlc.py:lookup','sdlc.py:mark-spec','factory.py:write-spec','sdlc.py:ship']: print(k, sorted(c.get(k,())))
    "; ls skills/intent; grep -rn "## \|Surface\|surface\|unmeasured" docs/REFERENCE.md | grep -in "surface\|unmeasured" | head
Exit: 0
Output:
    sdlc.py:status ['sdlc:idea', 'sdlc:intent', 'sdlc:ship', 'sdlc:spec', 'sdlc:status']
    sdlc.py:groups ['sdlc:intent']
    sdlc.py:lookup ['sdlc:intent', 'sdlc:spec']
    sdlc.py:mark-spec ['sdlc:spec']
    factory.py:write-spec ['sdlc-factory:build', 'sdlc-factory:spec']
    sdlc.py:ship ['sdlc:ship']
    batch.md
    SKILL.md
    29:docs/REFERENCE.md:1421:is; and `measured` and `unmeasured`, the changes with and without the line, which move no figure.
    30:docs/REFERENCE.md:1455:share of `n`, the changes classed; `unmeasured` are those no rule classes (an unreadable impact
    31:docs/REFERENCE.md:1466:dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
    33:docs/REFERENCE.md:1517:Its `surface` is how much of the plugin the window used, read-only like the rest. `items` lists
    34:docs/REFERENCE.md:1521:`uses` and a `state`: `used`; `unused`, only where a record could have shown it; or `unmeasured`,
    35:docs/REFERENCE.md:1537:record could show didn't run, or nothing reads it; `unmeasured` when every reader runs where no
    36:docs/REFERENCE.md:1540:so a command only those skills run is unmeasured; one an agent ran is still used. `share` is used
    37:docs/REFERENCE.md:1541:over used and unused, per kind (`skills`, `commands`, `keys`) and `overall`, the unmeasured in
    39:docs/REFERENCE.md:1614:in `unmeasured`: it needs per-test coverage or mutation results no host records here.
    41:docs/REFERENCE.md:1658:overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is.

### Call 7

Command:
    sed -n 1515,1560p docs/REFERENCE.md
Exit: 0
Output:
    over used and unused, per kind (`skills`, `commands`, `keys`) and `overall`, the unmeasured in
    neither, beside `coverage` and `missing_because`: the window's changes whose `Close` carries
    `Sdlc-Skill` or `Sdlc-Tool` lines. `retire` names each item unused in each of the last
    `RETIRE_AFTER` (3) windows that measured it, the current one first: a window that couldn't
    measure it is passed over, and the walk back stops for a kind at a window closed before that kind
    was counted. Its `windows` says how many windows the answer rests on, the windows actually read:
    below `RETIRE_AFTER` when every item was decided early (each used, or never a candidate), and no
    candidate is hidden then; with fewer than three measured, it names nothing. `footprint` is what
    setup left: the paths `.sdlc/setup.json`'s
    `created` names, the keys the config sets, and the lines of the tracked files under `.sdlc/` but
    the change folders, `retros/` and `reports/`, all on the base branch; with no `setup.json` it is
    null and `why.footprint` says so. `growth`, in the plugin's own repo only (null elsewhere, with
    `why.growth`), is one row per release tag in the window and the tag before the first: `skills`,
    `commands`, `keys` (from that tag's `setup.json`) and `doc_lines`, each read at the tag and null
    where it can't be, their `change` since the row before, and `capability`, the `major` and `minor`
    changes between the two tags. `docs/FEATURES.md` maps the features these count.

    Its `architecture` is where the code is going, from git alone, for any language. Each closed
    change carries `added`, `deleted` and `by_kind`: its lines and files as `code`, `tests` or `docs`.
    A path is tests when a directory in it is `test`, `tests`, `spec` or `__tests__`, or its name

### Call 8

Command:
    grep -rn "SKILL_RUNS\|_skill_where\|_callers(" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/\|^./.claude/" ; grep -n "groups\|EnterWorktree" skills/intent/batch.md | head; cat .sdlc/work/345-surface-supervised-calls/runs/held.md
Exit: 0
Output:
    .sdlc/work/345-surface-supervised-calls/spec.md:39:R8. `test_every_skill_says_where_it_runs` is extended. Every `SKILL_RUNS` key must be a skill folder's `plugin:name`, or `plugin:name/<file>.md` naming a file other than `SKILL.md` in that
    .sdlc/work/345-surface-supervised-calls/spec.md:48:- `_states()` in `scripts/retro.py` calls a command `OUTSIDE_WHY` only when every caller in `_callers()` is a skill whose `_skill_where()` isn't `inside`. Any one `inside` caller makes zero
    .sdlc/work/345-surface-supervised-calls/spec.md:49:- `_callers()` adds a call to the skill whatever file of the skill's folder it is in.
    .sdlc/work/345-surface-supervised-calls/spec.md:70:**Side-file sites (R1).** `_callers()` keeps its shape, `dict[str, set[str]]`. A value is a site: `plugin:skill` for `SKILL.md` and unclassed side files, or `plugin:skill/<file>.md` when `S
    .sdlc/work/345-surface-supervised-calls/spec.md:94:- Ask first: classing any other side file or skill in `SKILL_RUNS`, or changing `RETIRE_AFTER`.
    .sdlc/work/345-surface-supervised-calls/spec.md:103:- **`surface` is built from the code, never a hand-kept list** (AGENTS.md, *Retrospectives*). The new `SKILL_RUNS` key classes a file by where it runs, as the existing keys class skills. I
    .sdlc/work/345-surface-supervised-calls/spec.md:106:- **`factory.py` is read as text, never run.** `_callers()` reads only skill markdown, and the factory's commands still come from `COMMAND_RE`.
    .sdlc/work/345-surface-supervised-calls/spec.md:112:  - `_states()`' and `_retire()`'s docstrings and the `SKILL_RUNS` comment are updated in the same diff.
    10:Split the argument on `;` into groups, in order. Each group is one or more register ids, then
    18:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groups "<group>" "<group>"
    27:takes, a group with no id, a tier that isn't 1 or 2, a slug two groups share, an `after` naming no
    54:`leave one out` and `edit one` take the person's answer: run `groups` again without that group, or
    63:1. When it has an `after`, run `groups` again with the whole batch: its `depends_on` is now the
    71:Never `EnterWorktree`. **A refusal from `new` stops the run there:** the changes made so far are
    HELD: 341
    SINCE: 2026-12-12T01:12:02Z
    APPROVES: build
    RUN: 2c5383c100c3f7d19b2c416d0a73279239115fd583e263e2297c1dd2c4c91a51
    SEEN: 343
    RELEASED: 2026-12-12T11:32:37Z

### Call 9

Command:
    uv run --group dev pytest -q tests/test_surface.py::test_every_skill_says_where_it_runs tests/test_surface.py::test_a_batch_only_call_runs_outside 2>&1 | tail -5
Exit: 0
Output:
    tests/test_surface.py:495: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_surface.py::test_a_batch_only_call_runs_outside - KeyError:...
    1 failed, 1 passed in 46.22s

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    t = p.read_text()
    old_c = """# Every other skill is `inside`: its run and its calls are the change's.
    SKILL_RUNS = {
        "sdlc:bug": "outside","""
    new_c = """# Every other skill is `inside`: its run and its calls are the change's. A side file a skill runs
    # somewhere else of its own is keyed `plugin:skill/<file>.md` (345): `/sdlc:intent`'s batch never
    # enters a worktree, so no change keeps its session, though the intent's own run is recorded.
    SKILL_RUNS = {
        "sdlc:bug": "outside","""
    assert old_c in t; t = t.replace(old_c, new_c)
    old = """    "sdlc:idea": "outside",
        "sdlc:publish": "outside","""
    new = """    "sdlc:idea": "outside",
        "sdlc:intent/batch.md": "outside",
        "sdlc:publish": "outside","""
    assert old in t; t = t.replace(old, new)
    old = '''def _skill_where(name: str) -> str:
        """`inside`, `supervised` or `outside`: whether a skill's run, and its calls, are counted."""
        return SKILL_RUNS.get(name, "inside")'''
    new = '''def _skill_where(name: str) -> str:
        """`inside`, `supervised` or `outside`: whether a skill's run, and its calls, are counted. A
        call site (`_callers()`) is looked up itself, then as its skill, the part before `/`."""
        return SKILL_RUNS.get(name) or SKILL_RUNS.get(name.partition("/")[0], "inside")'''
    assert old in t; t = t.replace(old, new)
    old = '''    """Each script command's callers: the skills whose bash blocks, `SKILL.md` and side files,
        run it (`sdlc.bash_commands()`, as `prose_metrics()` reads them)."""
        found: dict[str, set[str]] = {}
        for skill, folder in _skill_dirs(factory):
            for path in sorted(folder.glob("*.md")):
                for line in sdlc.bash_commands(path.read_text(encoding="utf-8")):
                    for script, cmd in SCRIPT_CALL_RE.findall(line):
                        found.setdefault(f"{script}:{cmd}", set()).add(skill)'''
    new = '''    """Each script command's call sites: the skills whose bash blocks, `SKILL.md` and side files,
        run it (`sdlc.bash_commands()`, as `prose_metrics()` reads them), a side file `SKILL_RUNS`
        classes as its own site, `plugin:skill/<file>.md` (345 R1)."""
        found: dict[str, set[str]] = {}
        for skill, folder in _skill_dirs(factory):
            for path in sorted(folder.glob("*.md")):
                site = f"{skill}/{path.name}"
                site = site if site in SKILL_RUNS else skill
                for line in sdlc.bash_commands(path.read_text(encoding="utf-8")):
                    for script, cmd in SCRIPT_CALL_RE.findall(line):
                        found.setdefault(f"{script}:{cmd}", set()).add(site)'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_surface.py::test_every_skill_says_where_it_runs tests/test_surface.py::test_a_batch_only_call_runs_outside 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 3.39s

### Call 11

Command:
    mkdir -p /tmp/r8 && cat > /tmp/r8/conftest_probe.py <<'EOF'
    import tests.test_surface as t
    t.sdlc.retro.SKILL_RUNS["sdlc:intent/nope.md"] = "outside"
    try:
        t.test_every_skill_says_where_it_runs(); print("PASSED (bad)")
    except AssertionError as e:
        print("FAILED as expected:", e)
    EOF
    uv run --group dev python /tmp/r8/conftest_probe.py 2>&1 | tail -2
Exit: 0
Output:
        import tests.test_surface as t
    ModuleNotFoundError: No module named 'tests'

### Call 12

Command:
    PYTHONPATH=. uv run --group dev python /tmp/r8/conftest_probe.py 2>&1 | tail -2; rm -rf /tmp/r8
Exit: 0
Output:
    FAILED as expected: sdlc:intent/nope.md names no side file

### Call 13

Command:
    uv run --group dev pytest -q tests/test_surface.py -k "idle or recorded_callers or recorded_caller_ran or without_skill_lines or own_runs" 2>&1 | tail -10
Exit: 0
Output:
    >       assert "sdlc.py:mark-spec" in names and windows == 4
    E       AssertionError: assert ('sdlc.py:mark-spec' in {'commands.close_list', 'commands.round_check', 'commands.worktree_setup', 'metrics.idle_minutes', 'metrics.stop_allowance', 'metrics.transcripts', ...} and 3 == 4)

    tests/test_surface.py:653: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_surface.py::test_a_command_whose_recorded_callers_never_ran_is_unmeasured
    FAILED tests/test_surface.py::test_a_window_without_skill_lines_measures_no_idle_command
    FAILED tests/test_surface.py::test_a_key_read_only_by_idle_commands_is_passed_over
    FAILED tests/test_surface.py::test_an_idle_window_is_passed_over_in_the_retire_walk
    4 failed, 2 passed, 29 deselected in 6.13s

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    t = p.read_text()
    old = '''# A key whose every reader, command or skill, runs where no record shows its use.
    UNSEEN_READ_WHY = "read only where no record shows it"
    '''
    new = '''# A key whose every reader, command or skill, runs where no record shows its use.
    UNSEEN_READ_WHY = "read only where no record shows it"
    # A command no call counted whose every caller that records its calls didn't run in the window
    # (345): a window's why, like `UNRECORDED_WHY`, so the retire walk passes the window over.
    IDLE_CALLER_WHY = "no skill that records its calls ran"
    '''
    assert old in t; t = t.replace(old, new)
    old = '''    """Each item with its `uses` and `state` in one window: `used` when anything counted it;
        `unmeasured`, with its `why`, when nothing could have (run outside a change, run by no skill,
        or recorded by no change in the window); `unused` only where a record could have shown it.
        A key's uses are the config setting it (1) and its `readers`' uses (`_key_readers()`); unused
        is a reader a record could show not running, or no reader at all; unmeasured otherwise, with
        `no change recorded it` when that is a reader's why, else `UNSEEN_READ_WHY`."""
        uses = _uses(changes)
        recorded = {k: any(_recorded(c, k) for c in changes) for k in ("skill", "command")}

        def measured(kind: str, name: str) -> tuple[int, str | None]:
            if kind == "skill" and _skill_where(name) == "outside":
                why = OUTSIDE_WHY
            elif kind == "command" and not callers.get(name):
                why = NO_CALLER_WHY
            elif kind == "command" and all(_skill_where(s) != "inside" for s in callers[name]):
                why = OUTSIDE_WHY
            else:
                why = None if recorded[kind] else UNRECORDED_WHY
            return uses[(kind, name)], why
    '''
    new = '''    """Each item with its `uses` and `state` in one window: `used` when anything counted it;
        `unmeasured`, with its `why`, when nothing could have (run outside a change, run by no skill,
        or recorded by no change in the window); `unused` only where a record could have shown it.
        A command nothing called is unused only when a caller that records its calls (an `inside`
        site of `callers`) ran in the window (345): with no `Sdlc-Skill` line in the window that can't
        be known (`UNRECORDED_WHY`), and with none of them run it is `IDLE_CALLER_WHY`.
        A key's uses are the config setting it (1) and its `readers`' uses (`_key_readers()`); unused
        is a reader a record could show not running, or no reader at all; unmeasured otherwise, with
        `no change recorded it` when that is a reader's why, else `IDLE_CALLER_WHY` when that is,
        else `UNSEEN_READ_WHY`."""
        uses = _uses(changes)
        recorded = {k: any(_recorded(c, k) for c in changes) for k in ("skill", "command")}

        def measured(kind: str, name: str) -> tuple[int, str | None]:
            n = uses[(kind, name)]
            inside = [s for s in callers.get(name, ()) if _skill_where(s) == "inside"]
            if kind == "skill" and _skill_where(name) == "outside":
                why = OUTSIDE_WHY
            elif kind == "command" and not callers.get(name):
                why = NO_CALLER_WHY
            elif kind == "command" and not inside:
                why = OUTSIDE_WHY
            elif not recorded[kind] or (kind == "command" and not n and not recorded["skill"]):
                why = UNRECORDED_WHY
            elif kind == "command" and not any(uses[("skill", s.partition("/")[0])] for s in inside):
                why = IDLE_CALLER_WHY
            else:
                why = None
            return n, why
    '''
    assert old in t; t = t.replace(old, new)
    old = '''                why = UNRECORDED_WHY if UNRECORDED_WHY in whys else UNSEEN_READ_WHY
    '''
    new = '''                why = next(w for w in (UNRECORDED_WHY, IDLE_CALLER_WHY, UNSEEN_READ_WHY)
                               if w in whys or w == UNSEEN_READ_WHY)  # fmt: skip
    '''
    assert old in t; t = t.replace(old, new)
    old = '''    nor breaking its run; an item whose use is never recorded (`OUTSIDE_WHY`, `NO_CALLER_WHY`,
        and a key's `UNSEEN_READ_WHY`) is never a candidate.'''
    new = '''    nor breaking its run (`UNRECORDED_WHY`, and `IDLE_CALLER_WHY`, a command whose recorded
        callers didn't run there); an item whose use is never recorded (`OUTSIDE_WHY`,
        `NO_CALLER_WHY`, and a key's `UNSEEN_READ_WHY`) is never a candidate.'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_surface.py 2>&1 | tail -5
Exit: 0
Output:
    ...................................                                      [100%]
    35 passed in 29.89s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_surface.py::test_the_reference_quotes_every_surface_why 2>&1 | grep -E "AssertionError|passed|failed"
Exit: 0
Output:
    E           AssertionError: runs outside a change's sessions
    tests/test_surface.py:652: AssertionError
    1 failed in 0.28s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_surface.py::test_the_reference_quotes_every_surface_why 2>&1 | grep -E "AssertionError|passed|failed"
Exit: 0
Output:
    1 passed in 0.09s

### Call 17

Command:
    git diff docs/REFERENCE.md | head -60; awk 'length > 100 {print FILENAME": "FNR}' docs/REFERENCE.md | head
Exit: 0
Output:
     over used and unused, per kind (`skills`, `commands`, `keys`) and `overall`, the unmeasured in
     neither, beside `coverage` and `missing_because`: the window's changes whose `Close` carries
     `Sdlc-Skill` or `Sdlc-Tool` lines. `retire` names each item unused in each of the last
     `RETIRE_AFTER` (3) windows that measured it, the current one first: a window that couldn't
    -measure it is passed over, and the walk back stops for a kind at a window closed before that kind
    +measure it (`no change recorded it`, `no skill that records its calls ran`) is passed over, an
    +item whose use no record ever shows is never named, and the walk back stops for a kind at a window closed before that kind
     was counted. Its `windows` says how many windows the answer rests on, the windows actually read:
     below `RETIRE_AFTER` when every item was decided early (each used, or never a candidate), and no
     candidate is hidden then; with fewer than three measured, it names nothing. `footprint` is what
    docs/REFERENCE.md: 35
    docs/REFERENCE.md: 37
    docs/REFERENCE.md: 38
    docs/REFERENCE.md: 41
    docs/REFERENCE.md: 42
    docs/REFERENCE.md: 43
    docs/REFERENCE.md: 46
    docs/REFERENCE.md: 47
    docs/REFERENCE.md: 49
    docs/REFERENCE.md: 50

### Call 18

Command:
    sed -n 1530,1537p docs/REFERENCE.md; sed -n 1550,1560p docs/REFERENCE.md
Exit: 0
Output:
    change's sessions, ran in the window and didn't call it; when none of those ran it is
    `unmeasured` (`no skill that records its calls ran`), and in a window whose changes carry no
    `Sdlc-Skill` line, where no one can tell whether one ran, `no change recorded it`. The skill
    itself is still measured by its own runs. A skill's use is the runs on its `Sdlc-Skill` lines, a
    command's the calls on the `Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`, or `PowerShell:sdlc.py:<command>` where
    Windows gave a session that shell), never `Sdlc-Calls` on top. A key's use is
    the base branch's `.sdlc/config.toml` setting it, a default alone being no setting, and its
    readers' uses: each `sdlc.py` command that reads it by name, through every function it calls
    over used and unused, per kind (`skills`, `commands`, `keys`) and `overall`, the unmeasured in
    neither, beside `coverage` and `missing_because`: the window's changes whose `Close` carries
    `Sdlc-Skill` or `Sdlc-Tool` lines. `retire` names each item unused in each of the last
    `RETIRE_AFTER` (3) windows that measured it, the current one first: a window that couldn't
    measure it (`no change recorded it`, `no skill that records its calls ran`) is passed over, an
    item whose use no record ever shows is never named, and the walk back stops for a kind at a
    window closed before that kind was counted. Its `windows` says how many windows the answer rests on, the windows actually read:
    below `RETIRE_AFTER` when every item was decided early (each used, or never a candidate), and no
    candidate is hidden then; with fewer than three measured, it names nothing. `footprint` is what
    setup left: the paths `.sdlc/setup.json`'s
    `created` names, the keys the config sets, and the lines of the tracked files under `.sdlc/` but

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    reps = [("""command's the calls on the `Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`, or `PowerShell:sdlc.py:<command>` where
    Windows gave a session that shell), never `Sdlc-Calls` on top. A key's use is
    """, """command's the calls on the `Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`, or
    `PowerShell:sdlc.py:<command>` where Windows gave a session that shell), never `Sdlc-Calls` on
    top. A key's use is
    """), ("""window closed before that kind was counted. Its `windows` says how many windows the answer rests on, the windows actually read:
    """, """window closed before that kind was counted. Its `windows` says how many windows the answer
    rests on, the windows actually read:
    """)]
    for a, b in reps:
        assert t.count(a) == 1; t = t.replace(a, b)
    p.write_text(t)
    EOF
    git diff -U0 docs/REFERENCE.md | grep '^+' | awk 'length > 101'
Exit: 0
Output:
    (Bash completed with no output)

### Call 20

Command:
    uv run --group dev pytest -q tests/test_surface.py tests/test_feature_map.py
Exit: 0
Output:
    ..............................................                           [100%]
    46 passed in 30.84s

### Call 21

Command:
    uv run --group dev ruff check scripts/retro.py tests/test_surface.py && uv run --group dev ruff format --check scripts/retro.py tests/test_surface.py
Exit: 1
Output:
    E501 Line too long (112 > 100)
        --> scripts/retro.py:3707:101
         |
    3705 |     nor breaking its run (`UNRECORDED_WHY`, and `IDLE_CALLER_WHY`, a command whose recorded
    3706 |     callers didn't run there); an item whose use is never recorded (`OUTSIDE_WHY`,
    3707 |     `NO_CALLER_WHY`, and a key's `UNSEEN_READ_WHY`) is never a candidate. The walk back stops once every item is
         |                                                                                                     ^^^^^^^^^^^^
    3708 |     decided, and for a kind at a window closed before that kind was counted
    3709 |     (`_counted_before()`), since no older one was either.
         |

    Found 1 error.

### Call 22

Command:
    uv run --group dev ruff check scripts/retro.py tests/test_surface.py && uv run --group dev ruff format --check scripts/retro.py tests/test_surface.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 23

Command:
    uv run --quiet --group dev python -c "
    import importlib.util
    from pathlib import Path
    s=importlib.util.spec_from_file_location('s','scripts/sdlc.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    root=Path('.').resolve();cfg=m.load_config(root)[0];t=cfg['git']['base']
    since=m.last_retrospective(root,t);ch=m.closed_changes(root,since['sha'] if since else None,t)
    su=m.retro.surface(root,cfg,ch,since)
    for i in su['items']:
        if i['name'] in ('sdlc.py:groups','sdlc.py:lookup','sdlc.py:mark-spec','factory.py:write-spec','sdlc-factory:spec','sdlc:spec'): print(i['name'],i['state'],i.get('why'))
    print(sorted(i['name'] for i in su['retire']['items']), su['retire']['windows'])
    "
Exit: 0
Output:
    sdlc:spec unused None
    sdlc-factory:spec unused None
    sdlc.py:groups unmeasured runs outside a change's sessions
    sdlc.py:lookup unused None
    sdlc.py:mark-spec unmeasured no skill that records its calls ran
    factory.py:write-spec unmeasured no skill that records its calls ran
    ['sdlc-factory:spec', 'sdlc.py:findings', 'sdlc.py:lookup', 'sdlc.py:next', 'sdlc:spec'] 7

### Call 24

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 345
Exit: 0
Output:
    345-surface-supervised-calls: waiting for a gate slot (1 of 1 in use)
    345-surface-supervised-calls: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    345-surface-supervised-calls: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 387s)
    Command did not complete within its 600s timeout and was moved to the background (ID: bt36oa7n1). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-345-surface-supervised-calls/bc8

### Call 25

Command:
    uv run --group dev pytest -q tests/test_surface.py tests/test_feature_map.py
Exit: 0
Output:
    ..............................................                           [100%]
    46 passed in 34.28s

### Call 26

Command:
    for i in $(seq 100); do grep -qE "passed|failed|exit|error|green|red" "/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-345-surface-supervised-calls/bc8ccdf4-cb96-4f20-a257-bd214137ee3d/tasks/bt36oa7n1.output" && break; sleep 5; done; tail -15 "/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-345-surface-supervised-calls/bc8ccdf4-cb96-4f20-a257-bd214137ee3d/tasks/bt36oa7n1.output"
Exit: 0
Output:
    345-surface-supervised-calls: waiting for a gate slot (1 of 1 in use)
    345-surface-supervised-calls: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    345-surface-supervised-calls: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 387s)
    All checks passed!
    397 files already formatted

### Call 27

Command:
    F="/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-345-surface-supervised-calls/bc8ccdf4-cb96-4f20-a257-bd214137ee3d/tasks/bt36oa7n1.output"; for i in $(seq 110); do grep -qE " passed| failed|Validation|✘|✔" "$F" && break; sleep 5; done; sleep 20; tail -8 "$F"
Exit: 0
Output:
    bringing up nodes...

    ......s.........ss..............ss.....ss.sssssss.....................ss [  1%]
    sss.ss........sss........sss.......sss.....sss.....sss....ss.....s...... [  2%]
    ........................................................................ [  3%]
    ........................................................................ [  5%]
    ........................................................................ [  6%]
    .....................................................................

### Call 28

Command:
    F="/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-345-surface-supervised-calls/bc8ccdf4-cb96-4f20-a257-bd214137ee3d/tasks/bt36oa7n1.output"; for i in $(seq 110); do grep -qE "[0-9]+ (passed|failed)" "$F" && break; sleep 5; done; tail -6 "$F"
Exit: 0
Output:
    ........................................................................ [ 26%]
    ........................................................................ [ 28%]
    ........................................................................ [ 29%]
    ........................................................................ [ 30%]
    .............................
    [killed]

