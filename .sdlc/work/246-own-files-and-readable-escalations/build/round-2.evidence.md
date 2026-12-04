# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 575f7c5b-2f9d-4562-adfe-3ba79bbad035
Task: rework

### Call 1

Command:
    grep -n "uncarried()\`), or a \`verified.md\`" AGENTS.md; grep -n "RECONSIDER in lines\|RECONSIDER not in" plugins/factory/scripts/run_state.py plugins/factory/scripts/factory.py; sed -n 2345,2356p plugins/factory/scripts/factory.py
Exit: 0
Output:
    363:landing (`uncarried()`), or a `verified.md` the script can't read, is the one stop a run mends, once
    plugins/factory/scripts/run_state.py:133:    return [] if factory.RECONSIDER in lines else [factory.NO_REASON]
    plugins/factory/scripts/factory.py:2163:    if exhausted and (m.group(1) != "ESCALATE" or RECONSIDER not in lines):
    plugins/factory/scripts/factory.py:2352:    if RECONSIDER not in [line.strip() for line in lines]:
        return max(taken, default=0) + 1


    def reconsider_section(text: str) -> str | None:
        """A decision's `## Reconsider the approach` section, its heading and lines up to the next
        `## ` heading, word for word; None when it has none."""
        lines = text.splitlines()
        if RECONSIDER not in [line.strip() for line in lines]:
            return None
        start = [line.strip() for line in lines].index(RECONSIDER)
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        return "\n".join(lines[start:end]).rstrip()

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_factory_loop.py'
    s=open(p).read()
    old='''        "## Reconsider the approach\\n\\nSplit it.\\n",
        ],
        ids=["look", "backticked-look", "reconsider"],'''
    new='''        "## Reconsider the approach\\n\\nSplit it.\\n",
            "## Reconsider the approach  \\n\\nSplit it.\\n",
        ],
        ids=["look", "backticked-look", "reconsider", "reconsider-trailing-space"],'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w').write(s)
    p='tests/test_land.py'
    s=open(p).read()
    old='''@needs_uv
    def test_land_without_a_snapshot_refuses_an_untracked_path('''
    new='''@needs_uv
    def test_land_leaves_a_stray_whose_name_starts_with_a_dash(tmp_path, capsys) -> None:
        """246: each path is joined to its flag (`--leave=PATH`), so a stray named like an option
        never makes ship's argument parser refuse and stop the landing."""
        root = _repo(tmp_path)
        tree = _ready(root, "dashed", "dashed's one")
        (tree / "-x.lock").write_text("pid\\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"], out["left"]) == (0, "committed", ["-x.lock"]), out
        assert "-x.lock" not in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()


    @needs_uv
    def test_land_without_a_snapshot_refuses_an_untracked_path('''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''    assert (_flags(first, "--add"), _flags(first, "--leave")) == (["drafts.py"], ["tool.lock"])
        # The first run staged drafts.py, so the rerun's ship stages it as a tracked edit.
        assert _flags(rerun, "--leave") == ["tool.lock"] and _flags(rerun, "--add") == [], rerun'''
    new='''    assert (_flags(first, "--add"), _flags(first, "--leave")) == (["drafts.py"], ["tool.lock"])
        # The first run staged drafts.py, so the rerun's ship stages it as a tracked edit.
        assert _flags(rerun, "--leave") == ["tool.lock"] and _flags(rerun, "--add") == [], rerun'''
    s=s.replace(old,new)
    old='''def _flags(args: list[str], flag: str) -> list[str]:
        return [args[i + 1] for i, a in enumerate(args[:-1]) if a == flag]'''
    new='''def _flags(args: list[str], flag: str) -> list[str]:
        """The paths `args` passes `flag`, each joined to it as `--flag=PATH`."""
        return [a.removeprefix(f"{flag}=") for a in args if a.startswith(f"{flag}=")]'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_land.py -k "trailing or dash or leaves_a_stray"
Exit: 1
Output:
            never makes ship's argument parser refuse and stop the landing."""
            root = _repo(tmp_path)
            tree = _ready(root, "dashed", "dashed's one")
            (tree / "-x.lock").write_text("pid\n", encoding="utf-8")
            code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    >       assert (code, out["state"], out["left"]) == (0, "committed", ["-x.lock"]), out
    E       AssertionError: {'change': '001-dashed', 'state': 'refused', 'refusals': ['sdlc.py ship refused: usage: sdlc.py ship [-h] [--leave PAT...ugh ID]
    E                             id
    E         sdlc.py ship: error: argument --leave: expected one argument'], 'filed_nits': [], ...}
    E       assert (1, 'refused', ['-x.lock']) == (0, 'committed', ['-x.lock'])
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff

    tests/test_land.py:1069: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_an_escalate_with_one_look_reason_is_done[reconsider-trailing-space]
    FAILED tests/test_land.py::test_land_commits_the_builds_new_file_and_leaves_a_stray
    FAILED tests/test_land.py::test_land_leaves_a_stray_whose_name_starts_with_a_dash
    3 failed, 219 deselected in 15.47s

### Call 3

Command:
    sed -n 360,366p AGENTS.md && python3 - <<'EOF'
    def edit(p, old, new):
        s=open(p).read(); assert s.count(old)==1, (p, old); open(p,'w').write(s.replace(old,new))
    edit('plugins/factory/scripts/run_state.py',
    '''    return [] if factory.RECONSIDER in lines else [factory.NO_REASON]''',
    '''    return [] if factory.RECONSIDER in [line.strip() for line in lines] else [factory.NO_REASON]''')
    edit('plugins/factory/scripts/landing.py',
    '''    flags = [f for p in found for f in (("--add", p) if p in snap else ("--leave", p))]''',
    '''    # Each path joined to its flag, so a name that starts with `-` is never read as an option.
        flags = [f"--add={p}" if p in snap else f"--leave={p}" for p in found]''')
    edit('AGENTS.md',
    '''landing (`uncarried()`), or a `verified.md` the script can't read, is the one stop a run mends, once''',
    '''landing (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`,
    `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`,
    copied in `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one
    stop a run mends, once''')
    EOF
    sed -n 358,370p AGENTS.md
Exit: 0
Output:
    apply (`is_read()`); a reply whose evidence fails, holding verdict or decision lines that disagree,
    none of them first (`opening()`, `preamble()`, `decision_preamble()`), a READY decision that leaves
    an open default it may not carry to the
    landing (`uncarried()`), or a `verified.md` the script can't read, is the one stop a run mends, once
    a round for each role, a landing round counting as its own (`agent --task mend` or
    `--task land-mend`, recorded in `runs/mended`). No agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    `agent` writes from the session's own stream (`session_calls()`, `build/*.evidence.md`, vouched),
    never the reply's own `exit:` lines; with no record it can trust, `read_evidence()`'s old rules
    apply (`is_read()`); a reply whose evidence fails, holding verdict or decision lines that disagree,
    none of them first (`opening()`, `preamble()`, `decision_preamble()`), a READY decision that leaves
    an open default it may not carry to the
    landing (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`,
    `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`,
    copied in `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one
    stop a run mends, once
    a round for each role, a landing round counting as its own (`agent --task mend` or
    `--task land-mend`, recorded in `runs/mended`). No agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as

### Call 4

Command:
    python3 - <<'EOF'
    p='AGENTS.md'; s=open(p).read()
    old='''none of them first (`opening()`, `preamble()`, `decision_preamble()`), a READY decision that leaves
    an open default it may not carry to the
    landing (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`,
    `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`,
    copied in `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one
    stop a run mends, once
    a round for each role, a landing round counting as its own (`agent --task mend` or
    `--task land-mend`, recorded in `runs/mended`).'''
    new='''none of them first (`opening()`, `preamble()`, `decision_preamble()`), a READY decision that leaves
    an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no reason the
    script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read
    unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the script
    can't read, is the one stop a run mends, once a round for each role, a landing round counting as
    its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`).'''
    assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_land.py -k "trailing or dash or leaves_a_stray or escalate_with or snapshot_refuses"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 214 deselected in 8.63s

### Call 5

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory_loop.py tests/test_land.py tests/test_modules.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_skills.py
Exit: 1
Output:
    ........................................................................ [ 86%]
    ........................................................................ [ 95%]
    .....................................                                    [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw2] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/246-own-files-and-readable-escalations/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [366] == []
    E
    E         Left contains one more item: 366
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 828 passed in 138.25s (0:02:18)

### Call 6

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    364 files already formatted

### Call 7

Command:
    python3 - <<'EOF'
    p='AGENTS.md'; s=open(p).read()
    old='''unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the script
    can't read, is the one stop a run mends, once a round for each role, a landing round counting as
    its own'''
    new='''unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the
    script can't read, is the one stop a run mends, once a round for each role, a landing round counting
    as its own'''
    assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    EOF
    awk 'length > 100 {print NR": "length}' AGENTS.md
Exit: 0
Output:
    12: 103
    366: 124

### Call 8

Command:
    sed -n 360,370p AGENTS.md | cat -A | cut -c1-140 | head -12
Exit: 0
Output:
    apply·(`is_read()`);·a·reply·whose·evidence·fails,·holding·verdict·or·decision·lines·that·disagree,␊
    none·of·them·first·(`opening()`,·`preamble()`,·`decision_preamble()`),·a·READY·decision·that·leaves␊
    an·open·default·it·may·not·carry·to·the·landing·(`uncarried()`),·an·ESCALATE·with·no·reason·the␊
    script·reads·(`NO_REASON`,·`unreasoned()`;·a·`-·ESCALATED:`·line·in·one·pair·of·backticks·is·read␊
    unwrapped,·`unwrapped()`,·copied·in·`factory_records.py`·and·pinned),·or·a·`verified.md`·the␊
    script·can't·read,·is·the·one·stop·a·run·mends,·once·a·round·for·each·role,·a·landing·round·counting␊
    as·its·own·(`agent·--task·mend`·or·`--task·land-mend`,·recorded·in·`runs/mended`).·No·agent·but·the·builder·runs·`checks.md`␊
    (`test_no_agent_but_the_builder_runs_checks`).·Only·the·current·`decision.md`·is·ever·a·run's␊
    decision:·an·ESCALATE·sent·back·for·another·build·(`restart_state()`,·`cmd_restart()`)·is·kept·as␊
    `decision-<n>.md`,·never·written·over,·and·its·new·run·counts·its·rounds·from·the·round·its␊
    `build/round-<R>.restart.md`·names.·The·eval·and·the·review·write·only·under·`.sdlc/reports/`,·and␊

### Call 9

Command:
    python3 - <<'EOF'
    p='AGENTS.md'; s=open(p).read()
    old='''as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`).'''
    new='''as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the
    builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`).'''
    assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    EOF
    python3 -c "
    for n,l in enumerate(open('AGENTS.md',encoding='utf-8').read().splitlines(),1):
        if len(l)>100: print(n,len(l))"
Exit: 0
Output:
    367 118

### Call 10

Command:
    sed -n 366,369p AGENTS.md
Exit: 0
Output:
    as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the
    builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as
    `decision-<n>.md`, never written over, and its new run counts its rounds from the round its

### Call 11

Command:
    python3 - <<'EOF'
    p='AGENTS.md'; s=open(p).read()
    old='''builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as
    `decision-<n>.md`,'''
    new='''builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). Only the current
    `decision.md` is ever a run's decision: an ESCALATE sent back for another build (`restart_state()`,
    `cmd_restart()`) is kept as `decision-<n>.md`,'''
    assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    EOF
    python3 -c "
    for n,l in enumerate(open('AGENTS.md',encoding='utf-8').read().splitlines(),1):
        if len(l)>100: print(n,len(l))"; sed -n 366,372p AGENTS.md
Exit: 0
Output:
    369 119
    as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the
    builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). Only the current
    `decision.md` is ever a run's decision: an ESCALATE sent back for another build (`restart_state()`,
    `cmd_restart()`) is kept as `decision-<n>.md`, never written over, and its new run counts its rounds from the round its
    `build/round-<R>.restart.md` names. The eval and the review write only under `.sdlc/reports/`, and
    never the register.

### Call 12

Command:
    python3 - <<'EOF'
    p='AGENTS.md'; s=open(p).read()
    old='''`cmd_restart()`) is kept as `decision-<n>.md`, never written over, and its new run counts its rounds from the round its
    `build/round-<R>.restart.md` names. The eval and the review write only under `.sdlc/reports/`, and
    never the register.'''
    new='''`cmd_restart()`) is kept as `decision-<n>.md`, never written over, and its new run counts its
    rounds from the round its `build/round-<R>.restart.md` names. The eval and the review write only
    under `.sdlc/reports/`, and never the register.'''
    assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    EOF
    python3 -c "
    for n,l in enumerate(open('AGENTS.md',encoding='utf-8').read().splitlines(),1):
        if len(l)>100: print(n,len(l))"; git diff --stat AGENTS.md
Exit: 0
Output:
     AGENTS.md | 19 ++++++++++---------
     1 file changed, 10 insertions(+), 9 deletions(-)

### Call 13

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory_loop.py tests/test_land.py tests/test_modules.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 34%]
    ........................................................................ [ 43%]
    ........................................................................ [ 52%]
    ........................................................................ [ 60%]
    ........................................................................ [ 69%]
    ........................................................................ [ 78%]
    ........................................................................ [ 86%]
    ........................................................................ [ 95%]
    .....................................                                    [100%]
    829 passed in 67.36s (0:01:07)

### Call 14

Command:
    python3 - <<'EOF'
    p='.sdlc/work/246-own-files-and-readable-escalations/plan.md'; s=open(p).read()
    old='''   and the same strays get `--leave`; the rerun test checks that, and the commit it makes.
    '''
    new=old+'''   Each path is passed joined to its flag (`--add=PATH`, `--leave=PATH`), so a file named like
       an option never stops the landing (round 1's review).
    '''
    assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    EOF
    echo ok
Exit: 0
Output:
    ok

## Run 2

Session: 575f7c5b-2f9d-4562-adfe-3ba79bbad035
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_land.py -k "trailing or dash or leaves_a_stray or escalate_with or snapshot_refuses"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 214 deselected in 5.16s

