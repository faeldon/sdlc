# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bf9e1d50-c7d7-4d00-bf44-991055403350
Task: review

### Call 1

Command:
    ls .sdlc/work/311-kept-change-back-to-factory .sdlc/work/311-kept-change-back-to-factory/build .sdlc/work/311-kept-change-back-to-factory/reviews/*; git log --oneline -8; git status --short
Exit: 0
Output:
    docs.md
    security.md
    test.md
    verified.md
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
    git diff plugins/factory/scripts/landing.py; git diff --stat; grep -n "^def test_.*\(reland\|by_person\|amend\|stray\|staged\)" tests/test_train.py
Exit: 0
Output:
    +        lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
    +        tried = _fix_tried(folder, k) is not None
    +        return {"round": k, "lines": lines, "offer": "; ".join(lines), "tried": tried}
    +    return None
     plugins/factory/README.md            |  12 +-
     plugins/factory/scripts/landing.py   | 177 +++++++++++++++++++----
     plugins/factory/skills/land/SKILL.md |  26 ++--
     tests/test_autopilot.py              |   5 +
     tests/test_land.py                   | 268 +++++++++++++++++++++++++++++++++++
     tests/test_skills.py                 |  22 +++
     tests/test_train.py                  | 112 +++++++++++++++
     7 files changed, 588 insertions(+), 34 deletions(-)
    597:def test_train_begin_refuses_an_impact_not_by_person(tmp_path, capsys, monkeypatch, by) -> None:
    1649:def test_a_staged_modify_delete_resolution_lands(
    1678:def test_a_path_staged_as_kept_is_no_deletion(tmp_path, capsys) -> None:
    1715:def test_a_deleted_both_modified_file_is_refused(tmp_path, capsys, staged) -> None:
    1752:def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys, how) -> None:
    3138:def test_an_ejection_is_recorded_and_amended_in(tmp_path, capsys) -> None:
    4036:def test_only_the_persons_train_records_a_relanded_landing_as_theirs(tmp_path) -> None:
    4059:def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_train.py::test_only_the_persons_train_records_a_relanded_landing_as_theirs tests/test_train.py::test_a_relanded_close_never_commits_a_staged_stray tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_land.py::test_land_shown_offers_the_kept_lines tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_land.py::test_a_landing_fix_is_said_in_the_commit tests/test_land.py::test_a_fix_already_made_is_still_a_signal tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 88.46s (0:01:28)

### Call 4

Command:
    S=$(mktemp -d) && cat > $S/test_probe.py <<'EOF' && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir $S -c pyproject.toml $S/test_probe.py
    import sys

    from test_train import _begin, _folder, _git, _keeping, _ready, _repo, _run, _three, drive_train, factory


    def say(capsys, *a):
        with capsys.disabled():
            print(*a, file=sys.stderr)


    def test_two_trains(tmp_path, capsys):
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
        assert code == 0, out

        def fix(tree):
            (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")

        last = drive_train(factory, root, capsys, fix=fix)[-1]
        say(capsys, "LANDED", last["landed"], "EJECTED", last["ejected"])
        assert last["landed"] == [two, four.name], last
        for line in _git(root, "log", "--format=%H %s", "main").splitlines():
            sha, subject = line.split(" ", 1)
            if subject in (f"Close {two}", f"Close {four.name}"):
                say(capsys, "BEFORE", subject)
                say(capsys, _git(root, "log", "-1", "--format=%B", sha + "^"))


    def test_stray_then_clean(tmp_path, capsys):
        root = _repo(tmp_path, check="true")
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        _begin(root, capsys, "person", "001")
        (tree / "stray.txt").write_text("unreviewed\n", encoding="utf-8")
        _git(tree, "add", "stray.txt")
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        say(capsys, "STRAY", code, out)
        say(capsys, "STATUS", _git(tree, "status", "--short"))
        _git(tree, "rm", "-q", "-f", "stray.txt")
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        say(capsys, "CLEAN", code, out)
        say(capsys, _git(root, "log", "-3", "--format=%s%n%b", "main"))
    EOF
Exit: 0
Output:
    Sdlc-Totals: elapsed=747 required=4 target=5 allowance=1
    Sdlc-Rework: final=1 rounds=1 changes=0 escalate=0 blocking=0 defaults=0 defaults_open=0 defaults_settled=0
    Sdlc-Review: behaviour changes=0 requests=0
    Sdlc-Review: code changes=0 requests=0
    Sdlc-Review: docs changes=0 requests=0
    Sdlc-Review: security changes=0 requests=0
    Sdlc-Review: test changes=0 requests=0
    Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=yes first=1 of=1
    Sdlc-Lead: lead=1 landing=0 source=git
    Sdlc-Runtime: plugin=1.13.0
    Sdlc-Base: 2c1c780db51ec89a3b58b08dfcf51f44de3965a0

    aa
    <What's wrong or missing today, in the originator's own words. See .sdlc/work/001-aa/.

    Sdlc-Landed: by=person

    init
    .                                                                       [100%]
    2 passed in 59.12s

