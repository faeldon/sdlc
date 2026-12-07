# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eb1c81fd-1b4f-4037-8d6a-69f6c774cc33
Task: review

### Call 1

Command:
    ls .sdlc/work/293-park-module-and-child-env .sdlc/work/293-park-module-and-child-env/* && git status --short && git log --oneline -8 && git diff main --stat
Exit: 0
Output:
    ee8f1adb A landing lands the first time: a stale build meets main before its gate, a fix for each change, and checks that survive a rewrap
    cdc9589c Close 290-spurious-stops-by-cause
    e1a81d34 The factory's spurious stops are counted by cause, and the commonest, the behaviour brief's `cat`, goes
     .sdlc/work/inbox.md                  | 101 ++++++---
     AGENTS.md                            |   5 +-
     plugins/factory/README.md            |  28 ++-
     plugins/factory/scripts/factory.py   | 398 ++++++-----------------------------
     plugins/factory/scripts/landing.py   |   6 +-
     plugins/factory/scripts/run_state.py |  16 +-
     tests/test_autopilot.py              |  34 ++-
     tests/test_board.py                  |   8 +-
     tests/test_factory_decisions.py      |   8 +-
     tests/test_factory_gate.py           |  15 +-
     tests/test_factory_park.py           |  36 ++--
     tests/test_factory_seed.py           |  11 +
     tests/test_hand_gate.py              |   2 +-
     tests/test_modules.py                | 193 ++++++++++++++++-
     tests/test_train.py                  |   2 +-
     tests/test_windows.py                |   6 +
     16 files changed, 445 insertions(+), 424 deletions(-)

### Call 2

Command:
    git diff HEAD -- plugins AGENTS.md; cat plugins/factory/scripts/parking.py
Exit: 0
Output:
    +with a deadline from the base branch alone, past which it stops, by the rules
    +`plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    +`ready`'s list; every host command and agent session the factory starts gets its environment
    +from `child_env()`, which leaves out the loops' markers; `STEPS` and the factory README's
     table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
     the commands their claims rest on, which `evidence_problems()` alone judges against the record
     `agent` writes from the session's own stream (`build/*.evidence.md`, vouched), never the reply's
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index a9d86afb..6a82480a 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -256,16 +256,15 @@ spec.
       at a time may use (a shared deployment, a database object) can say so: set `[park] exit` on the
       base branch, and have the check exit with that code, printing any of `SDLC-BUSY-RESOURCE:`,
       `SDLC-BUSY-HOLDER:` and `SDLC-BUSY-UNTIL:` (a UTC time, `YYYY-MM-DDTHH:MM:SSZ`, or whole
    -  minutes). The gate then records no attempt and **parks** the change in `runs/parked.md`: what is
    -  held, by whom, since when, the next retry (the host's `UNTIL`, else `[park] retry` minutes on)
    -  and the deadline, `[park] deadline` minutes after the first busy answer, which no later answer
    ...
    </persisted-output>

### Call 3

Command:
    cat plugins/factory/scripts/parking.py
Exit: 0
Output:
            decision, _ = factory.read_decision(folder)
            # `shipped` with its worktree still open: a landing stopped after its commit, to finish.
            if meta.get("stage") not in ("test", "shipped") or decision is None:
                continue
            ready.append({
                "change": branch, "worktree": str(path), "decision": decision,
                "depends_on": re.findall(r"\d{3,}", meta.get("depends_on", "")),
                "cost": factory.run_cost(folder),
                "paths": set(factory._changed_paths(path, base)) if base else set(),
            })  # fmt: skip
        for r in ready:
            r["overlaps"] = sorted(o["change"] for o in ready if o is not r and r["paths"] & o["paths"])
        order, left = [], sorted(ready, key=lambda r: r["change"])
        while left:
            names = [o["change"] for o in left]
            free = [r for r in left if not _waits(r, names)]
            pick = free[0] if free else left[0]  # a cycle: by id, and the overlaps say why
            order.append(pick)
            left.remove(pick)
        return order

### Call 4

Command:
    git diff HEAD -- plugins/factory/scripts/factory.py | grep '^[+]' ; git diff HEAD -- plugins/factory/scripts/landing.py plugins/factory/scripts/run_state.py
Exit: 0
Output:
    -    (`factory.capped_park()`) and `expired` once `now` reaches it, when it is a problem too."""
    +    (`factory.parking.capped_park()`) and `expired` once `now` reaches it, when it is a problem
    +    too."""
         path = folder / factory.PARKED
         if not path.is_file():
             return None, None, False
         rel = factory.PARKED.as_posix()
         try:
    -        park = factory.read_park(path.read_text(encoding="utf-8"))
    +        park = factory.parking.read_park(path.read_text(encoding="utf-8"))
         except (OSError, UnicodeDecodeError):
             park = None
         if park is None or not factory.vouched(root, folder, path):
             return None, f"{rel} isn't a park record the script wrote: remove it, then rerun", False
         if park["round"] != built or not waiting:
             return None, None, True
    -    park = factory.capped_park(park, cfg)
    +    park = factory.parking.capped_park(park, cfg)
         park["expired"] = now >= factory._stamp_time(park["deadline"])
         return park, park_problem(park) if park["expired"] else None, False

### Call 5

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
    191 passed in 4.70s

### Call 6

Command:
    wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py
Exit: 0
Output:
        9389 plugins/factory/scripts/factory.py
         354 plugins/factory/scripts/parking.py
        9743 total

### Call 7

Command:
    sed -n 1,200p tests/test_factory_park.py; grep -n '@command("gate"\|@command("park"\|@command("ready"\|@command("check"\|@command("verdicts"' -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
        assert out["exit"] == "75" and out["tree"] == "changed: README.md", out
        text = _gate_file(root).read_text(encoding="utf-8")
        assert text.startswith("GATE: FAIL\n") and "Tree: changed: README.md" in text, text
        assert not _parked(root).exists(), "a run that changed the tree parks nothing"


    def test_a_repark_keeps_its_deadline(tmp_path, capsys, monkeypatch) -> None:
        """R4: a second busy attempt keeps SINCE and DEADLINE, counts the attempt, and an UNTIL past
        the deadline is cut to it; an UNTIL in the past is never less than a minute away."""
        late = _stamp(T0 + timedelta(hours=5))
        root = _busy_change(tmp_path, BUSY.replace("; exit", f"; echo SDLC-BUSY-UNTIL: {late}; exit"))
        _at(monkeypatch, T0)
        _gate(root, capsys)
        first = factory.parking.read_park(_parked(root).read_text(encoding="utf-8"))
        assert first["retry"] == first["deadline"] == _stamp(T0 + timedelta(minutes=60))
        _at(monkeypatch, T0 + timedelta(minutes=20))
        _gate(root, capsys)
        second = factory.parking.read_park(_parked(root).read_text(encoding="utf-8"))
        assert (second["since"], second["deadline"]) == (first["since"], first["deadline"])
        assert second["attempts"] == 2 and second["retry"] == second["deadline"]

### Call 8

Command:
    grep -n 'def _change\b\|def _gate_config\|def _on_main\|def _build_report\|def _decision\|def _run\b\|^NAME' -A22 tests/factory_helpers.py | head -150
Exit: 0
Output:
    246-    _git(root, "checkout", "-q", "main")
    247-    (root / ".sdlc").mkdir(exist_ok=True)
    248-    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    249-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    250-    _git(root, "add", ".sdlc/config.toml")
    251-    _git(root, "commit", "-q", "-m", "gate")
    252-    _git(root, "checkout", "-q", NAME)
    253-
    254-
    255-def _gate(root, capsys) -> tuple[int, dict]:
    256-    return _run(capsys, factory.cmd_gate, root, "008")
    257-
    258-
    259-def _fixed(root: Path, n: int = 1) -> None:
    260-    """What a fix does to the round's report and snapshot: added to, so the build is a new one."""
    261-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    262-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    263-
    264-
    265-# ---------------------------------------------------------------- the step record (088)

### Call 9

Command:
    mkdir -p /tmp/beh293-r1/base && git archive main plugins | tar -x -C /tmp/beh293-r1/base && cat > /tmp/beh293-r1/e2e.py <<'EOF'
    import os, re, shutil, subprocess, sys, tempfile
    from pathlib import Path

    WT = Path(sys.argv[1])
    sys.path.insert(0, str(WT / "tests"))
    from factory_helpers import NAME, _build_report, _change, _gate_config, _git, _on_main

    CHECK = (
        'echo "marker=${SDLC_AUTOPILOT_RUN-unset} cpus=${SDLC_CPUS:+set}" >&2; '
        'printf "SDLC-BUSY-RESOURCE: staging db\\nSDLC-BUSY-HOLDER: 219-other\\nSDLC-BUSY-UNTIL: soon\\n"; exit 75'
    )
    results = {}
    for label, plug in (("base", Path("/tmp/beh293-r1/base")), ("new", WT)):
        tmp = Path(tempfile.mkdtemp(dir="/tmp/beh293-r1"))
        root = _change(tmp)
        _gate_config(root, CHECK)
        _on_main(root, "[park]\nexit = 75\ndeadline = 1\nretry = 1\n")
        _build_report(root, 1)
        script = plug / "plugins/factory/scripts/factory.py"
        out = []

        def run(*args):
            p = subprocess.run(["uv", "run", "--quiet", "--script", str(script), *args], cwd=root,
                               capture_output=True, text=True, encoding="utf-8", timeout=200)
            text = f"$ {' '.join(args)} -> {p.returncode}\n{p.stdout}{p.stderr}"
            text = text.replace(str(tmp.resolve()), "<tmp>").replace(str(tmp), "<tmp>")
            out.append(re.sub(r"\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?Z", "<time>", text))

        run("check", "008")
        run("gate", "008")
        parked = root / ".sdlc/work" / NAME / "runs/parked.md"
        out.append(re.sub(r"\d{4}-\d\d-\d\dT[\d:]+Z", "<time>", parked.read_text()))
        run("park", "008", "--clear")
        run("park", "008", "--wait")
        run("ready")
        intent = root / ".sdlc/work" / NAME / "intent.md"
        intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
        (intent.parent / "decision.md").write_text("DECISION: READY\n\nFine.\n")
        run("ready")
        results[label] = "\n".join(out)

    print(results["new"])
    import difflib
    diff = list(difflib.unified_diff(results["base"].splitlines(), results["new"].splitlines(), "base", "new", lineterm=""))
    print("=== DIFF base/new ===")
    print("\n".join(diff) or "(identical)")
    EOF
    uv run --group dev python -B /tmp/beh293-r1/e2e.py <path-to-clone>/.claude/worktrees/293-park-module-and-child-env
Exit: 0
Output:
              "cache_read": 0
            }
          },
          "overlaps": []
        }
      ]
    }

    === DIFF base/new ===
    --- base
    +++ new
    @@ -72,7 +72,7 @@
       "change": "008-reopen-drafts",
       "rounds": [],
       "decision": null,
    -  "head": "6876311",
    +  "head": "f5cef54",
       "head_moved": false,
       "problems": [
         "parked past its deadline <time>: staging db is still held by 219-other after 1 attempts"

### Call 10

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_check_sees_no_marker tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.05s

### Call 11

Command:
    git diff HEAD -U1 -- tests/test_autopilot.py tests/test_board.py tests/test_factory_decisions.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_factory_seed.py tests/test_hand_gate.py tests/test_train.py tests/test_windows.py tests/test_modules.py; git status --short; git log --oneline HEAD..main
Exit: 0
Output:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_factory_gate.py
     M tests/test_factory_park.py
     M tests/test_factory_seed.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/293-park-module-and-child-env/
    ?? plugins/factory/scripts/parking.py
    dc525a39 File 2026-12-07-22
    573a5a6c Retire 2026-10-27-10, 2026-11-19-78, 2026-11-20-60, 2026-11-21-25, 2026-11-22-18, 2026-11-22-20, 2026-12-04-38, 2026-12-07-20
    a9f99180 File 2026-12-07-21

## Run 2

Session: 2d02d37a-0248-46fb-9217-1df3aacc5f1d
Task: mend

### Call 1

Command:
    ls .sdlc/work/293-park-module-and-child-env .sdlc/work/293-park-module-and-child-env/build .sdlc/work/293-park-module-and-child-env/reviews/round-1 /tmp/beh293-r1; git status --short; git log --oneline -3; git merge-base HEAD main
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_factory_gate.py
     M tests/test_factory_park.py
     M tests/test_factory_seed.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/293-park-module-and-child-env/
    ?? plugins/factory/scripts/parking.py
    d38f0b37 Close 292-evidence-module
    0825e0ba The factory's evidence check has a module of its own
    685f11b1 Close 291-hold-until-dependencies-land
    d38f0b37043d44ed0e0908047e90e7606208cef6

### Call 2

Command:
    git ls-tree -r d38f0b37 -- plugins/factory/scripts | awk '{print $3, $4}'; for f in /tmp/beh293-r1/base/plugins/factory/scripts/*.py; do echo "$(git hash-object "$f") $(basename "$f")"; done
Exit: 0
Output:
    85d2d69288c153663f014c4c32390e12b7c8e134 plugins/factory/scripts/autopilot.py
    22baa386b17b5ddc843ec0ff4278460c7f327dea plugins/factory/scripts/evidence.py
    c6d988956675271c36d2a15db2d957ff7dfe504e plugins/factory/scripts/factory.py
    e6df961abad4feb8b9c03917eaad11eccf6c0c80 plugins/factory/scripts/landing.py
    69026a86fb115a933dd7594e3408773675238c58 plugins/factory/scripts/run_state.py
    85d2d69288c153663f014c4c32390e12b7c8e134 autopilot.py
    22baa386b17b5ddc843ec0ff4278460c7f327dea evidence.py
    c6d988956675271c36d2a15db2d957ff7dfe504e factory.py
    e6df961abad4feb8b9c03917eaad11eccf6c0c80 landing.py
    69026a86fb115a933dd7594e3408773675238c58 run_state.py

### Call 3

Command:
    uv run --group dev python -B /tmp/beh293-r1/e2e.py "$PWD"
Exit: 0
Output:
              "cache_read": 0
            }
          },
          "overlaps": []
        }
      ]
    }

    === DIFF base/new ===
    --- base
    +++ new
    @@ -72,7 +72,7 @@
       "change": "008-reopen-drafts",
       "rounds": [],
       "decision": null,
    -  "head": "cf33cf2",
    +  "head": "883e8bf",
       "head_moved": false,
       "problems": [
         "parked past its deadline <time>: staging db is still held by 219-other after 1 attempts"

### Call 4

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
    191 passed in 10.00s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_check_sees_no_marker tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.44s

### Call 6

Command:
    wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py
Exit: 0
Output:
        9389 plugins/factory/scripts/factory.py
         354 plugins/factory/scripts/parking.py
        9743 total

### Call 7

Command:
    git diff d38f0b37 -- tests/ | grep -E '^[-+][[:space:]]*(def test_|@pytest\.mark)'
Exit: 0
Output:
    -def test_take_markers_moves_both_markers_out_of_the_env(tmp_path, monkeypatch, given) -> None:
    +def test_take_markers_moves_both_markers_out_of_the_env(monkeypatch, given) -> None:
    +@pytest.mark.portable
    +def test_child_env_drops_the_markers_and_sets_the_share(monkeypatch) -> None:
    +def test_check_sees_no_marker(tmp_path, monkeypatch) -> None:
    +def test_setup_sees_no_marker_and_no_share(tmp_path, monkeypatch) -> None:
    +def test_the_park_and_readiness_live_in_parking() -> None:
    +def test_parking_defines_no_constant() -> None:
    +def test_park_and_ready_stay_factory_commands() -> None:
    +def test_the_parking_docstring_holds_the_rules() -> None:
    +def test_the_docs_point_to_the_parking_module() -> None:
    +def test_every_host_command_gets_child_env() -> None:
    +def test_one_env_builder() -> None:
    +def test_the_park_records_names_stay_pinned() -> None:
    +def test_every_factory_module_is_a_windows_script() -> None:

### Call 8

Command:
    git rev-parse d38f0b37:plugins/factory/scripts/factory.py d38f0b37:plugins/factory/scripts/landing.py d38f0b37:plugins/factory/scripts/run_state.py d38f0b37:plugins/factory/scripts/autopilot.py d38f0b37:plugins/factory/scripts/evidence.py
Exit: 0
Output:
    c6d988956675271c36d2a15db2d957ff7dfe504e
    e6df961abad4feb8b9c03917eaad11eccf6c0c80
    69026a86fb115a933dd7594e3408773675238c58
    85d2d69288c153663f014c4c32390e12b7c8e134
    22baa386b17b5ddc843ec0ff4278460c7f327dea

### Call 9

Command:
    git hash-object /tmp/beh293-r1/base/plugins/factory/scripts/factory.py /tmp/beh293-r1/base/plugins/factory/scripts/landing.py /tmp/beh293-r1/base/plugins/factory/scripts/run_state.py /tmp/beh293-r1/base/plugins/factory/scripts/autopilot.py /tmp/beh293-r1/base/plugins/factory/scripts/evidence.py
Exit: 0
Output:
    c6d988956675271c36d2a15db2d957ff7dfe504e
    e6df961abad4feb8b9c03917eaad11eccf6c0c80
    69026a86fb115a933dd7594e3408773675238c58
    85d2d69288c153663f014c4c32390e12b7c8e134
    22baa386b17b5ddc843ec0ff4278460c7f327dea

### Call 10

Command:
    git diff d38f0b37 -- tests/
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

### Call 11

Command:
    git diff d38f0b37 --name-only -G'skip|xfail' -- tests/
Exit: 0
Output:
    tests/test_board.py
    tests/test_modules.py

### Call 12

Command:
    git diff d38f0b37 -U0 -G'skip|xfail' -- tests/test_board.py tests/test_modules.py
Exit: 0
Output:
    +            "ATTEMPTS_RE", "NOTE_RE"}  # fmt: skip
    +    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    +
    +
    @@ -995 +1167 @@ def test_both_park_readers_read_a_record_alike(text) -> None:
    -    """222 R16: core's `read_park()` is a copy of `factory.py`'s, reading every record alike."""
    +    """222 R16: core's `read_park()` is a copy of `parking.py`'s, reading every record alike."""
    @@ -998 +1170 @@ def test_both_park_readers_read_a_record_alike(text) -> None:
    -    assert records.read_park(text) == factory.read_park(text)
    +    assert records.read_park(text) == factory.parking.read_park(text)
    @@ -1008 +1180 @@ def test_park_records_read_back_what_the_factory_writes() -> None:
    -    assert records.read_park(factory.park_text(fields, ["n"])) == {**fields, "notes": ["n"]}
    +    assert records.read_park(factory.parking.park_text(fields, ["n"])) == {**fields, "notes": ["n"]}
    @@ -1013 +1185 @@ def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    -    """229: core's `capped_park()` cuts a park's deadline and retry as `factory.py`'s does, given
    +    """229: core's `capped_park()` cuts a park's deadline and retry as `parking.py`'s does, given
    @@ -1024 +1196,2 @@ def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    -            assert ours == factory.capped_park(given, {"park": {"deadline": minutes}}), given
    +            theirs = factory.parking.capped_park(given, {"park": {"deadline": minutes}})
    +            assert ours == theirs, given

