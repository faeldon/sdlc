# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c71aa1d2-2ced-4507-ba1f-83718e4ac428
Task: review

### Call 1

Command:
    ls -R .sdlc/work/311-kept-change-back-to-factory && git status --short && git log --oneline -6
Exit: 0
Output:
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/311-kept-change-back-to-factory/
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    6e3ac724 A held build starts on its own once what it waits on lands

### Call 2

Command:
    git diff -- plugins/
Exit: 0
Output:
    +  changes its landing review kept lands through `/sdlc-factory:land <NNN>`, answered `yes, with a
    +  change`, which offers them as the fix for its builder; otherwise the person lands it later with
    +  `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship` from its worktree only where the reason
    +  says `ship it by hand`.
     - `stop`: every change not landed goes back to its pre-train commit, and the train ends; then
       Step 4, without the loop:

    @@ -355,8 +363,10 @@ Then `train --run` with `run_in_background`, as above.
     Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
     and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
     archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    -`cause` `gate`, with its undo, or the person resumed past it; and what the person does next:
    -`/sdlc-factory:land NNN` once fixed, or `/sdlc:ship NNN` from its worktree), put back by a stop,
    +`cause` `gate`, with its undo, or the person resumed past it; and what the person does next: for
    +changes its landing review kept, `/sdlc-factory:land <NNN>`, answered `yes, with a change`, which
    +offers them as the fix; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
    +from its worktree only where the reason says `ship it by hand`), put back by a stop,
     excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
     cases' score or why they were skipped (run before any stack), each undone item's disposition and
     where it went (the seed's id, in the register once it closed), and each decision confirmed. Say

### Call 3

Command:
    grep -n "def train_names\|def _landing_commit\|def cmd_land_close\|def register_only\|def _close_reading\|\"stacked\"\]\|\[\"on\"\]\|def _record_landed\|def _train_landed" plugins/factory/scripts/landing.py; grep -n "def test_a_kept_change_lands_through_a_fix_at_its_next_landing" -A110 tests/test_train.py
Exit: 0
Output:
    3996-    code, out = _run(
    3997-        capsys, factory.landing.cmd_train, root, begin=["2"], by="person", fix=["2=R1"]
    3998-    )
    3999-    assert code == 0 and out["fixes"] == [{"change": two, "ask": "R1"}], out
    4000-    readings = drive_train(factory, root, capsys, fix=fix)
    4001-    last = readings[-1]
    4002-    assert last["next"] == "done" and last["landed"] == [two] and not last["ejected"], last
    4003-    steps = [(r["next"], r.get("change")) for r in readings]
    4004-    at = steps.index(("fix", two))
    4005-    assert ("gate", two) in steps[at:], steps
    4006-    reviews = [r["verdict"] for r in readings if r.get("next") == "review"]
    4007-    assert {v["round"] for v in reviews} == {kept_round + 1}, "a new round, never the ejected one"
    4008-    assert reviews[0]["fixed"] and set(reviews[0]["missing"]) == set(REVIEWED), reviews[0]
    4009-    close = next(c for c in _git(root, "log", "--format=%H %s", "main").splitlines()
    4010-                 if c.endswith(f"Close {two}"))  # fmt: skip
    4011-    landed = _git(root, "log", "-1", "--format=%B", close.split()[0] + "^")
    4012-    assert f"Fixed while landing (land-{kept_round + 1}): {offer}" in landed, landed
    4013-    assert re.search(r"^Sdlc-Landed: by=person\b", landed, re.M), landed
    4014-    assert "by=auto" not in landed, "the person's rerun, never the first train's word"
    4015-    assert _git(root, "show", f"{close.split()[0]}^:bb.txt") == "bb, and more"

### Call 4

Command:
    sed -n 2420,2570p plugins/factory/scripts/landing.py; sed -n 2835,2880p plugins/factory/scripts/landing.py; grep -n "^def _three\|^def _begin\|^def _keeping\|^def drive_train" -A35 tests/test_train.py | head -150; grep -rn "def drive_train" tests/
Exit: 0
Output:
    490-
    491-
    492-@needs_uv
    493-def test_a_train_stacks_each_change_on_the_one_before(tmp_path, capsys) -> None:
    494-    """R1: change 1 goes onto the base branch's tip and change k onto stacked commit k−1, each
    495-    rebased in its own worktree; `<trunk>..<k>` holds exactly changes 1..k's commits."""
    496-    root, trees = _three(tmp_path)
    497-    _begin(root, capsys)
    498-    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
    499-    assert readings[-1].get("change") == trees[0].name, readings
    500-    heads = [_git(t, "rev-parse", "HEAD") for t in trees]
    501-    base = _git(root, "rev-parse", "main")
    502-    assert _git(trees[0], "rev-parse", "HEAD^") == base
    503-    for k in (1, 2):
    504-        assert _git(trees[k], "rev-parse", "HEAD^") == heads[k - 1], f"{k + 1} on {k}"
    505-        own = _git(trees[k], "rev-list", f"main..{trees[k].name}").splitlines()
    506-        assert own == list(reversed(heads[: k + 1])), "exactly changes 1..k, one commit each"
    507-        dirty = _git(trees[k], "status", "--porcelain").splitlines()
    508-        assert all(f".sdlc/work/{trees[k].name}/" in d for d in dirty), (
    tests/train_driver.py:64:def drive_train(

### Call 5

Command:
    S=$(mktemp -d) && echo $S && cat > $S/test_probe_stack.py <<'EOF'
    import re

    from test_train import *  # noqa: F403
    from test_train import _begin, _folder, _git, _keeping, _ready, _run, _three, drive_train, factory


    def test_probe_relanded_first_with_a_change_stacked_on_it(tmp_path, capsys):
        root, trees = _three(tmp_path, check="true")
        one, folder = trees[0].name, _folder(trees[0])
        _begin(root, capsys, "auto")
        review, arbitrate = _keeping(one)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
        print("FIRST landed", first["landed"], "ejected", first["ejected"])
        four = _ready(root, "dd", {"dd.txt": "dd\n"})
        code, checked = _run(capsys, factory.landing.cmd_land_check, root, ["001", "004"])
        print("SHOWN", checked["shown"])
        print("CLEAR", checked["clear"], [c["signals"] for c in checked["batch"]])
        offer = checked["batch"][0]["kept"]["offer"]
        (folder / "decisions.md").write_text(
            f"# Decisions\n\n- [x] R1 (person, fix): {offer}\n", encoding="utf-8"
        )
        code, out = _run(
            capsys, factory.landing.cmd_train, root, begin=["1", "4"], by="person", fix=["1=R1"]
        )
        print("BEGIN", code, out)

        def fix(tree):
            (tree / "aa.txt").write_text("aa, and more\n", encoding="utf-8")

        last = drive_train(factory, root, capsys, fix=fix)[-1]
        print("LAST", last)
        print(_git(root, "log", "--first-parent", "--format=%s", "main"))
        for name in (one, four.name):
            close = next(
                c.split()[0]
                for c in _git(root, "log", "--format=%H %s", "main").splitlines()
                if c.endswith(f"Close {name}")
            )
            print("MESSAGE", name)
            print(_git(root, "log", "-1", "--format=%B", close + "^"))
    EOF
    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir $S -c pyproject.toml $S/test_probe_stack.py::test_probe_relanded_first_with_a_change_stacked_on_it
Exit: 1
Output:
        def test_probe_relanded_first_with_a_change_stacked_on_it(tmp_path, capsys):
            root, trees = _three(tmp_path, check="true")
            one, folder = trees[0].name, _folder(trees[0])
            _begin(root, capsys, "auto")
            review, arbitrate = _keeping(one)
            first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
            print("FIRST landed", first["landed"], "ejected", first["ejected"])
            four = _ready(root, "dd", {"dd.txt": "dd\n"})
            code, checked = _run(capsys, factory.landing.cmd_land_check, root, ["001", "004"])
            print("SHOWN", checked["shown"])
            print("CLEAR", checked["clear"], [c["signals"] for c in checked["batch"]])
    >       offer = checked["batch"][0]["kept"]["offer"]
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: 'NoneType' object is not subscriptable

    <tmp>/tmp.9wb9fjKTB0/test_probe_stack.py:18: TypeError
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/tmp.9wb9fjKTB0/test_probe_stack.py::test_probe_relanded_first_with_a_change_stacked_on_it
    1 failed in 51.70s

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_land.py::test_land_shown_offers_the_kept_lines tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_land.py::test_a_landing_fix_is_said_in_the_commit tests/test_land.py::test_a_fix_already_made_is_still_a_signal tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 79.93s (0:01:19)

### Call 7

Command:
    S=$(mktemp -d) && cat > $S/test_probe_why.py <<'EOF'
    from test_train import _begin, _folder, _keeping, _run, _three, drive_train, factory


    def test_probe_why(tmp_path, capsys):
        root, trees = _three(tmp_path, check="true")
        one = trees[0].name
        _begin(root, capsys, "auto")
        review, arbitrate = _keeping(one)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
        print("FIRST", first["next"], "landed", first["landed"], "ejected", first["ejected"])
        code, checked = _run(capsys, factory.landing.cmd_land_check, root, ["001"])
        print("CHECK", code, checked)
    EOF
    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider --rootdir $S -c pyproject.toml $S/test_probe_why.py::test_probe_why
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    CHECK 0 {'batch': [], 'excluded': [], 'over_limit': [], 'clear': False, 'question': None, 'shown': None, 'auto': True, 'limit': 5, 'warnings': []}
    .
    1 passed in 31.44s

### Call 8

Command:
    S=$(mktemp -d) && cat > $S/test_probe_why2.py <<'EOF'
    import sys

    from test_train import _begin, _git, _keeping, _three, drive_train, factory


    def test_probe_why(tmp_path, capsys):
        root, trees = _three(tmp_path, check="true")
        one = trees[0].name
        _begin(root, capsys, "auto")
        review, arbitrate = _keeping(one)
        readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        steps = [(r.get("next"), r.get("change")) for r in readings]
        log = _git(root, "log", "--first-parent", "--format=%s", "main")
        with capsys.disabled():
            print("STEPS", steps, file=sys.stderr)
            print("LAST", readings[-1], file=sys.stderr)
            print(log, file=sys.stderr)
    EOF
    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir $S -c pyproject.toml $S/test_probe_why2.py::test_probe_why
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    STEPS [('commit', '001-aa'), ('commit', '002-bb'), ('commit', '003-cc'), ('stack', '002-bb'), ('stack', '003-cc'), ('gate', '003-cc'), ('review', '002-bb'), ('review', '003-cc'), ('close', '001-aa'), ('close', '002-bb'), ('close', '003-cc')
    LAST {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, 'by': 'auto', 'base': 'main', 'order': ['001-aa', '002-bb', '003-cc'], 'live': [], 'landed': ['001-aa', '002-bb', '003-cc'], 'ejected': [], 'moves': 0, 'register_mov
    Close 003-cc
    cc
    Close 002-bb
    bb
    Close 001-aa
    aa
    init
    .                                                                        [100%]
    1 passed in 33.21s

### Call 9

Command:
    S=$(mktemp -d) && cat > $S/test_probe_stack2.py <<'EOF'
    import sys

    from test_train import _begin, _folder, _git, _keeping, _ready, _run, _three, drive_train, factory


    def say(capsys, *a):
        with capsys.disabled():
            print(*a, file=sys.stderr)


    def test_probe_relanded_with_a_change_stacked_on_it(tmp_path, capsys):
        root, trees = _three(tmp_path, check="true")
        two, folder = trees[1].name, _folder(trees[1])
        _begin(root, capsys, "auto")
        review, arbitrate = _keeping(two)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
        say(capsys, "FIRST landed", first["landed"], "ejected", first["ejected"])
        four = _ready(root, "dd", {"dd.txt": "dd\n"})
        code, checked = _run(capsys, factory.landing.cmd_land_check, root, ["002", "004"])
        say(capsys, "SHOWN", checked["shown"])
        say(capsys, "CLEAR", checked["clear"], [c["signals"] for c in checked["batch"]])
        offer = checked["batch"][0]["kept"]["offer"]
        (folder / "decisions.md").write_text(
            f"# Decisions\n\n- [x] R1 (person, fix): {offer}\n", encoding="utf-8"
        )
        code, out = _run(
            capsys, factory.landing.cmd_train, root, begin=["2", "4"], by="person", fix=["2=R1"]
        )
        say(capsys, "BEGIN", code, out)

        def fix(tree):
            (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")

        readings = drive_train(factory, root, capsys, fix=fix)
        say(capsys, "STEPS", [(r.get("next"), r.get("change")) for r in readings])
        say(capsys, "LANDED", readings[-1]["landed"], "EJECTED", readings[-1]["ejected"])
        say(capsys, _git(root, "log", "--first-parent", "--format=%s", "main"))
        for line in _git(root, "log", "--format=%H %s", "main").splitlines():
            sha, subject = line.split(" ", 1)
            if subject in (f"Close {two}", f"Close {four.name}"):
                say(capsys, "BEFORE", subject)
                say(capsys, _git(root, "log", "-1", "--format=%B", sha + "^"))
    EOF
    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir $S -c pyproject.toml $S/test_probe_stack2.py::test_probe_relanded_with_a_change_stacked_on_it
Exit: 0
Output:
    cc
    Close 001-aa
    aa
    init
    BEFORE Close 004-dd
    dd

    <What's wrong or missing today, in the originator's own words. See .sdlc/work/004-dd/.

    Sdlc-Landed: by=person
    BEFORE Close 002-bb
    bb

    <What's wrong or missing today, in the originator's own words. See .sdlc/work/002-bb/.

    Fixed while landing (land-2): behaviour: bb.txt:1: say more

    Sdlc-Landed: by=person
    .                                                                        [100%]
    1 passed in 50.31s

## Run 2

Session: 1aec4617-8404-4b4d-b5e6-a53e1e556016
Task: mend

### Call 1

Command:
    ls -R .sdlc/work/311-kept-change-back-to-factory; git log --oneline -8; git status --short
Exit: 0
Output:
    spec-questions.md
    spec-writer.sessions
    step.md
    stopped.md
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    6e3ac724 A held build starts on its own once what it waits on lands
    bddbcc16 Close 307-retro-figure-gaps
    9f147511 The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/311-kept-change-back-to-factory/

### Call 2

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_land.py::test_land_shown_offers_the_kept_lines tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_land.py::test_a_landing_fix_is_said_in_the_commit tests/test_land.py::test_a_fix_already_made_is_still_a_signal tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 30.03s

### Call 3

Command:
    S=$(mktemp -d) && cat > $S/test_probe_stack2.py <<'EOF'
    import sys

    from test_train import _begin, _folder, _git, _keeping, _ready, _run, _three, drive_train, factory


    def say(capsys, *a):
        with capsys.disabled():
            print(*a, file=sys.stderr)


    def test_probe_relanded_with_a_change_stacked_on_it(tmp_path, capsys):
        root, trees = _three(tmp_path, check="true")
        two, folder = trees[1].name, _folder(trees[1])
        _begin(root, capsys, "auto")
        review, arbitrate = _keeping(two)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
        say(capsys, "FIRST landed", first["landed"], "ejected", first["ejected"])
        four = _ready(root, "dd", {"dd.txt": "dd\n"})
        code, checked = _run(capsys, factory.landing.cmd_land_check, root, ["002", "004"])
        say(capsys, "SHOWN", checked["shown"])
        say(capsys, "CLEAR", checked["clear"], [c["signals"] for c in checked["batch"]])
        offer = checked["batch"][0]["kept"]["offer"]
        (folder / "decisions.md").write_text(
            f"# Decisions\n\n- [x] R1 (person, fix): {offer}\n", encoding="utf-8"
        )
        code, out = _run(
            capsys, factory.landing.cmd_train, root, begin=["2", "4"], by="person", fix=["2=R1"]
        )
        say(capsys, "BEGIN", code, out)

        def fix(tree):
            (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")

        readings = drive_train(factory, root, capsys, fix=fix)
        say(capsys, "STEPS", [(r.get("next"), r.get("change")) for r in readings])
        say(capsys, "LANDED", readings[-1]["landed"], "EJECTED", readings[-1]["ejected"])
        say(capsys, _git(root, "log", "--first-parent", "--format=%s", "main"))
        for line in _git(root, "log", "--format=%H %s", "main").splitlines():
            sha, subject = line.split(" ", 1)
            if subject in (f"Close {two}", f"Close {four.name}"):
                say(capsys, "BEFORE", subject)
                say(capsys, _git(root, "log", "-1", "--format=%B", sha + "^"))
    EOF
    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir $S -c pyproject.toml $S/test_probe_stack2.py::test_probe_relanded_with_a_change_stacked_on_it
Exit: 0
Output:
    cc
    Close 001-aa
    aa
    init
    BEFORE Close 004-dd
    dd

    <What's wrong or missing today, in the originator's own words. See .sdlc/work/004-dd/.

    Sdlc-Landed: by=person
    BEFORE Close 002-bb
    bb

    <What's wrong or missing today, in the originator's own words. See .sdlc/work/002-bb/.

    Fixed while landing (land-2): behaviour: bb.txt:1: say more

    Sdlc-Landed: by=person
    .                                                                        [100%]
    1 passed in 77.75s (0:01:17)

### Call 4

Command:
    S=$(mktemp -d) && cat > $S/test_probe_stack3.py <<'EOF' && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir $S -c pyproject.toml $S/test_probe_stack3.py::test_probe_relanded_with_a_change_stacked_on_it
    import sys

    from test_train import _begin, _folder, _git, _keeping, _ready, _run, _three, drive_train, factory


    def say(capsys, *a):
        with capsys.disabled():
            print(*a, file=sys.stderr)


    def test_probe_relanded_with_a_change_stacked_on_it(tmp_path, capsys):
        root, trees = _three(tmp_path, check="true")
        two, folder = trees[1].name, _folder(trees[1])
        _begin(root, capsys, "auto")
        review, arbitrate = _keeping(two)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
        say(capsys, "FIRST landed", first["landed"], "ejected", first["ejected"])
        four = _ready(root, "dd", {"dd.txt": "dd\n"})
        code, checked = _run(capsys, factory.landing.cmd_land_check, root, ["002", "004"])
        say(capsys, "SHOWN", checked["shown"])
        say(capsys, "CLEAR", checked["clear"], [c["signals"] for c in checked["batch"]])
        offer = checked["batch"][0]["kept"]["offer"]
        (folder / "decisions.md").write_text(
            f"# Decisions\n\n- [x] R1 (person, fix): {offer}\n", encoding="utf-8"
        )
        code, out = _run(
            capsys, factory.landing.cmd_train, root, begin=["2", "4"], by="person", fix=["2=R1"]
        )
        say(capsys, "BEGIN", code, out)

        def fix(tree):
            (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")

        readings = drive_train(factory, root, capsys, fix=fix)
        say(capsys, "STEPS", [(r.get("next"), r.get("change")) for r in readings])
        say(capsys, "LANDED", readings[-1]["landed"], "EJECTED", readings[-1]["ejected"])
        say(capsys, _git(root, "log", "--first-parent", "--format=%s", "main"))
        for line in _git(root, "log", "--format=%H %s", "main").splitlines():
            sha, subject = line.split(" ", 1)
            if subject in (f"Close {two}", f"Close {four.name}"):
                say(capsys, "BEFORE", subject)
                say(capsys, _git(root, "log", "-1", "--format=%B", sha + "^"))
    EOF
Exit: 0
Output:
    cc
    Close 001-aa
    aa
    init
    BEFORE Close 004-dd
    dd

    <What's wrong or missing today, in the originator's own words. See .sdlc/work/004-dd/.

    Sdlc-Landed: by=person
    BEFORE Close 002-bb
    bb

    <What's wrong or missing today, in the originator's own words. See .sdlc/work/002-bb/.

    Fixed while landing (land-2): behaviour: bb.txt:1: say more

    Sdlc-Landed: by=person
    .                                                                        [100%]
    1 passed in 50.96s

