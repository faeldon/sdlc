# Evidence: reviews/round-6/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc8c4df0-85d2-4fc7-a978-ad60182d2fad
Task: review

### Call 1

Command:
    cd .sdlc/work/308-ready-wait-cleared; ls . build reviews reviews/round-5; cat intent.md; git -C ../../.. log --oneline -12
Exit: 0
Output:
      the landing runs them only again as stacked; a `checks.md` edited after that record is run again
      before the question, as today.
    - The landing's yes and train behave as today for a change whose checks fail or whose record is
      stale.
    - Each part has a test that fails without it, and the existing lead-time figures read as today for
      changes closed before this one.
    - **Moves O3:** the largest wait in a change's life is named, and the part the factory can clear
      itself is cleared before the person is asked.
    f133fc8b Close 305-evidence-leftovers
    c875a188 The evidence check accepts a cd into the session's own checkout, reads a symlinked checkout path, and drops the echoed-exit reader
    2fe5cbf7 File 2026-12-08-6
    82a2237c Close 304-docs-followups
    51413e80 Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts
    7e2a4625 Close 298-landing-hardening
    de576a95 The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps
    4e8fa754 Close 306-status-seed-groups
    3ea01c94 Status names build only for a seed no draft holds, and a theme's group takes its bugs and nits
    e9ff2b25 Close 299-module-tidy-up
    01bdb9bd The factory's modules are all under the Windows rules and the heat indicator, and the park's copies read their source
    b4f8c091 Close 302-hold-by-overlap-degree

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared; W=.sdlc/work/308-ready-wait-cleared; cat $W/decisions.md $W/build/round-6.gate.md $W/build/round-6.md $W/build/round-6.restart.md $W/build/round-6.files; ls $W/checks.md; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared; grep -n "_shipped_uncommitted\|def accept_build\|def _accept_state\|def _commit_failed\|def land_parts\|def land_signals\|def _land_readiness\|def cmd_accept\|def cmd_precheck\|def _run_accept\|def _write_accept" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7776:def _commit_failed(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/factory.py:7786:def accept_build(root: Path, folder: Path) -> str:
    plugins/factory/scripts/factory.py:7807:def cmd_accept(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:7869:def _write_accept(
    plugins/factory/scripts/landing.py:508:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    plugins/factory/scripts/landing.py:744:def land_signals(
    plugins/factory/scripts/landing.py:1334:def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
    plugins/factory/scripts/landing.py:1344:def cmd_precheck(root: Path, ident: str) -> int:
    plugins/factory/scripts/landing.py:1589:def _land_readiness(root: Path, folder: Path, by: str) -> dict:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared; sed -n 7760,7900p plugins/factory/scripts/factory.py; sed -n 505,580p plugins/factory/scripts/landing.py; sed -n 1320,1440p plugins/factory/scripts/landing.py; sed -n 1589,1720p plugins/factory/scripts/landing.py
Exit: 0
Output:
                return _land_refused(root, folder, out, why, plain)
            # The nits the change took in are retired at close, from `Retire` lines in its
            # `entries.md`: after ship, so every refusal of its comes before this write.
            if nits:
                retire_nits(folder, nits)
                factory._git(root, "add", "--", (folder / ENTRIES).relative_to(root).as_posix())
            if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
                plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
                return _land_refused(root, folder, out, why, plain)
        elif factory._commit_failed(root, folder):
            # Shipped, but its commit never made: ship again (a rerun is harmless) and commit what
            # the first run would have. Its disposals, checks and impact ran before ship stamped it.
            flags, why, plain = _ship_args(root, folder)
            if why:
                return _land_refused(root, folder, out, why, plain)
            factory._record_land(root, folder, "ship")
            code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
            if code:
                why = f"sdlc.py ship refused: {said.strip()[-500:]}"
                plain = SHIP_REFUSED.format(id=folder.name.split("-")[0])

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared; grep -n "def test_an_edit_after_a_refused_commit\|def test_an_auto_landing_with_passed\|def test_a_fail_after_a_refused" tests/test_land.py; grep -n -A60 "def test_an_edit_after_a_refused_commit" tests/test_land.py; grep -n "accept_build\|_commit_failed" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    2257-    assert parts["checks"] and not any(c["passed"] for c in parts["checks"])
    2258-    assert "passed on the build" not in factory.landing.land_shown([{"change": "x", **parts}])
    2259-    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    2260-    assert "its acceptance checks run as shown, and again as stacked" in asked
    2261-    assert "accept" in factory.landing._land_readiness(tree, folder, "person")["before"]
    plugins/factory/scripts/run_state.py:132:    as it stands (`factory.accept_build()`). Read from files and git alone, running nothing."""
    plugins/factory/scripts/run_state.py:138:    build = factory.accept_build(root, folder)
    plugins/factory/scripts/landing.py:553:    # matched on the same digest (`factory.accept_build()`, 308 D3, R12).
    plugins/factory/scripts/landing.py:1340:    ran_on = last and (settled or last["build"] == factory.accept_build(root, folder))
    plugins/factory/scripts/landing.py:1349:    `factory.accept_build()`, adding the run's `since` and `until` to `runs/ready-waits.jsonl`
    plugins/factory/scripts/landing.py:1377:    build = factory.accept_build(root, folder)
    plugins/factory/scripts/landing.py:1417:    if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
    plugins/factory/scripts/landing.py:1608:        and not factory._commit_failed(root, folder)
    plugins/factory/scripts/landing.py:1663:    landing_ = meta.get("stage") == "test" or factory._commit_failed(root, folder)
    plugins/factory/scripts/landing.py:1710:    elif factory._commit_failed(root, folder):
    plugins/factory/scripts/factory.py:7776:def _commit_failed(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/factory.py:7786:def accept_build(root: Path, folder: Path) -> str:
    plugins/factory/scripts/factory.py:7791:    whose commit failed (`_commit_failed()`) keeps the digest: ship writes only in its
    plugins/factory/scripts/factory.py:7795:    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    plugins/factory/scripts/factory.py:7822:    build = accept_build(root, folder)

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared; grep -n -A45 "^def _tree_hashes" plugins/factory/scripts/factory.py; grep -n -A8 "^def _before_commit" plugins/factory/scripts/factory.py; grep -n -A25 "^def _at_build\|^def _hook\|^def _staged\|^def _repo\|^def _run\b\|^def _run(" tests/test_land.py; sed -n 1,60p tests/test_land.py; sed -n 1720,1745p plugins/factory/scripts/landing.py
Exit: 0
Output:
                factory._git(root, "add", "--", (folder / ENTRIES).relative_to(root).as_posix())
            if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
                plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
                return _land_refused(root, folder, out, why, plain)
        # Else landed before, its commit made: it stands, and the train stacks it.
        if landing_:
            _train_cleared(root, folder)  # the commit this run made: a refusal before it is done with
        out.update(head=factory._git(root, "rev-parse", "--short", "HEAD"), retired_nits=nits)
        out.update(state="committed", round=factory.land_round(folder) or None)
        return factory.emit(out)


    def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
        """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside
        change `folder` and `STATE_FILES` (246 R7, R8): `--add` for each the newest build round's
        snapshot names, which the reviewers and the gate saw. Any other, a stray, is why the landing
        refuses, naming each, as a ship by hand does: left in the worktree it would stop the train at
        its next step and at close anyway, and a file a person added by hand is staged first, when it
        counts as a tracked edit the landing's yes was shown (`land_unreviewed()`). With such files and
        no snapshot, why too. Each why comes with its plain line for the board. Read from `git

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared; S=$(mktemp -d); echo "$S"; cat > "$S/e2e.py" <<'EOF'
    import contextlib, io, json, sys, tempfile
    from pathlib import Path
    sys.path.insert(0, str(Path.cwd() / "tests"))
    import test_land as t
    f = t.factory
    L = f.landing

    def run(fn, *a):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = fn(*a)
        return code, json.loads(buf.getvalue())

    for how in ["unedited", "unedited-files", "checks-edit", "checks-removed-section", "code-edit", "new-file", "fail-accept", "edit-then-accept"]:
        root = t._repo(Path(tempfile.mkdtemp()))
        (root / "gone.txt").write_text("g\n"); (root / "old.txt").write_text("same content\n")
        t._git(root, "add", "-A"); t._git(root, "commit", "-qm", "more")
        checks = t.CHECKS
        tree, folder = t._at_build(root, "x", checks)
        if how == "unedited-files":
            (tree / "gone.txt").unlink()
            (tree / "old.txt").rename(tree / "renamed.txt")
            (tree / "added.txt").write_text("new\n")
            run(f.cmd_snapshot, tree, "001", 1)
        pc = run(L.cmd_precheck, tree, "001")
        t._staged(folder, "test")
        t._hook(root, "hook says no")
        c1, o1 = run(L.cmd_land, tree, "001", "auto")
        t._hook(root, None)
        stage = f.frontmatter((folder / "intent.md").read_text())["stage"]
        cm = folder / "checks.md"
        if how in ("checks-edit", "fail-accept", "edit-then-accept"):
            cm.write_text(t.CHECKS.replace("true", "true && true" if how == "edit-then-accept" else "false"))
        if how == "checks-removed-section":
            cm.write_text(t.CHECKS + "\n## Another\n\n```bash\nfalse\n```\n")
        if how == "code-edit":
            (tree / "README.md").write_text("edited after refusal\n")
        if how == "new-file":
            (tree / "stray.txt").write_text("s\n"); t._git(tree, "add", "stray.txt")
        acc = None
        if how in ("fail-accept", "edit-then-accept"):
            c, o = run(f.cmd_accept, tree, "001"); acc = (c, o.get("verdict"), o.get("refusals"))
        _, batch = run(L.cmd_land_check, root, [])
        entry = batch["batch"][0] if batch.get("batch") else {}
        c2, o2 = run(L.cmd_land, tree, "001", "auto")
        msg = t._git(tree, "log", "-1", "--format=%B")
        print(how, "| precheck", pc[0], pc[1].get("verdict"), "| first land", c1, stage, "| accept", acc,
              "\n    passed", [x["passed"] for x in entry.get("checks", [])], "signals", entry.get("signals"), "clear", batch.get("clear"),
              "\n    rerun", c2, o2["state"], o2["refusals"], "| landed:", [l for l in msg.splitlines() if l.startswith("Sdlc-Landed")])
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/e2e.py"
Exit: 0
Output:
        passed [True] signals [] clear True
        rerun 0 committed [] | landed: ['Sdlc-Landed: by=auto']
    checks-edit | precheck 0 PASS | first land 1 shipped | accept None
        passed [False] signals ['acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: acceptance checks to run: 1"] | landed: []
    checks-removed-section | precheck 0 PASS | first land 1 shipped | accept None
        passed [False] signals ['acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: acceptance checks to run: 1"] | landed: []
    code-edit | precheck 0 PASS | first land 1 shipped | accept None
        passed [False] signals ['changed since its last review: README.md', 'acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: changed since its last review: README.md; acceptance checks to run: 1"] | landed: []
    new-file | precheck 0 PASS | first land 1 shipped | accept None
        passed [False] signals ['changed since its last review: stray.txt', 'acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: changed since its last review: stray.txt; acceptance checks to run: 1"] | landed: []
    fail-accept | precheck 0 PASS | first land 1 shipped | accept (1, 'FAIL', None)
        passed [False] signals ['acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: acceptance checks to run: 1"] | landed: []
    edit-then-accept | precheck 0 PASS | first land 1 shipped | accept (0, 'PASS', None)
        passed [True] signals [] clear True
        rerun 0 committed [] | landed: ['Sdlc-Landed: by=auto']

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared; PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun tests/test_land.py::test_a_landing_whose_commit_failed_commits_on_rerun tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_precheck_runs_read_only_checks_and_marks_no_landing tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............                                                            [100%]
    13 passed in 21.58s

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared; git diff HEAD -- plugins/factory/scripts/landing.py | grep -n "stage\|before\|_commit_failed"; git show HEAD:plugins/factory/scripts/landing.py | grep -n -A8 'if meta.get("stage") == "test":'; git diff HEAD -- docs/REFERENCE.md
Exit: 0
Output:
     `share`, full over both; a run never lightens, so its last reading is its deepest, and a run from
    @@ -1918,6 +1925,18 @@ known is left out, never 0. A change with no `opened:` (one opened before it was
     no line, and `Sdlc-Coverage` says ` lead=none` (` lead=bad-opened` for a value that doesn't fit,
     ` lead=failed` when timing it failed); a dropped change has none.

    +A factory change whose close has its ready mark and its transcripts' events also splits
    +`ready_wait` by what it waited on, as five fields right after it: `wait_checks` (its acceptance
    +checks, run by the build's `precheck` before it was handed back, from its `runs/ready-waits.jsonl`),
    +`wait_asked` (a question naming the change, the landing's included, while it waited for your
    +answer), `wait_train` (any landing train under way, from the train log in the git common dir,
    +`sdlc-factory-trains.jsonl`), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines) and
    +`wait_rest`, the minutes the other four leave, so the five add up to `ready_wait`. A moment two of
    +the timed ones share counts once, for the first in that order. A change built by hand, or one
    +with no events, gets none of them, since its rest would hide your time; a `Close` commit without
    +them is unsplit, never a wait of 0. The retrospective gives each cause's share of `ready_wait`
    +over the changes whose line carries all five (`process.lead.ready_causes`).
    +
     What the change ran on goes on the line after it, on every `Close` and `Drop` commit:
     `Sdlc-Runtime: claude=<v>[,<v>…] models=<m>[,<m>…] plugin=<v>`. `claude` is each Claude Code
     version the change's transcript entries carry (the main session's, each factory agent's session's

### Call 10

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.M6UzmQZMo9/e2e.py
Exit: 0
Output:
        passed [True] signals [] clear True
        rerun 0 committed [] | landed: ['Sdlc-Landed: by=auto']
    checks-edit | precheck 0 PASS | first land 1 shipped | accept None
        passed [False] signals ['acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: acceptance checks to run: 1"] | landed: []
    checks-removed-section | precheck 0 PASS | first land 1 shipped | accept None
        passed [False] signals ['acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: acceptance checks to run: 1"] | landed: []
    code-edit | precheck 0 PASS | first land 1 shipped | accept None
        passed [False] signals ['changed since its last review: README.md', 'acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: changed since its last review: README.md; acceptance checks to run: 1"] | landed: []
    new-file | precheck 0 PASS | first land 1 shipped | accept None
        passed [False] signals ['changed since its last review: stray.txt', 'acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: changed since its last review: stray.txt; acceptance checks to run: 1"] | landed: []
    fail-accept | precheck 0 PASS | first land 1 shipped | accept (1, 'FAIL', None)
        passed [False] signals ['acceptance checks to run: 1'] clear False
        rerun 1 refused ["the gate is the person's: acceptance checks to run: 1"] | landed: []
    edit-then-accept | precheck 0 PASS | first land 1 shipped | accept (0, 'PASS', None)
        passed [True] signals [] clear True
        rerun 0 committed [] | landed: ['Sdlc-Landed: by=auto']

### Call 11

Command:
    grep -n 'if meta.get("stage") == "test":' plugins/factory/scripts/landing.py; git status --short | grep -v '^ M'
Exit: 0
Output:
    1630:    if meta.get("stage") == "test":
    1668:    if meta.get("stage") == "test":
    ?? .sdlc/work/308-ready-wait-cleared/

