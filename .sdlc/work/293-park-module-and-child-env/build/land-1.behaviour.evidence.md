# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 76d22f2e-db28-4d07-b7bf-15265be7ccf0
Task: land-review

### Call 1

Command:
    ls .sdlc/work/293-park-module-and-child-env .sdlc/work/293-park-module-and-child-env/build .sdlc/work/293-park-module-and-child-env/reviews/* ; git log --oneline -6; git status --short; git diff --stat 61532b4c288517abeedc64a97f641f72483aa822...HEAD
Exit: 0
Output:
     .../runs/spec-writer.sessions                      |    1 +
     .../293-park-module-and-child-env/runs/step.md     |    6 +
     .sdlc/work/293-park-module-and-child-env/spec.md   |  228 +++
     AGENTS.md                                          |    5 +-
     plugins/factory/README.md                          |   28 +-
     plugins/factory/scripts/factory.py                 |  398 +----
     plugins/factory/scripts/landing.py                 |    6 +-
     plugins/factory/scripts/parking.py                 |  354 ++++
     plugins/factory/scripts/run_state.py               |   16 +-
     tests/test_autopilot.py                            |   34 +-
     tests/test_board.py                                |    8 +-
     tests/test_factory_decisions.py                    |    8 +-
     tests/test_factory_gate.py                         |   15 +-
     tests/test_factory_park.py                         |   36 +-
     tests/test_factory_seed.py                         |   11 +
     tests/test_hand_gate.py                            |    2 +-
     tests/test_modules.py                              |  206 ++-
     tests/test_train.py                                |    2 +-
     tests/test_windows.py                              |    6 +
     63 files changed, 4725 insertions(+), 395 deletions(-)

### Call 2

Command:
    git diff 61532b4c288517abeedc64a97f641f72483aa822...HEAD -- plugins AGENTS.md; ls .sdlc/work/293-park-module-and-child-env/decisions.md 2>/dev/null
Exit: 1
Output:
     ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:
    @@ -6152,11 +5916,15 @@ def _claude(
         what went wrong, its figures (`_figures()`), a failed session's included, and the Bash calls
         it ran (`session_calls()`, None with no stream). A session fails on a non-zero exit, no
         `result` event, an error on the last one, or no reply with any text, and then returns no
    -    reply. Text mode in UTF-8 whatever the locale, no shell, nothing read from stdin."""
    +    reply. Text mode in UTF-8 whatever the locale, no shell, nothing read from stdin. Its
    +    environment is `child_env()` with the share of the base branch's `gate_jobs`, so a builder's
    +    own runs leave room for the gates beside it, and `--by autopilot` and a train's in-loop steps
    +    stay the loops' alone, whatever a session runs with its `Bash`."""
         try:
             done = subprocess.run(
                 argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
    -            stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT, env=agent_env(cwd),
    +            stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT,
    +            env=child_env(load_config(cwd)[0]["gate_jobs"]),
             )  # fmt: skip
         except subprocess.TimeoutExpired:
             return 124, [], f"the agent ran past {AGENT_TIMEOUT // 60} minutes", None, None
    @@ -7295,58 +7063,12 @@ def cmd_auto

### Call 3

Command:
    git diff 61532b4c288517abeedc64a97f641f72483aa822...HEAD -- plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/scripts/run_state.py | grep -E '^[+]' 
Exit: 0
Output:
    +
    +
    +parking = _load_parking()
    +
    +
    +++ b/plugins/factory/scripts/landing.py
    +        for r in factory.parking.ready(root)
    +        r
    +        for r in factory.parking.ready(main)
    +        if any(factory.names_change(r["change"], i) for i in idents)
    +++ b/plugins/factory/scripts/run_state.py
    +(`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`), read with
    +`parking.py`'s reader. What a round changed (`reworked()`) and a round only answers wrote
    +(`answer_round()`) are `factory.py`'s, since it reads them too. It decides from the rounds alone,
    +reading no state file but `runs/mended`, the vouched `runs/parked.md`, the vouched
    +`runs/edited.md` (an agent's edit of `decisions.md` or
    +    (`factory.parking.capped_park()`) and `expired` once `now` reaches it, when it is a problem
    +    too."""
    +        park = factory.parking.read_park(path.read_text(encoding="utf-8"))
    +    park = factory.parking.capped_park(park, cfg)

### Call 4

Command:
    grep -nE 'def (_repo|repo|host|busy|_busy|scratch|fixture)|^def |SDLC-BUSY|\[park\]' tests/test_factory_park.py | head -50
Exit: 0
Output:
    187:def test_a_repark_keeps_its_deadline(tmp_path, capsys, monkeypatch) -> None:
    191:    root = _busy_change(tmp_path, BUSY.replace("; exit", f"; echo SDLC-BUSY-UNTIL: {late}; exit"))
    208:def test_an_until_that_wont_parse_is_noted(tmp_path, capsys, monkeypatch) -> None:
    211:    root = _busy_change(tmp_path, BUSY.replace("; exit", "; echo SDLC-BUSY-UNTIL: soon; exit"))
    224:def test_a_run_that_isnt_busy_ends_the_park(tmp_path, capsys, monkeypatch) -> None:
    240:def test_verdicts_parks_then_retries_then_stops(tmp_path, capsys, monkeypatch) -> None:
    256:def test_verdicts_reads_only_files_and_its_clock(tmp_path, capsys, monkeypatch) -> None:
    267:def test_a_forged_park_never_waits(tmp_path, capsys, monkeypatch) -> None:
    269:    record's deadline is capped by the base branch's `[park] deadline`."""
    291:def test_a_stale_park_is_passed_over_and_removed(tmp_path, capsys, monkeypatch) -> None:
    308:def test_a_stop_at_the_deadline_reads_back_as_parked(tmp_path, capsys, monkeypatch) -> None:
    328:def factory_records():
    337:def _assigned_steps(tree: ast.AST) -> set[str]:
    360:def test_every_step_has_a_row_and_a_bound() -> None:
    381:def test_a_gate_slot_wait_ends(tmp_path, monkeypatch) -> None:
    395:def test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1(tmp_path, capfd, monkeypatch) -> None:
    396:    """R12: a gate past `SLOT_WAIT` records no attempt and parks on `gate slot`, with no `[park]`
    414:def test_check_passes_busy_through_and_writes_nothing(tmp_path, capfd) -> None:
    416:    without `[park]`, its output is the command's own, uncaught."""
    423:    assert "SDLC-BUSY-RESOURCE: staging db" in seen.out

### Call 5

Command:
    grep -nE -A30 '^def (_repo|_on_main|_change|_host)\(' tests/test_factory_gate.py | head -120; ls /tmp/beh293-r1 2>/dev/null; mktemp -d /tmp/beh293-land1.XXXXXX
Exit: 0
Output:
    base
    e2e.py
    tmp2mg0qm08
    tmp9z35_kt0
    tmpc7fzr1mj
    tmps92sjmrx
    /tmp/beh293-land1.x0IcrA

### Call 6

Command:
    grep -nE -A32 '^def (_change|_gate_config|_on_main|_build_report|_git)\(|^NAME|^ROOT' tests/factory_helpers.py; grep -nE 'AUTOPILOT_RUN_ENV =|TRAIN_RUN_ENV =' plugins/factory/scripts/*.py
Exit: 0
Output:
    258-
    259-def _fixed(root: Path, n: int = 1) -> None:
    260-    """What a fix does to the round's report and snapshot: added to, so the build is a new one."""
    261-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    262-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    263-
    264-
    265-# ---------------------------------------------------------------- the step record (088)
    266-
    267-
    268-def _step(root: Path) -> Path:
    269-    return root / ".sdlc" / "work" / NAME / factory.STEP
    270-
    271-
    272-def _fields(root: Path) -> dict:
    273-    return factory.read_step(_step(root).read_text(encoding="utf-8"))
    274-
    275-
    plugins/factory/scripts/landing.py:2986:TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"
    plugins/factory/scripts/factory.py:4486:AUTOPILOT_RUN_ENV = "SDLC_FACTORY_AUTOPILOT_RUN"

### Call 7

Command:
    cat > /tmp/beh293-land1.x0IcrA/e2e.py <<'EOF'
    import difflib, json, os, re, subprocess, sys, tempfile
    from pathlib import Path

    wt = Path(sys.argv[1]); scratch = Path(__file__).parent
    sys.path.insert(0, str(wt / "tests"))
    sys.dont_write_bytecode = True
    import factory_helpers as h

    base = scratch / "base"
    base.mkdir(exist_ok=True)
    tar = subprocess.run(["git", "-C", str(wt), "archive", "61532b4c", "plugins", "scripts", "templates", ".claude-plugin"], capture_output=True, check=True)
    subprocess.run(["tar", "-x", "-C", str(base)], input=tar.stdout, check=True)

    CHECK = ('echo "marker=${SDLC_FACTORY_AUTOPILOT_RUN-unset} train=${SDLC_FACTORY_TRAIN_RUN-unset} cpus=${SDLC_CPUS-unset}" >&2; '
             'printf "SDLC-BUSY-RESOURCE: staging db\\nSDLC-BUSY-HOLDER: 219-other\\n"; exit 75')

    def side(label, plugin_root):
        tmp = Path(tempfile.mkdtemp(dir=scratch))
        root = h._change(tmp)
        h._gate_config(root, CHECK)
        h._on_main(root, "[park]\nexit = 75\nretry = 1\ndeadline = 1\n")
        h._build_report(root, 1)
        folder = root / ".sdlc/work" / h.NAME
        env = {k: v for k, v in os.environ.items() if k not in ("VIRTUAL_ENV", "SDLC_CPUS")}
        env.update(SDLC_FACTORY_AUTOPILOT_RUN="x", SDLC_FACTORY_TRAIN_RUN="y")
        out = []
        def run(*args):
            p = subprocess.run(["uv", "run", "--quiet", "--script", str(plugin_root / "plugins/factory/scripts/factory.py"), *args],
                               cwd=root, env=env, capture_output=True, text=True, timeout=200)
            out.append(f"$ {' '.join(args)}\nexit {p.returncode}\n{p.stdout}{p.stderr}")
        def record():
            f = folder / "runs/parked.md"
            out.append("parked.md:\n" + (f.read_text() if f.exists() else "(none)\n"))
        run("ready")
        run("check", "008")
        run("gate", "008"); record()
        run("park", "008", "--clear")
        run("park", "008", "--wait")
        run("gate", "008"); record()
        run("park", "008", "--wait")
        run("park", "008", "--clear"); record()
        intent = folder / "intent.md"
        intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
        (folder / "decision.md").write_text("DECISION: READY\n")
        run("ready")
        run("park", "--help")
        run("ready", "--help")
        text = "".join(out).replace(str(root.resolve()), "<root>").replace(str(root), "<root>")
        text = text.replace(str(plugin_root), "<plugin>")
        text = re.sub(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", "<time>", text)
        (scratch / f"{label}.txt").write_text(text)
        return text

    a = side("base", base)
    b = side("new", wt)
    print(b)
    print("---- diff base -> new ----")
    print("".join(difflib.unified_diff(a.splitlines(True), b.splitlines(True))) or "(identical)")
    EOF
    uv run --group dev python -B /tmp/beh293-land1.x0IcrA/e2e.py "$PWD"
Exit: 0
Output:
    ---
    +++
    @@ -71,7 +71,7 @@
       "change": "008-reopen-drafts",
       "rounds": [],
       "decision": null,
    -  "head": "e4066ef",
    +  "head": "68f2b1c",
       "head_moved": false,
       "problems": [
         "parked past its deadline <time>: staging db is still held by 219-other after 1 attempts"
    @@ -178,7 +178,7 @@
       "change": "008-reopen-drafts",
       "rounds": [],
       "decision": null,
    -  "head": "e4066ef",
    +  "head": "68f2b1c",
       "head_moved": false,
       "problems": [
         "parked past its deadline <time>: staging db is still held by 219-other after 2 attempts"

### Call 8

Command:
    uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_factory_park.py tests/test_windows.py tests/test_autopilot.py -k "parking or park or child_env or env or windows or ready or markers"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 37%]
    ........................................................................ [ 75%]
    ...............................................                          [100%]
    191 passed in 8.57s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_check_sees_no_marker tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.05s

### Call 10

Command:
    wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py; grep -rlE 'cmd_shots|\bshots\(' tests/*.py
Exit: 0
Output:
        9389 plugins/factory/scripts/factory.py
         354 plugins/factory/scripts/parking.py
        9743 total
    tests/test_factory_ui.py

### Call 11

Command:
    git diff 61532b4c288517abeedc64a97f641f72483aa822...HEAD -- tests/
Exit: 0
Output:
    +    assert [r["change"] for r in factory.parking.ready(root)] == [name]
         assert not steps.ran("train", "--begin") and not out["landed"]
         # The landing sees the hold: a signal, so its WAIT never approves itself (`land.auto`).
         code, got, _ = _quiet(factory.landing.cmd_land_check, root, [])
    @@ -1463,7 +1463,7 @@ def test_a_held_change_whose_run_is_not_done_stays_at_build(tmp_path, capsys, mo
         name, mine, folder = _only(root)
         assert mine["place"] == "held" and _stage_of(folder) == "build"
         assert not [a for _, a in steps.ran("stage") if a[2] == "test"]
    -    assert factory.ready(root) == []
    +    assert factory.parking.ready(root) == []


     def test_the_run_s_end_hands_back_a_held_change_it_missed(tmp_path, capsys, monkeypatch) -> None:
    @@ -1602,10 +1602,10 @@ MARKERS = (factory.AUTOPILOT_RUN_ENV, factory.landing.TRAIN_RUN_ENV)

     @pytest.mark.portable
     @pytest.mark.parametrize("given", [True, False], ids=["both-set", "neither-set"])
    -def test_take_markers_moves_both_markers_out_of_the_env(tmp_path, monkeypatch, given) -> None:
    ...
    </persisted-output>

### Call 12

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_ui.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 3.13s

### Call 13

Command:
    uv run --group dev python -B /tmp/beh293-land1.x0IcrA/e2e.py "$PWD"
Exit: 0
Output:
    ---
    +++
    @@ -71,7 +71,7 @@
       "change": "008-reopen-drafts",
       "rounds": [],
       "decision": null,
    -  "head": "7cec7dc",
    +  "head": "54bb807",
       "head_moved": false,
       "problems": [
         "parked past its deadline <time>: staging db is still held by 219-other after 1 attempts"
    @@ -178,7 +178,7 @@
       "change": "008-reopen-drafts",
       "rounds": [],
       "decision": null,
    -  "head": "7cec7dc",
    +  "head": "54bb807",
       "head_moved": false,
       "problems": [
         "parked past its deadline <time>: staging db is still held by 219-other after 2 attempts"

