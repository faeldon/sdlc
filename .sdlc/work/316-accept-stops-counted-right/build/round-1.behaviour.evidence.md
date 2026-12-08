# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9f4b1d20-af36-464d-82fd-74bbc9a7a6b4
Task: review

### Call 1

Command:
    cd .sdlc/work/316-accept-stops-counted-right && ls -R . && cat intent.md spec.md checks.md decisions.md build/round-1.gate.md 2>/dev/null; git -C . log --oneline -5; git -C . status --short
Exit: 0
Output:
          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ae1d52d6 Close 313-host-skill-cases
    c97a9847 A host declares its own skills' cases, and ship and the landing run them
    9557a43a Close 310-gate-faster
    d3a7487f The train reads git once per question, and the slow and drifted tests are pruned
    23e893be File 2026-12-08-19
     M ../../../docs/REFERENCE.md
     M ../../../plugins/factory/scripts/factory.py
     M ../../../plugins/factory/scripts/landing.py
     M ../../../scripts/factory_records.py
     M ../../../tests/test_land.py
     M ../../../tests/test_modules.py
    ?? ./

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/316-accept-stops-counted-right && git diff && cat .sdlc/work/316-accept-stops-counted-right/plan.md .sdlc/work/316-accept-stops-counted-right/build/round-1.md
Exit: 0
Output:
    $ uv run --group dev pytest -q tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop tests/test
    $ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_modules.py tests/test_retro.py
    $ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_modules.py
    $ uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py scripts/factory_records.py tests/test_land.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/fact

    The gate's one failure is fixed; the build is otherwise as round 1 left it.

    **Gate fix:** the gate failed on `tests/test_registry.py::test_each_command_sits_beside_its_handler[factory]`. That test requires a command's adapter (`cli_accept`) to be the next function after its handler (`cmd_accept`), and my new helper

    **The change, unchanged from round 1:**
    - **Only a person's `accept` counts as a stop.** `cmd_accept()` writes `By: train` on an attempt the train loop runs and `By: autopilot` on one autopilot runs; a person's run writes no `By:` line. `landing_accepts()` in `scripts/factory_rec
    - **A person's rerun after a refused commit asks for `accept` first.** `_land_readiness()` and `cmd_land()`'s rerun path ask for `accept` on a shipped change whose commit was refused, as at `stage: test`. The refusal wording is one constant
    - **Tests:** `test_a_persons_rerun_after_a_refused_commit_asks_for_accept` and `test_only_a_persons_accept_is_a_stop` in `tests/test_land.py`. Each failed before its fix: the first because `before` came back `[]` instead of `["accept"]`, th

    `plan.md` is unchanged, since the move doesn't change it, and nothing is in `notes.md`.

    ## Evidence

    $ uv run --group dev pytest -q tests/test_registry.py tests/test_land.py::test_only_a_persons_accept_is_a_stop
    $ uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py

### Call 3

Command:
    grep -nE "def (take_markers|loop_marker|loop_env|train_running|autopilot_running|_commit_failed|_before_commit)\b|LOOP_MARKERS|TRAIN_RUN_ENV|AUTOPILOT_RUN_ENV|\"accept\"" plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5311:# The loops' markers this process was started with (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`),
    plugins/factory/scripts/factory.py:5316:LOOP_MARKERS: dict[str, str] = {}
    plugins/factory/scripts/factory.py:5319:def take_markers() -> None:
    plugins/factory/scripts/factory.py:5320:    """Move the loops' markers from `os.environ` into `LOOP_MARKERS`: `main()`'s first step."""
    plugins/factory/scripts/factory.py:5321:    for name in (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV):
    plugins/factory/scripts/factory.py:5323:            LOOP_MARKERS[name] = os.environ.pop(name)
    plugins/factory/scripts/factory.py:5326:def loop_marker(name: str) -> str | None:
    plugins/factory/scripts/factory.py:5328:    return LOOP_MARKERS.get(name) or os.environ.get(name)
    plugins/factory/scripts/factory.py:5331:def loop_env() -> dict[str, str]:
    plugins/factory/scripts/factory.py:5334:    return {**os.environ, **LOOP_MARKERS}
    plugins/factory/scripts/factory.py:5337:def autopilot_running(root: Path) -> bool:
    plugins/factory/scripts/factory.py:5341:    said, where = loop_marker(AUTOPILOT_RUN_ENV), _slot_dir(root)
    plugins/factory/scripts/factory.py:5604:    This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
    plugins/factory/scripts/factory.py:5609:    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV)
    plugins/factory/scripts/factory.py:8479:def _commit_failed(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/factory.py:8514:    if loop_marker(landing.TRAIN_RUN_ENV):
    plugins/factory/scripts/factory.py:8516:    if loop_marker(AUTOPILOT_RUN_ENV):
    plugins/factory/scripts/factory.py:8547:    "accept",
    plugins/factory/scripts/factory.py:8562:    code, found, said = _sdlc(["accept", folder.name], root)
    plugins/factory/scripts/factory.py:8626:def _before_commit(folder: Path) -> bool:

### Call 4

Command:
    sed -n 8479,8505p plugins/factory/scripts/factory.py; grep -nE -A22 "^def (_repo|_at_build|_staged|_hook|_run)\(" tests/test_land.py; sed -n 1,60p tests/test_land.py
Exit: 0
Output:
    needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    # A landing fix's builder report that the fix was already made, with its evidence and no edit:
    # the answer line alone, and the whole report (`test_train.py`'s copy is its own change's).
    ALREADY_MADE = "FIX: ALREADY MADE"
    MADE_REPORT = (
        f"{ALREADY_MADE}\n\nREADME.md already says it.\n\n"
        "## Evidence\n$ grep -c one README.md\n1\nexit: 0\n"
    )


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
        )
        return out.stdout.strip()


    def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
        code = fn(*args, **kwargs)
        return code, json.loads(capsys.readouterr().out)

### Call 5

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py train --help; uv run --quiet --script plugins/factory/scripts/factory.py land --help; uv run --quiet --script scripts/sdlc.py retro --help; grep -n "accept_stops" scripts/retro.py; grep -nE '"--run"|train.*--begin' tests/test_train.py | head -20; mktemp -d
Exit: 0
Output:
      --close               close it, from the main checkout
    usage: sdlc.py retro [-h] [--metrics] [--report] [--insights]

    options:
      -h, --help  show this help message and exit
      --metrics   each change's measured numbers too, from its Close commit's
                  trailers
      --report    the report retro-commit would write, as Markdown
      --insights  each synthesis question with its pillar's figures, as JSON; runs
                  no host command
    1318:            "accept_stops": {
    2266:        f"- Accept stops: {land['accept_stops']['total']} "
    2267:        f"({_num(land['accept_stops']['per_change'])} per change), in "
    2268:        f"{land['accept_stops']['changes']} of {n}.",
    550:    """R19: the train's state lives in the git common dir, never in a tree; a second `--begin`
    683:    """308 R4: `train --begin` appends its `began` to the train log in the git common dir, and
    3021:        [sys.executable, str(SCRIPT), "train", "--run"],
    3074:        [sys.executable, str(SCRIPT), "train", "--run"],
    4057:    shipped) and a train over it under way, its state written as `train --begin` writes it: git
    <tmp>/tmp.1T1Sc3wi30

### Call 6

Command:
    cat > <tmp>/tmp.1T1Sc3wi30/e2e.py <<'EOF'
    import contextlib, io, json, os, subprocess, sys, tempfile
    from pathlib import Path

    wt = Path.cwd()
    sys.path.insert(0, str(wt / "tests"))
    import test_land as t

    F = wt / "plugins/factory/scripts/factory.py"
    S = wt / "scripts/sdlc.py"


    def cli(script, cwd, *args, env=None):
        e = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
        e.update(env or {})
        r = subprocess.run(["uv", "run", "--quiet", "--script", str(script), *args], cwd=cwd,
                           capture_output=True, encoding="utf-8", env=e, timeout=300)
        try:
            return r.returncode, json.loads(r.stdout)
        except ValueError:
            return r.returncode, r.stdout + r.stderr


    def host():
        root = t._repo(Path(tempfile.mkdtemp(dir=Path(__file__).parent)))
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc/config.toml").write_text('[commands]\ncheck = "true"\n')
        t._git(root, "add", "-A")
        t._git(root, "commit", "-q", "-m", "config")
        return root


    def built(root, slug):
        with contextlib.redirect_stdout(io.StringIO()):
            tree, folder = t._at_build(root, slug)
        c, o = cli(F, tree, "precheck", "001")
        print(" precheck", c, o.get("verdict") if isinstance(o, dict) else o)
        t._staged(folder, "test")
        return tree, folder


    def land(tree):
        c, o = cli(F, tree, "land", "001", "--by", "person")
        print(" land --by person ->", c, o.get("state"), o.get("refusals"), "HEAD", t._git(tree, "log", "-1", "--format=%s")[:60])


    def bys(folder):
        secs = (folder / "build/land-accept.md").read_text().split("## Attempt ")[1:]
        return [[l for l in s.splitlines() if l.startswith("By: ")] for s in secs]


    for edit in ("none", "checks", "code", "failing"):
        print(f"== refused commit, then edit: {edit}")
        root = host()
        tree, folder = built(root, "rerun")
        t._hook(root, "hook says no")
        land(tree)
        t._hook(root, None)
        if edit == "checks":
            (folder / "checks.md").write_text(t.CHECKS.replace("true", "true || false"))
        if edit == "code":
            (tree / "README.md").write_text("edited since\ntwo\nthree\n")
        if edit == "failing":
            (folder / "checks.md").write_text(t.CHECKS.replace("true", "false"))
        c, o = cli(F, tree, "land-check", "001")
        print(" land-check before:", c, json.dumps(o)[:0], [x.get("before") for x in o.get("changes", [])] if isinstance(o, dict) else o)
        land(tree)
        if edit != "none":
            c, o = cli(F, tree, "accept", "001")
            print(" accept", c, o.get("verdict") if isinstance(o, dict) else o, bys(folder))
            land(tree)

    print("== train --run takes accept itself; then the retrospective's count")
    root = host()
    tree, folder = built(root, "trained")
    c, o = cli(F, tree, "accept", "001")
    print(" person accept", c, o.get("verdict"))
    c, o = cli(F, root, "train", "--begin", "001", "--by", "person")
    print(" begin", c, o if c else "ok")
    c, o = cli(F, root, "train", "--run")
    print(" run", c, json.dumps(o)[:900])
    rec = subprocess.run(["git", "-C", str(root), "log", "--all", "-p", "--format=== %s", "--", "*land-accept.md"], capture_output=True, encoding="utf-8").stdout
    print(" By lines in history:", [l for l in rec.splitlines() if l.startswith(("+By: ", "+## Attempt", "+Verdict", "+Held"))])
    if tree.exists():
        print(" By per attempt:", bys(folder))
    c, o = cli(F, tree if tree.exists() else root, "accept", "001", env={"SDLC_FACTORY_AUTOPILOT_RUN": "x"})
    print(" autopilot-marked accept", c, bys(folder) if tree.exists() else o)
    c, o = cli(S, root, "retro", "--report")
    print(" retro", c, [l for l in str(o).splitlines() if "Accept stops" in l])
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.1T1Sc3wi30/e2e.py
Exit: 0
Output:
     land --by person -> 1 refused ['the commit failed: hook says no'] HEAD config
     land-check before: 0  []
     land --by person -> 1 refused ["its acceptance checks haven't passed on the change as it stands: run factory.py accept 001"] HEAD config
     accept 0 PASS [['By: precheck'], []]
     land --by person -> 0 committed [] HEAD rerun
    == refused commit, then edit: failing
     precheck 0 PASS
     land --by person -> 1 refused ['the commit failed: hook says no'] HEAD config
     land-check before: 0  []
     land --by person -> 1 refused ["its acceptance checks haven't passed on the change as it stands: run factory.py accept 001"] HEAD config
     accept 1 FAIL [['By: precheck'], []]
     land --by person -> 1 refused ["its acceptance checks haven't passed on the change as it stands: run factory.py accept 001"] HEAD config
    == train --run takes accept itself; then the retrospective's count
     precheck 0 PASS
     person accept 0 PASS
     begin 0 ok
     run 0 {"landed": ["001-trained"], "live": [], "moves": 0, "register_moves": 0, "gates": 1, "ungated": null, "ejected": [], "undos": [], "released": [], "done": true}
     By lines in history: ['+## Attempt 1', '+Verdict: PASS', '+By: precheck', '+## Attempt 2', '+Verdict: PASS']
     autopilot-marked accept 1 {'refusals': ["run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"]}
     retro 0 ['- Accept stops: 1 (1 per change), in 1 of 1.']

### Call 7

Command:
    cat > <tmp>/tmp.1T1Sc3wi30/train.py <<'EOF'
    import contextlib, io, json, subprocess, sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).parent))
    sys.dont_write_bytecode = True
    src = (Path(__file__).parent / "e2e.py").read_text().split('for edit in ("none"')[0]
    exec(src)

    print("== land-check after a refused commit and an edit")
    root = host()
    tree, folder = built(root, "shown")
    t._hook(root, "hook says no")
    land(tree)
    t._hook(root, None)
    (folder / "checks.md").write_text(t.CHECKS.replace("true", "true || false"))
    c, o = cli(F, root, "land-check", "001")
    print(" land-check", c, json.dumps(o)[:1500])

    print("== a train of two: the loop reruns the stacked change's checks")
    root = host()
    trees = []
    for num, slug in (("001", "first"), ("002", "second")):
        with contextlib.redirect_stdout(io.StringIO()):
            tree, folder = t._at_build(root, slug)
        if num == "002":
            (tree / "README.md").write_text("one\ntwo\nsecond's three\n")
        c, o = cli(F, tree, "precheck", num)
        print(" precheck", num, c, o.get("verdict"))
        t._staged(folder, "test")
        trees.append((tree, folder))
    c, o = cli(F, root, "train", "--begin", "001", "002", "--by", "person")
    print(" begin", c, o if c else "ok")
    c, o = cli(F, root, "train", "--run")
    print(" run", c, json.dumps(o)[:900])
    rec = subprocess.run(["git", "-C", str(root), "log", "--all", "-p", "--format=== %s", "--", "*002-second/build/land-accept.md"], capture_output=True, encoding="utf-8").stdout
    print(" 002 record:", [l for l in rec.splitlines() if l.startswith(("== ", "+By: ", "+## Attempt", "+Verdict", "+Held"))])
    if trees[1][1].exists():
        print(" 002 By per attempt:", bys(trees[1][1]))
    c, o = cli(S, root, "retro", "--report")
    print(" retro", c, [l for l in str(o).splitlines() if "Accept stops" in l])
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.1T1Sc3wi30/train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    == land-check after a refused commit and an edit
     precheck 0 PASS
     land --by person -> 1 refused ['the commit failed: hook says no'] HEAD config
     land-check 0 {"batch": [{"change": "001-shown", "worktree": "<tmp>/tmp.1T1Sc3wi30/tmp3bmc_pyf/host/.claude/worktrees/001-shown", "decision": "READY", "impact": "minor", "signals": ["accept
    == a train of two: the loop reruns the stacked change's checks
     precheck 001 0 PASS
     precheck 002 0 PASS
     begin 0 ok
     run 1 {"landed": [], "live": ["001-first", "002-second"], "moves": 0, "register_moves": 0, "gates": 1, "ungated": null, "ejected": [], "undos": [], "released": [], "stopped": {"next": "review", "change": "002-second", "cause": null, "reaso
     002 record: ['== second', '+## Attempt 1', '+Verdict: PASS', '+By: precheck']
     002 By per attempt: [['By: precheck'], ['By: train']]
     retro 0 []

### Call 8

Command:
    cat > <tmp>/tmp.1T1Sc3wi30/auto.py <<'EOF'
    import sys
    from pathlib import Path

    sys.dont_write_bytecode = True
    src = (Path(__file__).parent / "e2e.py").read_text().split('for edit in ("none"')[0]
    exec(src)

    root = host()
    tree, folder = built(root, "marked")
    for env in ({"SDLC_FACTORY_AUTOPILOT_RUN": "x"}, {"SDLC_FACTORY_TRAIN_RUN": "x"}, {}):
        c, o = cli(F, tree, "accept", "001", env=env)
        print(" accept", env, c, o.get("verdict"))
    print(" By per attempt:", bys(folder))
    records = t.sdlc.factory_records
    print(" stops counted:", records.landing_accepts((folder / "build/land-accept.md").read_text()))
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.1T1Sc3wi30/auto.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
     precheck 0 PASS
     accept {'SDLC_FACTORY_AUTOPILOT_RUN': 'x'} 0 PASS
     accept {'SDLC_FACTORY_TRAIN_RUN': 'x'} 0 PASS
     accept {} 0 PASS
     By per attempt: [['By: precheck'], ['By: autopilot'], ['By: train'], []]
     stops counted: 1

### Call 9

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.1T1Sc3wi30/e2e.py
Exit: 0
Output:
     land --by person -> 1 refused ['the commit failed: hook says no'] HEAD config
     land-check before: 0  []
     land --by person -> 1 refused ["its acceptance checks haven't passed on the change as it stands: run factory.py accept 001"] HEAD config
     accept 0 PASS [['By: precheck'], []]
     land --by person -> 0 committed [] HEAD rerun
    == refused commit, then edit: failing
     precheck 0 PASS
     land --by person -> 1 refused ['the commit failed: hook says no'] HEAD config
     land-check before: 0  []
     land --by person -> 1 refused ["its acceptance checks haven't passed on the change as it stands: run factory.py accept 001"] HEAD config
     accept 1 FAIL [['By: precheck'], []]
     land --by person -> 1 refused ["its acceptance checks haven't passed on the change as it stands: run factory.py accept 001"] HEAD config
    == train --run takes accept itself; then the retrospective's count
     precheck 0 PASS
     person accept 0 PASS
     begin 0 ok
     run 0 {"landed": ["001-trained"], "live": [], "moves": 0, "register_moves": 0, "gates": 1, "ungated": null, "ejected": [], "undos": [], "released": [], "done": true}
     By lines in history: ['+## Attempt 1', '+Verdict: PASS', '+By: precheck', '+## Attempt 2', '+Verdict: PASS']
     autopilot-marked accept 1 {'refusals': ["run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"]}
     retro 0 ['- Accept stops: 1 (1 per change), in 1 of 1.']

### Call 10

Command:
    mkdir -p <tmp>/tmp.1T1Sc3wi30/bin && printf '#!/bin/sh\necho "stub claude: no model session in this check" >&2\nexit 1\n' > <tmp>/tmp.1T1Sc3wi30/bin/claude && chmod +x <tmp>/tmp.1T1Sc3wi30/bin/claude
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    PATH=<tmp>/tmp.1T1Sc3wi30/bin:$PATH PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.1T1Sc3wi30/train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    == land-check after a refused commit and an edit
     precheck 0 PASS
     land --by person -> 1 refused ['the commit failed: hook says no'] HEAD config
     land-check 0 {"batch": [{"change": "001-shown", "worktree": "<tmp>/tmp.1T1Sc3wi30/tmpvyp_6j1n/host/.claude/worktrees/001-shown", "decision": "READY", "impact": "minor", "signals": ["accept
    == a train of two: the loop reruns the stacked change's checks
     precheck 001 0 PASS
     precheck 002 0 PASS
     begin 0 ok
     run 1 {"landed": [], "live": ["001-first", "002-second"], "moves": 0, "register_moves": 0, "gates": 1, "ungated": null, "ejected": [], "undos": [], "released": [], "stopped": {"next": "review", "change": "002-second", "cause": null, "reaso
     002 record: ['== second', '+## Attempt 1', '+Verdict: PASS', '+By: precheck']
     002 By per attempt: [['By: precheck'], ['By: train']]
     retro 0 []

### Call 12

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.1T1Sc3wi30/auto.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
     precheck 0 PASS
     accept {'SDLC_FACTORY_AUTOPILOT_RUN': 'x'} 0 PASS
     accept {'SDLC_FACTORY_TRAIN_RUN': 'x'} 0 PASS
     accept {} 0 PASS
     By per attempt: [['By: precheck'], ['By: autopilot'], ['By: train'], []]
     stops counted: 1

### Call 13

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 5.18s

