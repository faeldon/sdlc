# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d5409e2b-cf3c-4160-960d-b03154e76acd
Task: rework

### Call 1

Command:
    cat .sdlc/work/523-lifecycle-tables/reviews/round-1/verified.md; ls .sdlc/work/523-lifecycle-tables .sdlc/work/523-lifecycle-tables/reviews/round-1; cat .sdlc/work/523-lifecycle-tables/decisions.md 2>/dev/null; git status --short; sed -n 103,114p docs/PROCESS.md; sed -n 232,243p docs/CONTRIBUTING.md; sed -n 93,103p AGENTS.md; sed -n 3300,3312p scripts/sdlc.py; sed -n 10925,10990p plugins/factory/scripts/factory.py; sed -n 85,112p tests/test_stage_lifecycle.py; sed -n 78,97p tests/test_train_lifecycle.py; grep -n "def _put\|def _allowed\|leaves_out" -A22 tests/test_stage_lifecycle.py | head -100; sed -n '/^def _train_begin/,/^def /p' plugins/factory/scripts/train.py | head -60; grep -n "begins_only" -A35 tests/test_train_lifecycle.py; grep -n "^STARTS" -A45 tests/test_train_lifecycle.py
Exit: 0
Output:
    316-    [why] = held("live")
    317-    assert f"{NAME}, 009-next" in why and "/sdlc-factory:land" in why and "train --stop" in why
    318-    monkeypatch.setitem(MEMBER, "builds", (*MEMBER["builds"], "live"))
    319-    assert not held("live")
    320-
    321-
    322-# ---------------------------------------------------------------- the readers (R9)
    323-
    324-TREE_STATES = {**dict.fromkeys(("under way", "running"), True), None: False}
    325-
    326-
    327-@pytest.fixture(scope="module")
    328-def stood(tmp_path_factory) -> Path:
    329-    """Change 008 landing at `stage: test` on a branch of two commits, the base's gate named, each
    330-    record a reader asked below looks in. `_stands()` puts it in a train; copied for each reader."""
    331-    root = _member(tmp_path_factory.mktemp("stood"), None, _passed)
    332-    folder = root / ".sdlc" / "work" / NAME
    333-    (folder / "decisions.md").write_text(
    334-        "- [ ] D1 (code round 1, finding): Slow.\n", encoding="utf-8"
    335-    )

### Call 2

Command:
    cat > /tmp/r1.py <<'E'
    def r(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    r("tests/test_stage_lifecycle.py",
    ('''    for at in STAGES["states"]:
            may = [to''','''    for at in STATES:
            may = [to'''),
    ('''stage a change is at already is set again, and any other is refused, naming the stage it is
        at and those it may go to, its files byte for byte as they were."""''','''stage a change is at already is set again, and any other is refused, naming the stage it is
        at and those it may go to, its files byte for byte as they were; a change whose `stage:` can't
        be read goes nowhere."""'''),
    ('''goes ahead in those its guard names and is
        refused in the rest."""''','''goes ahead in those its guard names and is
        refused in the rest, one with no readable `stage:` included."""'''),
    ('''        ahead = {s for s in STAGES["states"]
    ''','''        ahead = {s for s in STATES
    '''))
    r("tests/test_train_lifecycle.py",
    ('''def test_the_trains_state_is_read_from_its_file_and_its_lock(tmp_path, made, state) -> None:
        """R7: a train put in a declared state by a real state file and a real lock reads as that
        state; a loop that removed the train and holds its lock still is no train."""''','''def test_the_trains_state_is_read_from_its_file_and_its_lock(
        tmp_path, capsys, made, state
    ) -> None:
        """R7: a train put in a declared state by a real state file and a real lock reads as that
        state; a loop that removed the train and holds its lock still is no train, and no other begins
        until it lets go."""'''),
    ('''            assert _train_state(root) is None

    ''','''            assert _train_state(root) is None
                code, out = _run(capsys, _command(root, "train --begin"))
                assert code == 1 and "running" in out["refusals"][0], out
                assert factory.read_train(root) is None

    '''),
    ('''    "restart": (_escalated, lambda root: factory.cmd_restart(root, "008", None)),
    }''','''    "restart": (_escalated, lambda root: factory.cmd_restart(root, "008", None)),
        "fresh": (_escalated, lambda root: factory.cmd_fresh(root, "008")),
    }'''),
    ('''"""R11: `start --for build`, `patch` and `restart` refuse a change exactly in the states the
        member table's `builds` leaves out, `live` alone, naming the train and the way on and writing
        nothing; a state''','''"""R11: `start --for build`, `patch` and `restart`, and `fresh`, which moves the branch a build
        starts on, refuse a change exactly in the states the member table's `builds` leaves out,
        `live` alone, naming the train and the way on, writing nothing and moving no branch; a state'''),
    ('''        before = _files(root / ".sdlc")
            code, out = _run(capsys, start, root)''','''        before, tip = _files(root / ".sdlc"), _git(root, "rev-parse", "HEAD")
            code, out = _run(capsys, start, root)'''),
    ('''        assert not why or _files(root / ".sdlc") == before, "a refusal writes nothing"
            return why
    ''','''        assert not why or _files(root / ".sdlc") == before, "a refusal writes nothing"
            moved = _git(root, "rev-parse", "HEAD") != tip
            assert moved == (command == "fresh" and not why), "only `fresh` moves the branch"
            return why
    '''))
    r("tests/lifecycles.py",('''The state itself
    is never stored: a test builds a real record and asks the reader.''','''A test
    builds a real record and asks the reader for its state, never the table.'''))
    E
    python3 /tmp/r1.py; uv run --group dev pytest -q tests/test_train_lifecycle.py tests/test_stage_lifecycle.py 2>&1 | grep "^E  \|^FAILED\|passed\|failed" | cut -c1-400
Exit: 0
Output:
    E               AssertionError: {'refusals': ['a train --run is under way: wait for it to end, or train --cancel']}
    E               assert (1 == 1 and 'running' in 'a train --run is under way: wait for it to end, or train --cancel')
    E       AssertionError: only `fresh` moves the branch
    E       assert False == (('fresh' == 'fresh'
    E
    E           fresh and not []))
    FAILED tests/test_train_lifecycle.py::test_the_trains_state_is_read_from_its_file_and_its_lock[None]
    FAILED tests/test_train_lifecycle.py::test_no_build_starts_on_a_change_live_in_a_train[fresh]
    2 failed, 72 passed in 55.52s

### Call 3

Command:
    sed -i.bak 's/"running" in out\["refusals"\]\[0\], out$/"train --run is under way" in out["refusals"][0], out/' tests/test_train_lifecycle.py && rm tests/test_train_lifecycle.py.bak
    cat > tests/test_zz_probe.py <<'E'
    from test_train_lifecycle import *
    from test_train_lifecycle import _escalated,_member,_git,_in_process
    def test_probe(tmp_path,capsys):
        root=_member(tmp_path/"x",None,_escalated)
        print(_git(root,"log","--oneline","--all","--graph"), _git(root,"status","--short"))
        factory.cmd_fresh(root,"008"); print(_git(root,"log","--oneline","--all","--graph")); assert 0
    E
    uv run --group dev pytest -q tests/test_zz_probe.py -k probe 2>&1 | grep -A40 "Captured stdout call"; rm tests/test_zz_probe.py; sed -n 1,20p /dev/null; grep -n "^def _change" -A3 tests/factory_helpers.py; git status --short tests
Exit: 0
Output:
      "refusals": []
    }
    * c1c0f52 gate
    * 0e80ba9 init
    =========================== short test summary info ============================
    FAILED tests/test_zz_probe.py::test_no_build_starts_on_a_change_live_in_a_train[fresh]
    FAILED tests/test_zz_probe.py::test_probe - assert 0
    2 failed, 23 passed in 19.13s
    104:def _change(
    105-    tmp_path: Path,
    106-    tier: int = 2,
    107-    stage: str = "design",
     M tests/test_factory_agent.py
     M tests/test_factory_seed.py
     M tests/test_patch_lifecycle.py
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py

### Call 4

Command:
    sed -n '/^def fresh_branch/,/^def \|^@/p' plugins/factory/scripts/factory.py; sed -n '/^def cmd_base/,/^@command/p' scripts/sdlc.py | head -90; grep -n "cmd_fresh" tests/*.py | head -20
Exit: 0
Output:
            return "resolved", resolved.get("undo"), None
        if state != "conflict":
            why = (resolved or {}).get("reason") or said
            return "refused", None, f"sdlc.py resolve refused: {str(why).strip()[-500:]}"
        files = ", ".join(resolved.get("conflicted") or [])
        way = (
            f"{name} conflicts with {base or 'the base branch'} in {files}: left as it was, for the "
            "person to resolve with /sdlc:ship from its worktree, or sdlc.py resolve"
        )
        _, aborted, said = _sdlc(["resolve", name, "--abort"], root)
        if (aborted or {}).get("state") != "aborted":
            why = (aborted or {}).get("reason") or said
            undo = resolved.get("undo")
            way = f"{way}; resolve --abort refused ({str(why).strip()[-300:]}): undo: {undo}"
        return "refused", None, way


    @memo_call
    ...
    </persisted-output>

### Call 5

Command:
    python3 - <<'E'
    import ast
    s=open("scripts/sdlc.py").read();L=s.splitlines()
    for f in ast.parse(s).body:
        if getattr(f,"name","")=="cmd_base": print("\n".join(L[f.lineno-1:f.end_lineno]))
    E
    grep -n "cmd_fresh" tests/*.py | head -8; sed -n '/^def _member/,/^def _passed/p' tests/test_train_lifecycle.py
Exit: 0
Output:
    # ---------------------------------------------------------------- when a build may start (R11)


    def _member(where: Path, state: str | None, build: Callable[[Path], object]) -> Path:
        """Change 008 at `stage: test`, as `build` leaves it, and a train whose entry for it is in
        `state`; in none, the train is over another change."""
        root = _change(where, 2, "test")
        _gate_config(root, "true")
        build(root)
        changes = {"009-next": {"worktree": str(root)}}
        if state:
            changes = {NAME: {"worktree": str(root), **ENTRY[state]}, **changes}
        factory.train.write_train(root, {
            "base": "main", "by": "person", "order": list(changes), "changes": changes, "gates": [],
            "ejections": [], "moves": 0, "base_tip": "", "expected": "", "began": "x",
        })  # fmt: skip
        return root


    def _passed(root: Path) -> None:

### Call 6

Command:
    sed -n 800,900p tests/test_factory_gate.py; echo ------; sed -n '/^def _passed/,/^# -----.*R12/p' tests/test_train_lifecycle.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_no_reader_of_either_state_is_left_out() -> None:
        """R9: every function in the scripts that reads the train's state or a change's in it is
        listed, and none that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(root):\n    return factory.read_train(root)\n"
            "def carded(card):\n    return card.get('loop_idle')\n"
            "def taken(state):\n    return state['ejected']\n"
            "def other(state):\n    return state['order']\n"
        )
        assert lifecycles.found_in("train", sample, _reads) == {
            "train.asked", "train.carded", "train.taken"
        }  # fmt: skip
        assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
        left = lifecycles.unlisted(
            lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
        )
        assert not left, left

### Call 7

Command:
    python3 - <<'E'
    import ast
    for p,names in (("plugins/factory/scripts/factory.py",("cmd_fresh","fresh_branch","train_refusal")),("tests/test_factory_agent.py",("_change",)),("tests/test_factory_gate.py",("_change","_gate_config"))):
        s=open(p).read();L=s.splitlines()
        for f in ast.parse(s).body:
            if getattr(f,"name","") in names: print(p,f.lineno);print("\n".join(L[f.lineno-1:f.end_lineno]));print()
    E
    sed -n 1,75p tests/test_train_lifecycle.py; git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/PROCESS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_factory_seed.py
     M tests/test_patch_lifecycle.py
    ?? .sdlc/work/523-lifecycle-tables/
    ?? tests/lifecycles.py
    ?? tests/test_deploy_lifecycle.py
    ?? tests/test_lifecycles.py
    ?? tests/test_stage_lifecycle.py
    ?? tests/test_train_lifecycle.py

### Call 8

Command:
    cat > /tmp/edit1.py <<'E'
    p="tests/test_train_lifecycle.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a)
        s=s.replace(a,b)
    r('''    "fresh": (_escalated, lambda root: factory.cmd_fresh(root, "008")),\n''','')
    r('''    """R11: `start --for build`, `patch` and `restart`, and `fresh`, which moves the branch a build
        starts on, refuse a change exactly in the states the member table's `builds` leaves out,
        `live` alone, naming the train and the way on, writing nothing and moving no branch; a state added to the table goes ahead, so the table is what they read."""
    ''','''    """R11: `start --for build`, `patch` and `restart` refuse a change exactly in the states the
        member table's `builds` leaves out, `live` alone, naming the train and the way on and writing
        nothing; a state added to the table goes ahead, so the table is what they read."""
    ''')
    r('''        before, tip = _files(root / ".sdlc"), _git(root, "rev-parse", "HEAD")
    ''','''        before = _files(root / ".sdlc")
    ''')
    r('''        moved = _git(root, "rev-parse", "HEAD") != tip
            assert moved == (command == "fresh" and not why), "only `fresh` moves the branch"
    ''','')
    r('''    monkeypatch.setitem(MEMBER, "builds", (*MEMBER["builds"], "live"))
        assert not held("live")
    ''','''    monkeypatch.setitem(MEMBER, "builds", (*MEMBER["builds"], "live"))
        assert not held("live")


    @pytest.mark.parametrize("state", lifecycles.states(MEMBER))
    def test_fresh_never_moves_the_branch_of_a_change_live_in_a_train(tmp_path, capsys, state) -> None:
        """R11: `fresh` brings a change behind the base up to its tip in each state the member table's
        `builds` holds, and refuses one a train still has to land, its branch where the train has it."""
        root, tree = _behind(tmp_path)
        _commit_on_main(root, "one.txt", "1\\n")
        changes = {"002-next": {"worktree": str(root)}}
        if state:
            changes[tree.name] = {"worktree": str(tree), **ENTRY[state]}
        factory.train.write_train(root, {"base": "main", "order": list(changes), "changes": changes})
        head, tip = _git(tree, "rev-parse", "HEAD"), _git(root, "rev-parse", "main")
        code, out = _run(capsys, factory.cmd_fresh, tree, "001")
        if state in MEMBER["builds"]:
            assert (code, out["state"]) == (0, "fast-forwarded"), out
            assert _git(tree, "rev-parse", "HEAD") == tip
        else:
            assert _git(tree, "rev-parse", "HEAD") == head, "the branch stays where the train has it"
            assert (code, out["state"]) == (1, "refused"), out
            assert "in the landing train under way" in out["refusals"][0]
    ''')
    r('''from test_train import _three
    ''','''from test_factory_gate import _behind, _commit_on_main
    from test_train import _three
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/edit1.py && grep -n "_commit_on_main" tests/*.py | head -4
    uv run --group dev pytest -q tests/test_train_lifecycle.py -k "fresh_never or no_build_starts or its_file_and_its_lock" 2>&1 | tail -40
Exit: 0
Output:
            if state:
                changes[tree.name] = {"worktree": str(tree), **ENTRY[state]}
            factory.train.write_train(root, {"base": "main", "order": list(changes), "changes": changes})
            head, tip = _git(tree, "rev-parse", "HEAD"), _git(root, "rev-parse", "main")
            code, out = _run(capsys, factory.cmd_fresh, tree, "001")
            if state in MEMBER["builds"]:
                assert (code, out["state"]) == (0, "fast-forwarded"), out
                assert _git(tree, "rev-parse", "HEAD") == tip
            else:
    >           assert _git(tree, "rev-parse", "HEAD") == head, "the branch stays where the train has it"
    E           AssertionError: the branch stays where the train has it
    E           assert 'f8224caf6eec...79d49446df707' == '70493631f0af...51dd1c56b50a6'
    E
    E             - 70493631f0af4cd9a30a91f999c51dd1c56b50a6
    E             + f8224caf6eecf567280150a0ce379d49446df707

    tests/test_train_lifecycle.py:345: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train_lifecycle.py::test_fresh_never_moves_the_branch_of_a_change_live_in_a_train[live]
    1 failed, 9 passed, 17 deselected in 4.07s

### Call 9

Command:
    sed -n 90,115p docs/PROCESS.md; echo -----; sed -n 205,262p docs/CONTRIBUTING.md; echo -----; sed -n 88,104p AGENTS.md; echo ----; grep -n "all refuse" -B6 -A4 plugins/factory/README.md; echo ----; grep -n "train_refusal\|restart" .sdlc/work/523-lifecycle-tables/plan.md; sed -n 3295,3315p scripts/sdlc.py; grep -rn "train_refusal" plugins scripts docs AGENTS.md
Exit: 0
Output:
            report["refusals"].append(f"{work_rel(root)}/{branch}/intent.md doesn't exist")
            return emit(1)
        report["change"] = branch
        text = intent.read_text(encoding="utf-8")
        tier = (frontmatter_list(text, "tier") or [""])[0]
        stage = (frontmatter_list(text, "stage") or [""])[0]
        if tier != "2":
            report["refusals"].append(f"{branch} is Tier {tier or '?'}: only a Tier 2 has a spec")
        if stage in ("shipped", "dropped"):
            report["refusals"].append(f"{branch} is at stage: {stage}; its spec is no longer marked")
        if not spec.is_file():
            report["refusals"].append(f"{work_rel(root)}/{branch}/spec.md doesn't exist")
        elif is_unfilled(spec):
            report["refusals"].append(f"{work_rel(root)}/{branch}/spec.md is still the scaffold")
        lines = text.splitlines()
        close = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
    plugins/factory/scripts/patch_round.py:317:    if why := factory.train_refusal(root, folder):
    plugins/factory/scripts/factory.py:2561:def train_refusal(root: Path, folder: Path) -> str | None:
    plugins/factory/scripts/factory.py:2627:    if purpose == "build" and (why := train_refusal(root, folder)):
    plugins/factory/scripts/factory.py:7869:    if why := train_refusal(root, folder):

### Call 10

Command:
    cat > /tmp/edit2.py <<'E'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a)
            s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("plugins/factory/scripts/factory.py",
    ("""    landing would change what the train stacks, gates and closes. `start`, `patch` and `restart`
        ask it before they write anything; a change the train ejected is asked for as ever.\"\"\"
    ""","""    landing would change what the train stacks, gates and closes. `start`, `patch` and `restart`
        ask it before they write anything, and `fresh` before it moves the branch; a change the train
        ejected is asked for as ever.\"\"\"
    """),
    ("""    gated and reviewed on the base they had; or `refused`,
        with why, the worktree as `fresh` found it. A real conflict is aborted (`resolve --abort`),
        left for the person: no agent runs before the run's yes.\"\"\"
    ""","""    gated and reviewed on the base they had; or `refused`, with why, the worktree as `fresh` found
        it, as for a change a landing train still has to land (`train_refusal()`). A real conflict is
        aborted (`resolve --abort`), left for the person: no agent runs before the run's yes.\"\"\"
    """),
    ("""    state, undo, why = fresh_branch(root, folder.name, out["base"])
        if why:
            return refuse(why)
        out.update(state=state, undo=undo)
    ""","""    if why := train_refusal(root, folder):
            return refuse(why)
        state, undo, why = fresh_branch(root, folder.name, out["base"])
        if why:
            return refuse(why)
        out.update(state=state, undo=undo)
    """))
    ed("tests/test_train_lifecycle.py",
    ("from factory_helpers import NAME, _change, _escalated, _files, _gate_config, _git, factory, sdlc\nfrom test_factory_gate import _behind, _commit_on_main\n",
    """from factory_helpers import (
        NAME,
        _change,
        _commit_on_main,
        _escalated,
        _files,
        _gate_config,
        _git,
        factory,
        sdlc,
    )
    from test_factory_gate import _behind
    """))
    ed("plugins/factory/README.md",
    ("""to land, `start --for build`, `patch` and `restart` all refuse, naming the train: finish it or
    stop it first. Its question and preview name each answer
    with your words for it,""","""to land, `start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train: finish
    it or stop it first. A patch round's question and preview name each answer with your words for it,"""))
    ed("docs/PROCESS.md",
    ("""differ, printing the one to paste. A start or an end (`[*]`) is no record of it at all. No state
    but a change's stage is stored: it is worked out on each read, from the records and locks named
    here.
    ""","""differ, printing the one to paste. A start or an end (`[*]`) is no record of it at all. Some
    states are stored: a change's stage on its `stage:` line, a deploy's `deploying`, `stopped` or
    `waiting` in its record, a train member's `landed` or `ejected` in the train's file. The rest, a
    deploy's `running` included, are worked out on each read from the records and locks named here.
    """))
    ed("docs/CONTRIBUTING.md",
    ("""states the step may go ahead in, so a state nobody thought of is refused. The step reads its guard
    from the table and never holds a list of its own. `None` is no record, where a move may start or
    end, and never a state. Nothing but the stage is stored: the reader works the state out from the
    records and locks on every read, and a record never gains a field to hold it.
    ""","""states the step may go ahead in, so a state nobody thought of is refused. A step with a guard in a
    table reads it from there and never lists the states again. A command no table has a guard for
    still compares the stage itself, as `mark-spec`, `write-spec` and `tell` do. `None` is no record,
    where a move may start or end, and never a state.

    Some states are stored: the stage on its line, a deploy's `deploying`, `stopped` or `waiting` in its
    record (`running` is `deploying` with the close's lock held), and a train member's `landed` or
    `ejected` in the train's file. The reader works out every other state from the records and locks on
    each read, and no record gains a field for a table.
    """))
    ed("AGENTS.md",
    ("""`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are the one place a
    state, a move or a guard is written; no guarded function holds a list of its own: CONTRIBUTING.md,
    *The lifecycle tables*. A file with two or more lines starting with `<` is an unfilled scaffold.
    ""","""`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are where their states,
    moves and guards are declared. A guard a table names is read from it, never listed again inline; a
    command with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself:
    CONTRIBUTING.md, *The lifecycle tables*. A file with two or more lines starting with `<` is an
    unfilled scaffold.
    """))
    E
    python3 /tmp/edit2.py
    sed -n 18,34p .sdlc/work/523-lifecycle-tables/plan.md; grep -n "R11" .sdlc/work/523-lifecycle-tables/plan.md
    git diff -U0 AGENTS.md | awk 'length>101'
    uv run --group dev ruff format . ; uv run --group dev ruff check .
    sed -n 789,806p plugins/factory/README.md
Exit: 0
Output:
    Found 1 error.
    `stopped`, and a change lands clear only with none, or a done one. While it runs the landing's
    first `unbuilt` signal is `patch round <k> is running: wait for it, or /sdlc-factory:build NNN if
    its session ended`, a wait and never a stop, so no batch holding it approves itself.

    On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
    always for a READY (with nothing to build, your words are the round's, `yes, <words>`), for an
    ESCALATE whose only reasons are answers to build (nothing open, no `## Reconsider the approach`),
    and at `stage: shipped` for a change a train put back. While a landing train still has the change
    to land, `start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train: finish
    it or stop it first. A patch round's question and preview name each answer with your words for it, each kept line, a carried fix and the round's gate and review. After your
    yes, `patch` records what the round is sent and the tree it opens on, `build/patch-<k>.ask.md`,
    then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    only when it touches a `[review] sensitive` path or passes `[patch] review_lines`, and
    `patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    stop the round, and the next one offers them as kept. A kept line is offered to every round until
    one that names it is done, so the round after one that stopped may find some already built, and
    its report says so. No approver runs either: `decision.md`,

### Call 11

Command:
    cat > /tmp/edit3.py <<'E'
    def ed(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a)
            s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    ed("plugins/factory/README.md",
    ("""it or stop it first. A patch round's question and preview name each answer with your words for it, each kept line, a carried fix and the round's gate and review. After your
    yes, `patch` records""","""it or stop it first. A patch round's question and preview name each answer with your words for it,
    each kept line, a carried fix and the round's gate and review. After your yes, `patch` records"""))
    ed(".sdlc/work/523-lifecycle-tables/plan.md",
    ("""`train_refusal()`, asked by `_start_out()` and
      `cmd_restart()` (R11); `cmd_upgrade()`, `cmd_fresh()` and `cmd_restart()` read where they start.
    ""","""`train_refusal()`, asked by `_start_out()`,
      `cmd_restart()` and, before it moves the branch, `cmd_fresh()` (R11); `cmd_upgrade()`,
      `cmd_fresh()` and `cmd_restart()` read where they start.
    """))
    ed("tests/lifecycles.py",
    ("""to do when there is; `tests/test_lifecycles.py` shows each one failing on a sample. A test
    builds a real record and asks the reader for its state, never the table. Not a test module, and it loads no
    script: a caller passes in what it loaded.
    ""","""to do when there is; `tests/test_lifecycles.py` shows each one failing on a sample. A test builds a
    real record and asks the reader for its state, never the table. Not a test module, and it loads no
    script: a caller passes in what it loaded.
    """))
    E
    python3 /tmp/edit3.py
    git diff --stat; git diff -U0 | grep '^+' | awk 'length>101' | cut -c1-120
    git grep -n -i "is stored\|one place a$\|state, a move or a guard\|holds a list of its own\|Nothing but the stage\|field to hold it" -- . ; grep -n -i "stored\|field to hold\|one place" scripts/run_records.py tests/test_*lifecycle*.py .sdlc/work/523-lifecycle-tables/{plan,checks}.md | head
    cat /tmp/m.sh; sed -n 95,130p tests/test_stage_lifecycle.py; sed -n 405,450p tests/test_stage_lifecycle.py
Exit: 0
Output:
        tmp_path, capsys, monkeypatch, readied, step
    ) -> None:
        """R13: `spike`, in no guard, is refused, and goes ahead once the step's guard in the table
        names it: the function holds no list of its own."""
        guard, tiers, *_ = GUARDED[step]
        tier = tiers[-1]
        made = readied(step, tier)
        assert not _goes_ahead(step, tier, "spike", made, tmp_path / "before", capsys)
        _add(monkeypatch, guard, "spike", tier)
        assert _goes_ahead(step, tier, "spike", made, tmp_path / "after", capsys)


    # What each script names at load, as the table's own value: `(script, name, guard)`.
    NAMED = (
        (factory, "STARTS", "starts"), (factory, "HOLDS", "holds"), (sdlc, "UPGRADE_FROM", "upgrade"),
        (sdlc, "SPEC_REQUIRED_FROM", "owes_spec"), (sdlc, "PLAN_REQUIRED_FROM", "owes_plan"),
    )  # fmt: skip


    def _add(monkeypatch, guard: str, stage: str, tier: int) -> None:

### Call 12

Command:
    python3 - <<'E'
    import ast
    for p,names in (("plugins/factory/scripts/factory.py",("cmd_stage",)),("plugins/factory/scripts/train.py",("_train_begin","train_running","_train_command"))):
        s=open(p).read();L=s.splitlines()
        for f in ast.parse(s).body:
            if getattr(f,"name","") in names: print(p,f.lineno);print("\n".join(L[f.lineno-1:f.end_lineno][:75]));print()
    E
    cat /tmp/mutate.py /tmp/guards.py
Exit: 0
Output:
    try:
        p.write_text(t.replace(old,new))
        r=subprocess.run(["uv","run","--group","dev","pytest","-q","--no-header",*sys.argv[2:]],capture_output=True,text=True)
        out=[l for l in r.stdout.splitlines() if l.startswith(("E  ","FAILED"))or " passed" in l or " failed" in l or "error" in l.lower()]
        print("RED" if r.returncode==1 else f"!! exit {r.returncode}"); print("\n".join(l[:230] for l in out[:int(os.environ.get('N','5'))]+out[-3:]))
    finally: p.write_text(t)
    """Take one state out of each stage guard, run R18's test, put it back; then swap code for a literal."""
    import subprocess
    from pathlib import Path
    def go(f,old,new,*t):
        p=Path(f); s=p.read_text(); assert s.count(old)==1,(s.count(old),old)
        try:
            p.write_text(s.replace(old,new))
            r=subprocess.run(["uv","run","--group","dev","pytest","-q","--no-header",*t],capture_output=True,text=True)
            fails=[l.split("::")[1].split(" - ")[0] for l in r.stdout.splitlines() if l.startswith("FAILED")]
            why=[l.strip()[:150] for l in r.stdout.splitlines() if l.startswith("E  ") and "Error" in l][:2]
            print("RED " if r.returncode==1 else f"!!{r.returncode}",old[:60].strip(),"->",new[:50].strip(),"\n    ",fails,why,flush=True)
        finally: p.write_text(s)
    R="scripts/run_records.py"; T="tests/test_stage_lifecycle.py::"
    def g(old,new): go(R,old,new,"tests/test_stage_lifecycle.py","-k","leaves_out")

### Call 13

Command:
    python3 - <<'E'
    p="plugins/factory/README.md"
    s=open(p,encoding="utf-8").read()
    i=s.index("On a change at `stage: test`, `start --for build` offers a **patch round**"); j=s.index("\n\n",i)
    print(s[i:j])
    import textwrap
    new=textwrap.fill(" ".join(s[i:j].split("\n")),100,break_long_words=False,break_on_hyphens=False)
    s=s[:i]+new+s[j:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    git diff plugins/factory/README.md
    sed -n 335,404p tests/test_stage_lifecycle.py
    grep -n '\["lands"\]\|\["prechecks"\]\|\["patches"\]\|\["closes"\]' scripts/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
    scripts/sdlc.py:9738:    found["closes"].sort()
    scripts/sdlc.py:9750:    if up["closes"]:
    scripts/sdlc.py:9751:        line += "; a push closes " + ", ".join(f"#{i}" for i in up["closes"])
    scripts/sdlc.py:11420:        for n in rec["closes"]:
    scripts/sdlc.py:11667:    "closes.md": lambda parts, path: bool(parts["closes"]["closes"]),
    scripts/sdlc.py:12139:        out["closes"] = found.titles(numbers)
    plugins/factory/scripts/autopilot.py:1425:        values["closes"] = f"[{', '.join(str(n) for n in closes)}]"
    plugins/factory/scripts/factory.py:2630:    elif purpose == "build" and stage in (*stages["patches"], *restarts) and tier in (1, 2):
    plugins/factory/scripts/factory.py:5704:            found.append(str(row["closes"]))
    plugins/factory/scripts/factory.py:10963:    if stage in stages["patches"] and patch_round.patch_offer(root, folder, stage)[0] is not None:
    plugins/factory/scripts/factory.py:12036:        closes += [n for n in e["closes"] or [] if n not in closes]
    plugins/factory/scripts/factory.py:12146:        if fields["closes"] is None or (item is not None and item.get("issues") is None):
    plugins/factory/scripts/factory.py:12154:            "closes": fields["closes"], "origin": fields["origin"],
    plugins/factory/scripts/factory.py:12905:    if group["closes"]:
    plugins/factory/scripts/factory.py:12906:        values["closes"] = _listed_value([str(n) for n in group["closes"]])
    plugins/factory/scripts/landing.py:1534:    if state and state["state"] not in factory.run_records.PATCH_LIFECYCLE["lands"]:
    plugins/factory/scripts/landing.py:2313:    prechecks = factory.run_records.STAGE_LIFECYCLE["prechecks"]
    plugins/factory/scripts/landing.py:2673:    lands = factory.run_records.STAGE_LIFECYCLE["lands"]
    plugins/factory/scripts/parking.py:399:        lands = factory.run_records.STAGE_LIFECYCLE["lands"]
    plugins/factory/scripts/patch_round.py:202:    if stage not in factory.run_records.STAGE_LIFECYCLE["patches"]:

### Call 14

Command:
    python3 - <<'E'
    import subprocess
    p="plugins/factory/README.md"
    old=subprocess.run(["git","show","HEAD:"+p],capture_output=True,text=True,encoding="utf-8").stdout
    k="On a change at `stage: test`, `start --for build` offers a **patch round**"
    para=lambda s:(s.index(k),s.index("\n\n",s.index(k)))
    i,j=para(old); o=old[i:j]
    a="""and at `stage: shipped` for a change a train put back. Its question and preview name each answer
    with your words for it, each kept line, a carried fix and the round's gate and review. After your
    yes, `patch` records"""
    b="""and at `stage: shipped` for a change a train put back. While a landing train still has the change
    to land, `start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train: finish
    it or stop it first. A patch round's question and preview name each answer with your words for it,
    each kept line, a carried fix and the round's gate and review. After your
    yes, `patch` records"""
    assert o.count(a)==1
    s=open(p,encoding="utf-8").read(); i,j=para(s)
    open(p,"w",encoding="utf-8",newline="\n").write(s[:i]+o.replace(a,b)+s[j:])
    E
    git diff -U0 plugins/factory/README.md | sed -n '/793\|79[0-9]/,/^@@ -1/p' | cut -c1-110
    cat > /tmp/rw.py <<'E'
    exec(open("/tmp/guards.py").read())
    F="plugins/factory/scripts/"
    S="tests/test_stage_lifecycle.py"; TR="tests/test_train_lifecycle.py"
    go(F+"factory.py","    if stage != at and stage not in may:\n","    if at and stage != at and stage not in may:\n",S,"-k","makes_only_a_declared_move")
    go("scripts/closing.py",'    if kind not in sdlc.run_records.STAGE_LIFECYCLE["closes"]:','    if kind and kind not in sdlc.run_records.STAGE_LIFECYCLE["closes"]:',S,"-k","leaves_out")
    go(F+"patch_round.py",'    if stage not in factory.run_records.STAGE_LIFECYCLE["patches"]:','    if stage and stage not in factory.run_records.STAGE_LIFECYCLE["patches"]:',S,"-k","leaves_out")
    go(F+"landing.py",'    lands = factory.run_records.STAGE_LIFECYCLE["lands"]','    lands = (None, *factory.run_records.STAGE_LIFECYCLE["lands"])',S,"-k","leaves_out")
    go(F+"train.py","        if begin or eject or stop or run:\n","        if eject or stop or run:\n",TR,"-k","its_file_and_its_lock")
    go(F+"factory.py",'    if why := train_refusal(root, folder):\n        return refuse(why)\n    state, undo, why = fresh_branch','    state, undo, why = fresh_branch',TR,"-k","fresh_never")
    E
    python3 /tmp/rw.py; git status --short | head -30; sed -n 1380,1400p scripts/closing.py; sed -n 195,206p plugins/factory/scripts/patch_round.py; sed -n 2668,2685p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if not _unlanded_shipped(root, folder):
                return None, f"{folder.name} is shipped and landed: there is nothing to patch"
        )
        out["proposed"] = read_impact(folder)
        out["persons"] = persons_impact(root, folder)
        out["impact"] = impact = out["persons"] or out["proposed"]
        decision = factory.read_decision(folder)[0]
        lands = factory.run_records.STAGE_LIFECYCLE["lands"]
        if meta.get("stage") not in lands or decision is None:
            return {**out, "refusal": f"{folder.name} isn't ready: stage test with a decision"}
        if (
            meta.get("stage") == "shipped"
            and not factory._commit_failed(root, folder)
            and (
                f"\n{factory.run_records.LANDED}: "
                not in "\n" + (factory._git(root, "log", "-1", "--format=%B") or "")
            )
        ):
            # A commit a person made, `stage: shipped` in it: never amended into or committed over.
            return {**out, "refusal": (

### Call 15

Command:
    sed -n '/^def _put/,/^$/p' tests/test_stage_lifecycle.py
    python3 - <<'E'
    exec(open("/tmp/guards.py").read())
    F="plugins/factory/scripts/"; S="tests/test_stage_lifecycle.py"
    o='    lands = factory.run_records.STAGE_LIFECYCLE["lands"]'
    go(F+"landing.py",o,o.replace('= factory','= (None, "", *factory')+')',S,"-k","leaves_out")
    o='        lands = factory.run_records.STAGE_LIFECYCLE["lands"]'
    go(F+"parking.py",o,o.replace('= factory','= (None, "", *factory')+')',S,"-k","leaves_out")
    E
    git diff --stat -- plugins/factory/scripts scripts
    uv run --group dev ruff format --check . ; uv run --group dev ruff check .
Exit: 0
Output:
        text, unplaced = factory.set_stage(text, stage or "", "2026-12-22")
        assert not unplaced
        intent.write_text(text, encoding="utf-8", newline="\n")
        return intent.parent

    RED  lands = factory.run_records.STAGE_LIFECYCLE["lands"] -> lands = (None, "", *factory.run_records.STAGE_
         ['test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[landing._land_readiness]'] ["E           AssertionError: ('landing._land_readiness', 1)"]
    RED  lands = factory.run_records.STAGE_LIFECYCLE["lands"] -> lands = (None, "", *factory.run_records.ST
         ['test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[parking.ready]'] ["E           AssertionError: ('parking.ready', 1)"]
     plugins/factory/scripts/factory.py     |  83 ++++++++++++++-----
     plugins/factory/scripts/landing.py     |   9 ++-
     plugins/factory/scripts/parking.py     |   3 +-
     plugins/factory/scripts/patch_round.py |   8 +-
     plugins/factory/scripts/train.py       |  10 +--
     scripts/closing.py                     |  21 ++---
     scripts/run_records.py                 | 143 +++++++++++++++++++++++++++++++++
     scripts/sdlc.py                        |  68 +++++++++-------
     8 files changed, 276 insertions(+), 69 deletions(-)
    461 files already formatted
    All checks passed!

### Call 16

Command:
    git diff -U0 plugins/factory/README.md | cut -c1-105; grep -n "patch. and .restart\|\`patch\` or \`restart\`\|patch, restart" -r docs plugins/factory/README.md plugins/factory/skills README.md AGENTS.md
Exit: 0
Output:
    index c108dd52..543be443 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -769 +769 @@ in `/sdlc:status`.
    -| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the
    +| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the
    @@ -796,2 +796,4 @@ ESCALATE whose only reasons are answers to build (nothing open, no `## Reconside
    -and at `stage: shipped` for a change a train put back. Its question and preview name each answer
    -with your words for it, each kept line, a carried fix and the round's gate and review. After your
    +and at `stage: shipped` for a change a train put back. While a landing train still has the change
    +to land, `start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train: finish
    +it or stop it first. A patch round's question and preview name each answer with your words for it,
    +each kept line, a carried fix and the round's gate and review. After your
    @@ -1702,2 +1704,3 @@ listed in this repo's `[review] sensitive` too; it commits nothing, leaving ever
    -`run_records.py`. Each docstring is its module's
    -rules: change a rule
    +`run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    +`MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and
    +`docs/PROCESS.md`'s *Lifecycles* draws them. Each docstring is its module's rules: change a rule
    plugins/factory/README.md:797:to land, `start --for build`, `fresh`, `patch` and `restart` all refuse, naming the train: finish

### Call 17

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py tests/test_stage_lifecycle.py tests/test_lifecycles.py tests/test_deploy_lifecycle.py tests/test_patch_lifecycle.py
Exit: 0
Output:
    ........................................................................ [ 55%]
    .........................................................                [100%]
    129 passed in 64.93s (0:01:04)

### Call 18

Command:
    ! git grep -n -e "Nothing but the stage is stored" -e "but a change's stage is stored" -e "never holds a list of its own" -e "no guarded function holds" -- docs AGENTS.md README.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_factory_gate.py tests/test_factory_decisions.py
Exit: 0
Output:
    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 19%]
    ........................................................................ [ 25%]
    ........................................................................ [ 32%]
    ........................................................................ [ 38%]
    ........................................................................ [ 44%]
    ........................................................................ [ 51%]
    ........................................................................ [ 57%]
    ........................................................................ [ 64%]
    ........................................................................ [ 70%]
    ........................................................................ [ 76%]
    ........................................................................ [ 83%]
    ........................................................................ [ 89%]
    ........................................................................ [ 96%]
    ............................................                             [100%]
    1124 passed in 97.17s (0:01:37)

### Call 20

Command:
    uv run --quiet --script scripts/sdlc.py accept 523
Exit: 0
Output:
    {
      "change": "523-lifecycle-tables",
      "checks": [
        {
          "name": "the docs name each table",
          "command": "grep -q '^### The lifecycle tables$' docs/CONTRIBUTING.md && ! grep -q \"patch round's states\" docs/CONTRIBUTING.md && grep -q STAGE_LIFECYCLE docs/CONTRIBUTING.md && grep -q PATCH_LIFECYCLE docs/CONTRIBUTING.md && grep -
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "0557a75b6687f7fb65dfc21527896a3eeefcc221",
      "problems": [],
      "warnings": []
    }

### Call 21

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    461 files already formatted

### Call 22

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 23

Command:
    git status --short; git log --oneline -1; grep -n "fresh" plugins/factory/skills/build/*.md | head -20
Exit: 0
Output:
    0557a75b Close 522-handover-is-a-close-key
    plugins/factory/skills/build/hold.md:32:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    plugins/factory/skills/build/hold.md:46:the change, then go on with `SKILL.md`'s Step 0, from `fresh`, and ask `start`'s question. `start`
    plugins/factory/skills/build/hold.md:92:`hold <NNN> --wait` again, the same way, with no Step 0, no `fresh` and no question. Otherwise
    plugins/factory/skills/build/patch-round.md:16:already open, which the yes goes on with). `fresh` holds it, as a run stopped part way. `--model
    plugins/factory/skills/build/rerun.md:38:`reask`: its `round` and the `roles` to ask afresh, each one fresh session, a paid run, which its
    plugins/factory/skills/build/rerun.md:53:builder starts afresh at round `round`, told the approver's reasons.
    plugins/factory/skills/build/rerun.md:89:**On a rerun whose `start` gave `reask`,** the yes approved asking each of its `roles` afresh: after
    plugins/factory/skills/build/rerun.md:97:Each is a fresh session of that role, told its own task for the round and what the script found
    plugins/factory/skills/build/seed.md:17:There is no `fresh`: the spec is drafted in the main checkout, on the base branch `new` branches
    plugins/factory/skills/build/SKILL.md:14:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh *)'
    plugins/factory/skills/build/SKILL.md:141:that count as UI, and the `fixture` data the server is given a fresh copy of), and `max_runs`, the
    plugins/factory/skills/build/SKILL.md:219:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    plugins/factory/skills/build/SKILL.md:222:`fresh` runs `sdlc.py`'s own `base` in the change's worktree, and its `resolve` when the base
    plugins/factory/skills/build/SKILL.md:234:**If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not `start`'s: it is
    plugins/factory/skills/build/SKILL.md:248:worktree, which `start` made ignore itself) after `fresh` and before the spec-writer starts, in
    plugins/factory/skills/build/SKILL.md:286:what `fresh` did, its state, `from` → `head` and its `undo`, or, when it `held`, that the run
    plugins/factory/skills/build/SKILL.md:507:     the round limit counted from `P`. At a restart's round the builder is a fresh
    plugins/factory/skills/build/SKILL.md:672:     `reask`: a rerun's yes asks each afresh, once a round, in a fresh session (a paid run, see
    plugins/factory/skills/build/words.md:56:fresh.

