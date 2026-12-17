# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3cc6f240-8e7b-4846-9ff5-c1288d547337
Task: build

### Call 1

Command:
    ls .sdlc/work/418-*/ && cat .sdlc/work/418-*/intent.md .sdlc/work/418-*/spec.md .sdlc/work/418-*/plan.md; ls .sdlc/work/418-*/*; git status --short; git log --oneline -3
Exit: 0
Output:
    intent.md
    runs
    (eval):1: no matches found: .sdlc/work/418-*/spec.md
    .sdlc/work/418-landing-fix-to-own-records-is-a-fix/intent.md

    .sdlc/work/418-landing-fix-to-own-records-is-a-fix/runs:
    builder.sessions
    machine-waits.jsonl
    ?? .sdlc/work/418-landing-fix-to-own-records-is-a-fix/
    83bff17a File 2026-12-17-8
    e805262d File 2026-12-17-5
    355f91bc File 2026-12-17-4

### Call 2

Command:
    cat .sdlc/work/418-*/intent.md; ls .sdlc/work/418-*/runs; cat .sdlc/work/418-*/runs/builder.sessions
Exit: 0
Output:
    - No other path under `.sdlc/work/` starts counting as a change.
    - Git calls go through `factory._git_call()`, as today.

    ## Open questions

    - None.

    ## Approach

    Give `_tree_changed()` an optional change name. When the diff outside `.sdlc/work/` is empty and a
    name is given, run a second `git diff --quiet` over that change's own three files alone
    (`<work>/<name>/checks.md`, `plan.md`, `intent.md`), in a call of its own, since an exclude
    pathspec wins over a path named beside it. Pass the name from `_train_reading()`'s
    amended-commit check. Add `test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate`
    to `tests/test_train.py`, beside `test_a_train_fix_that_removes_a_check_reaches_the_gate`, as the
    bug describes it.
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl
    3cc6f240-8e7b-4846-9ff5-c1288d547337

### Call 3

Command:
    grep -n "_tree_changed" -r plugins/factory/scripts/ tests/ | head -30
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3025:def _tree_changed(root: Path, a: str, b: str) -> bool:
    plugins/factory/scripts/landing.py:3459:        elif head != mine["stacked"] and _tree_changed(tree, mine["stacked"], head):

### Call 4

Command:
    sed -n 3010,3050p plugins/factory/scripts/landing.py && sed -n 3400,3500p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if not n:
                continue
            verdict = land_verdict(tree, folder, cfg, n)
            if verdict["next"] == "pass":
                continue
            if verdict["next"] == "stop":
                return ejecting(name, "; ".join(verdict["problems"]), "review")
            if verdict["next"] == "accept":
                # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
                cleared = checks_clearance(tree, folder, state["changes"][name])
                shown = {"clear": cleared["clear"], "why": cleared["why"]}
                return done(cleared["step"], name, verdict=verdict, checks=shown)
            return done(verdict["next"], name, verdict=verdict)
        # 5. Closed in order.
        return done("close", train_live(state)[0])


    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
        """As the train turns to change `name`, each committed live change after it records the step
        `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't

### Call 5

Command:
    grep -n "def test_a_train_fix_that_removes_a_check_reaches_the_gate" tests/test_train.py
Exit: 0
Output:
    3930:def test_a_train_fix_that_removes_a_check_reaches_the_gate(tmp_path, capsys, monkeypatch) -> None:

### Call 6

Command:
    sed -n 3880,4020p tests/test_train.py
Exit: 0
Output:
    def _build_repo(
        tmp_path: Path,
        build: str | None = "true",
        when: str | None = None,
        sensitive: list[str] | None = None,
        check: str = "true",
    ) -> Path:
        """A scratch host whose base branch names `check`, and `build` and `build_when` when given,
        and `[review] sensitive` when given."""
        root = _repo(tmp_path, check=check)
        lines = [f"[commands]\ncheck = {json.dumps(check)}\n"]
        if build is not None:
            lines.append(f"build = {json.dumps(build)}\n")
        if when is not None:
            lines.append(f"build_when = {json.dumps(when)}\n")
        if sensitive is not None:
            lines.append(f"\n[review]\nsensitive = {json.dumps(sensitive)}\n")
        (root / ".sdlc" / "config.toml").write_text("".join(lines), encoding="utf-8")
        _git(root, "commit", "-q", "--allow-empty", "-am", "the base's commands")
        return root

### Call 7

Command:
    uv run --group dev pytest tests/test_train.py::test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate -q 2>&1 | tail -30
Exit: 75
Output:
    418-landing-fix-to-own-records-is-a-fix: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 8

Command:
    uv run --group dev pytest tests/test_train.py::test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate -q 2>&1 | tail -30
Exit: 0
Output:
                {
                    f"{one}:builder": {"write": {f".sdlc/work/{one}/checks.md": shorter}},
                    "approver": {"reply": "CHECKS: HARMLESS\n\nA check removed; the rest only tests.\n"},
                },
            )
            code, out, err = _loop(root, capsys)
    >       assert (code, out.get("done")) == (0, True), (out, err)
    E       AssertionError: ({'landed': [], 'live': ['001-aa'], 'moves': 0, 'register_moves': 0, ...}, "train: fix 001-aa
    E         train: gate 001-aa
    E         train: stopped at gate: train named gate for 001-aa twice in a row with nothing changed: the step didn't take
    E         ")
    E       assert (1, None) == (0, True)
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff

    tests/test_train.py:4003: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate
    1 failed in 3.81s

### Call 9

Command:
    grep -n "def work_rel" -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1349:def work_rel(root: Path) -> str:
    1350-    """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
    1351-    kept here because this script never imports that one."""
    1352-    return ".sdlc/work"
    1353-
    1354-
    1355-def max_runs(cfg: dict) -> int:

### Call 10

Command:
    uv run --group dev pytest tests/test_train.py::test_a_train_of_one_whose_fix_edits_only_its_checks_reaches_the_gate tests/test_train.py::test_a_train_fix_that_removes_a_check_reaches_the_gate -q
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 46.12s

### Call 11

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
Exit: 1
Output:
    E501 Line too long (101 > 100)
        --> tests/test_train.py:3990:101
         |
    3988 |     (_folder(tree) / "runs").mkdir()
    3989 |     (_folder(tree) / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    3990 |     code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1"], by="person", fix=["1=R1"])
         |                                                                                                     ^
    3991 |     assert code == 0, out
    3992 |     drive_train(factory, root, capsys, until=lambda o: o.get("next") in ("stack", "fix"))
         |

    Found 1 error.

### Call 12

Command:
    echo $SDLC_CPUS
Exit: 0
Output:
    1

### Call 13

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 14

Command:
    uv run --group dev pytest tests/test_train.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ...................................................s.................... [ 49%]
    ........................................................................ [ 74%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    288 passed, 1 skipped in 578.74s (0:09:38)

