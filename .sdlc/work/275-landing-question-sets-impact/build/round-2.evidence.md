# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 436df6a3-afc9-4fae-85e3-a6dbfbca21ae
Task: rework

### Call 1

Command:
    sed -n 1728,1742p docs/REFERENCE.md; grep -n "_commit_failed\|commit failed\|def test.*rerun\|def test.*failed_commit\|commit_fail" tests/test_land.py | head
Exit: 0
Output:
    branch's first-parent line reads as it does for changes landed one at a time. Its commit says who passed it, `Sdlc-Landed: by=person|auto|autopilot`; a pass
    nobody gave is `auto=1` on `Sdlc-Totals`, never a stop, and its ship and close read `auto` on
    `Sdlc-Happy`, which no first-time rate counts. A landing the factory's autopilot made
    (`/sdlc-factory:autopilot`, its `[autopilot]` table in `.sdlc/factory.toml`, read from the base
    branch and off until `enabled = true`) is `by=autopilot`, `autopilot=1` on `Sdlc-Totals` beside
    `auto=`, and its ship and close read `autopilot`: three values, never read as one another, and
    an intent autopilot opened says `opened_by: autopilot`, which `vet` reads and `status` shows. A change landed with paths that changed after its
    last review round (a hand edit after the approver) says how many on the same line,
    `Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
    compare, with the paths in the commit's body, never in a trailer. Close carries it to
    `Sdlc-Totals` as `unreviewed=`, beside `auto=`, on a landed change whose commit has it; no other
    change has the field.

    A stop is the person: an entry the harness sent (a background task's notice, a compaction summary)
    is counted as `harness=`, and a slash command other than the plugins' skills (`/reload-plugins`)
    1218:    assert code == 1 and "the commit failed" in out["refusals"][0], out
    1223:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    2518:def test_a_landing_rerun_files_each_nit_once(tmp_path) -> None:
    3788:        "its commit failed: the landing's output gives git's words; rerun it once fixed"

### Call 2

Command:
    sed -n 1195,1260p tests/test_land.py
Exit: 0
Output:
        assert _git(tree, "rev-parse", "HEAD") == before
        assert "stage: shipped" in intent.read_text(encoding="utf-8"), "ship ran before the commit"
        _hook(root, None)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
        assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
        message = _git(tree, "log", "-1", "--format=%B")
        assert message.splitlines()[-1] == "Sdlc-Landed: by=person", message
        assert f"Retired nits:\n- 2026-11-17-11: taken in by {tree.name}" in message, message
        assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
        shipped = _git(tree, "show", f"HEAD:{intent.relative_to(tree).as_posix()}")
        assert "stage: shipped" in shipped
        assert _git(tree, "show", "HEAD:.sdlc/work/inbox.md") == REGISTER.rstrip("\n"), "134 R1"
        held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md")
        assert f"Retire 2026-11-17-11: taken in by {tree.name}" in held


    def test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected(
        tmp_path, capsys, monkeypatch
    ) -> None:

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text()
    anchor = "def test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected("
    new = '''@needs_uv
    def test_a_rerun_after_a_failed_commit_keeps_the_persons_impact(tmp_path, capsys) -> None:
        """275 R4, R5: the rerun after a failed commit (`_commit_failed()`) writes the trailer the
        first run would have, `impact=` and `proposed=` included, on the impact the first run set."""
        root = _repo(tmp_path)
        tree = _ready(root, "retried", "retried's one", impact="major")
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person",
                         impacts=["001=minor"])  # fmt: skip
        assert code == 0, out
        _hook(root, "hook says no")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "hook says no" in out["refusals"][0], out
        _hook(root, None)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        message = _git(tree, "log", "-1", "--format=%B")
        assert message.splitlines()[-1] == "Sdlc-Landed: by=person impact=minor proposed=major"
        assert _landed_impact(tree) == "minor"


    '''
    assert anchor in t; t = t.replace(anchor, new + anchor, 1); p.write_text(t)
    EOF
    grep -n "rerun\|first run" plugins/factory/scripts/landing.py | grep -n "_land_commit" ; grep -n "_land_commit(root, folder, by, nits, unreviewed, \*\*whose)" plugins/factory/scripts/landing.py
Exit: 0
Output:
    1550:        if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
    1570:        if why := _land_commit(root, folder, by, nits, unreviewed, **whose):

### Call 4

Command:
    cp plugins/factory/scripts/landing.py /tmp/landing-275.bak && sed -i '' '1570s/, \*\*whose)/)/' plugins/factory/scripts/landing.py && sed -n 1570p plugins/factory/scripts/landing.py && uv run --group dev pytest -q tests/test_land.py -k rerun_after_a_failed_commit_keeps 2>&1 | tail -3; cp /tmp/landing-275.bak plugins/factory/scripts/landing.py && git diff --stat plugins/factory/scripts/landing.py
Exit: 0
Output:
            if why := _land_commit(root, folder, by, nits, unreviewed):
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_rerun_after_a_failed_commit_keeps_the_persons_impact
    1 failed, 124 deselected in 48.48s
     plugins/factory/scripts/landing.py | 132 ++++++++++++++++++++++++++++---------
     1 file changed, 100 insertions(+), 32 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    old = '''compare, with the paths in the commit's body, never in a trailer. Close carries it to'''
    new = '''compare, with the paths in the commit's body, never in a trailer. A change whose impact the
    person changed at the landing (`yes, with a change`) says so on the same line,
    `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, the person's and the approver's,
    before any `unreviewed=`; a landing without them shipped the approver's impact. Close carries it to'''
    assert t.count(old) == 1; t = t.replace(old, new); p.write_text(t)
    EOF
    grep -c "whose)" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    old = "before any `unreviewed=`; a landing without them shipped the approver's impact. Close carries it to\n`Sdlc-Totals` as `unreviewed=`,"
    new = "before any `unreviewed=`; a landing without them shipped the approver's impact. Close carries\nthe unreviewed count to `Sdlc-Totals` as `unreviewed=`,"
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    sed -n 1735,1745p docs/REFERENCE.md
Exit: 0
Output:
    last review round (a hand edit after the approver) says how many on the same line,
    `Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
    compare, with the paths in the commit's body, never in a trailer. A change whose impact the
    person changed at the landing (`yes, with a change`) says so on the same line,
    `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, the person's and the approver's,
    before any `unreviewed=`; a landing without them shipped the approver's impact. Close carries
    the unreviewed count to `Sdlc-Totals` as `unreviewed=`, beside `auto=`, on a landed change whose commit has it; no other
    change has the field.

    A stop is the person: an entry the harness sent (a background task's notice, a compaction summary)
    is counted as `harness=`, and a slash command other than the plugins' skills (`/reload-plugins`)

### Call 7

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    372 files already formatted

### Call 8

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py -k "rerun or failed or impact"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ............                                                             [100%]
    12 passed in 20.57s

### Call 9

Command:
    uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 48%]
    ........................................................................ [ 97%]
    ...                                                                      [100%]
    147 passed in 1.95s

