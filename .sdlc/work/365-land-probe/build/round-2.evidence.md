# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7eb86637-e45e-45ab-9d76-41e4286607f9
Task: rework

### Call 1

Command:
    cat .sdlc/work/365-land-probe/reviews/round-1/verified.md | head -40; grep -n "def test_the_probe_gets_the_merge_base" -A8 tests/test_land.py
Exit: 0
Output:
    - KEPT: behaviour: C4: plugins/factory/scripts/landing.py:931: a change that names its own branch as `[git] base` has its own edited probe script answer (same defect and fix as C1)
    - KEPT: docs: C5: AGENTS.md:295-299: the rewritten sentence says `scope` and the probe are the host commands that no-prompt commands run, but the granted `gate`, `precheck` and `train` run host commands too

    ## Notes

    - **What I ran:** only reads (`git status`, `git diff`, `grep`, `sed`). I ran no tests and didn't reproduce C4's scratch-host run. The gate record shows PASS (`./round-check.sh`, round scope).
    - **C1 and C4:** `run_probe()` calls `factory._base(worktree)`, which reads `git.base` from that checkout's file on disk, so even an uncommitted edit counts. It then uses that ref for both `merge-base` and `rev-parse`. The command itself is
    - **For the builder, C1:** `land_signals()` and `cmd_land_check()` also call `factory._base(worktree)`, for the `behind` wording and `build_due()`. That code predates this change, so it isn't part of this rework.
    - **C2:** no test contains `the host's probe didn't read`. The unread cases all stop at `probe_answer()` or `run_probe()`, and the only stubbed `run_probe` that reaches `land_signals()` returns a refusal.
    - **C3:** `_probed()` commits `probe.sh` on `main` before it adds the worktree, and nothing commits to `main` afterwards in the two tests named. Some signal tests do move `main`, but their inline probe can't tell the two commits apart.
    - **C5:** the build skill's `allowed-tools` grants `gate *` and `precheck *`, and the land skill's grants `train *`. The old sentence was limited to `READ_ONLY` commands, and the rewrite dropped that limit.
    5959:def test_the_probe_gets_the_merge_base(tmp_path) -> None:
    5960-    """365 R4: `{base}` is the merge base of the change's branch and the base branch."""
    5961-    root, tree = _probed(tmp_path)
    5962-    fork = _git(tree, "merge-base", "main", "HEAD")
    5963-    got = factory.landing.run_probe(tree, 'echo "SDLC-PROBE: refuse: at {base}" # {checkout}')
    5964-    assert got == ("refused", json.dumps(f"at {fork}")), got
    5965-
    5966-
    5967-def test_a_probe_with_no_checkout_starts_nothing(tmp_path) -> None:

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_land.py"); s=p.read_text()
    old='''def test_a_probe_with_no_checkout_starts_nothing(tmp_path) -> None:'''
    new='''def test_the_probe_runs_the_base_branchs_tip_given_the_fork(tmp_path) -> None:
        """365 R3, R4: the base branch moved after the change forked: the probe runs the tip's
        script, while `{base}` is still the fork, never the tip."""
        root, tree = _probed(tmp_path)
        fork = _git(tree, "merge-base", "main", "HEAD")
        (root / "probe.sh").write_text(
            'echo "SDLC-PROBE: refuse: tip, given $2"\\n', encoding="utf-8", newline="\\n"
        )
        _git(root, "commit", "-q", "-am", "the base branch's probe moves on")
        tip = _git(root, "rev-parse", "main")
        assert tip != fork
        got = factory.landing.run_probe(tree, "sh probe.sh {checkout} {base}")
        assert got == ("refused", json.dumps(f"tip, given {fork}")), got


    def test_a_change_naming_its_own_base_still_gets_the_base_branchs_probe(tmp_path) -> None:
        """365 R3 (round 1, C1, C4): a change whose own `.sdlc/config.toml` names its own branch as
        `[git] base`, and which edits the probe's script, still gets the answer of the base branch
        the main checkout names."""
        root, tree = _probed(tmp_path)
        (tree / ".sdlc").mkdir()
        (tree / ".sdlc" / "config.toml").write_text(
            '[git]\\nbase = "change"\\n', encoding="utf-8", newline="\\n"
        )
        (tree / "probe.sh").write_text('echo "SDLC-PROBE: pass"\\n', encoding="utf-8", newline="\\n")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "the change names itself the base and passes itself")
        got = factory.landing.run_probe(tree, "sh probe.sh {checkout}")
        assert got == ("refused", json.dumps(f"base says no to {tree.resolve().as_posix()}")), got


    '''
    assert s.count(old)==1; p.write_text(s.replace(old,new+old))
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "tip_given_the_fork or naming_its_own_base" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: None
    E       assert None == ('refused', '"base says no to <tmp>/pytest-of-<user>/pytest-579/test_a_change_naming_its_own_b0/host/.claude/worktrees/change tree"')
    1 failed, 1 passed, 230 deselected in 1.75s

### Call 3

Command:
    grep -n "_base_tree(factory.main_checkout(worktree), commit)" plugins/factory/scripts/landing.py
Exit: 0
Output:
    947:    with _base_tree(factory.main_checkout(worktree), commit) as tree:

### Call 4

Command:
    grep -n "a process group of its own that a timeout kills whole" -B4 plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    grep -n "def run_probe" -A8 plugins/factory/scripts/landing.py
Exit: 0
Output:
    922:def run_probe(worktree: Path, command: str) -> tuple[str, str] | None:
    923-    """Run the base branch's `[land] probe` once for the change in `worktree` (365 R3–R6, R11):
    924-    from a fresh checkout of the base branch's tip (`_base_tree()`), so a change can't edit what
    925-    answers for it, `{checkout}` the worktree and `{base}` the merge base, each quoted; in a
    926-    process group of its own that a timeout kills whole after `PROBE_TIMEOUT`; with
    927-    `child_env()`, an empty stdin and no machine slot. Its answer is `probe_answer()`'s; a probe
    928-    that names no `{checkout}` (nothing runs), no merge base, or no tree is unread."""
    929-    if "{checkout}" not in command:
    930-        return "unread", NO_PROBE_CHECKOUT

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py -k "tip_given_the_fork or naming_its_own_base or base_branchs_script or merge_base or cant_run" 2>&1 | tail -2
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 227 deselected in 2.00s

### Call 7

Command:
    grep -n "def test_the_probe_gets_no_loop_marker" -A16 tests/test_land.py; grep -n "ran: list\[str\] = \[\]" -A6 tests/test_land.py
Exit: 0
Output:
    6086-    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "1")
    6087-    monkeypatch.setenv(factory.landing.TRAIN_RUN_ENV, "1")
    6088-    out = tmp_path / "env.txt"
    6089-    got = factory.landing.run_probe(
    6090-        tree, f'env > {out.as_posix()}; cat; echo "SDLC-PROBE: pass" # {{checkout}}'
    6091-    )
    6092-    assert got is None, got
    6093-    names = {ln.split("=", 1)[0] for ln in out.read_text(encoding="utf-8").splitlines()}
    6094-    assert factory.AUTOPILOT_RUN_ENV not in names and factory.landing.TRAIN_RUN_ENV not in names
    6095-
    6096-
    6097-# A probe that refuses a change whose checkout path names `refused`, and passes the rest, logging
    6098-# each checkout it was given to `$PROBE_LOG`.
    6193:    ran: list[str] = []
    6194-    monkeypatch.setattr(factory.landing, "run_probe", lambda *a: ran.append("probe"))
    6195-    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    6196-    assert (code, out["state"]) == (0, "committed"), out
    6197-    assert ran == [], "no probe inside the train"
    6198-
    6199-

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_land.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    """365 R11: the probe gets `child_env()`, so neither loop's marker reaches it, and an empty
        stdin."""
        root, tree = _probed(tmp_path)
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "1")
        monkeypatch.setenv(factory.landing.TRAIN_RUN_ENV, "1")
        out = tmp_path / "env.txt"
        got = factory.landing.run_probe(
            tree, f'env > {out.as_posix()}; cat; echo "SDLC-PROBE: pass" # {{checkout}}'
        )
        assert got is None, got
        names = {ln.split("=", 1)[0] for ln in out.read_text(encoding="utf-8").splitlines()}
        assert factory.AUTOPILOT_RUN_ENV not in names and factory.landing.TRAIN_RUN_ENV not in names
    ''','''    """365 R11: the probe gets `child_env()`, so neither loop's marker reaches it, and an empty
        stdin, even when this process's own stdin holds text."""
        root, tree = _probed(tmp_path)
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "1")
        monkeypatch.setenv(factory.landing.TRAIN_RUN_ENV, "1")
        out, read = tmp_path / "env.txt", tmp_path / "stdin.txt"
        r, w = os.pipe()
        os.write(w, b"the person's own input\\n")
        os.close(w)
        saved = os.dup(0)
        os.dup2(r, 0)
        try:
            got = factory.landing.run_probe(
                tree,
                f"env > {out.as_posix()}; cat > {read.as_posix()}; "
                'echo "SDLC-PROBE: pass" # {checkout}',
            )
        finally:
            os.dup2(saved, 0)
            os.close(saved)
            os.close(r)
        assert got is None, got
        names = {ln.split("=", 1)[0] for ln in out.read_text(encoding="utf-8").splitlines()}
        assert factory.AUTOPILOT_RUN_ENV not in names and factory.landing.TRAIN_RUN_ENV not in names
        assert read.read_text(encoding="utf-8") == "", "nothing of this process's stdin reaches it"


    def test_a_probe_printing_bytes_that_arent_utf8_is_still_read(tmp_path) -> None:
        """365 R11: the probe's output is read with `errors="replace"`, so a line that isn't UTF-8
        never crashes `land-check`, and its last line is still read."""
        root, tree = _probed(tmp_path)
        got = factory.landing.run_probe(
            tree, "printf '\\\\377\\\\376 junk\\\\n'; echo 'SDLC-PROBE: refuse: odd bytes' # {checkout}"
        )
        assert got == ("refused", '"odd bytes"'), got
        got = factory.landing.run_probe(tree, "printf 'x\\\\377\\\\n' # {checkout}")
        assert got[0] == "unread" and "\\ufffd" in got[1], got
    ''')
    rep('''    ran: list[str] = []
        monkeypatch.setattr(factory.landing, "run_probe", lambda *a: ran.append("probe"))
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert ran == [], "no probe inside the train"
    ''','''    ran: list[str] = []
        monkeypatch.setattr(factory.landing, "run_probe", lambda *a: ran.append("probe"))
        readiness = factory.landing._land_readiness(tree, _folder(tree), "autopilot")
        assert readiness["refusal"] is None and ran == [], "autopilot's land starts no probe"
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert ran == [], "no probe inside the train"


    @needs_uv
    @pytest.mark.parametrize(
        "probe, why",
        [
            ("echo boom >&2; exit 3 # {checkout}", 'exit 3, the probe said: "boom"'),
            ("echo all fine # {checkout}", "its last line isn't SDLC-PROBE: pass"),
        ],
    )
    def test_an_unread_probe_is_a_signal_that_stops_an_auto_landing(
        tmp_path, capsys, probe, why
    ) -> None:
        """365 R6, R7 (round 1, C2): a probe that doesn't read is a `probe` signal saying so, in the
        batch and its question, the batch never clear, and `land --by auto` refuses with it."""
        root = _repo(tmp_path)
        tree = _ready(root, "unread", "unread's")
        _probe_main(root, f"[land]\\nprobe = '{probe}'\\n")
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        (entry,) = out["batch"]
        said = entry["probe"]
        assert said.startswith("the host's probe didn't read: ") and why in said, said
        assert entry["signal_kinds"][entry["signals"].index(said)] == "probe"
        assert out["clear"] is False and f"Host's probe: {said}" in out["shown"]
        readiness = factory.landing._land_readiness(tree, _folder(tree), "auto")
        assert "the gate is the person's" in readiness["refusal"] and said in readiness["refusal"]
    ''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_land.py && uv run --group dev ruff check tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "loop_marker or utf8 or unread_probe_is_a_signal or by_person_probes_nothing" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
    5 passed, 230 deselected in 9.02s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_land.py -k "loop_marker or utf8" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_land.py::test_the_probe_gets_no_loop_marker - AssertionErro...
    FAILED tests/test_land.py::test_a_probe_printing_bytes_that_arent_utf8_is_still_read
    2 failed, 233 deselected in 1.08s

### Call 10

Command:
    grep -n "a host command a\|host commands a read-only\|the host commands a command granted" AGENTS.md; sed -n 200,212p plugins/factory/README.md; grep -n "What it holds" -A14 plugins/factory/README.md | head -24
Exit: 0
Output:
      One approval covers the batch, and it **passes itself when no change in it carries a risk
      signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
      decision, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
      has seen, a path no review read, a fix made while landing, changes the last landing review
      kept, acceptance checks not already
    968:**What it holds**, unlanded, with nothing that depends on it built: a change touching the code
    969-the run runs, whatever `guards` says, where the plugin is read in place from the repo it lands
    970-into (`sdlc`'s `scripts/`, `templates/`, `guide/`, `hooks/` and `.claude-plugin/`, the factory's
    971-`scripts/`, `agents/`, `prompts/` and `.claude-plugin/`), so no run lands, unseen, the code its
    972-later steps would run; a change touching a path in `guards` (unset, the policy and review docs,
    973-`[review] irreversible` and `[review] sensitive`); one any agent's reply says can only
    974-be built by breaking a contract (`- CONTRACT:`) or would be far simpler with one relaxed
    975-(`- RELAX:`), which the spec-writer, builder and approver are asked for only under autopilot; an
    976-approver's ESCALATE that asks to reconsider the approach or gives a `gate` reason; an open default
    977-a reviewer or the approver raised that no later builder round says it built (`- BUILT: D<n>`,
    978-outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
    979-excludes or the train stops on; one with an acceptance check the read-only list refuses, or with
    980-skills' cases in scope, since neither runs unattended; and a blocking call with no recommendation,
    981-or one recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
    982-is still handed back at `stage: test`, as the supervisor's own run leaves one, so

### Call 11

Command:
    sed -n 212,218p plugins/factory/README.md; sed -n 294,300p AGENTS.md
Exit: 0
Output:
      kept, acceptance checks not already
      passed on the build as it stands, skills' cases in
      scope (and any that failed, hit the sandbox, were inconclusive or skipped, or a host scope
      that didn't read), undone notes, nits to file, a
      hold autopilot recorded in its `runs/autopilot.md`),
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name
    `run-cases`, the only caller of a host's `run`, is never in `ALLOW_RULES`, a skill's
    `allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
    a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
    change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
    `land-check` runs the same way (365), the host commands a command granted with no prompt runs
    (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
    trusted for its last line alone, the `Skill evals:` note.

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p=Path(path); s=p.read_text(); assert s.count(old)==1, old; p.write_text(s.replace(old,new))
    rep("AGENTS.md", """`land-check` runs the same way (365), the host commands a command granted with no prompt runs
    (`_base_tree()`, 325;""", """`land-check` runs the same way (365), the only host commands a read-only reading (`preflight`,
    `land-check`) runs, each with no prompt (`_base_tree()`, 325;""")
    rep("plugins/factory/README.md", """  that didn't read), undone notes, nits to file, a
      hold autopilot""", """  that didn't read), your `[land] probe` refusing it or not reading, undone notes, nits to file, a
      hold autopilot""")
    rep("plugins/factory/README.md", """skills' cases in scope, since neither runs unattended; and a blocking""", """skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't
    read, which only you weigh; and a blocking""")
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Output:
    1 failed, 41 passed in 6.39s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py 2>&1 | grep -E "^E  |FAILED" | head
Exit: 0
Output:
    E       assert [299] == []
    E
    E         Left contains one more item: 299
    E         Use -v to get more diff
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [2...

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    old="""change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
    `land-check` runs the same way (365), the only host commands a read-only reading (`preflight`,
    `land-check`) runs, each with no prompt (`_base_tree()`, 325;"""
    new="""change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
    `land-check` runs the same way (365), the only host commands a read-only reading
    (`preflight`, `land-check`) runs, each with no prompt (`_base_tree()`, 325;"""
    assert s.count(old)==1; p.write_text(s.replace(old,new))
    EOF
    awk 'length > 100 {print NR": "length}' AGENTS.md
Exit: 0
Output:
    12: 103
    299: 132

### Call 15

Command:
    sed -n 297,300p AGENTS.md; git diff AGENTS.md | head -30
Exit: 0
Output:
    -change's checkout given to it as `{checkout}`: the one host command a `READ_ONLY` command runs,
    -with no prompt (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
    +change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
    +`land-check` runs the same way (365), the only host commands a read-only reading
    +(`preflight`, `land-check`) runs, each with no prompt (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
     trusted for its last line alone, the `Skill evals:` note.
     `tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
     breaks one fails the gate, not a paid run.
    @@ -341,7 +342,10 @@ through one function (`_run_check()`), the only places it runs a host's command,
     `open-seed`, which runs the base branch's `[commands] worktree_setup` once, after build's yes
     alone, the question naming it, and never under autopilot (`_run_setup()`), and `shots`, which
     starts the base branch's `[ui] serve` and runs its `[ui] shoot` for a UI reviewer's screenshots
    -(`shots()`). Landing, in `scripts/landing.py`, is the one place it commits,
    +(`shots()`), and `land-check`, which runs the base branch's `[land] probe` for each change from
    +a fresh base tree, read-only and with no prompt, reading its `SDLC-PROBE:` last line into a
    +`probe` signal, never an exclusion (`run_probe()`, 365). Landing, in `scripts/landing.py`, is the
    +one place it commits,
     through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`): a batch lands as a train
     (`cmd_train()`, its state `TRAIN_STATE` in the git common dir, never in a tree), each change
     committed by `land` (which no longer runs `base`), stacked on the one before it by the factory's own

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    old="""(`preflight`, `land-check`) runs, each with no prompt (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
    trusted"""
    new="""(`preflight`, `land-check`) runs, each with no prompt (`_base_tree()`, 325; REFERENCE.md,
    *Your own skills' cases*). A host's run is trusted"""
    assert s.count(old)==1; p.write_text(s.replace(old,new))
    EOF
    awk 'length > 100 {print NR": "length}' AGENTS.md; git diff --quiet HEAD -- AGENTS.md; git show HEAD:AGENTS.md | awk 'length > 100 {print "HEAD " NR": "length}'
Exit: 0
Output:
    12: 103
    HEAD 12: 103

### Call 17

Command:
    uv run --group dev pytest -q tests/test_land.py -k probe
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed, 195 deselected in 23.81s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py tests/test_windows.py tests/test_modules.py tests/test_train.py::test_landing_starts_git_only_through_its_runner
Exit: 0
Output:
    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 48%]
    ........................................................................ [ 65%]
    ........................................................................ [ 81%]
    ........................................................................ [ 97%]
    ..........                                                               [100%]
    442 passed in 36.93s

### Call 19

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (144 > 100)
       --> plugins/factory/scripts/landing.py:925:101
        |
    923 | … change in `worktree` (365 R3–R6, R11):
    924 | …se_tree()`), the base branch the main
    925 | …answers for it, `{checkout}` the worktree and `{base}` the merge base, each quoted; in a
        |                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    926 | …after `PROBE_TIMEOUT`; with
    927 | …ts answer is `probe_answer()`'s; a probe
        |

    Found 1 error.

### Call 20

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    409 files already formatted

### Call 21

Command:
    uv run --group dev pytest -q tests/test_land.py -k probe
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed, 195 deselected in 21.91s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/365-land-probe/plan.md"); s=p.read_text()
    old="- R2's \"fixture\""
    new="""- Round 1 (C1, C4): `run_probe()` takes the base branch from the main checkout
      (`factory._base(factory.main_checkout(worktree))`), not `factory._base(worktree)` as the spec's
      Design said, so a change's own `[git] base` can't pick the tree its probe runs from.
    - R2's "fixture\""""
    assert s.count(old)==1; p.write_text(s.replace(old,new,1))
    EOF
    git status --short | head -20
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/365-land-probe/

