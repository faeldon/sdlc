# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ff531fb4-e95b-4f7b-91dc-31d7cb788b75
Task: build

### Call 1

Command:
    ls .sdlc/work/416-train-tests-build-each-setup-once && cat .sdlc/work/416-train-tests-build-each-setup-once/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    6. **Folds**: R9 into the rerun test (the no-check train of three that lands to done); the
       gate-needs fix into the stored-fix test (its check red until the fix); the gate half of the
       resolution test into the replay test, the rest renamed
       `test_a_review_ejection_drops_its_resolution`; 385 R11's count onto the step-memo test's
       memo-on run; the staged modify/delete cases asserting a clean status, one driven to done.

    ## Tests

    No requirement changes: every assertion moves into the test that now holds it, and every
    requirement id the old docstrings cited is named in the new one. Each merged test is run by name
    after its slice; the whole file at the end, `-n 0 --durations`, for `notes.md`.

    ## Rollback

    Tests only: `git revert` undoes it all.
     M tests/test_train.py
    ?? .sdlc/work/416-train-tests-build-each-setup-once/
    317d1296 Retire 2026-12-17-3
    52c23a8e Close 407-train-reading-asks-git-less
    1853b971 The train's plain reading asks git less

### Call 2

Command:
    ls -la .sdlc/work/416-train-tests-build-each-setup-once/runs && cat .sdlc/work/416-train-tests-build-each-setup-once/runs/* 2>/dev/null | head -50 && git diff --stat && git grep -n "test_a_reading_asks_git_each_question_once\|test_each_landed_change_records_its_place\|test_a_driven_train_reads_git_within_its_bound\|test_a_driven_trains_steps_read_git_within\|test_a_stopped_train_puts_every\|test_a_stopped_trains_rows_name_it\|test_an_ejection_is_recorded_and_amended_in\|test_a_train_of_three_lands_as_three_closes\|test_a_fix_the_gate_needs_is_made_before_the_gate\|test_a_gate_ejection_keeps_its_resolution\|test_a_driven_train_of_two_starts_few_git" -- . ':!.sdlc/work/inbox.md'
Exit: 0
Output:
    {"step": "check", "kind": "gate", "level": "normal", "share": 7, "weight": 5, "nested": 1, "pool": 10, "admitted": "fit", "since": "2026-12-17T01:50:03Z", "until": "2026-12-17T01:57:27Z", "wall": 444.108, "cpu": 2082.137, "peak_kb": 457248}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-17T01:50:03Z", "until": "2026-12-17T01:57:27Z", "wall": 444.361, "cpu": 2082.597, "peak_kb": 4572
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 10, "admitted": "fit", "since": "2026-12-17T05:28:33Z", "until": "2026-12-17T05:28:34Z", "wall": 0.437, "cpu": 0.047, "peak_kb": 6160}
    {"step": "command", "kind": "agent", "since": "2026-12-16T22:52:10Z", "until": "2026-12-16T22:56:36Z", "pool": 265.8, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T22:56:40Z", "until": "2026-12-16T22:57:00Z", "pool": 20.3, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T22:57:05Z", "until": "2026-12-16T22:57:15Z", "pool": 10.3, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T22:57:19Z", "until": "2026-12-16T22:57:29Z", "pool": 10.3, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T22:57:34Z", "until": "2026-12-16T23:02:35Z", "pool": 301.4, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T22:57:44Z", "until": "2026-12-16T23:02:46Z", "pool": 301.5, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:02:50Z", "until": "2026-12-16T23:07:52Z", "pool": 301.6, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:07:55Z", "until": "2026-12-16T23:12:56Z", "pool": 301.4, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:13:05Z", "until": "2026-12-16T23:14:55Z", "pool": 110.5, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:15:00Z", "until": "2026-12-16T23:20:01Z", "pool": 301.7, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:15:04Z", "until": "2026-12-16T23:20:05Z", "pool": 301.6, "memory": 0.0, "took": false}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:20:21Z", "until": "2026-12-16T23:23:27Z", "pool": 186.1, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:24:29Z", "until": "2026-12-16T23:28:50Z", "pool": 261.1, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:29:02Z", "until": "2026-12-16T23:29:32Z", "pool": 30.3, "memory": 0.0, "took": true}
    {"step": "command", "kind": "agent", "since": "2026-12-16T23:44:14Z", "until": "2026-12-16T23:49:15Z", "pool": 300.9, "memory": 0.0, "took": false}
     tests/test_train.py | 639 +++++++++++++++++++++++-----------------------------
     1 file changed, 286 insertions(+), 353 deletions(-)

### Call 3

Command:
    cat .sdlc/work/416-train-tests-build-each-setup-once/runs/step.md; git diff tests/test_train.py | head -700
Exit: 0
Output:
    +    310 R1: at the train's first `close`, one more reading asks git each question the memo keeps
    +    once a checkout: no branch tip, `--git-path`, config at the base or intent at a commit read
    +    twice.
    +
    +    R11: then stopped, every change not landed goes back to its pre-train commit: its parent is
    +    its old base again, its tree outside its own folder is its pre-train commit's, a `stop`
    +    record is in its commit, and no branch holds another change's commit.
    +
    +    180 R4, 174 R4: the stopped train leaves one `stop` row in each committed change's commit,
    +    each naming the train by its `began`, 174's three keys first (its time, and the landing round
    +    the change had reached, which its commit still holds: nit 2026-11-19-38) and `train` last; a
    +    change the train never moved records nothing. One walk to the first close serves all four
    +    (416)."""
         root, trees = _three(tmp_path)
    +    base = _git(root, "rev-parse", "main")
         _begin(root, capsys)
         readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
         assert readings[-1].get("change") == trees[0].name, readings
    ...
    </persisted-output>

### Call 4

Command:
    git diff tests/test_train.py | sed -n 700,900p; grep -n "def test_a_red_tip_ejects_the_change_at_fault" tests/test_train.py
Exit: 0
Output:
    -    processes, every in-process step's and `sdlc.py` call's counted."""
    -    root, _ = _three(tmp_path, check="test ! -f bb.txt", n=2)
    -    calls = git_calls(monkeypatch, children=True)
    -    _begin(root, capsys)
    -    readings = drive_train(factory, root, capsys)
    -    assert readings[-1]["next"] == "done", readings[-1]
    -    assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
    -    assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    -
    -
     # ---------------------------------------------------------------- a kept change at landing (311)


    @@ -4836,8 +4768,9 @@ def test_a_kept_change_lands_through_a_fix_at_its_next_landing(tmp_path, capsys)
         `yes, with a change` takes the offer as the fix, which its builder makes, the tip is gated,
         every reviewer at the run's depth reads a new round, and two lands, its commit saying so.
         The first train passed itself: the person's rerun records two's landing as theirs,
    -    `Sdlc-Landed: by=person`, so `land --close` takes the fix (D2)."""
    -    root, trees = _three(tmp_path, check="true")
    880:def test_a_red_tip_ejects_the_change_at_fault(tmp_path, capsys) -> None:

### Call 5

Command:
    sed -n 880,935p tests/test_train.py; sed -n 3110,3135p tests/test_train.py
Exit: 0
Output:
        assert len(gates) == 1, gates
        builders = [c for c in calls() if c["agent"] == "builder"]
        assert len(builders) == 1 and builders[0]["change"] == trees[0].name, "made once"
        own = _closes(root)
        assert _git(root, "show", f"{own[trees[0].name]}:aa.txt") == "AA"
        rel = f".sdlc/work/{trees[0].name}"
        assert _git(root, "show", f"{own[trees[0].name]}:{rel}/build/land-1.ask.md") == "say it louder"
        reviewed = {c["agent"] for c in calls() if c["change"] == trees[0].name}
        assert reviewed >= {f"reviewer-{r}" for r in REVIEWED}, reviewed
        assert sum(ln.startswith(f"train: gate {trees[1].name}") for ln in err.splitlines()) == 1


    # The builder's report that a landing fix was already made, for change `aa`.
    ALREADY_MADE_REPLY = (
        "FIX: ALREADY MADE\n\naa.txt says it.\n\n## Evidence\n$ grep -c aa aa.txt\n1\nexit: 0\n"
    )


    def _fix_stored(tmp_path: Path, capsys) -> tuple[Path, list[Path]]:
        """Two changes, a train begun by the person with a fix stored for the first."""

### Call 6

Command:
    git grep -n "test_a_sed_backup_is_named\|test_a_staged_path_the_replayed\|test_no_build_runs_unless\|test_a_gate_ejected_resolution\|test_a_review_ejection_drops" -- . ':!.sdlc/work/inbox.md' ':!tests/test_train.py'; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 7

Command:
    uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "test_a_green_train_of_three_gates_once or test_a_train_stacks_each_change_on_the_one_before or test_a_red_tip_ejects_the_change_at_fault or test_an_ejection_that_cant_be_recorded_still_ejects or test_a_rerun_resumes_the_train_and_a_second_refuses or test_a_sed_backup_is_named or test_a_staged_path_the_replayed_commit_doesnt_own_is_refused or test_a_staged_modify_delete_resolution_lands or test_a_modify_delete_conflict_reaches_the_resolver_and_lands or test_a_change_landed_again_by_hand or test_a_kept_change_lands_through_a_fix or test_a_reply_still_unreadable_after_its_mend or test_no_build_runs_unless_a_change_calls_for_it or test_train_run_makes_the_stored_fix_once or test_a_review_ejection_drops_its_resolution or test_a_gate_ejected_resolution_is_replayed or test_the_step_memos_change_no_step"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................                                                   [100%]
    22 passed in 106.17s (0:01:46)

## Run 2

Session: ff531fb4-e95b-4f7b-91dc-31d7cb788b75
Task: fix

### Call 1

Command:
    cat .sdlc/work/416-train-tests-build-each-setup-once/build/round-1.gate.md | tail -80
Exit: 75
Output:
    416-train-tests-build-each-setup-once: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 2

Command:
    uv run --group dev pytest -q -n 0 tests/test_surface.py::test_growth_reads_each_release_tag
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 3.00s

### Call 3

Command:
    grep -n "def test_growth_reads_each_release_tag" -A40 tests/test_surface.py; git log --oneline -3 -- tests/test_surface.py
Exit: 75
Output:
    416-train-tests-build-each-setup-once: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 4

Command:
    grep -n "def test_growth_reads_each_release_tag" -A40 tests/test_surface.py
Exit: 0
Output:
    746-    assert rows[0]["change"] is None and rows[0]["capability"] is None
    747-    assert rows[1]["change"]["commands"] == 1 and rows[1]["change"]["skills"] == 1
    748-    assert rows[1]["change"]["keys"] == 1 and rows[1]["change"]["doc_lines"] == 1
    749-    assert rows[1]["capability"] == ["001-reopen-drafts"]
    750-    # Before the registry, no command can be counted, and nothing is subtracted from it.
    751-    _git(root, "tag", "-d", "v1.0.0")
    752-    rows = _surface(root)["growth"]
    753-    assert [r["tag"] for r in rows] == ["v0.9.0", "v1.1.0"]
    754-    assert rows[0]["commands"] is None and rows[0]["keys"] is None
    755-    assert rows[1]["change"]["commands"] is None
    756-
    757-
    758-def test_a_tag_before_the_registry_has_no_commands(tmp_path: Path) -> None:
    759-    """184 R16: at a tag whose `sdlc.py` holds no `@command`, `commands` is None, never 0: no
    760-    command can be counted there, so none is subtracted in growth."""
    761-    root = _repo(tmp_path)
    762-    (root / "scripts").mkdir()
    763-    (root / "scripts" / "sdlc.py").write_text("sub.add_parser('status')\n", encoding="utf-8")
    764-    _git(root, "add", "-A")
    765-    _git(root, "commit", "-q", "-m", "Release 0.9.0")

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 416
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/416-train-tests-build-each-setup-once/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

