# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 61973a5c-cd99-4b0c-ba24-2f304846a878
Task: build

### Call 1

Command:
    ls .sdlc/work/408-four-test-gaps && cat .sdlc/work/408-four-test-gaps/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - No plugin script changes.

    ## Open questions

    None.

    ## Approach

    In `tests/test_gate_queue.py`, replace the timed holder with one released when the waiter's
    ticket is read as `slots` (poll the queue with a bounded deadline, as the file's other waits do).
    Beside `start` and `hold`'s tests, add one that sets `[commands] round_check` on the base branch,
    holds a change, and checks the release still reads the same run. In `tests/test_retro.py`, catch
    `CalledProcessError` in `_git` and raise with git's stderr and the command in the message, plus a
    small test of it. Reword the `SHARED_CHILDREN` comment.

    Nits taken in: 2026-12-13-18, 2026-12-08-36, 2026-12-16-16.
    ?? .sdlc/work/408-four-test-gaps/
    e8f1cac0 Retire 2026-12-15-12
    8495e1f7 Retire 2026-12-10-10
    05243c01 Close 404-docs-say-what-the-code-does

### Call 2

Command:
    sed -n 780,900p tests/test_gate_queue.py && grep -n "_holder\|def _wait\|deadline" tests/test_gate_queue.py | head -40
Exit: 0
Output:
            _until(lambda: sdlc.gate_queue(root))
            assert [(q["change"], q["kind"], q["weight"]) for q in sdlc.gate_queue(root)] == [
                ("010-build", "agent", 1)
            ]
            for fd in fds:
                factory._unlock(fd)
            thread.join(30)
            assert done == ["held"] and sdlc.gate_queue(root) == []
        finally:
            for fd in fds:
    226:def _holder(root: Path, tmp_path: Path, seconds: float = 120.0) -> subprocess.Popen:
    236:def _waiter(root: Path, change: str, level: str, dependents: int = 0) -> subprocess.Popen:
    263:    holder = _holder(root, tmp_path)
    280:    holder = _holder(root, tmp_path)
    313:    holder = _holder(root, tmp_path)
    327:    holder = _holder(root, tmp_path)
    432:    holder = _holder(root, tmp_path, seconds=1.5)
    567:    holder = _holder(root, tmp_path)
    781:    holder = _holder(root, tmp_path) if cause == "slots" else None
    849:    holder = _holder(root, tmp_path, seconds=1.0)

### Call 3

Command:
    sed -n 40,90p tests/test_retro.py && sed -n 900,935p tests/test_modules.py
Exit: 0
Output:
    # and `claude` with the share of `gate_jobs` (one argument), the setup and the UI commands with no
    # share of the script's (none), as REFERENCE.md's *The machine's share* promises. An agent's own
    # command under `command-run` (363) takes an agent's share too.
    SHARED_CHILDREN = {"_run_check", "_claude", "cmd_command_run"}
    UNSHARED_CHILDREN = {"_run_setup", "_serve", "shots"}
    HOST_CHILDREN = SHARED_CHILDREN | UNSHARED_CHILDREN


    def _children(path: Path):
        """Each `subprocess.run` or `subprocess.Popen` call in `path`, with the top-level function
        it is in."""
        for top in _tree(path).body:
            for node in ast.walk(top):
                if (
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Attribute)
                    and node.func.attr in ("run", "Popen")
                    and isinstance(node.func.value, ast.Name)
                    and node.func.value.id == "subprocess"
                ):

### Call 4

Command:
    sed -n 180,260p tests/test_gate_queue.py && sed -n 420,450p tests/test_gate_queue.py && grep -n "def _until\|def _ticket_causes\|def _kill\|def _tickets" -A12 tests/test_gate_queue.py | head -70
Exit: 0
Output:
    251-    for w in waiters:
    252-        out, err = w.communicate(timeout=60)
    253-        assert w.returncode == 0, (out, err)
    254-        _, change, when = out.split()
    255-        got.append((float(when), change))
    256-    return min(got)[1]
    --
    763:def _ticket_causes(root: Path) -> list:
    764-    out = []
    765-    for path in _common(root).glob(factory.TICKET_GLOB):
    766-        try:
    767-            out.append(json.loads(path.read_text(encoding="utf-8")).get("cause"))
    768-        except (OSError, ValueError):
    769-            continue  # caught mid-replace
    770-    return out
    771-
    772-
    773-@pytest.mark.parametrize("cause", ["slots", "memory"])
    774-def test_a_waiting_ticket_names_its_cause(tmp_path, monkeypatch, cause) -> None:
    775-    """359 R2: a step that waits rewrites its own ticket with why: `slots` while the slots it

### Call 5

Command:
    grep -n "run_digest" -r plugins/factory/scripts tests | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11280:        run = run_digest(_run_fields(main, tier), check, _sensitive(main, base),
    tests/test_holding.py:238:    run = factory.run_digest(factory._run_fields(tree, 1), None, [])
    tests/test_holding.py:271:    assert out["hold"]["run"] == factory.run_digest(factory._run_fields(tree, 2), None, [])
    tests/test_holding.py:336:def test_the_run_digest_names_every_field_the_question_names(field) -> None:
    tests/test_holding.py:340:    digest = factory.run_digest(RUN_FIELDS, check, sensitive)
    tests/test_holding.py:347:        assert factory.run_digest(RUN_FIELDS, "make check", sensitive) != digest
    tests/test_holding.py:349:        assert factory.run_digest(RUN_FIELDS, check, ["docs/"]) != digest
    tests/test_holding.py:351:        assert factory.run_digest({**RUN_FIELDS, field: other[field]}, check, sensitive) != digest
    tests/test_holding.py:353:    assert factory.run_digest(dict(reversed(list(rest.items()))), check, sensitive) == digest
    tests/test_holding.py:357:def test_the_run_digest_covers_the_round_check_when_set() -> None:
    tests/test_holding.py:361:    before = factory.run_digest(RUN_FIELDS, check, sensitive)
    tests/test_holding.py:362:    assert factory.run_digest(RUN_FIELDS, check, sensitive, None) == before
    tests/test_holding.py:363:    fast = factory.run_digest(RUN_FIELDS, check, sensitive, "./round-check.sh")
    tests/test_holding.py:365:    assert factory.run_digest(RUN_FIELDS, check, sensitive, "make quick") not in (fast, before)
    tests/test_holding.py:489:    run = factory.run_digest(factory._run_fields(tree, 2), None, [])
    tests/test_holding.py:936:    run = factory.run_digest(factory._run_fields(tree, 2), None, [])
    tests/test_holding.py:1209:        and "run_digest()" in factory.holding.cmd_hold.__doc__
    tests/test_holding.py:1308:    assert run == factory.run_digest(fields, "make check", ["docs/"])
    tests/test_modules.py:257:    "cli_hold", "depends_ids", "cmd_start", "_start_out", "run_digest", "gate_dependents",
    tests/test_land.py:5666:    run = factory.run_digest(factory._run_fields(held["held"], 1), None, [])

### Call 6

Command:
    sed -n 1940,1975p plugins/factory/scripts/factory.py && sed -n 2300,2320p plugins/factory/scripts/factory.py && sed -n 11270,11290p plugins/factory/scripts/factory.py && sed -n 585,610p plugins/factory/scripts/holding.py && sed -n 775,800p plugins/factory/scripts/holding.py
Exit: 0
Output:
        base = factory._base(root)
        if not ids:
            out["refusals"].append("--on names no change to wait on")
        elif base is None:
            out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
        if out["refusals"]:
            return factory.emit(out, 1)
        if run and run != factory.run_digest(
            factory._run_fields(root, tier), factory._base_check(root, base),
            factory._sensitive(root, base), factory._base_command(root, base, "round_check"),
        ):  # fmt: skip
            out["refusals"].append(f"the run changed since it was shown: run start {ident} again")
            return factory.emit(out, 1)
        waited = []
        for each, state, name in dep_states(root, base, ids, folder.name):
            if state == "waits":
                waited.append(factory.DIR_RE.match(name).group(1))
            elif state == "self":
                out["refusals"].append(f"{each} names {folder.name} itself")
            else:

### Call 7

Command:
    sed -n 1,120p tests/test_holding.py && grep -n "^def \|round_check" tests/test_holding.py | head -120
Exit: 0
Output:
    926:def test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed(tmp_path, capsys) -> None:
    963:def test_the_hold_rule_is_stated_where_it_is_read() -> None:
    990:def test_a_released_hold_starts_only_when_nothing_changed(tmp_path, capsys, case) -> None:
    1039:def test_a_release_is_spent_once(tmp_path, capsys) -> None:
    1061:def test_a_stop_that_asks_spends_the_yes(tmp_path, capsys, monkeypatch) -> None:
    1088:def _pauses(monkeypatch, then=None, most: int = 3) -> list[float]:
    1105:def _wait_on(capsys, tree: Path) -> tuple[int, dict]:
    1109:def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
    1130:def test_hold_wait_returns_when_the_folder_goes(tmp_path, capsys, monkeypatch) -> None:
    1143:def test_hold_wait_returns_when_the_change_moves_on(tmp_path, capsys, monkeypatch) -> None:
    1158:def test_hold_wait_returns_at_its_bound_still_waiting(tmp_path, capsys, monkeypatch) -> None:
    1175:def _flat(rel: str) -> str:
    1180:def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
    1191:def test_the_land_skill_reports_released_holds() -> None:
    1200:def test_the_docs_name_the_approving_hold() -> None:
    1217:def test_seen_names_only_what_the_train_absorbs(tmp_path, capsys) -> None:
    1240:def test_a_mixed_wait_releases_once_the_holding_change_closes(tmp_path, capsys) -> None:
    1287:def test_the_run_fields_are_the_run_start_names(tmp_path, capsys) -> None:
    1318:def test_a_hold_past_where_it_stands_never_releases(tmp_path, capsys) -> None:
    1341:def test_the_build_skill_waits_out_a_hold_in_the_open() -> None:

### Call 8

Command:
    sed -n 200,335p tests/test_holding.py && sed -n 428,440p tests/test_holding.py && sed -n 533,575p tests/test_holding.py && sed -n 980,1060p tests/test_holding.py && sed -n 1287,1320p tests/test_holding.py
Exit: 0
Output:
        fields = factory._run_fields(tree, 2)
        for key in factory.RUN_KEYS:
            assert fields[key] == out[key], key
        assert (fields["mode"], fields["rounds"], fields["ui"]["serve"]) == (
            "acceptEdits", 2, "npm run dev -- --port {port}"), fields  # fmt: skip
        assert fields["models_at"]["full"]["builder"] == "sonnet", fields["models_at"]
        run = out["hold"]["run"]
        assert run == factory.run_digest(fields, "make check", ["docs/"])
        code, held = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
        assert code == 0 and held["approves"] == "build", held
        _write(root / ".sdlc" / "config.toml", gate + '[review]\nsensitive = ["scripts/"]\n')
        _git(root, "commit", "-qam", "another sensitive list")
        assert _waits(capsys, tree)["hold"]["run"] != run
        code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
        assert code == 1 and "the run changed since it was shown" in out["refusals"][0], out


    def test_a_hold_past_where_it_stands_never_releases(tmp_path, capsys) -> None:
        """303 R5's last condition: a change moved to `stage: build` is refused a release, writing
        nothing; and a `start` carrying a restart, an upgrade or a reask never starts the hold."""

### Call 9

Command:
    sed -n 5600,5700p tests/test_land.py; grep -n "def _seed_host\|def _seed\b\|def _seeded\|cmd_seed" tests/test_land.py | head -20
Exit: 0
Output:
            {"change": "003-plain", "approves": None},
            {
                "change": "006-dropwait",
                "approves": "build",
                "starts": False,
                "why": ["005 was dropped, not landed"],
            },
        ], out["released"]


    # ---------------------------------------------------------------- 313: a host's own skills' cases


    def _with_parts(monkeypatch, parts: dict[str, dict]) -> None:
        """`sdlc.py` as it is, but for `preflight`'s cases part, given per change by its slug: a host's
        `[cases]` whose `scope` printed a cap, or failed to read."""
        real = factory._sdlc

        def fake(args: list[str], cwd: Path, **kw):
            code, data, out = real(args, cwd, **kw)

### Call 10

Command:
    grep -rn "cmd_seed\b\|cmd_seed," tests/*.py | head; grep -rln "\"hold\"\]\[\"run\"\]\|\[\"hold\"\]" tests | head
Exit: 0
Output:
    tests/test_factory_seed.py:132:    code, out = _run(capsys, factory.cmd_seed, root, BUG)
    tests/test_factory_seed.py:150:    _, out = _run(capsys, factory.cmd_seed, root, FILED)
    tests/test_factory_seed.py:246:    code, out = _run(capsys, factory.cmd_seed, where, seed)
    tests/test_factory_seed.py:259:    _run(capsys, factory.cmd_seed, root, IDEA)
    tests/test_factory_seed.py:260:    _run(capsys, factory.cmd_seed, root, BUG)
    tests/test_factory_seed.py:263:    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    tests/test_factory_seed.py:273:    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    tests/test_factory_seed.py:276:    code, out = _run(capsys, factory.cmd_seed, root, BUG, True)
    tests/test_factory_seed.py:280:    _run(capsys, factory.cmd_seed, root, BUG, True)
    tests/test_factory_seed.py:282:    _run(capsys, factory.cmd_seed, root, BUG, True)
    tests/test_holding.py
    tests/test_autopilot.py
    tests/test_modules.py
    tests/test_factory_seed.py

### Call 11

Command:
    grep -n "\[\"hold\"\]\|depends\|def _\|^def test" tests/test_factory_seed.py | head -80
Exit: 0
Output:
    1146:    assert out["preview"].startswith("Waits on: 007-other-drafts (depends_on)\n")
    1161:    assert (meta["stage"], meta["depends_on"]) == ("design", "[007]"), meta
    1173:def test_nothing_public_before_the_yes(tmp_path, capsys, monkeypatch, gh) -> None:
    1204:def test_seed_copies_are_autopilots(tmp_path) -> None:
    1217:def _status_commands(root: Path, monkeypatch) -> dict[str, str]:
    1225:def test_status_names_build_only_where_seed_takes_it(tmp_path, capsys, monkeypatch) -> None:
    1254:def test_status_names_a_seeds_draft_where_seed_refuses_it(tmp_path, capsys, monkeypatch) -> None:
    1280:def _bash_commands(text: str) -> list[tuple[int, str]]:
    1293:def test_build_skill_opens_a_seed_behind_its_one_wait() -> None:
    1314:def test_build_skill_opens_a_group_and_reports_its_setup() -> None:
    1333:def test_seed_commands_are_documented() -> None:
    1382:def _after_host(tmp_path: Path, config: str = "") -> Path:
    1395:def test_seed_gives_the_after_seeds_changes_as_depends_on(tmp_path, capsys) -> None:
    1397:    changes' numbers as `depends_on`, the group's union; a taken `After:` seed with no change to
    1402:    assert code == 0 and out["depends_on"] == ["009"] and out["warnings"] == [], out
    1405:    assert code == 0 and out["depends_on"] == ["009"], out
    1408:    assert code == 0 and out["depends_on"] == [], out
    1412:    seeds = {"a": {"depends_on": ["1000", "009"]}, "b": {"depends_on": ["999", "009"]}}
    1413:    assert factory.group_depends(["a", "b"], seeds) == ["009", "999", "1000"]
    1417:def test_seed_refusals_say_why_a_seed_is_not_open(tmp_path, capsys) -> None:

### Call 12

Command:
    sed -n 60,95p tests/test_factory_seed.py && sed -n 365,400p tests/test_factory_seed.py && sed -n 1118,1172p tests/test_factory_seed.py
Exit: 0
Output:
        for step in (
            (factory.cmd_write_spec, tree, number),
            (factory.cmd_stage, tree, number, "design"),
            (factory.holding.cmd_hold, tree, number, "007"),
        ):
            code, out = _run(capsys, *step)
            assert code == 0, out
        meta = factory.frontmatter((change / "intent.md").read_text(encoding="utf-8"))
        assert (meta["stage"], meta["depends_on"]) == ("design", "[007]"), meta
        assert factory.holding.held(change) == ["007"]
        assert not (change / "runs" / "builder.sessions").exists()


    # ---------------------------------------------------------------- R6: nothing public before the yes


    GITHUB = '[archive]\ntarget = "github"\n\n[git]\npush = []\n'


    @needs_uv

### Call 13

Command:
    grep -n "CalledProcessError\|pytest.raises" tests/test_retro.py | head; grep -n "^import\|^from" tests/test_retro.py; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import shutil
    16:import subprocess
    17:import sys
    18:from collections import Counter
    19:from datetime import date
    20:from pathlib import Path
    22:import pytest
    SDLC_CPUS=1

### Call 14

Command:
    sed -n 90,120p tests/test_retro.py && grep -n "^def test" tests/test_retro.py | head -5
Exit: 0
Output:
        does. Each file gets the change's name appended, but those in `rewrite`, which it replaces
        whole. `reworks` is the intent's line; `trailers` go on the `Close`; `texts` are files the
        change's own commit writes whole, beside the rest. `fixes` is the intent's `fixes:` line;
        `own` are trailers on that commit; `proposed` the intent's `proposed:` line."""
        start = _git(root, "rev-parse", "HEAD")
        when = f"{closed}T12:00:00"
        for rel in before:
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"{path.read_text() if path.exists() else ''}{name}\n", "utf-8")
        if before:
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", f"start {name}", when=when)
        nid, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
    201:def test_retro_lives_in_its_own_file() -> None:
    212:def test_retro_reads_sdlcs_names_when_it_runs(tmp_path: Path, monkeypatch) -> None:
    229:def test_retro_has_no_entry_point_of_its_own() -> None:
    240:def test_it_reports_every_key_and_writes_nothing(tmp_path: Path, capsys) -> None:
    254:def test_the_boundary_is_the_last_retrospective_commit(tmp_path: Path) -> None:

### Call 15

Command:
    git -C /tmp rev-parse --verify no-such-ref; uv run --group dev pytest -q tests/test_retro.py::test_a_failing_git_call_says_what_git_said 2>&1 | tail -5
Exit: 0
Output:
    fatal: not a git repository (or any of the parent directories): .git

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_a_failing_git_call_says_what_git_said - subp...
    1 failed in 1.29s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_failing_git_call_says_what_git_said 2>&1 | tail -5
Exit: 75
Output:
    408-four-test-gaps: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 17

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_failing_git_call_says_what_git_said
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.64s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_holding.py::test_a_round_check_on_the_base_is_the_same_run_from_start_to_release
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.90s

### Call 19

Command:
    mkdir -p /tmp/408 && cat > /tmp/408/mutate.py <<'EOF'
    """Drop round_check at one run_digest call site (argv[1]: start|release|hold|seed) in place."""
    import sys
    from pathlib import Path
    F = Path("plugins/factory/scripts/factory.py"); H = Path("plugins/factory/scripts/holding.py")
    cuts = {
        "start": (F, 'run = run_digest(_run_fields(root, tier), check, _sensitive(root, base),\n                             _base_command(root, base, "round_check"))',
                  'run = run_digest(_run_fields(root, tier), check, _sensitive(root, base))'),
        "seed": (F, 'run = run_digest(_run_fields(main, tier), check, _sensitive(main, base),\n                         _base_command(main, base, "round_check"))',
                 'run = run_digest(_run_fields(main, tier), check, _sensitive(main, base))'),
        "release": (H, "factory._sensitive(root, base), fast,\n", "factory._sensitive(root, base),\n"),
        "hold": (H, 'factory._sensitive(root, base), factory._base_command(root, base, "round_check"),\n',
                 "factory._sensitive(root, base),\n"),
    }
    path, old, new = cuts[sys.argv[1]]
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, sys.argv[1]
    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 20

Command:
    for site in start release hold; do python3 /tmp/408/mutate.py $site && echo "== $site" && uv run --group dev pytest -q tests/test_holding.py::test_a_round_check_on_the_base_is_the_same_run_from_start_to_release 2>&1 | grep -E "^E  |passed|failed" | head -4; git checkout -- plugins/factory/scripts; done; git status --short
Exit: 0
Output:
    Traceback (most recent call last):
      File "/tmp/408/mutate.py", line 17, in <module>
        path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'
    Traceback (most recent call last):
      File "/tmp/408/mutate.py", line 17, in <module>
        path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'
    Traceback (most recent call last):
      File "/tmp/408/mutate.py", line 17, in <module>
        path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'
     M tests/test_holding.py
     M tests/test_retro.py
    ?? .sdlc/work/408-four-test-gaps/

### Call 21

Command:
    for site in start release hold; do uv run --group dev python /tmp/408/mutate.py $site && echo "== $site" && uv run --group dev pytest -q tests/test_holding.py::test_a_round_check_on_the_base_is_the_same_run_from_start_to_release 2>&1 | grep -E "^E  |passed|failed" | head -4; git checkout -- plugins/factory/scripts; done; git status --short
Exit: 0
Output:
    == start
    E       AssertionError: assert 'a64b1534a754...9be019846b9c3' == 'e5020553f340...2bb2b04038cbf'
    E
    E         - e5020553f340c67bbc09e556a30a7e254831e10c5a83db0ea3f2bb2b04038cbf
    E         + a64b1534a754e2dc9cd9d4f711f8e9c3f5391c22c7d32e626fb9be019846b9c3
    == release
    E       AssertionError: {'approves': 'build', 'on': ['288'], 'since': '2026-12-16T22:29:57Z', 'starts': False, ...}
    E       assert ({'approves': 'build', 'on': ['288'], 'since': '2026-12-16T22:29:57Z', 'starts': False, ...} is not None and (False, ['the...ate changed']) == (True, [])
    E
    E         At index 0 diff: False != True
    == hold
    E       AssertionError: {'change': '008-reopen-drafts', 'refusals': ['the run changed since it was shown: run start 008 again']}
    E       assert (1 == 0)
    1 failed in 0.47s
     M tests/test_holding.py
     M tests/test_retro.py
    ?? .sdlc/work/408-four-test-gaps/

### Call 22

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check 2>&1 | tail -15
Exit: 75
Output:
    408-four-test-gaps: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 23

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check 2>&1 | tail -15
Exit: 75
Output:
    408-four-test-gaps: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 24

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.66s

### Call 25

Command:
    uv run --group dev python /tmp/408/mutate.py seed && uv run --group dev pytest -q tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check 2>&1 | grep -E "^E  |passed|failed" | head -3; git checkout -- plugins/factory/scripts; git status --short
Exit: 0
Output:
    E       AssertionError: assert 'b3e5b7715ba4...81be76dd7b5a4' == '8bacc4af89bc...8fff89cc57e26'
    E
    E         - 8bacc4af89bcb27fd557742fa637eb62d6d6da814be55bced698fff89cc57e26
     M tests/test_factory_seed.py
     M tests/test_holding.py
     M tests/test_retro.py
    ?? .sdlc/work/408-four-test-gaps/

### Call 26

Command:
    grep -n "def machine_slots" -A60 plugins/factory/scripts/factory.py | grep -n "_try_lock\|grace\|GRACE\|_note_cause" | head
Exit: 0
Output:
    26:5847-    folder `record`, the wait's row once it waited past the grace, taken or run out (R10).

### Call 27

Command:
    sed -n 5850,5960p plugins/factory/scripts/factory.py | grep -n "_try_lock\|GRACE\|grace\|_note_cause\|def \|_take" | head -30
Exit: 0
Output:
    56:    def charge(now_cause: str | None) -> None:
    64:            _note_cause(where, token, now_cause)
    66:    def row(took: bool) -> None:
    78:        token, ticket_fd = _take_ticket(where, change, level, dependents, kind, need, turn)
    84:            taken, free = _take_place(fds, queue, token, slots, jobs, held > 0)
    85:            if taken is None and not said and time.monotonic() - start < SLOT_GRACE:
    86:                time.sleep(SLOT_GRACE_POLL)

### Call 28

Command:
    grep -c 'monkeypatch.setattr(factory, "_note_cause", note)' tests/test_gate_queue.py && cat > /tmp/408/slow.py <<'EOF'
    """Write argv[2]: test file argv[1] with the waiter's first `_take_ticket` slowed by 1.5 s."""
    import sys
    from pathlib import Path
    anchor = '    monkeypatch.setattr(factory, "_note_cause", note)\n'
    slow = (anchor + "    real_take, first = factory._take_ticket, []\n"
            "    def slow_take(*a, **k):\n"
            "        if not first:\n"
            "            first.append(1)\n"
            "            time.sleep(1.5)\n"
            "        return real_take(*a, **k)\n"
            '    monkeypatch.setattr(factory, "_take_ticket", slow_take)\n')
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    assert text.count(anchor) == 1
    Path(sys.argv[2]).write_text(text.replace(anchor, slow), encoding="utf-8")
    EOF
    git show HEAD:tests/test_gate_queue.py > /tmp/408/old.py && python3 /tmp/408/slow.py /tmp/408/old.py tests/test_tmp408_old.py && python3 /tmp/408/slow.py tests/test_gate_queue.py tests/test_tmp408_new.py && echo written
Exit: 0
Output:
    1
    written

### Call 29

Command:
    uv run --group dev pytest -q -p no:cacheprovider "tests/test_tmp408_old.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds" "tests/test_tmp408_new.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8; rm -f tests/test_tmp408_old.py tests/test_tmp408_new.py; git status --short
Exit: 0
Output:
    E       AssertionError: [('memory', 'memory')]
    E       assert [('memory', 'memory')] == [('slots', 's...y', 'memory')]
    E
    E         At index 0 diff: ('memory', 'memory') != ('slots', 'slots')
    E         Right contains one more item: ('memory', 'memory')
    E         Use -v to get more diff
    FAILED tests/test_tmp408_old.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds
    1 failed, 1 passed in 8.18s
     M tests/test_factory_seed.py
     M tests/test_gate_queue.py
     M tests/test_holding.py
     M tests/test_retro.py
    ?? .sdlc/work/408-four-test-gaps/

### Call 30

Command:
    tr -s '[:space:]' ' ' < tests/test_modules.py | grep -qF "with a step's share of \`[machine] slots\` (one argument)" && ! grep -qF 'the share of `gate_jobs`' tests/test_modules.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    uv run --group dev ruff check tests/test_retro.py tests/test_holding.py tests/test_factory_seed.py tests/test_gate_queue.py tests/test_modules.py && uv run --group dev ruff format --check tests/test_retro.py tests/test_holding.py tests/test_factory_seed.py tests/test_gate_queue.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    5 files already formatted

### Call 32

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_failing_git_call_says_what_git_said tests/test_holding.py::test_a_round_check_on_the_base_is_the_same_run_from_start_to_release tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 3.04s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_retro.py tests/test_modules.py
Exit: 1
Output:
    root = PosixPath('<tmp>/pytest-of-<user>/pytest-1439/test_the_architecture_block_st0/repo')
    when = '2026-10-02T12:00:00', args = ('commit', '-q', '-m', 'ship 006-change-5')

        def _git(root: Path, *args: str, when: str | None = None) -> str:
            env = os.environ | ({"GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when} if when else {})
            try:
                out = subprocess.run(
                    ["git", "-C", str(root), *args], capture_output=True, text=True, check=True, env=env
                )
            except subprocess.CalledProcessError as e:
    >           raise AssertionError(
                    f"git {' '.join(args)} exited {e.returncode}: {(e.stderr or '').strip()}"
                ) from e
    E           AssertionError: git commit -q -m ship 006-change-5 exited 128: fatal: could not parse HEAD

    tests/test_retro.py:70: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
    1 failed, 497 passed in 257.83s (0:04:17)

### Call 34

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 3.75s

