# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6e49a865-0c30-40d2-af7e-857a8965253b
Task: build

### Call 1

Command:
    ls .sdlc/work/339-tests-pruned-1-14 && cat .sdlc/work/339-tests-pruned-1-14/{intent,spec,decisions,plan}.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    ?? .sdlc/work/339-tests-pruned-1-14/
    fe2f2ed6 File 2026-12-11-17
    493a98b0 Close 337-evidence-cwd-per-call
    0d49e1d7 The evidence check knows where each call ran, and a reask that ran nothing is named

### Call 2

Command:
    ls .sdlc/work/ ../ ; git branch -a | grep 338; wc -l tests/{test_findings,test_factory_seed,test_factory_depth,test_board_browser,factory_helpers,test_archive,test_records_ledger,test_factory,test_base_ci,test_work_folder,test_train,test_retro,train_driver}.py; ls .sdlc/work/339-tests-pruned-1-14/runs; cat .sdlc/work/339-tests-pruned-1-14/runs/* | head -50
Exit: 0
Output:
    - A test file stops reading as drifted only when a change touches it. Its last change then gives it the code that change touched that it loads, and this change touches no code (`indicators.drifted_tests()`). A file that is read and confirme
    - Five of the six slow tests drive a real train through `drive_train()` or `train --run`. Each landing step's `ship` and `close` is a `uv run --script` subprocess (`needs_uv`, `tests/train_driver.py`). That is where their time goes.
    - `test_the_architecture_block_stays_small_however_large_the_repo` builds 200 files and 40 closed changes. It then calls the whole `retro()`, every section, when the only thing it asserts is `architecture` (`tests/test_retro.py` 2224).
    - The paths of several drifted files are named in code and docs: `scripts/sdlc.py`, `scripts/factory_records.py`, `plugins/factory/scripts/factory.py`, `scripts/ci_reading.py`, `scripts/trackers/github.py`, `pyproject.toml`, `tests/conftest

    The requirements:

    R1. Each of the six slow tests, or the test that replaces it, takes at most 10 s when run alone and serially (`-n 0`) on the build machine. The check is the `checks.md` section *The six run under the line*. It runs the six node ids in one s

    R2. Each of the six still proves what its docstring cites. Its docstring keeps the citation, and the test keeps these assertions:
    - `test_the_step_memos_change_no_step` (326 R5): a train driven to `done` both with `git_memo` stood out and as shipped. It ejects a change, prints at least six comparable steps, and both runs' readings are equal.
    - `test_train_run_cancels_between_steps` (147 R7): `--cancel` with no loop refuses. A cancel during a review lets that step finish, removes the cancel file, and leaves the train under way with no `Close`. A rerun lands every change.
    - `test_unchanged_checks_run_as_stacked_without_a_stop` (185 R2): every `accept` reading is cleared `as approved`. Each landed `land-accept.md` holds two `Build:` lines with different commits.
    - `test_a_register_only_move_lands_with_no_new_gate` (270 R2, R3): under `[land] moves = 1`, two register moves are counted apart from `moves`. There is one gate at the tip and one PASS attempt. No change is stacked or reviewed twice.
    - `test_each_landing_step_opens_one_memo_for_its_call` (326 R3): all five step tags are seen, each with its memo the right way round, and no memo outlives its step.
    - The architecture test: more closed changes than `retro.ARCH_LOOKBACK`, `lookback.changes == ARCH_LOOKBACK`, and the block under 8,000 characters of JSON.

    The check is each test itself, plus the `checks.md` section *What the six prove*. It greps `tests/` for each cited id (`326 R5`, `147 R7`, `185 R2`, `270 R2`, `326 R3`) and for `ARCH_LOOKBACK` in the architecture test.

    R3. Each of the ten drifted files is touched by this change: `tests/test_findings.py`, `test_factory_seed.py`, `test_factory_depth.py`, `test_board_browser.py`, `factory_helpers.py`, `test_archive.py`, `test_records_ledger.py`, `test_factor

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/338-holding-module && git status --short | head -30; git log --oneline -3; sed -n 1,80p .sdlc/work/338-holding-module/intent.md
Exit: 0
Output:
    - **Moves O6:** a change to a hold reads one module and one test file, so its review checks what
      it changes, not a 10,000-line file.

    ## Affected

    - **Area:** the factory's script layout
    - **Files & components:** `plugins/factory/scripts/factory.py`, a new
      `plugins/factory/scripts/holding.py`, `tests/test_modules.py`, `tests/test_factory.py`, a new
      `tests/test_holding.py`, `tests/factory_helpers.py` if a helper moves, `AGENTS.md` and
      `plugins/factory/README.md` where they name where the code lives
    - **Downstream:** `start`, `hold`, `fresh`, `seed`, `open-seed`, the landing's release report,
      autopilot, the board and `status` (which read `runs/held.md` through core's copies)
    - **Contracts:** modules loaded by path, never imported, bound as `factory.<name>`
      (`tests/test_modules.py`); `factory.py` never imports `sdlc.py`; core's pinned copies of
      `factory.py`'s records and regexes; the scripts run on Windows (no top-level platform import)

    ## Constraints

    - No behaviour changes: a pure move, plus the loader and the docstrings.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14

### Call 4

Command:
    grep -n "def test_the_step_memos_change_no_step\|def test_train_run_cancels_between_steps\|def test_the_architecture_block_stays_small_however_large_the_repo\|def test_unchanged_checks_run_as_stacked_without_a_stop\|def test_a_register_only_move_lands_with_no_new_gate\|def test_each_landing_step_opens_one_memo_for_its_call" tests/*.py
Exit: 0
Output:
    tests/test_retro.py:2224:def test_the_architecture_block_stays_small_however_large_the_repo(tmp_path: Path) -> None:
    tests/test_train.py:2037:def test_a_register_only_move_lands_with_no_new_gate(tmp_path, capsys) -> None:
    tests/test_train.py:2731:def test_train_run_cancels_between_steps(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3481:def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:4340:def test_each_landing_step_opens_one_memo_for_its_call(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:4408:def test_the_step_memos_change_no_step(tmp_path, capsys, monkeypatch) -> None:

### Call 5

Command:
    uv run --group dev pytest -q -n 0 --durations=0 -p no:cacheprovider tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | tail -25
Exit: 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 30ms
    ......                                                                   [100%]
    ============================== slowest durations ===============================
    64.95s call     tests/test_train.py::test_the_step_memos_change_no_step
    27.63s call     tests/test_train.py::test_train_run_cancels_between_steps
    26.24s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    23.55s call     tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call
    22.18s call     tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
    10.44s call     tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo

    (12 durations < 0.005s hidden.  Use -vv to show these durations.)
    6 passed in 183.51s (0:03:03)

### Call 6

Command:
    cat tests/train_driver.py
Exit: 0
Output:
        on the agent's first call in that worktree alone, every later call replying `then_reply` (a
        passing one when unset) and doing nothing else. Returns a reader of the calls it finished,
        each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers
        (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held, by name (228 R2)."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir(exist_ok=True)
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
        log = tmp_path / "agents.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
        monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

        def calls() -> list[dict]:
            if not log.exists():
                return []
            return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

        return calls

### Call 7

Command:
    sed -n 1,140p tests/test_train.py; grep -n "^def _three\|^def _repo\|^def _ready\|^def _run\b\|^def _land_all\|^def _sdlc\|^def _\w*(" tests/test_train.py | head -60
Exit: 0
Output:
    2238:def _committed_step(root: Path, name: str) -> dict:
    2349:def _stubbed_loop(
    2372:def _step(nxt: str, **parts) -> dict:
    2412:def _answers(monkeypatch, results: list[dict]) -> list:
    2810:def _fix_stored(tmp_path: Path, capsys) -> tuple[Path, list[Path]]:
    2903:def _two_asked(tmp_path: Path, check: str = "true") -> tuple[Path, list[Path]]:
    3077:def _killed_at_its_gate(tmp_path: Path, capsys, popen: dict, kill) -> None:
    3439:def _checks(tree: Path, *checks: tuple[str, str]) -> Path:
    3447:def _sha(path: Path) -> str:
    3453:def _to_the_stack(root: Path, capsys, trees: list[Path], by: str = "person") -> None:
    3562:def _judging(tmp_path: Path, monkeypatch, current: list[dict]) -> tuple[Path, Path, dict]:
    3576:def _judged(folder: Path, reply: str, sha: str | None = None) -> None:
    3725:def _build_repo(
    3874:def _fresh_before_begin(root: Path, tree: Path) -> None:
    4009:def _counted_readings(monkeypatch, calls: list) -> list[tuple[int, int]]:
    4098:def _a_landed_change(tmp_path: Path) -> tuple[Path, Path]:
    4219:def _read_through_memo(root: Path, ref: str) -> str | None:
    4302:def _tag_steps(monkeypatch) -> tuple[list[tuple[str, bool]], list[tuple[str, bool]]]:
    4529:def _landed_alone(tmp_path: Path, line: str) -> tuple[Path, Path]:
    4541:def _train_of(root: Path, folder: Path, by: str, relanded: bool) -> None:

### Call 8

Command:
    sed -n 190,500p tests/test_train.py
Exit: 0
Output:
            text = text or verdict(factory, role)
            (folder / "reviews" / f"land-{n}" / f"{role}.md").write_text(text, encoding="utf-8")
            _recorded(folder / "reviews" / f"land-{n}" / f"{role}.md")

        def arbitrate(folder: Path, found: dict) -> None:
            verified(factory, folder, found["round"], kept=asked(found))

        return review, arbitrate


    def _three(tmp_path: Path, check: str | None = None, n: int = 3) -> tuple[Path, list[Path]]:
        """A host with three ready changes (or the first `n`), each editing a file of its own."""
        root = _repo(tmp_path, check)
        slugs = ("aa", "bb", "cc")[:n]
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
        return root, trees


    def _first_parent(root: Path) -> list[str]:
        return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()

### Call 9

Command:
    sed -n 2001,2110p tests/test_train.py; sed -n 2700,2810p tests/test_train.py
Exit: 0
Output:
        code, out, err = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), (out, err)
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

### Call 10

Command:
    uv run --group dev python -m cProfile -o /tmp/339-reg.prof -m pytest -q -n 0 -p no:cacheprovider tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate 2>&1 | tail -2 && uv run --group dev python -c "
    import pstats; p=pstats.Stats('/tmp/339-reg.prof'); p.sort_stats('cumulative').print_stats(45)" 2>&1 | grep -v '^$' | sed -n 1,70p
Exit: 0
Output:
          793    0.084    0.000   18.782    0.024 <home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1165(communicate)
          793    0.108    0.000   18.692    0.024 <home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:2062(_communicate)
         1540    0.042    0.000   18.276    0.012 <home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/selectors.py:402(select)
         1540   18.231    0.012   18.231    0.012 {method 'poll' of 'select.poll' objects}
           15    0.001    0.000   11.695    0.780 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/factory.py:8436(_sdlc)
           15    0.000    0.000    9.156    0.610 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/landing.py:2695(cmd_train)
           15    0.001    0.000    9.155    0.610 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/landing.py:2735(_train_command)
         1301    0.007    0.000    8.441    0.006 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/factory.py:604(_git)
           14    0.003    0.000    7.898    0.564 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/landing.py:2911(_train_reading)
            3    0.000    0.000    6.375    2.125 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/landing.py:1736(cmd_land)
            3    0.001    0.000    6.375    2.125 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/landing.py:1750(_land_step)
            6    0.001    0.000    5.851    0.975 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/landing.py:1681(_land_readiness)
            3    0.000    0.000    5.835    1.945 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/landing.py:2080(cmd_land_close)
            3    0.002    0.001    5.835    1.945 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/landing.py:2100(_land_close_step)
          793    0.176    0.000    5.398    0.007 <home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:807(__init__)
          793    0.141    0.000    5.123    0.006 <home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1791(_execute_child)
            6    0.000    0.000    4.276    0.713 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/landing.py:329(_preflight)
         3115    3.525    0.001    3.525    0.001 {built-in method posix.read}
           25    0.001    0.000    2.285    0.091 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/factory.py:2840(_rounds_at_depth)
           42    0.000    0.000    2.002    0.048 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/plugins/factory/scripts/factory.py:1262(_changed_paths)

### Call 11

Command:
    sed -n 8380,8480p plugins/factory/scripts/factory.py; grep -n "def sdlc_path\|def _uv_script\|def uv_argv" -A15 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
        def refuse(why: str) -> int:
            out["refusals"].append(why)
            out["head"] = _git(root, "rev-parse", "--short", "HEAD")
            return emit(out, 1)
    8416:def sdlc_path(factory: Path = FACTORY_ROOT) -> tuple[Path | None, str | None]:
    8417-    """The `sdlc` plugin's `scripts/sdlc.py` of this factory's own version, or why there is none:
    8418-    the clone's, when the factory is read in place from `plugins/factory/` inside it, else the
    8419-    marketplace cache's, `<cache>/<marketplace>/sdlc/<version>/` beside the factory's
    8420-    `<cache>/<marketplace>/sdlc-factory/<version>/`. A copy of another version is refused: landing
    8421-    runs the code this factory was released with."""
    8422-    mine = _plugin(factory).get("version")
    8423-    candidates = [factory.parents[1], factory.parents[1] / "sdlc" / str(mine)]
    8424-    for root in candidates:
    8425-        found = _plugin(root)
    8426-        if found.get("name") == "sdlc" and (root / "scripts" / "sdlc.py").is_file():
    8427-            if found.get("version") != mine:
    8428-                return None, (
    8429-                    f"sdlc at {root} is version {found.get('version')}, this factory {mine}: "
    8430-                    "update both to one version"
    8431-                )

### Call 12

Command:
    grep -rn "_sdlc\b\|\"_sdlc\"\|'_sdlc'" tests/*.py | grep -i "setattr\|monkeypatch" | head -20; grep -rn "SDLC_UV_ARGS\|UV_OFFLINE" tests/conftest.py tests/uv_run.py | head
Exit: 0
Output:
    tests/test_autopilot.py:463:def fake_sdlc(monkeypatch):
    tests/test_autopilot.py:477:    monkeypatch.setattr(factory, "_sdlc", run)
    tests/test_autopilot.py:792:        monkeypatch.setattr(factory, "_sdlc", self.sdlc)
    tests/test_autopilot.py:2488:    monkeypatch.setattr(factory, "_sdlc", run)
    tests/test_autopilot.py:2975:    tmp_path, capsys, fake_sdlc, no_env, monkeypatch
    tests/test_factory_decisions.py:203:    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (0, {}, ""))
    tests/test_factory_decisions.py:1478:    monkeypatch.setattr(factory, "_sdlc", lambda *a: pytest.fail("held: nothing to run"))
    tests/test_factory_seed.py:804:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:873:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:901:    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    tests/test_factory_seed.py:984:    monkeypatch.setattr(factory, "_sdlc", spy)
    tests/test_factory_seed.py:1008:    monkeypatch.setattr(factory, "_sdlc", spy)
    tests/test_factory_seed.py:1106:    monkeypatch.setattr(factory, "_sdlc", spy)
    tests/test_factory_gate.py:759:    monkeypatch.setattr(factory, "_sdlc", lambda *a: pytest.fail("held: nothing to run"))
    tests/test_factory_gate.py:769:    monkeypatch.setattr(factory, "_sdlc", lambda *a: pytest.fail("refused: nothing to run"))
    tests/test_factory_gate.py:778:    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd: ran.append(args) or (
    tests/test_factory_gate.py:818:def test_fresh_refuses_without_its_own_sdlc(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land.py:514:    monkeypatch.setattr(factory, "_sdlc", fake)
    tests/test_land.py:1391:    monkeypatch.setattr(factory, "_sdlc", recording)
    tests/test_land.py:1411:    monkeypatch.setattr(factory, "_sdlc", recording)

### Call 13

Command:
    cd /tmp && S=<path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/scripts/sdlc.py; for i in 1 2 3; do /usr/bin/time -p uv run --quiet --script $S --help >/dev/null; done 2>&1 | grep real; for i in 1 2; do /usr/bin/time -p <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/.venv/bin/python $S --help >/dev/null; done 2>&1 | grep real
Exit: 0
Output:
    real 0.19
    real 0.24
    real 0.22
    real 0.16
    real 0.15
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14

### Call 14

Command:
    sed -n 4290,4470p tests/test_train.py
Exit: 0
Output:
        counted: list[int] = []

        def wrap(owner, name: str) -> None:
            real = getattr(owner, name)

            def step(*args, **kwargs):
                start = len(calls)
                try:
                    return real(*args, **kwargs)
                finally:
                    counted.append(len(calls) - start)

            monkeypatch.setattr(owner, name, step)

        wrap(factory.landing, "cmd_land")
        wrap(factory.landing, "cmd_land_close")
        wrap(factory, "cmd_gate")
        readings = drive_train(factory, root, capsys, strict=True)
        assert readings[-1]["next"] == "done", readings[-1]
        assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"

### Call 15

Command:
    sed -n 3436,3530p tests/test_train.py; sed -n 1925,1992p tests/test_train.py; sed -n 2225,2240p tests/test_train.py
Exit: 0
Output:
        assert not _state_file(root).exists()


    def _title(root: Path, name: str) -> str:

    SCRIPT = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    KEEPS = "VERDICT: CHANGES\n- CHANGE: bb.txt:1: say more\n\n## Evidence\n$ true\nexit: 0\n"


    def _loop(root: Path, capsys) -> tuple[int, dict, str]:
        """`train --run` in process, its own steps each a subprocess: exit, JSON, progress lines."""
        capsys.readouterr()
        code = factory.landing.cmd_train(root, run=True)
        said = capsys.readouterr()
        return code, json.loads(said.out), said.err


    def _committed_step(root: Path, name: str) -> dict:
        """The `runs/land-step.md` a landed change's own commit holds."""
        own = _closes(root)[name]

### Call 16

Command:
    sed -n 2195,2262p tests/test_retro.py; grep -n "def _architecture\|ARCH_LOOKBACK =" scripts/retro.py; grep -n "^def _retro\b\|^def _retro(" -A12 tests/test_retro.py | head -20
Exit: 0
Output:
        )
        (root / ".sdlc" / "PRODUCT.md").write_text(text, encoding="utf-8")
        code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))
        assert code == 0, capsys.readouterr().out
        assert sorted(_git(root, "show", "--name-only", "--format=", "HEAD").splitlines()) == [
    50:ARCH_LOOKBACK = 30
    4190:def _architecture(
    156:def _retro(root: Path) -> dict:
    157-    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    158-
    159-
    160-def _state(root: Path) -> tuple[str, str]:
    161-    return _git(root, "status", "--porcelain"), _git(root, "rev-parse", "HEAD")
    162-
    163-
    164-def _record(root: Path, day: str = "2026-10-10") -> None:
    165-    (root / ".sdlc").mkdir(exist_ok=True)
    166-    (root / ".sdlc" / "DIRECTION.md").write_text(f"# Direction\n\n{day}\n", encoding="utf-8")
    167-    _git(root, "add", "-A")
    168-    _git(root, "commit", "-q", "-m", f"Retrospective {day}")

### Call 17

Command:
    sed -n 4190,4215p scripts/retro.py; grep -n "_architecture(" scripts/retro.py; grep -n "^def _close\b\|^def _close(" -A30 tests/test_retro.py | head -40
Exit: 0
Output:
    92-    later: tuple[str, ...] = (),
    93-    before: tuple[str, ...] = (),
    94-    based: bool = False,
    95-    reworks: str = "",
    96-    fixes: str = "",
    97-    rewrite: tuple[str, ...] = (),
    98-    trailers: tuple[str, ...] = (),
    99-    texts: dict[str, str] | None = None,
    100-    own: tuple[str, ...] = (),
    101-) -> None:
    102-    """A change's own commit, with its intent and the files it touches, then its `Close`. `later`
    103-    is a second commit on the change, touching those files, before it closes; `before` a first
    104-    one, without its folder. `based` writes where the change started on the `Close`, as close
    105-    does. Each file gets the change's name appended, but those in `rewrite`, which it replaces
    106-    whole. `reworks` is the intent's line; `trailers` go on the `Close`; `texts` are files the
    107-    change's own commit writes whole, beside the rest. `fixes` is the intent's `fixes:` line;
    108-    `own` are trailers on that commit."""
    109-    start = _git(root, "rev-parse", "HEAD")
    110-    when = f"{closed}T12:00:00"
    111-    for rel in before:

### Call 18

Command:
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=3 tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo 2>&1 | tail -6
Exit: 0
Output:
    .                                                                        [100%]
    ============================= slowest 3 durations ==============================
    8.72s call     tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    1 passed in 9.70s

### Call 19

Command:
    uv run --group dev python -m cProfile -o /tmp/339-arch.prof -m pytest -q -n 0 -p no:cacheprovider tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo 2>&1 | tail -1 && uv run --group dev python -c "
    import pstats; p=pstats.Stats('/tmp/339-arch.prof'); p.sort_stats('cumulative').print_stats('test_retro|retro.py', 15)" 2>&1 | grep -E "test_retro|retro.py" | head -20
Exit: 0
Output:
    1 passed in 7.71s
       List reduced from 2997 to 20 due to restriction <'test_retro|retro.py'>
            1    0.006    0.006    7.548    7.548 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/tests/test_retro.py:2224(test_the_architecture_block_stays_small_however_large_the_repo)
          205    0.009    0.000    5.211    0.025 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/tests/test_retro.py:63(_git)
           40    0.033    0.001    5.006    0.125 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/tests/test_retro.py:81(_close)
            1    0.000    0.000    2.164    2.164 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/scripts/retro.py:4190(_architecture)
            1    0.000    0.000    2.130    2.130 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/scripts/retro.py:4179(_lookback)
           30    0.001    0.000    2.097    0.070 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/scripts/retro.py:4027(_change_rows)
            1    0.000    0.000    0.064    0.064 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/tests/test_retro.py:71(_repo)
            1    0.000    0.000    0.059    0.059 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/tests/test_retro.py:1(<module>)
            1    0.000    0.000    0.058    0.058 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/tests/test_retro.py:27(_load)
            1    0.000    0.000    0.029    0.029 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/scripts/retro.py:4168(_line_counts)
          201    0.000    0.000    0.004    0.000 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/scripts/retro.py:4165(<lambda>)
            1    0.000    0.000    0.003    0.003 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/scripts/retro.py:1(<module>)
            1    0.000    0.000    0.001    0.001 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/scripts/retro.py:119(_load_indicators)
          240    0.000    0.000    0.000    0.000 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/tests/test_retro.py:2236(<genexpr>)
          942    0.000    0.000    0.000    0.000 <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/scripts/retro.py:4176(<lambda>)

### Call 20

Command:
    sed -n 60,80p tests/test_retro.py; sed -n 109,155p tests/test_retro.py
Exit: 0
Output:
            kept = path.read_text() if path.exists() and rel not in rewrite else ""
            path.write_text(f"{kept}{name}\n", encoding="utf-8")
        for rel, body in (texts or {}).items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"ship {name}", *(["-m", "\n".join(own)] if own else []),
             when=when)  # fmt: skip
        if later:
            for rel in later:
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(f"{path.read_text() if path.exists() else ''}{name}\n", "utf-8")
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", f"follow up {name}", when=when)
        _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
        said = ["-m", "\n".join([*([f"Sdlc-Base: {start}"] if based else []), *trailers])]
        said = said if said[1] else []
        _git(root, "commit", "-q", "-m", f"Close {name}", *said, when=when)

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    s=s.replace("""    for n in range(sdlc.retro.ARCH_LOOKBACK + 10):""","""    for n in range(sdlc.retro.ARCH_LOOKBACK + 1):""")
    s=s.replace("""characters of JSON over 200 files and more changes than that. It reads""","""characters of JSON over 200 files and one change more than that. It reads""")
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=3 tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo 2>&1 | tail -4
Exit: 0
Output:
    6.06s call     tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    1 passed in 6.61s

### Call 22

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    open and leave none once they return; a build round's `gate` opens none."""
        root, trees = _three(tmp_path, check="true")
        emitted, returned = _tag_steps(monkeypatch)'''
    new='''    open and leave none once they return; a build round's `gate` opens none. A train of one takes
        every one of those steps (339)."""
        root, trees = _three(tmp_path, check="true", n=1)
        emitted, returned = _tag_steps(monkeypatch)'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=3 tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    ============================= slowest 3 durations ==============================
    4.74s call     tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    1 passed in 5.33s

### Call 23

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    """326 R5: a train of three that stacks, gates, bisects and ejects, driven to `done` once with
        `git_memo` stood out and once as shipped, in two scratch repos, prints the same readings and
        the same `state`, `verdict` and `refusals` from every step."""'''
    new='''    """326 R5: a train that stacks, gates, bisects and ejects, driven to `done` once with
        `git_memo` stood out and once as shipped, in two scratch repos, prints the same readings and
        the same `state`, `verdict` and `refusals` from every step. Two changes take every one of
        those steps: the tip is red, `aa` alone is green, and `bb` is ejected (339)."""'''
    assert old in s
    s=s.replace(old,new)
    old='''        root, _ = _three(tmp_path / name, check="test ! -f bb.txt")
            seen: list = []'''
    new='''        root, _ = _three(tmp_path / name, check="test ! -f bb.txt", n=2)
            seen: list = []'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=3 tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    ============================= slowest 3 durations ==============================
    17.91s call     tests/test_train.py::test_the_step_memos_change_no_step

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    1 passed in 18.42s

### Call 24

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    runs lets that step finish, then the loop exits `cancel`, removes the file and leaves the
        train under way; a rerun lands the batch."""
        root, trees = _three(tmp_path, check="true")'''
    new='''    runs lets that step finish, then the loop exits `cancel`, removes the file and leaves the
        train under way; a rerun lands the batch. Two changes are enough for a step in flight and a
        rerun (339)."""
        root, trees = _three(tmp_path, check="true", n=2)'''
    assert old in s
    s=s.replace(old,new)
    old='''    assert (code, out.get("done")) == (0, True), out
        assert len(out["landed"]) == 3


    @needs_uv
    def test_train_run_makes_the_stored_fix_once('''
    new='''    assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [t.name for t in trees], out


    @needs_uv
    def test_train_run_makes_the_stored_fix_once('''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=3 tests/test_train.py::test_train_run_cancels_between_steps 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    ============================= slowest 3 durations ==============================
    7.78s call     tests/test_train.py::test_train_run_cancels_between_steps

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    1 passed in 8.11s

### Call 25

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    """185 R2: two changes with checks, stacked over a base that moved: each reading names
        `accept` cleared `as approved`, and the loop runs it itself, to `done`; each landed commit's
        `build/land-accept.md` holds a second attempt, on its stacked commit."""
        root = _repo(tmp_path, check="true")
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\\n"}) for slug in ("aa", "bb")]'''
    new='''    """185 R2: a change with checks, stacked over a base that moved: each reading names `accept`
        cleared `as approved`, and the loop runs it itself, to `done`; each landed commit's
        `build/land-accept.md` holds a second attempt, on its stacked commit. One change is stacked,
        and so accepted again, as each of a batch is (339)."""
        root = _repo(tmp_path, check="true")
        trees = [_ready(root, "aa", {"aa.txt": "aa\\n"})]'''
    assert old in s, 1
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=3 tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    ============================= slowest 3 durations ==============================
    5.41s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    1 passed in 49.23s

### Call 26

Command:
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 -vv tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop 2>&1 | tail -8
Exit: 0
Output:
    tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop PASSED [100%]

    ============================== slowest durations ===============================
    13.89s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    0.01s setup    tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop

    (1 durations < 0.005s hidden.  Use -vv to show these durations.)
    ============================== 1 passed in 14.24s ==============================

### Call 27

Command:
    uptime; ps -Ao pcpu,comm -r | head -8
Exit: 0
Output:
     5:21  up 19 days, 17:13, 2 users, load averages: 35.22 32.57 20.21
     %CPU COMM
    134.2 /Applications/Spotify.app/Contents/Frameworks/Spotify Helper (Renderer).app/Contents/MacOS/Spotify Helper (Renderer)
     90.3 /System/Library/Frameworks/CoreServices.framework/Versions/A/Frameworks/FSEvents.framework/Versions/A/Support/fseventsd
     45.6 /System/Library/PrivateFrameworks/XprotectFramework.framework/Versions/A/XPCServices/XprotectService.xpc/Contents/MacOS/XprotectService
     30.1 <path-to-clone>/.claude/worktrees/338-holding-module/.venv/bin/python
     26.9 <path-to-clone>/.claude/worktrees/338-holding-module/.venv/bin/python
     26.8 <path-to-clone>/.claude/worktrees/338-holding-module/.venv/bin/python
     25.2 <path-to-clone>/.claude/worktrees/338-holding-module/.venv/bin/python

### Call 28

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    start=s.index('def test_a_register_only_move_lands_with_no_new_gate(')
    end=s.index('@needs_uv\ndef test_a_change_carrying_the_register_re_stacks_on_a_register_move')
    new='''def test_a_register_only_move_lands_with_no_new_gate(tmp_path, capsys) -> None:
        """270 R2, R3: an idea filed before A's close and another before B's are followed by the
        close's own rebase past: nothing re-stacks, the tip is gated once, B is reviewed once, and
        under `[land] moves = 1` the train still lands both, the two moves counted apart. Two changes
        take a move before each close, with B still to close after the first (339)."""
        root = _repo(tmp_path, check="true")
        (root / ".sdlc" / "factory.toml").write_text("[land]\\nmoves = 1\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "land.moves = 1")
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\\n"}) for slug in ("aa", "bb")]
        names = [t.name for t in trees]
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")
        assert readings[-1]["change"] == names[0], readings[-1]
        _file_an_idea(root, capsys, 1)
        readings += drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:1])
        _file_an_idea(root, capsys, 2)
        readings += drive_train(factory, root, capsys)
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == names, last
        assert (last["moves"], last["register_moves"]) == (0, 2), last
        ended = json.loads(_ran(capsys, factory.landing._run_end, root, last, []))
        assert (ended["moves"], ended["register_moves"]) == (0, 2), ended
        steps = [(r["next"], r.get("change")) for r in readings]
        assert [c for step, c in steps if step == "gate"] == [names[1]], "one gate, at the tip"
        assert [c for step, c in steps if step == "stack"].count(names[1]) == 1, "B stacked once"
        assert [c for step, c in steps if step == "review"].count(names[1]) == 1, "B reviewed once"
        own = _closes(root)
        landing = _git(
            root, "ls-tree", "-d", "--name-only", own[names[1]], f".sdlc/work/{names[1]}/reviews/"
        )
        assert f".sdlc/work/{names[1]}/reviews/land-2" not in landing.splitlines(), landing
        attempts = [a for name, sha in own.items() for a in _gate_attempts(root, sha, name)]
        assert [a["verdict"] for a in attempts] == ["PASS"], attempts
        assert _first_parent(root)[:6] == [
            f"Close {names[1]}",
            _title(root, names[1]),
            "File 2026-10-02-2",
            f"Close {names[0]}",
            _title(root, names[0]),
            "File 2026-10-02-1",
        ]
        register = (root / INBOX).read_text(encoding="utf-8")
        assert "Late 1" in register and "Late 2" in register


    '''
    s=s[:start]+new+s[end:]
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=3 tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate 2>&1 | tail -25
Exit: 0
Output:
    .                                                                        [100%]
    ============================= slowest 3 durations ==============================
    16.43s call     tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    1 passed in 16.96s

### Call 29

Command:
    for f in test_findings test_factory_seed test_factory_depth test_board_browser factory_helpers test_archive test_records_ledger test_base_ci test_work_folder; do echo "=== $f ($(grep -c '^def test_\|^    def test_' tests/$f.py) tests)"; awk 'NR==1,/"""$/ {print} NR>1 && /"""$/ {exit}' tests/$f.py | head -30; done
Exit: 0
Output:
    command or not at all: the change's own commit on main is the copy either way.
    GitHub is a fake `gh` on PATH that keeps its issues in a JSON file, so these run offline and can
    make any step fail.
    """
    === test_records_ledger (7 tests)
    """199: the records ledger, `sdlc-factory-records.jsonl` in the git common dir, where the script
    vouches for each gate, build and accept record it writes, so a record an agent wrote in the
    change's folder is never read as a verdict.

    The landing's and the train's refusals are tested beside them, in `test_land.py` and
    `test_train.py`; the hand gate's in `test_hand_gate.py`.
    """
    === test_base_ci (19 tests)
    """CI on the base branch's tip, read through the tracker (`Tracker.ci()`, `base_ci()`): `status`
    names a red one under Problems, ship's question says it, and the reading is cached in the git
    common dir (`CI_CACHE`), so `status` reaches the network at most once in `CI_EVERY` per tip."""
    === test_work_folder (12 tests)
    """The change folder is `.sdlc/work/`, whatever an old repo still holds: the old `work/` is read
    only from history, for good. Every path the script builds, on disk and in git, comes from
    `work_rel()`."""

### Call 30

Command:
    git diff --stat && uv run --group dev ruff check tests/test_train.py tests/test_retro.py && uv run --group dev ruff format --check tests/test_train.py tests/test_retro.py
Exit: 0
Output:
     tests/test_retro.py |  8 ++++++--
     tests/test_train.py | 50 +++++++++++++++++++++++++++-----------------------
     2 files changed, 33 insertions(+), 25 deletions(-)
    All checks passed!
    2 files already formatted

### Call 31

Command:
    uptime && uv run --group dev pytest -q -n 0 --durations=0 -p no:cacheprovider tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_the_step_memos_change_no_step
Exit: 0
Output:
     5:23  up 19 days, 17:15, 2 users, load averages: 42.40 35.98 22.98
    ......                                                                   [100%]
    ============================== slowest durations ===============================
    30.76s call     tests/test_train.py::test_the_step_memos_change_no_step
    20.17s call     tests/test_train.py::test_train_run_cancels_between_steps
    16.03s call     tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
    14.59s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    9.27s call     tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call
    7.72s call     tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo

    (12 durations < 0.005s hidden.  Use -vv to show these durations.)
    6 passed in 98.82s (0:01:38)

### Call 32

Command:
    rm -rf /tmp/339-base && mkdir -p /tmp/339-base && git archive HEAD | tar -x -C /tmp/339-base && ls /tmp/339-base | head -30
Exit: 0
Output:
    agents
    AGENTS.md
    check.sh
    defaults
    docs
    evals
    guide
    hooks
    LICENSE
    NOTICE
    plugins
    pyproject.toml
    README.md
    round-check.sh
    scripts
    skills
    templates
    tests
    uv.lock

### Call 33

Command:
    grep -n "test_findings\|test_the_trailer_never_counts_an_agent_finding\|test_finding_by_names_every_factory_reviewer" .sdlc/REVIEW.md AGENTS.md docs/*.md | head; git grep -c "mark.portable" HEAD -- tests/test_findings.py tests/test_factory_seed.py tests/test_factory_depth.py tests/test_board_browser.py tests/factory_helpers.py tests/test_archive.py tests/test_records_ledger.py tests/test_base_ci.py tests/test_work_folder.py tests/test_train.py tests/test_retro.py
Exit: 0
Output:
    .sdlc/REVIEW.md:64:  `test_the_trailer_never_counts_an_agent_finding` and `test_finding_by_names_every_factory_reviewer`
    .sdlc/REVIEW.md:65:  (`tests/test_findings.py`).
    HEAD:tests/test_base_ci.py:1
    HEAD:tests/test_factory_depth.py:1
    HEAD:tests/test_factory_seed.py:9
    HEAD:tests/test_records_ledger.py:2
    HEAD:tests/test_retro.py:4
    HEAD:tests/test_train.py:31

### Call 34

Command:
    sed -n 100,190p tests/test_base_ci.py; sed -n 1045,1068p scripts/sdlc.py; sed -n 1090,1096p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def work_dir(root: Path) -> Path:
        return root / work_rel(root)


    def checkout_of(folder: Path) -> Path:
        """The checkout a change folder `<checkout>/<WORK or HISTORY_WORK>/NNN-slug` sits in, read from
        its path alone, so it holds outside git too, and for a path history or a transcript holds."""
        parent = folder.parent
        if parent.name == Path(WORK).name and parent.parent.name == Path(WORK).parent.name:
            return parent.parent.parent
        return parent.parent




    def work_rel(root: Path) -> str:
        """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
        kept here because this script never imports that one."""
        return ".sdlc/work"

### Call 35

Command:
    cat tests/test_work_folder.py; sed -n 1995,2030p tests/test_sdlc.py
Exit: 0
Output:
        assert _gh_calls(closing + '\nRUN = ["gh", "issue"]\n')


    def test_the_source_guards_reach_the_new_modules() -> None:
        """312 R10: the `main` guard, the `gh` guard and the work-path guard each read the modules
        split out of `sdlc.py`: a bad line planted in each is found, not passed over."""
        from test_work_folder import CORE as WORK_CORE
        from test_work_folder import _work_paths

        for name in ("updates.py", "ci_reading.py", "upstream.py"):
            path = REPO / "scripts" / name
            assert path in CORE and path in WORK_CORE, f"{name} is outside a guard's reach"
            text = path.read_text(encoding="utf-8")
            assert not _main_refs(text) and not _gh_calls(text) and not _work_paths(text), name
            assert _main_refs(text + '\nREF = "refs/heads/main"\n'), name
            assert _gh_calls(text + '\nRUN = ["gh", "issue"]\n'), name
            assert _work_paths(text + '\nPATH = "work/x"\n'), name


    def test_archive_targets_are_the_tracker_modules() -> None:

### Call 36

Command:
    python3 - <<'EOF'
    p='tests/test_work_folder.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a[:60]
        s=s.replace(a,b)
    rep('''"""The change folder is `.sdlc/work/`, whatever an old repo still holds: the old `work/` is read
    only from history, for good. Every path the script builds, on disk and in git, comes from
    `work_rel()`."""''','''"""The change folder is `.sdlc/work/`, whatever an old repo still holds: `work_rel()` is the
    constant `WORK`, and the old `work/` (`HISTORY_WORK`) is read only from history, for good, by
    `CHANGE_FOLDERS`, `next_entry_ids()` and `checkout_of()`. No string the core modules run (`CORE`:
    `sdlc.py` and the modules split out of it) names a literal `work/`.

    Read against `scripts/sdlc.py`, `scripts/metrics.py` and `plugins/factory/scripts/factory.py`
    by 339."""''')
    rep('''def test_the_old_folder_is_never_the_change_folder(tmp_path: Path) -> None:
        """On disk or only in history, an old `work/` is not where changes live: a repo that hasn't
        moved it moves it by hand."""
        root = _repo(tmp_path)
        _write(root, "work/001-reopen-drafts/intent.md")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Ship 001-reopen-drafts")
        assert sdlc.work_rel(root) == ".sdlc/work"
        _git(root, "rm", "-r", "-q", "work")
        _git(root, "commit", "-q", "-m", "Close 001-reopen-drafts")
        assert sdlc.work_rel(root) == ".sdlc/work"
        tree = tmp_path / "tree"
        _git(root, "worktree", "add", "-q", "-b", "002-keep-one-draft", str(tree))
        assert sdlc.work_dir(tree) == tree / ".sdlc" / "work"
    ''','''def test_the_old_folder_is_never_the_change_folder(tmp_path: Path) -> None:
        """An old `work/` on disk is not where changes live: a repo that hasn't moved it moves it by
        hand. `work_rel()` reads nothing of the repo, so a folder in history or in a worktree reaches
        no more code than this one does."""
        root = _repo(tmp_path)
        _write(root, "work/001-reopen-drafts/intent.md")
        assert sdlc.work_rel(root) == ".sdlc/work"
        assert sdlc.work_dir(root) == root / ".sdlc" / "work"
    ''')
    rep('''@pytest.mark.parametrize("layout", ["new", "old", "both"])
    def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path, layout: str) -> None:
        root = _repo(tmp_path)
        if layout in ("old", "both"):
            _write(root, "work/inbox.md")
        if layout in ("new", "both"):
            _write(root, ".sdlc/work/inbox.md")
        assert factory.work_rel(root) == sdlc.work_rel(root)''','''def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path) -> None:
        """The factory's copy of `work_rel()`, kept since it never imports `sdlc.py`, says the same
        folder. Both are constants, so no layout on disk changes either."""
        assert factory.work_rel(tmp_path) == sdlc.work_rel(tmp_path) == ".sdlc/work"''')
    rep('''MOVE = re.compile(r"old `?work/|`work/` to `\\.sdlc/work/`|move-work|Move work|before 1\\.4\\.0")''',
    '''MOVE = re.compile(r"old `?work/|`work/` to `\\.sdlc/work/`|Move work|before 1\\.4\\.0")''')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 0 -p no:cacheprovider tests/test_work_folder.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 80%]
    .................                                                        [100%]
    89 passed in 0.61s

### Call 37

Command:
    sed -n 1,45p tests/test_archive.py; grep -n "sdlc_github\|github\b" tests/test_archive.py | head; sed -n 1390,1405p tests/test_archive.py; sed -n 2516,2522p scripts/sdlc.py; sed -n 7280,7290p scripts/sdlc.py; sed -n 914,950p tests/test_archive.py
Exit: 0
Output:
        code, out = _close(root, capsys, "001")
        assert code == 0 and not _on_main(root, name), out
        later = [c[:2] for c in gh()["calls"][calls:]]
        assert ["issue", "edit"] not in later and ["issue", "close"] not in later
        assert "\nCloses #1\n" in _git(root, "log", "-1", "--format=%b", "main")


    def _hooked(root: Path, capsys, name: str) -> Path:
        """Close archives the change, then its Close commit fails to a hook; the hook, to remove."""
        hook = Path(_git(root, "rev-parse", "--absolute-git-dir")) / "hooks" / "pre-commit"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        hook.chmod(0o755)
        code, out = _close(root, capsys, "001")
        assert code == 1 and out["skipped"][0] == "remove folder", out
        assert _on_main(root, name)
        return hook


    def test_an_issue_already_closed_reads_as_archived(tmp_path, gh, capsys) -> None:

### Call 38

Command:
    grep -n "def test_close_times_a_factory_change_from_its_run_files\|def test_close_writes_the_runtime_line\|def test_close_reads_the_run_rows_the_factory_writes" -A6 tests/test_archive.py; sed -n 570,580p scripts/closing.py
Exit: 0
Output:
    2748-    root = _repo(tmp_path)
    --
    2790:def test_close_reads_the_run_rows_the_factory_writes(tmp_path, monkeypatch) -> None:
    2791-    """162 R9: closing's readers are pinned to rows `record_cost()` and `_record_land()` wrote."""
    2792-    spec = importlib.util.spec_from_file_location(
    2793-        "factory_lead_pin", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    2794-    )
    2795-    factory = importlib.util.module_from_spec(spec)
    2796-    spec.loader.exec_module(factory)
                return from_history("no transcripts for this change")
            closes = _close_times(main, cfg["git"]["base"])
            dep_closes = {}
            for ident in sdlc.depends_on(text):
                name = next((n for n in closes if sdlc.names_change(n, ident)), ident)
                dep_closes[name] = closes.get(name)
            summary = sdlc.metrics.summarize(events, dep_closes, settings, way, tier, landed)
            summary["coverage"] = f"transcripts={files} {summary['coverage']}"
            return finish(summary, events)
        except Exception as e:
            return from_history(f"capture failed: {type(e).__name__}")

### Call 39

Command:
    grep -n "tail = \[lead, ran, spec\]" -B4 -A4 scripts/closing.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 40

Command:
    grep -n "Sdlc-Spec\|spec_line\|runtime_trailer" scripts/closing.py | head
Exit: 0
Output:
    464:    """The `Sdlc-Spec` line of a Tier 2 change that isn't dropped (240), from its branch alone
    475:        return sdlc.metrics.spec_line(show("spec.md"), counts, tier)
    541:            ran = sdlc.metrics.runtime_trailer(events, list(models), sdlc.plugin_version())

### Call 41

Command:
    sed -n 536,560p scripts/closing.py
Exit: 0
Output:
                ran = sdlc.metrics.runtime_trailer(events, list(models), sdlc.plugin_version())
            except Exception:
                summary["coverage"] += " runtime=failed"
                ran = None
            spec = _spec_trailer(main, branch, folder, text, tier, summary)
            tail = [line for line in (lead, ran, spec) if line]
            return summary, sdlc.metrics.trailers(summary) + extra + tail

        def from_history(reason: str) -> tuple[dict, list[str]]:
            now = datetime.now(UTC)
            start = _day_start(created, now)
            summary = sdlc.metrics.history_summary(
                (now - start).total_seconds(), way, tier, settings, reason
            )
            return finish(summary, [])

        if not settings["transcripts"]:
            return from_history("metrics.transcripts is off")
        try:
            dirs = sdlc._project_dirs(main)

### Call 42

Command:
    python3 - <<'EOF'
    p='tests/test_archive.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a[:70]
        s=s.replace(a,b)
    rep('''"""Where a change's number comes from, and where a closed change goes.

    With a GitHub remote, a change is numbered by the issue /sdlc:intent opens for it, and /sdlc:close
    fills that issue with its artifacts and reads it back before it removes the folder from main.
    Without one, the committed counter in `.sdlc/last-id` numbers it, and close mirrors to the host's
    command or not at all: the change's own commit on main is the copy either way.
    GitHub is a fake `gh` on PATH that keeps its issues in a JSON file, so these run offline and can
    make any step fail.
    """''','''"""Where a change's number comes from, where a closed change goes, and what close writes on its
    `Close` commit.

    With `archive.target = "github"` (`ids_mode()`), a change is numbered by the issue /sdlc:intent
    opens for it, and /sdlc:close fills that issue with its artifacts, labels it `landed` for the
    push to close, and reads it back before it removes the folder from main. Otherwise the committed
    counter in `.sdlc/last-id` numbers it, and close mirrors to the host's command or not at all: the
    change's own commit on main is the copy either way.

    Beside the archive, close's other steps (`scripts/closing.py`): the handoff to the change's own
    script, drop, `sync`, intake and triage, and the trailers `measure` writes (`Sdlc-Base`, the lead
    time and its ready-wait split, `Sdlc-Runtime`, `Sdlc-Spec`), read through `factory_records.py`
    where a factory run left its rows.

    GitHub is a fake `gh` on PATH that keeps its issues in a JSON file, so these run offline and can
    make any step fail. Read against the code it loads by 339.
    """''')
    rep('''sdlc = _load()
    _spec = importlib.util.spec_from_file_location("sdlc_github", sdlc.TRACKER_DIR / "github.py")
    sdlc_github = importlib.util.module_from_spec(_spec)
    _spec.loader.exec_module(sdlc_github)
    ''','''sdlc = _load()
    ''')
    rep('''def test_tier_zero_never_reaches_github(tmp_path, gh, monkeypatch) -> None:
        root = _repo(tmp_path)''','''def test_tier_zero_never_reaches_github(tmp_path, gh, monkeypatch) -> None:
        """Tier 0 gets no folder: `new --tier` takes 1 or 2 alone, so a Tier 0 is refused before any
        command runs, and nothing reaches the tracker."""
        root = _repo(tmp_path)''')
    rep('''    """An earlier run filled and closed the issue, then its commit failed: here, to a hook."""
        root = _repo(tmp_path)
        name = _shipped(root)
        hook = Path(_git(root, "rev-parse", "--absolute-git-dir")) / "hooks" / "pre-commit"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\\nexit 1\\n", encoding="utf-8")
        hook.chmod(0o755)
        code, out = _close(root, capsys, "001")
        assert code == 1 and out["skipped"][0] == "remove folder", out
        assert _on_main(root, name) and _git(root, "status", "--porcelain") == ""''','''    """An earlier run filled the issue and labelled it `landed`, then its commit failed: here, to a
        hook. The rerun only removes the folder."""
        root = _repo(tmp_path)
        name = _shipped(root)
        hook = _hooked(root, capsys, name)
        assert _git(root, "status", "--porcelain") == ""''')
    rep('''landing the earliest `since`; overlapping reviewers count once. The line comes after every
        existing one but `Sdlc-Runtime` (170 R3), each staying as it was, and lands on the `Close`
        commit."""''','''landing the earliest `since`; overlapping reviewers count once. The line comes after every
        existing one but `Sdlc-Runtime` (170 R3) and a Tier 2's `Sdlc-Spec` (240), each staying as it
        was, and lands on the `Close` commit."""''')
    rep('''    """170 R3: after every other line, from the transcripts and the plugin's version. A drop's,
        `plugin=` alone: `test_a_drop_records_the_plugin_alone`."""''','''    """170 R3: after every other line but a Tier 2's `Sdlc-Spec` (240), from the transcripts and
        the plugin's version. A drop's, `plugin=` alone: `test_a_drop_records_the_plugin_alone`."""''')
    rep('''    """162 R9: closing's readers are pinned to rows `record_cost()` and `_record_land()` wrote."""''','''    """162 R9: the readers close calls, `factory_records.timed_rows()` and `land_sinces()`, are
        pinned to rows `record_cost()` and `_record_land()` wrote."""''')
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "def _hooked" tests/test_archive.py; uv run --group dev ruff check tests/test_archive.py tests/test_work_folder.py
Exit: 0
Output:
    939:def _hooked(root: Path, capsys, name: str) -> Path:
    All checks passed!

### Call 43

Command:
    uv run --group dev pytest -q -n 4 -p no:cacheprovider tests/test_archive.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 77%]
    ..........................................                               [100%]
    186 passed in 32.97s

### Call 44

Command:
    sed -n 110,142p tests/factory_helpers.py; sed -n 270,285p tests/factory_helpers.py; grep -n "EVIDENCE = " tests/test_decision_alternatives.py
Exit: 0
Output:
        return calls



    def _gate(root, capsys) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_gate, root, "008")


    def _fixed(root: Path, n: int = 1) -> None:
        """What a fix does to the round's report and snapshot: added to, so the build is a new one."""
        report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
        report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")


    # ---------------------------------------------------------------- the step record (088)


    def _step(root: Path) -> Path:
        return root / ".sdlc" / "work" / NAME / factory.STEP
    20:EVIDENCE = "\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"

### Call 45

Command:
    sed -n 1,6p tests/factory_helpers.py && python3 - <<'EOF'
    p='tests/factory_helpers.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a[:70]
        s=s.replace(a,b)
    rep('''# What a builder report and a behaviour check end with: each command, its output's tail, its exit.
    EVIDENCE =''','''# What a builder report and a behaviour check end with: each command it cites, on a `$ ` line.
    # The output and `exit:` after it are a reply's old form, never read (evidence.py, 244): the
    # verdict comes from the session's own record, which `_recorded()` writes.
    EVIDENCE =''')
    rep('''    """The calls a reply's `## Evidence` says its session ran: each `$ ` line, with the `exit:`
        typed after it before the next one (0 when none). What a test's stand-in session ran, given
        to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""''','''    """The calls a reply's `## Evidence` says its session ran: each `$ ` line, exiting 0 unless an
        `exit:` line typed after it says otherwise. The code never reads that line (evidence.py, 244);
        here it only lets a stand-in reply say what its session ran. What a test's stand-in session
        ran, given to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""''')
    rep('''    """What a fix does to the round's report and snapshot: added to, so the build is a new one."""''','''    """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
        snapshot together, reads the build as a new one."""''')
    open(p,'w',newline="\n").write(s)
    EOF
Exit: 0
Output:
    """What the factory's test files share: `factory.py` and `sdlc.py` loaded by path, once, and the
    scratch change, its reviews and its rounds that each test builds. Imported by name, as
    `train_driver.py` is, never copied.
    """

    from __future__ import annotations

### Call 46

Command:
    sed -n 4655,4676p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # pinned to these by `tests/test_records_ledger.py`. It guards against a write in a worktree,
    # never one into the git common dir itself.
    RECORDS_LEDGER = "sdlc-factory-records.jsonl"
    RECORDS_LOCK = "sdlc-factory-records.lock"
    RECORDS_LOCK_WAIT = 30.0
    # Every record the ledger vouches for, as globs from the change's folder.
    RECORD_GLOBS = (
        "build/round-*.gate.md",
        "build/land-*.gate.md",
        "build/land-*.build.md",
        "build/land-accept.md",
        "build/gate.md",
        "build/*.evidence.md",
        "build/round-*.answered.md",
        "build/round-*.directed.md",
        "runs/parked.md",
        "runs/edited.md",
        "build/land-*.untracked",
        "runs/unrecorded",
    )

### Call 47

Command:
    python3 - <<'EOF'
    import re
    def edit(p, a, b):
        s=open(p).read(); assert s.count(a)==1, (p, a[:60]); open(p,'w',newline="\n").write(s.replace(a,b))
    edit('tests/test_records_ledger.py','''"""199: the records ledger, `sdlc-factory-records.jsonl` in the git common dir, where the script
    vouches for each gate, build and accept record it writes, so a record an agent wrote in the
    change's folder is never read as a verdict.
    ''','''"""199: the records ledger, `sdlc-factory-records.jsonl` in the git common dir, where the script
    vouches for each record it writes, so a record an agent wrote in the change's folder is never
    read as a verdict. These tests take the gate's record, the first; `RECORD_GLOBS` in `factory.py`
    names the rest (evidence, answered and directed rounds, parks, edits, `runs/unrecorded`), each
    tested where it is written. Its writers are pinned here to core's copies in `factory_records.py`
    and `sdlc.py`'s hand gate (read against them by 339).
    ''')
    edit('tests/test_base_ci.py','''"""CI on the base branch's tip, read through the tracker (`Tracker.ci()`, `base_ci()`): `status`
    names a red one under Problems, ship's question says it, and the reading is cached in the git
    common dir (`CI_CACHE`), so `status` reaches the network at most once in `CI_EVERY` per tip."""''','''"""CI on the base branch's tip, read through the tracker (`Tracker.ci()`, and `base_ci()` in
    `scripts/ci_reading.py`, bound to `sdlc.py` as `sdlc.ci_reading`): `status` names a red one under
    Problems, ship's question says it, and the reading is cached in the git common dir (`CI_CACHE`),
    so `status` reaches the network at most once in `CI_EVERY` per tip. Ship's question and
    `preflight` read it within `CI_FRESH`; `preflight`'s part is `test_preflight.py`'s. Read against
    `ci_reading.py` and `trackers/github.py` by 339."""''')
    edit('tests/test_board_browser.py','''"""The board's drawer, driven in a real browser: the keyboard behaviour `tests/test_board.py` can
    only read in the page's source.''','''"""The board, driven in a real browser: the drawer's keyboard behaviour `tests/test_board.py` can
    only read in the page's source, a stop's and a problem's folds (260, 283) kept open across a poll,
    and the register's seeds and seed cards (287), each against `scripts/board.html` as `board.py`
    serves it (read against both by 339).''')
    EOF
    grep -n "CI_FRESH" scripts/ci_reading.py | head -2; sed -n 1,8p tests/test_board_browser.py
Exit: 0
Output:
    9:question) once in `CI_FRESH`. A CI the tracker can't read is `unknown`, never red: no base branch,
    42:CI_FRESH = 60  # seconds a reading serves ship's preflight and question, one landing's worth
    """The board, driven in a real browser: the drawer's keyboard behaviour `tests/test_board.py` can
    only read in the page's source, a stop's and a problem's folds (260, 283) kept open across a poll,
    and the register's seeds and seed cards (287), each against `scripts/board.html` as `board.py`
    serves it (read against both by 339). Playwright is a `dev`-group dependency of this repo alone; no plugin
    script declares or imports it. Without the library or its Chromium the test skips, saying which, so
    `./check.sh` stays green on a machine that has neither (docs/CONTRIBUTING.md, *The gate*)."""

    from __future__ import annotations

### Call 48

Command:
    grep -n "^def test_" -A3 tests/test_board_browser.py | grep -v "^--"; uv run --group dev python -c "import playwright" && echo has-playwright; ls ~/<dir>/Caches/ms-playwright 2>/dev/null
Exit: 0
Output:
    187-    """260: a poll that rebuilds the cards keeps a fold the person opened open, its focus kept."""
    188-    root, url = board_url
    189-    page = chromium.new_page()
    207:def test_a_stop_early_is_a_state_line_and_folds(board_url, chromium) -> None:
    208-    """283: a run stopped early is the approver's to weigh, so nothing on its card is red; its
    209-    reasons are one neutral line naming how many, folded open to each; one reason alone is one
    210-    neutral line in full, and no fold."""
    240:def test_a_cards_problems_fold_under_it(board_url, chromium) -> None:
    241-    """283: a card's problems (a file that won't read) fold as a stop's do, one line naming how
    242-    many, opening to each in full; the card's one red line is its `needs you:`, naming them by
    243-    count, since a problem puts it under Needs you."""
    268:def test_the_register_count_opens_the_seeds_view(board_url, chromium) -> None:
    269-    """287 R9: the header's count opens the register in the drawer, `status`'s next seed marked
    270-    and named at the top, focus kept inside and back on the count once it closes; a seed being
    271-    drafted is a card in Designing saying its spec-writer runs."""
    has-playwright
    chromium_headless_shell-1254
    chromium_headless_shell-1255
    chromium-1254
    ffmpeg-1013

### Call 49

Command:
    python3 - <<'EOF'
    p='tests/test_board_browser.py'
    s=open(p).read()
    a='''"""The board, driven in a real browser: the drawer's keyboard behaviour `tests/test_board.py` can
    only read in the page's source, a stop's and a problem's folds (260, 283) kept open across a poll,
    and the register's seeds and seed cards (287), each against `scripts/board.html` as `board.py`
    serves it (read against both by 339). Playwright is a `dev`-group dependency of this repo alone; no plugin
    script declares or imports it.'''
    b='''"""The board, driven in a real browser: what `tests/test_board.py` can only read in the page's
    source. The drawer's keyboard behaviour; a stop's, a stop early's and a card's problems, each
    folded (260, 283), a fold the person opened kept open across a poll; and the register's seeds
    view (287 R9). Each runs against `scripts/board.html` as `board.py` serves it (read against both
    by 339). Playwright is a `dev`-group dependency of this repo alone; no plugin script declares or
    imports it.'''
    assert s.count(a)==1
    open(p,'w',newline="\n").write(s.replace(a,b))
    EOF
    uv run --group dev pytest -q -n 0 -p no:cacheprovider -rs tests/test_board_browser.py tests/test_records_ledger.py tests/test_base_ci.py 2>&1 | tail -4
Exit: 0
Output:
    ...............................................                          [100%]
    47 passed in 32.34s

### Call 50

Command:
    sed -n 384,395p tests/test_findings.py; sed -n 650,662p tests/test_findings.py; sed -n 84,100p tests/test_factory_depth.py; sed -n 38,45p .sdlc/config.toml; sed -n 4756,4775p scripts/sdlc.py
Exit: 0
Output:
    def _cases_report(root: Path, path: Path | None) -> dict:
        """What `cases` prints and `preflight` carries: whether this repo has the suite, its cases,
        for change `path` the ones its diff calls for and the cap, and the last runs. Two sources, in
        order (313): this plugin's own `evals/`, then a host's `[cases]` from the base branch, whose
        `scope` runs only for a change (`_host_scope()`); with neither, `available` false and nothing
        else is read."""
        home = main_root(root)
        evals = root / CASES_DIR
        if not (_own_repo(home) and evals.is_dir()):
            trunk = load_config(home)[0]["git"]["base"]
            host = _host_cases(home, trunk)
            if host is None:
                return {"available": False}
            out = {"available": True, "source": "host"}
            if path is None:
                return out
            checkout = checkout_of(path)
            base = _git(checkout, "merge-base", trunk, "HEAD")

### Call 51

Command:
    sed -n 100,125p tests/test_factory_depth.py
Exit: 0
Output:
            out = _verdicts(root, capsys)
            assert out["depth"] == "full" and path in out["sensitive"], (path, out)
        for n, path in enumerate(scripts):
            root = _change(tmp_path / f"script-{n}", config=config)
            _touch(root, path)
            _build_report(root, 1)
            out = _verdicts(root, capsys)
            assert out["depth"] == "light" and not out["sensitive"], (path, out)
        risky = sdlc.risk_paths([closing, landing, *scripts], sensitive)
        assert risky == [closing, landing], risky


    def _light_round(tmp_path: Path, tier: object, factory_toml: str | None = None) -> Path:
        """A change at `tier` whose first build touches no sensitive path, with no review yet."""
        root = _change(tmp_path, tier, "build", config=LISTED)
        if factory_toml is not None:
            (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
        _touch(root, "src/a.py")
        _build_report(root, 1)
        return root

### Call 52

Command:
    python3 - <<'EOF'
    def edit(p, a, b):
        s=open(p).read(); assert s.count(a)==1, (p, a[:60]); open(p,'w',newline="\n").write(s.replace(a,b))
    p='tests/test_factory_depth.py'
    edit(p,'''    """153 R10: this repo's own `[review] sensitive` names `closing.py` and `landing.py`, so a
        diff touching either runs full depth, while one elsewhere in `sdlc.py` or `factory.py` stays
        light; and ship's `risk_paths()` names the same two modules and not the scripts."""''','''    """153 R10: this repo's own `[review] sensitive` names `closing.py`, `landing.py` and
        `autopilot.py`, so a diff touching any of them runs full depth, while one elsewhere in
        `sdlc.py` or `factory.py` stays light; and ship's `risk_paths()` names the same modules and
        not the scripts."""''')
    edit(p,'''    closing, landing = "scripts/closing.py", "plugins/factory/scripts/landing.py"
        scripts = ["scripts/sdlc.py", "plugins/factory/scripts/factory.py"]
        for path in (closing, landing, *scripts):
            assert (ROOT / path).exists(), path
        for n, path in enumerate((closing, landing)):''','''    modules = [
            "scripts/closing.py",
            "plugins/factory/scripts/landing.py",
            "plugins/factory/scripts/autopilot.py",
        ]
        scripts = ["scripts/sdlc.py", "plugins/factory/scripts/factory.py"]
        for path in (*modules, *scripts):
            assert (ROOT / path).exists(), path
        for n, path in enumerate(modules):''')
    edit(p,'''    risky = sdlc.risk_paths([closing, landing, *scripts], sensitive)
        assert risky == [closing, landing], risky''','''    risky = sdlc.risk_paths([*modules, *scripts], sensitive)
        assert risky == modules, risky''')
    p='tests/test_findings.py'
    edit(p,'''    """R10: in this plugin's repo, a diff that reaches a skill with cases never lands with them
        silently unrun; anywhere else `_cases_report` is `available: false` and this never fires."""''','''    """R10: where `_cases_report` finds cases (this plugin's own `evals/`, or a host's `[cases]`,
        313), a diff that reaches a skill with cases never lands with them silently unrun; with
        neither it is `available: false` and this never fires. A host's own suite through its real
        `[cases]`: `test_host_cases.py`'s `test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases`."""''')
    EOF
    sed -n 80,90p tests/test_factory_depth.py; sed -n 1,10p tests/test_factory_depth.py
Exit: 0
Output:
        (root / ".sdlc" / "config.toml").write_text('[review]\nsensitive = ["src/"]\n')
        _touch(root, "src/a.py")
        _build_report(root, 1)
        assert _verdicts(root, capsys)["depth"] == "light", "editing the list here changes nothing"


    def test_the_landing_code_is_reviewed_in_depth(tmp_path, capsys) -> None:
        """153 R10: this repo's own `[review] sensitive` names `closing.py`, `landing.py` and
        `autopilot.py`, so a diff touching any of them runs full depth, while one elsewhere in
        `sdlc.py` or `factory.py` stays light; and ship's `risk_paths()` names the same modules and
    """A run's depth, set by risk, the evidence a builder report and a behaviour check owe, the copies
    of `sdlc`'s rules the factory keeps, and the build gate's question.

    `factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    on a change branch with its folder, as `/sdlc:intent` leaves one, so nothing here runs an agent.
    """

    from __future__ import annotations

    import json

### Call 53

Command:
    python3 - <<'EOF'
    def edit(p, a, b):
        s=open(p).read(); assert s.count(a)==1, (p, a[:60]); open(p,'w',newline="\n").write(s.replace(a,b))
    edit('tests/test_factory_depth.py','''"""A run's depth, set by risk, the evidence a builder report and a behaviour check owe, the copies
    of `sdlc`'s rules the factory keeps, and the build gate's question.

    `factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    on a change branch with its folder, as `/sdlc:intent` leaves one, so nothing here runs an agent.
    """''','''"""A run's depth, set by risk, the evidence a builder report and a behaviour check owe, the copies
    of `sdlc`'s rules the factory keeps (`cases_failures()` now in `landing.py`), the build gate's
    question and its preview (210), and the docs round (271).

    `factory.py` is loaded by path, once, in `factory_helpers.py`, with `landing.py` and
    `run_state.py` reached through it. A test that needs a repo builds a scratch one on a change
    branch with its folder, as `/sdlc:intent` leaves one; the rest read a function or a prompt alone.
    No agent runs: an answer round's `agent` call gets a stand-in `_claude()`. Read against the code
    it loads by 339.
    """''')
    edit('tests/test_factory_seed.py','''Each test builds a scratch host on `main` with a register, and runs the real `sdlc.py` through
    `factory._sdlc()`, as the skill does; agents are stand-ins for `_claude()`.
    """''','''It also covers a seed group (285), a held seed and its `After:` waits (291, 294), and what
    `status` says of a seed being drafted (284, 306). A test that opens a seed builds a scratch host on
    `main` with a register, and runs the real `sdlc.py` through `factory._sdlc()`, as the skill does;
    a question's or a skill's wording is read alone. Agents are stand-ins for `_claude()`. Read
    against `factory.py` and `autopilot.py` by 339.
    """''')
    EOF
    uv run --group dev ruff check tests/ && uv run --group dev ruff format --check tests/
Exit: 1
Output:
    E501 Line too long (112 > 100)
       --> tests/test_findings.py:392:101
        |
    390 |     313), a diff that reaches a skill with cases never lands with them silently unrun; with
    391 |     neither it is `available: false` and this never fires. A host's own suite through its real
    392 |     `[cases]`: `test_host_cases.py`'s `test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases`."""
        |                                                                                                     ^^^^^^^^^^^^
    393 |     root, folder = change
    394 |     monkeypatch.setattr(sdlc, "_cases_report", lambda r, p: {"available": True, "scope": ["ship"]})
        |

    Found 1 error.

### Call 54

Command:
    python3 - <<'EOF'
    p='tests/test_findings.py'
    s=open(p).read()
    a='''    neither it is `available: false` and this never fires. A host's own suite through its real
        `[cases]`: `test_host_cases.py`'s `test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases`."""'''
    b='''    neither it is `available: false` and this never fires. A host's own suite, through its real
        `[cases]`, is `test_host_cases.py`'s."""'''
    assert s.count(a)==1
    open(p,'w',newline="\n").write(s.replace(a,b))
    EOF
    grep -on '\b\(284\|285\|291\|294\|306\)\b' tests/test_factory_seed.py | awk -F: '{print $3}' | sort | uniq -c; uv run --group dev ruff check tests/ && uv run --group dev ruff format --check tests/
Exit: 0
Output:
      33
    All checks passed!
    150 files already formatted
    [This command modified 1 file you've previously read: tests/test_findings.py. Call Read before editing.]

### Call 55

Command:
    grep -oE '"""(28[45]|29[14]|306)[ :]' tests/test_factory_seed.py | sort | uniq -c; grep -n '"""306\|"""284' -A2 tests/test_factory_seed.py | head -12
Exit: 0
Output:
       1 """284:
      12 """285
       1 """291
       7 """294
       1 """306:
    1226:    """284: status's copy of build's refusals (`sdlc.seed_command()`) is pinned to `cmd_seed()`'s
    1227-    own: a seed or a group status names build for is one `seed` takes, and one it names a fix for
    1228-    is one `seed` refuses, so status never recommends a refusal."""
    --
    1255:    """306: status's copy of `_other_folders()` is pinned to it. A seed another lead's draft holds
    1256-    is never named for build, which refuses it, and its line names the draft; the lead of a draft
    1257-    holding a group names the whole group, the one `seed` call that takes it again."""

### Call 56

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    a='''`After:` waits (291, 294), and what
    `status` says of a seed being drafted (284, 306).'''
    b='''`After:` waits (291, 294), and `status`'s
    copies of `seed`'s refusals, pinned to its own (284, 306).'''
    assert s.count(a)==1
    s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    sed -n 1,14p tests/test_factory_seed.py; uv run --group dev ruff format --check tests/test_factory_seed.py && uv run --group dev ruff check tests/test_factory_seed.py
Exit: 1
Output:
    `main` with a register, and runs the real `sdlc.py` through `factory._sdlc()`, as the skill does;
    a question's or a skill's wording is read alone. Agents are stand-ins for `_claude()`. Read
    against `factory.py` and `autopilot.py` by 339.
    """

    from __future__ import annotations

    import hashlib
    1 file already formatted
    E501 Line too long (108 > 100)
     --> tests/test_factory_seed.py:6:101
      |
    5 | It also covers a seed group (285), a held seed and its `After:` waits (291, 294), and `status`'s
    6 | copies of `seed`'s refusals, pinned to its own (284, 306). A test that opens a seed builds a scratch host on
      |                                                                                                     ^^^^^^^^
    7 | `main` with a register, and runs the real `sdlc.py` through `factory._sdlc()`, as the skill does;
    8 | a question's or a skill's wording is read alone. Agents are stand-ins for `_claude()`. Read
      |

    Found 1 error.

### Call 57

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    a=s[s.index("It also covers"):s.index('"""\n\nfrom __future__')]
    b='''It also covers a seed group (285), a held seed and its `After:` waits (291, 294), and `status`'s
    copies of `seed`'s refusals, pinned to its own (284, 306). A test that opens a seed builds a
    scratch host on `main` with a register, and runs the real `sdlc.py` through `factory._sdlc()`, as
    the skill does; a question's or a skill's wording is read alone. Agents are stand-ins for
    `_claude()`. Read against `factory.py` and `autopilot.py` by 339.
    '''
    s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check tests/ && uv run --group dev ruff format --check tests/ && uv run --group dev pytest -q -n 4 -p no:cacheprovider tests/test_findings.py tests/test_factory_seed.py tests/test_factory_depth.py tests/test_work_folder.py 2>&1 | tail -3
Exit: 0
Output:
    All checks passed!
    150 files already formatted
    ........................................................................ [ 77%]
    ...............................................................          [100%]
    279 passed in 26.18s

### Call 58

Command:
    git diff --stat; git diff -U0 -- tests | grep -E '^-\s*def test_' ; echo "removed-defs-done"; uptime
Exit: 0
Output:
     tests/factory_helpers.py     | 14 ++++++++-----
     tests/test_archive.py        | 48 +++++++++++++++++++++++-------------------
     tests/test_base_ci.py        |  9 +++++---
     tests/test_board_browser.py  |  9 +++++---
     tests/test_factory_depth.py  | 33 ++++++++++++++++++-----------
     tests/test_factory_seed.py   |  7 +++++--
     tests/test_findings.py       |  6 ++++--
     tests/test_records_ledger.py |  7 +++++--
     tests/test_retro.py          |  8 +++++--
     tests/test_train.py          | 50 ++++++++++++++++++++++++--------------------
     tests/test_work_folder.py    | 38 ++++++++++++++-------------------
     11 files changed, 131 insertions(+), 98 deletions(-)
    -def test_the_factory_finds_the_folder_sdlc_finds(tmp_path: Path, layout: str) -> None:
    removed-defs-done
     5:30  up 19 days, 17:22, 2 users, load averages: 7.01 19.02 21.18

### Call 59

Command:
    cd /tmp/339-base && <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14/.venv/bin/python -m pytest -q -n 0 -p no:cacheprovider --durations=0 tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | tail -10; uptime
Exit: 0
Output:
    ============================== slowest durations ===============================
    22.50s call     tests/test_train.py::test_the_step_memos_change_no_step
    11.90s call     tests/test_train.py::test_train_run_cancels_between_steps
    10.44s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    10.00s call     tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
    9.59s call     tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
    9.10s call     tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call

    (12 durations < 0.005s hidden.  Use -vv to show these durations.)
    6 passed in 75.09s (0:01:15)
     5:32  up 19 days, 17:24, 2 users, load averages: 6.36 15.82 19.74
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/339-tests-pruned-1-14

### Call 60

Command:
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | tail -10; uptime
Exit: 0
Output:
    ============================== slowest durations ===============================
    11.57s call     tests/test_train.py::test_the_step_memos_change_no_step
    7.95s call     tests/test_train.py::test_train_run_cancels_between_steps
    5.62s call     tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
    5.56s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    2.77s call     tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
    2.75s call     tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call

    (12 durations < 0.005s hidden.  Use -vv to show these durations.)
    6 passed in 36.66s
     5:32  up 19 days, 17:24, 2 users, load averages: 6.41 14.66 19.14

### Call 61

Command:
    grep -n 'ids = ' scripts/trackers/github.py; grep -n '"ids"' scripts/sdlc.py | head -3; grep -n "def test_the_note_says_whether_each_pass_ran" -B4 tests/test_findings.py; sed -n 1485,1490p scripts/sdlc.py; grep -n 'row\["record"\]' tests/test_records_ledger.py
Exit: 0
Output:
    280:                    f'{what}. Keep `ids = "local"` until those are archived'
    3066:    group: dict = {"ids": [], "slug": None, "tier": None, "after": None}
    3073:            group["ids"].append(word)
    3125:        if not group["ids"]:
    597-    "line, key",
    598-    [("Security review", "security"), ("Behaviour check", "behaviour"), ("UI review", "ui"),
    599-     ("UX review", "ux")],
    600-)  # fmt: skip
    601:def test_the_note_says_whether_each_pass_ran(tmp_path, line, key) -> None:
    UX_RE = re.compile(r"^>?\s*UX review:\s*(ran|skipped)\b,?\s*(.*)$")
    DOCS_RE = re.compile(r"^>?\s*Docs review:\s*(ran|skipped)\b,?\s*(.*)$")
    PASS_LINES = {"security": SECURITY_RE, "behaviour": BEHAVIOUR_RE, "ui": UI_RE, "ux": UX_RE,
                  "docs": DOCS_RE}  # fmt: skip
    # The behaviour check's evidence, the file's last section: each `$ <command>` line, then the tail
    # of its output. Read as evidence, never as a finding; no `exit:` line is owed or read (305).
    45:    return [row for row in rows if not row["record"].endswith(".evidence.md")]

### Call 62

Command:
    rm -rf /tmp/339-checks && mkdir /tmp/339-checks && python3 - <<'EOF'
    import re
    t=open('.sdlc/work/339-tests-pruned-1-14/checks.md').read()
    for i,(name,body) in enumerate(re.findall(r'^## (.+?)\n.*?```sh\n(.*?)```', t, re.S|re.M),1):
        open(f'/tmp/339-checks/{i}.sh','w').write(body); print(i,name)
    EOF
Exit: 0
Output:
    1 The six run under the line
    2 What the six prove
    3 The ten are touched
    4 Each file is accounted for
    5 Every removed test is covered
    6 No portable mark is lost
    7 Cited tests still exist
    8 Tests only

### Call 63

Command:
    for i in 2 3 4 5 6 7 8; do sh /tmp/339-checks/$i.sh; echo "check $i: $?"; done; git status --short
Exit: 0
Output:
    check 2: 0
    check 3: 0
    check 4: 0
    check 5: 0
    check 6: 0
    check 7: 0
    check 8: 0
     M tests/factory_helpers.py
     M tests/test_archive.py
     M tests/test_base_ci.py
     M tests/test_board_browser.py
     M tests/test_factory_depth.py
     M tests/test_factory_seed.py
     M tests/test_findings.py
     M tests/test_records_ledger.py
     M tests/test_retro.py
     M tests/test_train.py
     M tests/test_work_folder.py
    ?? .sdlc/work/339-tests-pruned-1-14/

### Call 64

Command:
    uptime && sh /tmp/339-checks/1.sh
Exit: 0
Output:
     5:34  up 19 days, 17:26, 2 users, load averages: 5.06 12.18 17.76

### Call 65

Command:
    sh /tmp/339-checks/2.sh && sh /tmp/339-checks/3.sh && sh /tmp/339-checks/4.sh && sh /tmp/339-checks/5.sh && sh /tmp/339-checks/6.sh && sh /tmp/339-checks/7.sh && sh /tmp/339-checks/8.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 66

Command:
    uv run --group dev ruff check tests/ && uv run --group dev ruff format --check tests/
Exit: 0
Output:
    All checks passed!
    150 files already formatted

### Call 67

Command:
    uv run --group dev pytest -q -n 4 -p no:cacheprovider tests/test_findings.py tests/test_factory_seed.py tests/test_factory_depth.py tests/test_board_browser.py tests/test_archive.py tests/test_records_ledger.py tests/test_base_ci.py tests/test_work_folder.py tests/test_sdlc.py::test_the_source_guards_reach_the_new_modules tests/test_sdlc.py::test_the_source_guards_reach_closing_py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 98%]
    ..........                                                               [100%]
    514 passed in 67.83s (0:01:07)

### Call 68

Command:
    uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_train_run_cancels_between_steps tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call tests/test_train.py::test_the_step_memos_change_no_step
Exit: 0
Output:
    ......                                                                   [100%]
    ============================== slowest durations ===============================
    10.99s call     tests/test_train.py::test_the_step_memos_change_no_step
    7.35s call     tests/test_train.py::test_train_run_cancels_between_steps
    5.66s call     tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
    5.31s call     tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
    2.78s call     tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
    2.54s call     tests/test_train.py::test_each_landing_step_opens_one_memo_for_its_call

    (12 durations < 0.005s hidden.  Use -vv to show these durations.)
    6 passed in 34.85s

## Run 2

Session: 6e49a865-0c30-40d2-af7e-857a8965253b
Task: decided

### Call 1

Command:
    cat .sdlc/work/339-tests-pruned-1-14/decisions.md; git status --short; grep -n "blocking\|pending the decision\|on \`keep R3\`" .sdlc/work/339-tests-pruned-1-14/{plan,notes,checks}.md
Exit: 0
Output:
    - [x] R1 (person, direction): leave tests/test_factory.py to 338
    - [x] D1 (builder round 1, blocking): Follow R1 over R3? Your direction (decisions.md R1: leave `tests/test_factory.py` to 338) contradicts spec R3, which needs that file touched. 338 renames it to `tests/test_holding.py`. Recommend follow
      - OPTION: follow R1 over R3 — no conflict with 338's rename; R3's check keeps the nine it now lists, and `test_factory.py` stays drifted until 338 lands
      - OPTION: keep R3 — I read `test_factory.py` and edit its docstring; whichever of 338 and 339 lands second rebases over a renamed file
      - WHY: 338 already moves and rewrites that file, so reading it here would be undone or conflict
     M tests/factory_helpers.py
     M tests/test_archive.py
     M tests/test_base_ci.py
     M tests/test_board_browser.py
     M tests/test_factory_depth.py
     M tests/test_factory_seed.py
     M tests/test_findings.py
     M tests/test_records_ledger.py
     M tests/test_retro.py
     M tests/test_train.py
     M tests/test_work_folder.py
    ?? .sdlc/work/339-tests-pruned-1-14/
    .sdlc/work/339-tests-pruned-1-14/plan.md:27:  a blocking decision; on `keep R3` it gets the same reading and a docstring edit.
    .sdlc/work/339-tests-pruned-1-14/plan.md:58:- R3: `checks.md` *The ten are touched* (nine, pending the decision on `test_factory.py`).
    .sdlc/work/339-tests-pruned-1-14/notes.md:136:  hold tests to `tests/test_holding.py`). Spec R3 asks for it: raised as a blocking decision.

### Call 2

Command:
    python3 - <<'EOF'
    def edit(p, a, b):
        s=open(p).read(); assert s.count(a)==1, (p, a[:60]); open(p,'w',newline="\n").write(s.replace(a,b))
    d='.sdlc/work/339-tests-pruned-1-14/'
    s=open(d+'plan.md').read()
    i=s.index('- `tests/test_factory.py`: **not touched**'); j=s.index('- `.sdlc/work/339-tests-pruned-1-14/notes.md` (new)')
    s=s[:i]+'''- `tests/test_factory.py`: **not touched**, by the person's direction (decisions.md R1: left to
      338, which moves its hold tests to `tests/test_holding.py`), followed over spec R3 by their
      answer to D1.
    '''+s[j:]
    s=s.replace("(nine, pending the decision on `test_factory.py`)","(nine: `test_factory.py` left to 338, D1)")
    open(d+'plan.md','w',newline="\n").write(s)
    edit(d+'notes.md',"Spec R3 asks for it: raised as a blocking decision.","Spec R3 asks for it; the\n  person's answer to D1 follows R1 over R3.")
    edit(d+'checks.md',"Nine, while the\nperson's direction leaves `tests/test_factory.py` to 338 (decisions.md).","Nine: the\nperson's direction leaves `tests/test_factory.py` to 338, followed over R3 (decisions.md D1).")
    EOF
    grep -n "test_factory.py" .sdlc/work/339-tests-pruned-1-14/{plan,notes,checks}.md | head
Exit: 0
Output:
    .sdlc/work/339-tests-pruned-1-14/plan.md:25:- `tests/test_factory.py`: **not touched**, by the person's direction (decisions.md R1: left to
    .sdlc/work/339-tests-pruned-1-14/plan.md:58:- R3: `checks.md` *The ten are touched* (nine: `test_factory.py` left to 338, D1).
    .sdlc/work/339-tests-pruned-1-14/checks.md:44:person's direction leaves `tests/test_factory.py` to 338, followed over R3 (decisions.md D1). Only a revert of a file's
    .sdlc/work/339-tests-pruned-1-14/checks.md:66:base=$(git merge-base HEAD main) && pruned=$(sed -n '/^## Pruned/,/^## For later/p' .sdlc/work/339-tests-pruned-1-14/notes.md) && for n in $(git diff -U0 "$base" -- tests/test_findings.py tests/
    .sdlc/work/339-tests-pruned-1-14/checks.md:84:base=$(git merge-base HEAD main) && test -z "$(git diff --name-only --diff-filter=DR "$base" -- tests)" && for f in tests/test_findings.py tests/test_factory_seed.py tests/test_factory_depth.py
    .sdlc/work/339-tests-pruned-1-14/notes.md:133:### tests/test_factory.py

### Call 3

Command:
    python3 -c "
    import re
    t=open('.sdlc/work/339-tests-pruned-1-14/checks.md').read()
    for i,(n,b) in enumerate(re.findall(r'^## (.+?)\n.*?\`\`\`sh\n(.*?)\`\`\`', t, re.S|re.M),1):
        assert open(f'/tmp/339-checks/{i}.sh').read()==b, n
    print('blocks unchanged')
    " && sh /tmp/339-checks/3.sh && sh /tmp/339-checks/4.sh && sh /tmp/339-checks/5.sh
Exit: 0
Output:
    blocks unchanged

