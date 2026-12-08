# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 51fcd60c-5bfe-491d-9707-b7f9e7d9a9fc
Task: land-review

### Call 1

Command:
    ls .sdlc/work/316-accept-stops-counted-right .sdlc/work/316-accept-stops-counted-right/build .sdlc/work/316-accept-stops-counted-right/reviews/* && git diff --stat a40874172faba701bdbb823ca43e9b0c5f79b005...HEAD
Exit: 0
Output:
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |  16 +
     .../316-accept-stops-counted-right/runs/held.md    |   6 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   4 +
     .../runs/mend-causes                               |   1 +
     .../316-accept-stops-counted-right/runs/mended     |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-security.sessions                |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .../316-accept-stops-counted-right/runs/step.md    |   6 +
     docs/REFERENCE.md                                  |  13 +-
     plugins/factory/scripts/factory.py                 |  27 +-
     plugins/factory/scripts/landing.py                 |  33 +-
     scripts/factory_records.py                         |  14 +-
     tests/test_land.py                                 |  55 ++
     tests/test_modules.py                              |   4 +-
     47 files changed, 2497 insertions(+), 27 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/316-accept-stops-counted-right/.sdlc/work/316-accept-stops-counted-right && cat intent.md plan.md reviews/round-2/behaviour.md; cat build/land-1.gate.md | head -50; cat findings.md decision.md; ls build runs
Exit: 0
Output:
    round-2.files
    round-2.gate.md
    round-2.md

    runs:
    approver.sessions
    arbiter.sessions
    builder.sessions
    costs.jsonl
    held.md
    land-step.md
    land-times.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    step.md

### Call 3

Command:
    git diff a40874172faba701bdbb823ca43e9b0c5f79b005...HEAD -- docs plugins scripts tests && git status --short && git log --oneline a40874172faba701bdbb823ca43e9b0c5f79b005..HEAD
Exit: 0
Output:
         # 308: what a ready change waited on, for close's split of `ready_wait`.
         "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
    +    # 316: the lines of an accept attempt a loop ran unasked, which no stop counts.
    +    "TRAIN_BY", "AUTOPILOT_BY",
     }  # fmt: skip

     # R3: the names the copies had before, in `sdlc.py`, `closing.py` and `board.py`.
    @@ -1284,7 +1286,7 @@ def test_the_ready_wait_records_names_stay_pinned() -> None:
         names and values."""
         records = _load("factory_records_wait_pins", RECORDS_PY)
         factory = _load("factory_wait_pins_theirs", FACTORY_PY)
    -    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY"):
    +    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY", "TRAIN_BY", "AUTOPILOT_BY"):
             assert _shape(getattr(records, name)) == _shape(getattr(factory, name)), name


     M .sdlc/work/316-accept-stops-counted-right/runs/land-step.md
     M .sdlc/work/316-accept-stops-counted-right/runs/land-times.jsonl
     M .sdlc/work/316-accept-stops-counted-right/runs/reviewer-behaviour.sessions
    2aac30ed Only a landing's accept that stopped the person counts as a stop, and a rerun after a refused commit runs unpassed checks

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/316-accept-stops-counted-right && cat .sdlc/work/316-accept-stops-counted-right/runs/land-step.md .sdlc/work/316-accept-stops-counted-right/runs/land-times.jsonl; git log --oneline -6 a40874172faba701bdbb823ca43e9b0c5f79b005
Exit: 0
Output:
    STEP: review
    ROUND: 2
    MOVES: 0
    LIMIT: 3
    SINCE: 2026-12-08T07:59:28Z
    TRAIN: 2 of 4
    {"step": "ship", "round": null, "seconds": 5.0, "since": "2026-12-08T07:31:48Z"}
    {"step": "wait", "round": null, "seconds": 98.0, "since": "2026-12-08T07:31:53Z"}
    {"step": "stack", "round": 1, "seconds": 420.0, "since": "2026-12-08T07:33:31Z"}
    {"step": "gate", "round": 1, "seconds": 334.0, "since": "2026-12-08T07:40:31Z"}
    {"step": "wait", "round": 1, "seconds": 339.0, "since": "2026-12-08T07:46:05Z"}
    {"step": "stack", "round": 2, "seconds": 464.0, "since": "2026-12-08T07:51:44Z"}
    a4087417 Close 322-evidence-false-stops
    db51e3c0 The evidence check stops no change for a command that did run
    0afa6d99 Close 320-ugrep-o-ext
    41fd04d8 The read-only check lets ugrep's `-O EXT` through, and still refuses BSD grep's `-O`
    553c1c14 Close 319-designing-card-spec-step
    55878b83 A card under Designing shows its spec step and how long it has run

### Call 5

Command:
    grep -n "^def _repo\b\|^def _at_build\|^def _staged\|^def _hook\|^def _run\b\|^CHECKS\|^from\|^import\|^factory\b\|^sdlc\b\|^FACTORY" tests/test_land.py; grep -n -A25 "^def take_markers\|^def loop_marker" plugins/factory/scripts/factory.py; grep -n "TRAIN_RUN_ENV =\|^AUTOPILOT_RUN_ENV =" plugins/factory/scripts/*.py; grep -n -A20 "^def spec_running" scripts/factory_records.py; cat tests/conftest.py | head -60
Exit: 0
Output:
        a test's own stand-in replaces this one."""
        if request.node.get_closest_marker("real_memory"):
            monkeypatch.delenv("SDLC_NO_MEMORY_READING", raising=False)
            return
        monkeypatch.setenv("SDLC_NO_MEMORY_READING", "1")
        for script in _scripts_that_read_memory():
            monkeypatch.setattr(script, "memory_pressure", lambda: None)


    # GitHub, as a fake `gh` on PATH that keeps its issues in a JSON file, so the tests that
    # reach the tracker run offline: test_archive.py's, and the adoption test that closes one.
    FAKE_GH = r"""#!/usr/bin/env python3
    import json, os, sys

    path = os.environ["FAKE_GH_STATE"]
    fail = os.environ.get("FAKE_GH_FAIL", "")
    start = int(os.environ.get("FAKE_GH_START", "0"))
    st = json.load(open(path)) if os.path.exists(path) else {"issues": [], "calls": []}
    args = sys.argv[1:]
    st["calls"].append(args)

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
Exit: 4
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ERROR: not found: <path-to-clone>/.claude/worktrees/316-accept-stops-counted-right/tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
    (no match in any of [<Module test_modules.py>])


    no tests ran in 0.04s

### Call 7

Command:
    grep -n "file_or_empty\|_text_or_empty\|315:" tests/test_modules.py scripts/factory_records.py | head; git log --oneline -3; git rev-parse HEAD; S=$(mktemp -d); echo $S
Exit: 0
Output:
    2aac30ed Only a landing's accept that stopped the person counts as a stop, and a rerun after a refused commit runs unpassed checks
    a4087417 Close 322-evidence-false-stops
    db51e3c0 The evidence check stops no change for a command that did run
    2aac30ed202cb62318e1540b8dfdddf02032458d
    <tmp>/tmp.MZXtk5xTva

### Call 8

Command:
    S=<tmp>/tmp.MZXtk5xTva; cat > $S/e2e.py <<'EOF'
    import json, os, subprocess, sys, tempfile
    from pathlib import Path

    wt = Path.cwd()
    sys.path.insert(0, str(wt / "tests"))
    import test_land as t

    script = str(wt / "plugins/factory/scripts/factory.py")
    os.environ.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t",
                      GIT_COMMITTER_EMAIL="t@t", SDLC_NO_MEMORY_READING="1")

    def cli(tree, *args, env=None):
        r = subprocess.run(["uv", "run", "--quiet", "--script", script, *args], cwd=tree,
                           capture_output=True, encoding="utf-8", env={**os.environ, **(env or {})})
        try:
            out = json.loads(r.stdout)
        except ValueError:
            out = {"stdout": r.stdout[-600:], "stderr": r.stderr[-600:]}
        keep = {k: out[k] for k in ("verdict", "state", "refusals", "stdout", "stderr") if k in out}
        print("$ factory.py", *args, env or "", "-> exit", r.returncode, keep)

    root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[1])))
    tree, folder = t._at_build(root, "rechecked")
    cli(tree, "precheck", "001")
    t._staged(folder, "test")
    cli(tree, "accept", "001", env={"SDLC_FACTORY_TRAIN_RUN": "x"})
    cli(tree, "accept", "001", env={"SDLC_FACTORY_AUTOPILOT_RUN": "x"})
    head = t._git(tree, "rev-parse", "HEAD")
    t._hook(root, "hook says no")
    cli(tree, "land", "001", "--by", "person")
    t._hook(root, None)
    (folder / "checks.md").write_text(t.CHECKS.replace("true", "true || false"), encoding="utf-8")
    cli(tree, "land", "001", "--by", "person")
    print("HEAD unchanged:", t._git(tree, "rev-parse", "HEAD") == head)
    cli(tree, "accept", "001")
    cli(tree, "land", "001", "--by", "person")
    print("one new commit:", t._git(tree, "rev-parse", "HEAD~1") == head)
    text = (folder / "build/land-accept.md").read_text(encoding="utf-8")
    print("By lines per attempt:", [[l for l in s.splitlines() if l.startswith("By: ")]
                                    for s in text.split("## Attempt ")[1:]])
    print("accept stops:", t.sdlc.factory_records.landing_accepts(text))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    S=<tmp>/tmp.MZXtk5xTva; PYTHONDONTWRITEBYTECODE=1 uv run --group dev python $S/e2e.py $S
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    $ factory.py precheck 001  -> exit 0 {'verdict': 'PASS'}
    $ factory.py accept 001 {'SDLC_FACTORY_TRAIN_RUN': 'x'} -> exit 0 {'verdict': 'PASS'}
    $ factory.py accept 001 {'SDLC_FACTORY_AUTOPILOT_RUN': 'x'} -> exit 0 {'verdict': 'PASS'}
    $ factory.py land 001 --by person  -> exit 1 {'state': 'refused', 'refusals': ['the commit failed: hook says no']}
    $ factory.py land 001 --by person  -> exit 1 {'state': 'refused', 'refusals': ["its acceptance checks haven't passed on the change as it stands: run factory.py accept 001"]}
    HEAD unchanged: True
    $ factory.py accept 001  -> exit 0 {'verdict': 'PASS'}
    $ factory.py land 001 --by person  -> exit 0 {'state': 'committed', 'refusals': []}
    one new commit: True
    By lines per attempt: [['By: precheck'], ['By: train'], ['By: autopilot'], []]
    accept stops: 1

### Call 10

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_only_a_persons_accept_is_a_stop tests/test_land.py::test_a_persons_rerun_after_a_refused_commit_asks_for_accept tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed tests/test_land.py::test_a_precheck_attempt_is_no_accept_stop tests/test_modules.py::test_the_ready_wait_records_names_stay_pinned
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed in 11.62s

