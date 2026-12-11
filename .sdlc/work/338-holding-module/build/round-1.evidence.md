# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f9f9d54b-5f39-453a-b10c-6787d40ac951
Task: build

### Call 1

Command:
    ls .sdlc/work/338-holding-module && cat .sdlc/work/338-holding-module/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Split `test_factory.py`'s cases across several files, or keep its name.** Rejected: every case in it is 291's, 302's or 303's, and `test_factory.py` reads as the tests of all of `factory.py`. One rename keeps its blame and puts the hold
    - **Fix `SINCE_RE` and `FENCE_RE` being bound twice while the code is open.** Rejected: no refactor rides along with a pure move. It's raised below as a seed for the person.

    ## Verification

    - `./check.sh`: ruff, the format check, the suite and `claude plugin validate --strict` all pass.
    - `uv run --group dev pytest -q -n auto tests/test_holding.py tests/test_modules.py tests/test_factory_seed.py tests/test_land.py tests/test_windows.py tests/test_function_heat.py`: every test passes, with as many hold tests as before the r
    - `uv run --group dev pytest -q -m portable`: passes, the new `holding` entries in `test_modules.py` and `test_windows.py` included.
    - `git diff --find-renames --stat main`: shows `tests/test_factory.py => tests/test_holding.py` as a rename, not a delete and an add.
    - `uv run --quiet --script plugins/factory/scripts/factory.py hold --help`: lists the same arguments and help lines as on `main`.
    - `wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py`, run before and after. The builder records both counts in the change's notes (about 785 lines expected to move; `factory.py` was 10,784).
    - **The person's read:**
      - The diff of the four test files changes only `factory.<name>` to `factory.holding.<name>` (and the one `monkeypatch.setattr` target), plus the new `test_modules.py` entries. No assertion line changes.
      - The diff of `landing.py` is confined to `released_by()`.
      - The moved functions' bodies are identical but for the `factory.` prefixes. `git diff --color-moved=dimmed-zebra main -- plugins/factory/scripts/` shows them as moved.

    ?? .sdlc/work/338-holding-module/
    fe2f2ed6 File 2026-12-11-17
    493a98b0 Close 337-evidence-cwd-per-call
    0d49e1d7 The evidence check knows where each call ran, and a reask that ran nothing is named

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py tests/test_factory.py tests/test_modules.py && grep -n "parking\|PARKING\|PARK_" tests/test_modules.py | head -80
Exit: 0
Output:
    615:    assert not missing, f"parking.py's docstring lacks {missing}"
    618:def test_the_docs_point_to_the_parking_module() -> None:
    619:    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
    622:    functions = set(_functions(_tree(PARKING_PY)))
    625:        assert "parking.py" in text, f"{path.name} doesn't name parking.py"
    629:        assert not named, f"{path.name} names {named}: leave them to parking.py's docstring"
    724:    assert factory.parking.factory.__dict__ is vars(factory)
    753:        pytest.param(PARKING_PY, "factory", id="parking"),
    777:    [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY],
    809:FACTORY_SCRIPTS = [FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY]
    1682:PARK_RECORDS = [
    1704:    for read in (records.read_park, factory.parking.read_park):
    1705:        park = read(PARK_RECORDS[-1])
    1710:@pytest.mark.parametrize("text", PARK_RECORDS)
    1712:    """222 R16: core's `read_park()` is a copy of `parking.py`'s, reading every record alike."""
    1715:    assert records.read_park(text) == factory.parking.read_park(text)
    1725:    assert records.read_park(factory.parking.park_text(fields, ["n"])) == {**fields, "notes": ["n"]}
    1730:    """229: core's `capped_park()` cuts a park's deadline and retry as `parking.py`'s does, given
    1734:    for text in PARK_RECORDS:
    1741:            theirs = factory.parking.capped_park(given, {"park": {"deadline": minutes}})

### Call 3

Command:
    grep -n "_load_parking\|^parking\|_load_run_state\|^run_state\|^class _Names\|^import\|^from" plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    120:import socket
    121:import stat
    122:import subprocess
    123:import sys
    124:import tempfile
    125:import time
    126:import tomllib
    127:import uuid
    128:from collections.abc import Iterator
    129:from contextlib import contextmanager, nullcontext, suppress
    130:from datetime import UTC, date, datetime
    131:from pathlib import Path, PurePosixPath, PureWindowsPath
    132:from string import Template
    133:from typing import BinaryIO
    134:from urllib.parse import urlparse
    137:class _Names:
    10614:def _load_run_state():
    10627:run_state = _load_run_state()
    10630:def _load_parking():
    10644:parking = _load_parking()

### Call 4

Command:
    sed -n 137,175p plugins/factory/scripts/factory.py && sed -n 10560,10660p plugins/factory/scripts/factory.py && sed -n 1,60p plugins/factory/scripts/parking.py
Exit: 0
Output:
    anything `factory.py` or another of its modules also calls stays there. So `factory.py` keeps every
    constant, regex and path this code reads (`factory_records.py`'s copies of `PARKED` and its regexes
    are pinned against `factory.py`'s globals), the clock (`_clock()`, `_stamp_time()`, `_stamp_of()`),
    and the `park` and `ready` commands' adapters in its registry.

    `factory.py` loads this file by path and binds `factory` here to a live view of its own names right
    after, as it does `landing.py` (the factory never imports `sdlc.py`, and neither does this file).
    Every name this code shares with the rest of the script is read as `factory.<name>` when it runs,
    so a test's stand-in on the loaded `factory` module (its `_clock`) reaches it; `factory.py` calls
    `parking.<name>`, its modules `factory.parking.<name>`, and the tests `factory.parking.<name>`.
    `factory` is unbound while this file loads, so nothing evaluated at load may read it.
    """

    from __future__ import annotations

    import re
    import sys
    import time
    from datetime import datetime, timedelta
    from pathlib import Path

### Call 5

Command:
    sed -n 1,60p tests/test_modules.py && sed -n 220,420p tests/test_modules.py
Exit: 0
Output:
        assert not in_script, f"{script.name} still defines {sorted(in_script)}"
        assert not missing, f"{module.name} lacks {sorted(missing)}"


    def test_close_push_and_the_lock_live_in_closing() -> None:
        """R1, by its own name."""
        test_the_named_code_lives_in_its_module(SDLC_PY, CLOSING_PY, CLOSING_NAMES)


    def test_the_update_check_lives_in_updates() -> None:
        """312 R1: the update check is `updates.py`'s, and the readers other modules share stay in
        `sdlc.py`, none of them taken by the module."""
        test_the_named_code_lives_in_its_module(SDLC_PY, UPDATES_PY, UPDATES_NAMES)
        left = SHARED_UPDATE_NAMES - _defined(_tree(SDLC_PY))
        assert not left, f"sdlc.py no longer defines {sorted(left)}"
        taken = SHARED_UPDATE_NAMES & _defined(_tree(UPDATES_PY))
        assert not taken, f"updates.py took {sorted(taken)}"


    def test_the_default_branch_is_still_a_common_name(tmp_path: Path) -> None:

### Call 6

Command:
    sed -n 560,830p tests/test_modules.py
Exit: 0
Output:
    # The host's commands and `claude`, each of which must take `child_env()`: the check, the build
    # and `claude` with the share of `gate_jobs` (one argument), the setup and the UI commands with no
    # share of the script's (none), as REFERENCE.md's *The machine's share* promises.
    SHARED_CHILDREN = {"_run_check", "_claude"}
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

### Call 7

Command:
    F=plugins/factory/scripts/factory.py; for n in waits_on dep_states _change_trees change_texts named_paths named_symbols symbol_spans _md_spans _string_after _code_spans _hunks overlap_of _names_span _tracked held held_record held_approves held_question wait_text _measure_text wait_lines release_state spend_hold hold_release _pause hold_wait cmd_hold set_depends _id_key cli_hold depends_ids; do echo "$n: $(grep -n "^def $n(" $F | cut -d: -f1)"; done
Exit: 0
Output:
    overlap_of: 2314
    _names_span: 2368
    _tracked: 2381
    held: 2035
    held_record: 2047
    held_approves: 2068
    held_question: 1830
    wait_text: 1815
    _measure_text: 1799
    wait_lines: 1825
    release_state: 2457
    spend_hold: 6111
    hold_release: 6125
    _pause: 6147
    hold_wait: 6152
    cmd_hold: 6189
    set_depends: 6092
    _id_key: 6087
    cli_hold: 6325
    depends_ids: 2081

### Call 8

Command:
    sed -n 1790,1920p plugins/factory/scripts/factory.py
Exit: 0
Output:
            hold["typed"] = [*shown[4:], answer, plain_hold]
            return f"{clause} {body} ({' / '.join(shown[:4])})", hold
        clause = f"{who} waits on {items}, not yet closed: {sets}"
        if rest := [w for w in waits if w not in holding]:
            others = _listed([f"{w['change']} ({wait_text(w)})" for w in rest])
            clause += (
                f" It also overlaps {others}, not in the same code: the landing train absorbs that."
            )
        hold["typed"] = [*shown[4:], plain_hold]
        return f"{clause} Or {body[:1].lower()}{body[1:]} ({' / '.join(shown[:4])})", hold


    def build_preview(
        start: dict, check: str | None, spec: str | None = None, sensitive: list[str] = (),
        waits: list[dict] | None = None, note: str | None = None,
    ) -> str:  # fmt: skip
        """The build gate's dialog preview (210), from the same `start` output and base-branch check
        `build_question()` words the question from, so the two never disagree: the gate, each depth's
        rounds and reviewers, `max_runs`, every role's model at each depth, and, with a `restart`, the
        archive and the round, or, with `upgraded`, its record and `spec`, the spec.md it wrote. The

### Call 9

Command:
    sed -n 1995,2520p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if (tier, stage) not in HOLDS:
            why.append(f"{folder.name} is tier {tier} at stage: {stage}, past where a hold stands")
        if start.get("restart") or start.get("upgraded") or start.get(REASK):
            why.append(f"{folder.name} has a restart, an upgrade or a reask under way")
        return {"approves": record["approves"], "on": record["on"], "since": record["since"],
                "starts": not why, "why": why}  # fmt: skip


    def cmd_start(root: Path, ident: str, purpose: str) -> int:
        """Whether a factory step may start on this change now, and what it will run with
        (`_start_out()`); with none refused, what the change closes, recorded in the ledger. An
        approving hold that doesn't start (`released.starts` false) leads to the question, so its yes
        is spent first (`spend_hold()`, 303 D5), its stamp `released.voided`: whatever the person
        answers now is the answer, and a cause that clears later starts nothing. Never under
        autopilot, which asks nothing."""
        out, folder = _start_out(root, ident, purpose)
        released = out.get("released")
        if released and not released["starts"] and not out["refusals"] and not autopilot_running(root):
            # A stop that asks spends the yes (303 D5): the answer to the question it asks wins.
            try:

### Call 10

Command:
    sed -n 6070,6345p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return cmd_hold(root, args.id, args.on, args.approves, args.run, args.release, args.wait)


    def cmd_urgent(root: Path, ident: str, clear: bool = False) -> int:
        """Mark change `ident` urgent in the gate queue (309 R7), or take the mark away with `clear`:
        `URGENT_FILE` in the git common dir, `{"changes": {"<NNN-slug>": "<UTC stamp>"}}`, written by
        temp file and `os.replace()`, never a file in a tree. A ticket already waiting reads it on its
        next poll. The person's alone (R8): refused, writing nothing, under a live autopilot run and
        for no such change. A clear of no mark writes nothing and exits 0."""
        if autopilot_running(root):
            return emit({"refusals": ["urgent is the person's call: never under autopilot"]}, 1)
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        where = _slot_dir(root)
        if where is None:
            return emit({"refusals": ["no git common dir: the gate queue lives there"]}, 1)
        path = where / URGENT_FILE
        try:
            data = json.loads(path.read_text(encoding="utf-8"))

### Call 11

Command:
    N='waits_on|dep_states|_change_trees|change_texts|named_paths|named_symbols|symbol_spans|_md_spans|_string_after|_code_spans|_hunks|overlap_of|_names_span|_tracked|held|held_record|held_approves|held_question|wait_text|_measure_text|wait_lines|release_state|spend_hold|hold_release|_pause|hold_wait|cmd_hold|set_depends|_id_key'; grep -rnE "factory\.($N)\b" plugins scripts tests .sdlc/*.py | grep -v "^tests/test_factory.py" ; echo ---; grep -cE "factory\.($N)\b" tests/test_factory.py; grep -nE "setattr\(factory, \"($N)\"" -r tests
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2235:    for name, t in sorted(factory._change_trees(root).items()):
    plugins/factory/scripts/landing.py:2237:        record = factory.held_record(folder)
    plugins/factory/scripts/landing.py:2242:        states = factory.dep_states(root, base, record["on"], name)
    plugins/factory/scripts/landing.py:2245:        approves = factory.held_approves(folder)
    plugins/factory/scripts/landing.py:2250:            state = None if start["refusals"] else factory.release_state(t["tree"], folder, start)
    tests/test_land.py:5120:        code, out = _run(capsys, factory.cmd_hold, held[slug], ident, on, *kw)
    tests/test_modules.py:1945:    assert records.held(tmp_path) is None and factory.held(tmp_path) is None
    tests/test_modules.py:1948:    assert records.held(tmp_path) == factory.held(tmp_path)
    tests/test_modules.py:1950:    assert records.held_approves(tmp_path) == factory.held_approves(tmp_path)
    tests/test_modules.py:1952:    assert factory.held_approves(tmp_path) == want, text
    tests/test_modules.py:2018:    theirs = [i for i, state, _ in factory.dep_states(root, "main", ids, "008-reopen-drafts")
    tests/test_factory_seed.py:1153:        (factory.cmd_hold, tree, number, "007"),
    tests/test_factory_seed.py:1159:    assert factory.held(change) == ["007"]
    tests/test_factory_seed.py:1538:    waits, _ = factory.waits_on(root, "main", factory.depends_ids(text), None, [text])
    tests/test_factory_seed.py:1581:    code, out = _run(capsys, factory.cmd_hold, tree, number, "009", "spec", seed_hold["run"])
    tests/test_factory_seed.py:1583:    assert factory.held(change) == ["009"] and factory.held_approves(change) == "spec"
    ---
    47
    tests/test_factory.py:1095:    monkeypatch.setattr(factory, "_pause", pause)

### Call 12

Command:
    N='waits_on|dep_states|_change_trees|change_texts|named_paths|named_symbols|symbol_spans|_md_spans|_string_after|_code_spans|_hunks|overlap_of|_names_span|_tracked|held|held_record|held_approves|held_question|wait_text|_measure_text|wait_lines|release_state|spend_hold|hold_release|_pause|hold_wait|cmd_hold|set_depends|_id_key'; grep -rnE "[\"']($N)[\"']" tests plugins scripts | grep -v "\.md:" | head -20; grep -n "def _run\b\|^def _run(" tests/test_land.py tests/test_factory_seed.py tests/test_factory.py tests/factory_helpers.py | head; grep -n "line-length\|\[tool.ruff" pyproject.toml
Exit: 0
Output:
    tests/test_factory.py:121:    assert _said(_waits(capsys, tree)["waits_on"]) == [
    tests/test_factory.py:136:    assert out["waits_on"] == [] and out.get("hold") is None
    tests/test_factory.py:155:    assert _said(out["waits_on"]) == [
    tests/test_factory.py:158:    ], out["waits_on"]
    tests/test_factory.py:164:    assert _said(out["waits_on"]) == [
    tests/test_factory.py:167:    ], out["waits_on"]
    tests/test_factory.py:175:    assert _waits(capsys, tree)["waits_on"] == []
    tests/test_factory.py:183:    assert _waits(capsys, tree)["waits_on"] == []
    tests/test_factory.py:375:    assert out["waits_on"] == [] and out["hold"] is None
    tests/test_factory.py:383:    assert out["waits_on"] and out["hold"] is None, out
    tests/test_factory.py:391:    assert out["upgraded"] and out["waits_on"] and out["hold"] is None, out
    tests/test_factory.py:399:    assert out["restart"] and out["waits_on"] and out["hold"] is None, out
    tests/test_factory.py:598:    assert found == {"waits_on", "held", "Requirements", "Writing a tracker"}, found
    tests/test_factory.py:607:                     "held"}, found  # fmt: skip
    tests/test_factory.py:695:    assert names({"waits_on"}, "How `waits_on()` decides", "docs/guide.md")
    tests/factory_helpers.py:98:def _run(capsys, fn, *args) -> tuple[int, dict]:
    tests/test_land.py:59:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    26:[tool.ruff]
    27:line-length = 100
    30:[tool.ruff.lint]

### Call 13

Command:
    grep -n "parking" .sdlc/function-heat.py tests/test_windows.py tests/test_function_heat.py; grep -n "def test_heat_reads_every_factory_module\|def test_this_repos_rows" -A15 tests/test_function_heat.py | head -50; sed -n 530,550p tests/test_windows.py
Exit: 0
Output:
    def test_every_script_is_a_windows_script() -> None:
        """299: every Python script the plugin runs, core's and the factory's, and this repo's own
        the retrospective runs (`.sdlc/*.py`, 310), is held to the Windows rules, so a module split
        out later fails here until it is listed."""
        found = {
            *(REPO / "scripts").rglob("*.py"),
            *(REPO / "plugins" / "factory" / "scripts").rglob("*.py"),
            *(REPO / ".sdlc").glob("*.py"),
        }
        assert not found - set(SCRIPTS), sorted(p.name for p in found - set(SCRIPTS))


    def test_every_core_module_is_a_windows_script() -> None:
        """312 R9: the modules split out of `sdlc.py` are held to the Windows rules by name, so one
        dropped from `SCRIPTS` fails here even while the glob above would miss its absence."""
        modules = ("updates.py", "ci_reading.py", "upstream.py")
        missing = [name for name in modules if REPO / "scripts" / name not in SCRIPTS]
        assert not missing, f"SCRIPTS lacks {missing}"

### Call 14

Command:
    grep -n "def test_every_shared_name_is_the_factorys" -A40 tests/test_modules.py | head -60
Exit: 0
Output:
    1601-    compares, so none of `factory_records.py`'s copies drops out of the pin."""
    1602-    records = _load("factory_records_park_pins", RECORDS_PY)
    1603-    factory = _load("factory_park_pins_theirs", FACTORY_PY)
    1604-    shared = {
    1605-        name
    1606-        for name in set(vars(records)) & set(vars(factory))
    1607-        if not name.startswith("__") and _comparable(getattr(records, name))
    1608-    }
    1609-    park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
    1610-            "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
    1611-    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    1612-
    1613-
    1614-def test_the_ready_wait_records_names_stay_pinned() -> None:
    1615-    """308 R4: the train log's and `precheck`'s rows' names are among those
    1616-    `test_every_shared_name_is_the_factorys` compares, so core reads them under the factory's
    1617-    names and values."""
    1618-    records = _load("factory_records_wait_pins", RECORDS_PY)
    1619-    factory = _load("factory_wait_pins_theirs", FACTORY_PY)
    1620-    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY", "TRAIN_BY", "AUTOPILOT_BY"):

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    def sub(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)
    sub('PARKING_PY = ROOT / "plugins" / "factory" / "scripts" / "parking.py"\n',
        'PARKING_PY = ROOT / "plugins" / "factory" / "scripts" / "parking.py"\n'
        'HOLDING_PY = ROOT / "plugins" / "factory" / "scripts" / "holding.py"\n')
    sub('''    "cmd_ready", "ready",
    }  # fmt: skip
    ''', '''    "cmd_ready", "ready",
    }  # fmt: skip

    # 338 R1: what a change waits on, the overlap measure, the hold's record and question, and its
    # release and command.
    HOLDING_NAMES = {
        "waits_on", "dep_states", "_change_trees", "change_texts",
        "named_paths", "named_symbols", "symbol_spans", "_md_spans", "_string_after", "_code_spans",
        "_hunks", "overlap_of", "_names_span", "_tracked",
        "held", "held_record", "held_approves", "held_question", "wait_text", "_measure_text",
        "wait_lines",
        "release_state", "spend_hold", "hold_release", "_pause", "hold_wait", "cmd_hold",
        "set_depends", "_id_key",
    }  # fmt: skip

    # 338 R3: the hold's neighbours that stay in `factory.py`, each called from outside the seam.
    HOLD_STAYS = {
        "cli_hold", "depends_ids", "cmd_start", "_start_out", "run_digest", "gate_dependents",
        "build_preview",
    }  # fmt: skip
    ''')
    sub('        [RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY],\n        id="landing",',
        '        [RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],\n        id="landing",')
    sub('        [LANDING_PY, EVIDENCE_PY, PARKING_PY],\n        id="run_state",',
        '        [LANDING_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],\n        id="run_state",')
    sub('        [LANDING_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY],\n        id="autopilot",',
        '        [LANDING_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],\n        id="autopilot",')
    sub('        [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, PARKING_PY],\n        id="evidence",',
        '        [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, PARKING_PY, HOLDING_PY],\n        id="evidence",')
    sub('''        [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY],
            id="parking",
        ),
    ]''', '''        [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, HOLDING_PY],
            id="parking",
        ),
        pytest.param(
            FACTORY_PY,
            HOLDING_PY,
            "holding",
            "factory",
            HOLDING_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY],
            id="holding",
        ),
    ]''')
    sub('''        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
        ],
    )''', '''        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
            pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
        ],
    )''')
    sub('''    assert factory.parking.factory.__dict__ is vars(factory)
    ''', '''    assert factory.parking.factory.__dict__ is vars(factory)
        assert factory.holding.factory.__dict__ is vars(factory)
    ''')
    sub('''        pytest.param(PARKING_PY, "factory", id="parking"),
        ],''', '''        pytest.param(PARKING_PY, "factory", id="parking"),
            pytest.param(HOLDING_PY, "factory", id="holding"),
        ],''')
    sub('''    [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY],
        ids=lambda p: p.name,''', '''    [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],
        ids=lambda p: p.name,''')
    sub('FACTORY_SCRIPTS = [FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY]\n',
        'FACTORY_SCRIPTS = [\n    FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY,\n]  # fmt: skip\n')
    new_tests = '''

    def test_the_hold_lives_in_holding() -> None:
        """338 R1, R6, by its own name: every hold and wait name is `holding.py`'s, `factory.py`
        keeps none of them, and the hold's tests are one file, `tests/test_holding.py`, renamed from
        `tests/test_factory.py`, which is gone."""
        test_the_named_code_lives_in_its_module(FACTORY_PY, HOLDING_PY, HOLDING_NAMES)
        assert not (ROOT / "tests" / "test_factory.py").exists(), "tests/test_factory.py is back"
        assert (ROOT / "tests" / "test_holding.py").is_file(), "tests/test_holding.py is missing"


    def test_holding_defines_no_constant() -> None:
        """338 R4: every constant, regex and path the hold reads stays in `factory.py`, where
        `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
        one top-level assignment is its binding."""
        assigned = [
            ast.unparse(node)
            for node in _tree(HOLDING_PY).body
            if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
        ]
        assert assigned == ["factory = None"], assigned


    def test_the_hold_command_stays_a_factory_command() -> None:
        """338 R3: `hold`'s adapter, `depends_ids()` and the callers outside the seam stay in
        `factory.py`, none in `holding.py`, and `hold` stays in the registry with its help line and
        arguments, so the retrospective's `surface` still reads it."""
        left = HOLD_STAYS - _defined(_tree(FACTORY_PY))
        assert not left, f"factory.py no longer defines {sorted(left)}"
        taken = HOLD_STAYS & _defined(_tree(HOLDING_PY))
        assert not taken, f"holding.py took {sorted(taken)}"
        factory = _load("factory_hold_command", FACTORY_PY)
        hold = factory.COMMANDS["hold"]
        assert hold.run is factory.cli_hold
        assert hold.about == (
            "hold a change until what it waits on lands: its depends_on:, and no agent until then"
        )
        assert [spec[1] for spec in hold.specs] == [
            ("id",), ("--on",), ("--approves",), ("--run",), ("--release",), ("--wait",)
        ]


    def test_the_holding_docstring_holds_the_rules() -> None:
        """338 R8: the module's docstring is the hold's contract."""
        doc = " ".join((ast.get_docstring(_tree(HOLDING_PY)) or "").split())
        rules = ("runs/held.md", "depends_on:", "HOLDS", "APPROVES:", "RUN:", "SEEN:", "RELEASED:",
                 "hold --release", "hold --wait", "same code", "waits_on()", "release_state()",
                 "tests/test_modules.py", "live view")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc]
        assert not missing, f"holding.py's docstring lacks {missing}"


    def test_the_docs_point_to_the_holding_module() -> None:
        """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
        its docstring: neither names a function it defines but `waits_on()` and `spend_hold()`."""
        functions = set(_functions(_tree(HOLDING_PY))) - {"waits_on", "spend_hold"}
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
            text = path.read_text(encoding="utf-8")
            assert "holding.py" in text, f"{path.name} doesn't name holding.py"
            named = sorted(f for f in functions if re.search(rf"(?<![\\w.]){re.escape(f)}\\(\\)", text))
            assert not named, f"{path.name} names {named}: leave them to holding.py's docstring"
    '''
    anchor = '''

    def test_run_state_defines_no_constant() -> None:'''
    sub(anchor, new_tests + anchor)
    sub('''def test_the_ready_wait_records_names_stay_pinned() -> None:''', '''def test_the_hold_records_names_stay_pinned() -> None:
        """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
        compares, so none of `factory_records.py`'s copies drops out of its pin."""
        records = _load("factory_records_hold_pins", RECORDS_PY)
        factory = _load("factory_hold_pins_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
            if not name.startswith("__") and _comparable(getattr(records, name))
        }
        hold = {"HELD", "HELD_RE", "APPROVES_RE", "RELEASED_RE"}
        assert hold <= shared, f"no longer pinned: {sorted(hold - shared)}"


    def test_the_ready_wait_records_names_stay_pinned() -> None:''')
    p.write_text(s)
    EOF
    grep -n "factory\.held\|factory\.dep_states\|factory\.held_approves" tests/test_modules.py
Exit: 0
Output:
    2053:    assert records.held(tmp_path) is None and factory.held(tmp_path) is None
    2056:    assert records.held(tmp_path) == factory.held(tmp_path)
    2058:    assert records.held_approves(tmp_path) == factory.held_approves(tmp_path)
    2060:    assert factory.held_approves(tmp_path) == want, text
    2126:    theirs = [i for i, state, _ in factory.dep_states(root, "main", ids, "008-reopen-drafts")

### Call 16

Command:
    sed -n 30,45p tests/test_windows.py && sed -n 28,45p .sdlc/function-heat.py
Exit: 0
Output:
        REPO / ".sdlc" / "function-heat.py",
        REPO / ".sdlc" / "round-tests.py",
    import subprocess
    import sys
    import tomllib
    from pathlib import Path

    FILES = [
        "scripts/sdlc.py",
        "scripts/closing.py",
        "plugins/factory/scripts/factory.py",
        "plugins/factory/scripts/landing.py",
        "plugins/factory/scripts/evidence.py",
        "plugins/factory/scripts/parking.py",
        "plugins/factory/scripts/run_state.py",
        "plugins/factory/scripts/autopilot.py",
    ]
    # Each file's top, cut so every file's rows at their widest stay under the retrospective's
    # `EVIDENCE_LIMIT` (pinned by `tests/test_function_heat.py`).
    TOP = 12

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py"); s = p.read_text()
    old = '    REPO / "plugins" / "factory" / "scripts" / "parking.py",\n'
    assert s.count(old) == 1
    s = s.replace(old, old + '    REPO / "plugins" / "factory" / "scripts" / "holding.py",\n'); p.write_text(s)
    p = Path(".sdlc/function-heat.py"); s = p.read_text()
    old = '    "plugins/factory/scripts/parking.py",\n'
    assert s.count(old) == 1
    s = s.replace(old, old + '    "plugins/factory/scripts/holding.py",\n'); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "holding or hold_" 2>&1 | tail -25
Exit: 0
Output:
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/338-holding-module/plugins/factory/scripts/holding.py'

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_named_code_lives_in_its_module[holding]
    FAILED tests/test_modules.py::test_the_hold_lives_in_holding - AssertionError...
    FAILED tests/test_modules.py::test_holding_defines_no_constant - FileNotFound...
    FAILED tests/test_modules.py::test_the_hold_command_stays_a_factory_command
    FAILED tests/test_modules.py::test_the_holding_docstring_holds_the_rules - Fi...
    FAILED tests/test_modules.py::test_the_docs_point_to_the_holding_module - Fil...
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[holding]
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[holding] - ...
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[holding]
    FAILED tests/test_modules.py::test_the_factory_never_loads_sdlc_py[holding.py]
    10 failed, 1 passed, 129 deselected in 0.73s

### Call 18

Command:
    mkdir -p /tmp/move338 && cat > /tmp/move338/move.py <<'EOF'
    """One-off: move 338's seam from factory.py into holding.py. Run from the worktree root."""
    import ast, re, sys
    from pathlib import Path

    MOVED = """waits_on dep_states _change_trees change_texts named_paths named_symbols symbol_spans
    _md_spans _string_after _code_spans _hunks overlap_of _names_span _tracked held held_record
    held_approves held_question wait_text _measure_text wait_lines release_state spend_hold
    hold_release _pause hold_wait cmd_hold set_depends _id_key""".split()
    KEPT_IMPORTS = {"re", "time", "keyword", "Path"}

    F = Path("plugins/factory/scripts/factory.py")
    src = F.read_text()
    lines = src.splitlines(keepends=True)
    tree = ast.parse(src)
    top = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            top[node.name] = node
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            for t in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                for sub in ast.walk(t):
                    if isinstance(sub, ast.Name):
                        top[sub.id] = node
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for a in node.names:
                top[(a.asname or a.name).split(".")[0]] = node

    def local_names(fn):
        names = set()
        for n in ast.walk(fn):
            if isinstance(n, ast.arg):
                names.add(n.arg)
            elif isinstance(n, ast.Name) and not isinstance(n.ctx, ast.Load):
                names.add(n.id)
            elif isinstance(n, ast.ExceptHandler) and n.name:
                names.add(n.name)
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                for a in n.names:
                    names.add(a.asname or a.name)
        return names

    def rewrite(fn, wanted, prefix):
        """The function's source lines, each bare read of a name in `wanted` prefixed."""
        start = min([fn.lineno] + [d.lineno for d in fn.decorator_list])
        seg = lines[start - 1 : fn.end_lineno]
        local = local_names(fn)
        hits = sorted(
            ((n.lineno, n.col_offset, n.id) for n in ast.walk(fn)
             if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)
             and n.id in wanted and n.id not in local),
            reverse=True,
        )
        shadowed = sorted({n.id for n in ast.walk(fn) if isinstance(n, ast.Name)
                           and n.id in wanted and n.id in local})
        seg = list(seg)
        used = set()
        for ln, col, name in hits:
            i = ln - start
            b = seg[i].encode()
            assert b[col : col + len(name)].decode() == name, (fn.name, ln, name)
            seg[i] = (b[:col] + prefix.encode() + b[col:]).decode()
            used.add(name)
        return start, seg, used, shadowed

    moved_nodes = [top[n] for n in MOVED]
    moved_nodes.sort(key=lambda n: n.lineno)
    for n in moved_nodes:
        s = min([n.lineno] + [d.lineno for d in n.decorator_list])
        prev = lines[s - 2].strip()
        if prev.startswith("#"):
            print("COMMENT ABOVE", n.name, ":", prev, file=sys.stderr)

    stay = set(top) - set(MOVED) - KEPT_IMPORTS
    body = []
    all_used = set()
    for n in moved_nodes:
        start, seg, used, shadowed = rewrite(n, stay, "factory.")
        if shadowed:
            print("SHADOW in", n.name, shadowed, file=sys.stderr)
        all_used |= used
        body.append("".join(seg))
    print("reached as factory.:", sorted(all_used), file=sys.stderr)

    # factory.py: cut the moved ranges, and point the remaining callers at holding.
    cut = set()
    for n in moved_nodes:
        s = min([n.lineno] + [d.lineno for d in n.decorator_list])
        e = n.end_lineno
        # The blank lines after it go too.
        while e < len(lines) and not lines[e].strip():
            e += 1
        cut.update(range(s, e + 1))
    new = list(lines)
    callers = set()
    for node in tree.body:
        if node in moved_nodes:
            continue
        if not isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            hit = [x for x in ast.walk(node) if isinstance(x, ast.Name) and x.id in MOVED]
            assert not hit, (node.lineno, [x.id for x in hit])
            continue
        start, seg, used, shadowed = rewrite(node, set(MOVED), "holding.")
        if shadowed:
            print("SHADOW in caller", node.name, shadowed, file=sys.stderr)
        if used:
            callers.add((node.name, tuple(sorted(used))))
            for k, text in enumerate(seg):
                new[start - 1 + k] = text
    for c in sorted(callers):
        print("caller", c, file=sys.stderr)
    out = "".join(t for i, t in enumerate(new, 1) if i not in cut)
    F.write_text(out)
    Path("/tmp/move338/body.py").write_text("\n\n".join(body))
    EOF
    cd <path-to-clone>/.claude/worktrees/338-holding-module && cp plugins/factory/scripts/factory.py /tmp/move338/factory.orig.py && wc -l plugins/factory/scripts/factory.py && python3 /tmp/move338/move.py
Exit: 0
Output:
       10802 plugins/factory/scripts/factory.py
    reached as factory.: ['APPROVES_RE', 'CODE_STAR', 'DATA_SUFFIXES', 'DEF_RE', 'DEP_ID_RE', 'DEP_ITEM_RE', 'DIR_RE', 'FENCE_RE', 'HEADING_RE', 'HELD', 'HELD_RE', 'HOLDS', 'HOLD_POLL', 'HOLD_WAIT', 'HUNK_RE', 'ITALIC_RE', 'NAMED_EXT_RE', 'NAME
    SHADOW in caller edit_problems ['held']
    SHADOW in caller gate_slot ['held']
    SHADOW in caller _other_folders ['held']
    caller ('_start_out', ('change_texts', 'held_approves', 'held_question', 'release_state', 'waits_on'))
    caller ('build_preview', ('wait_lines',))
    caller ('cli_hold', ('cmd_hold',))
    caller ('cmd_seed_start', ('held_question', 'waits_on'))
    caller ('cmd_start', ('spend_hold',))
    caller ('gate_dependents', ('held',))
    caller ('seed_preview', ('wait_lines',))

### Call 19

Command:
    for f in edit_problems gate_slot _other_folders; do awk -v f="$f" '$0 ~ "^def "f"\\(" {p=1} p && /^def / && $0 !~ "^def "f"\\(" {p=0} p' plugins/factory/scripts/factory.py | grep -n "\bheld\b"; echo --; done
Exit: 0
Output:
    --
    11:    (317): with every slot held, memory is not read. Each wait says so once, on stderr, and the
    20:    start, fds, held, token, ticket_fd = time.monotonic(), [], None, None, None
    27:        while held is None:
    30:            held, free = _take_place(fds, place)
    31:            if held is None and not said and time.monotonic() - start < SLOT_GRACE:
    36:            if (held is not None or free) and _short_of_memory():
    37:                if held is not None:
    38:                    _unlock(fds[held])
    39:                    held = None
    48:            if held is None:
    64:            yield held, waited
    66:            _unlock(fds[held])
    --
    7:        held = seed_ids(folder) if folder.is_dir() else None
    8:        if held is None:
    11:            if held != ids:
    13:                    f"{lead}'s folder holds another group ({', '.join(held)}): run seed {lead} "
    16:        elif shared := [i for i in ids if i in held]:
    --

### Call 20

Command:
    grep -n "keyword\.\|\btime\.\|\bre\.\|\bPath\b" /tmp/move338/body.py | awk -F: '{print $2}' | grep -o "keyword\.\|time\.\|re\.\|Path" | sort | uniq -c; grep -n "keyword" plugins/factory/scripts/factory.py; grep -n "what a build waits on (291)" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
       1 Path
       3 re.
       3 time.
    113:import keyword
    1886:# ---------------------------------------------------------------- what a build waits on (291)
    1887-#
    1888-# `start` reads a change's (or a seed draft's) `depends_on:` against the open changes and the
    1889-# base branch's `Close` commits, and proposes the open changes whose diffs touch a path it names,
    1890-# each with its overlap's measure (302); its question puts the hold first only when a wait's
    1891-# `hold` is true (`depends_on`, the same code, or an unread path), offers it typed otherwise, and
    1892-# `hold`, after the yes, records it.
    1893-
    1894-# The hold's record: the ids the change waits on, and when it was held. `factory_records.py`

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    def sub(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    sub("import keyword\n", "")
    sub("""# ---------------------------------------------------------------- what a build waits on (291)
    #
    # `start` reads a change's (or a seed draft's) `depends_on:` against the open changes and the
    # base branch's `Close` commits, and proposes the open changes whose diffs touch a path it names,
    # each with its overlap's measure (302); its question puts the hold first only when a wait's
    # `hold` is true (`depends_on`, the same code, or an unread path), offers it typed otherwise, and
    # `hold`, after the yes, records it.
    """, """# ---------------------------------------------------------------- what a build waits on (291)
    # The code is `holding.py`'s, its docstring the rules; its constants stay here, for the pins.
    """)
    sub('''    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py or
        parking.py uses them, so a test's stand-in reaches it.''', '''    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py,
        parking.py or holding.py uses them, so a test's stand-in reaches it.''')
    sub('''parking = _load_parking()
    ''', '''parking = _load_parking()


    def _load_holding():
        """`holding.py`, beside this file: what a build waits on and the hold (`runs/held.md`,
        `hold`), its docstring their rules, kept apart so a change to them needn't reopen this whole
        file. Loaded by path, never imported, and bound to a live view of this module's globals as
        `factory`."""
        spec = importlib.util.spec_from_file_location(
            "factory_holding", Path(__file__).resolve().parent / "holding.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        return mod


    holding = _load_holding()
    ''')
    p.write_text(s)
    EOF
    grep -n "^def \|^[A-Z_]* = \|^# ---" plugins/factory/scripts/factory.py | sed -n '/what a build waits/,+30p'
Exit: 0
Output:
    1908:DEP_ID_RE = re.compile(r"[^\s\[\],'\"]+")
    1909:DEP_ITEM_RE = re.compile(r"^\s+-\s*(\S.*?)\s*$")
    1910:NAMED_SPAN_RE = re.compile(r"`([^`\n]+)`")
    1911:NAMED_TOKEN_RE = <redacted>
    1912:NAMED_EXT_RE = re.compile(r"\w\.[A-Za-z0-9]+$")
    1915:def depends_ids(text: str) -> list[str]:
    1938:SYMBOL_SPAN_RE = re.compile(r"^(?:[A-Za-z_]\w*\.)*([A-Za-z_]\w*)(?:\(\))?$")
    1940:ITALIC_RE = re.compile(r"(?<![*\w])\*(?![\s*])((?:[^*\n]|\n(?![ \t]*\n))+?)(?<!\s)\*(?![*\w])")
    1942:CODE_STAR = "\0"
    1943:HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
    1944:FENCE_RE = re.compile(r"^\s*(```|~~~)")
    1945:DEF_RE = re.compile(
    1948:TOP_NAME_RE = re.compile(r"^([A-Za-z_]\w*)\s*(?::(?!:)|=(?!=))")
    1949:DATA_SUFFIXES = (".toml", ".yaml", ".yml", ".json")
    1952:HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+", re.M)
    1955:def cmd_start(root: Path, ident: str, purpose: str) -> int:
    1979:def _start_out(root: Path, ident: str, purpose: str) -> tuple[dict, Path | None]:
    2068:def cli_start(root: Path, args) -> int:
    2075:def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
    2089:def read_rounds(

### Call 22

Command:
    cat > /tmp/move338/head.py <<'EOF'
    """holding — what a factory build waits on, and the hold, apart from `factory.py` (338).

    `start` reads a change's (or a seed draft's) `depends_on:` against the open changes and the base
    branch's `Close` commits, and proposes the open changes whose diffs touch a path its intent or
    spec names, each with its overlap's measure (302): how many lines it adds and removes, whether the
    edit is layout only, and which of the symbols the texts name its hunks reach (`waits_on()`, the
    overlap measure under it). A wait holds, and the question puts the hold first, only for
    `depends_on`, the same code (a named symbol the open change's diff reaches, never a rewrap) or a
    path git couldn't read; any other overlap is shown, offered typed, and left to the landing train.
    The full rule is `waits_on()`'s docstring, where the build skill and the factory README point.

    After the person's yes, `hold` records it: the change's `depends_on:` set to what it waits on, and
    `runs/held.md`, its lines `HELD:` (the ids), `SINCE:` (a UTC stamp) and, for a hold whose answer
    approved the run (303), `APPROVES:` (`build`, or `spec` for a Tier 2 at `stage: plan`), `RUN:` (the
    digest of the run `start` showed, `run_digest()`) and `SEEN:` (the overlaps the yes saw beside what
    it holds on, which a release never reads as a new wait). The records ledger vouches for an
    approving hold before it is written. A hold stands only where no builder has started (`HOLDS`),
    never under autopilot.

    `hold --release` spends an approving hold on the one run it approved, adding `RELEASED:`, vouched
    before it is written, only when `release_state()` says it starts: the record vouched and unspent,
    every id it waits on closed, no wait the yes didn't weigh, the run as it stands the one approved,
    and the change still where a hold stands, with no restart, upgrade or reask. `hold --wait` writes
    nothing: it reads what the hold waits on every `HOLD_POLL` seconds, for at most `HOLD_WAIT`
    seconds, then prints `start`'s reading of the release. `start` spends the yes of an approving hold
    that doesn't start before the question a stop asks, so the answer to that question wins.

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is one of the hold's named entries or only code here calls it; anything `factory.py`
    or another of its modules also calls stays there. So `factory.py` keeps every constant, regex and
    path this code reads (`factory_records.py`'s copies of `HELD` and its regexes are pinned against
    `factory.py`'s globals), `depends_ids()`, which the gate queue and the seed path read too, and the
    `hold` command's adapter in its registry.

    `factory.py` loads this file by path and binds `factory` here to a live view of its own names right
    after, as it does `parking.py` (the factory never imports `sdlc.py`, and neither does this file).
    Every name this code shares with the rest of the script is read as `factory.<name>` when it runs,
    so a test's stand-in on the loaded `factory` module (its `HOLD_WAIT`, its `_start_out`) reaches it;
    `factory.py` calls `holding.<name>`, its modules `factory.holding.<name>`, and the tests
    `factory.holding.<name>`. `factory` is unbound while this file loads, so nothing evaluated at load
    may read it.
    """

    from __future__ import annotations

    import keyword
    import re
    import time
    from pathlib import Path

    factory = None


    EOF
    cat /tmp/move338/head.py /tmp/move338/body.py > plugins/factory/scripts/holding.py && uv run --group dev ruff format plugins/factory/scripts/holding.py plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts/holding.py plugins/factory/scripts/factory.py
Exit: 1
Output:
    598 |     fast = factory._base_command(root, base, "round_check") if base else None
    599 |     if base is None or factory.run_digest(factory._run_fields(root, tier), factory._base_check(root, base),
    600 |                                   factory._sensitive(root, base), fast) != record["run"]:  # fmt: skip
        |                                                                                                     ^^
    601 |         why.append(
    602 |             "the run the yes approved is not the run that would start now: the base branch's "
        |

    E501 Line too long (106 > 100)
       --> plugins/factory/scripts/holding.py:784:101
        |
    782 |     if out["refusals"]:
    783 |         return factory.emit(out, 1)
    784 |     if run and run != factory.run_digest(factory._run_fields(root, tier), factory._base_check(root, base),
        |                                                                                                     ^^^^^^
    785 |                                  factory._sensitive(root, base),
    786 |                                  factory._base_command(root, base, "round_check")):  # fmt: skip
        |

    Found 7 errors.

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(path, pairs):
        p = Path(path); s = p.read_text()
        for old, new in pairs:
            assert s.count(old) == 1, old
            s = s.replace(old, new)
        p.write_text(s)
    fix("plugins/factory/scripts/factory.py", [('''    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py,
        parking.py or holding.py uses them, so a test's stand-in reaches it. The factory's own, as `sdlc.py`'s is
        its: the factory never imports `sdlc.py`."""''', '''    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py,
        parking.py or holding.py uses them, so a test's stand-in reaches it. The factory's own, as
        `sdlc.py`'s is its: the factory never imports `sdlc.py`."""''')])
    fix("plugins/factory/scripts/holding.py", [
    ('''        f"the hold {opens}sets {factory._listed(on)} on its depends_on:; once they have all closed, this "
            f"answer starts''', '''        f"the hold {opens}sets {factory._listed(on)} on its depends_on:; once they have all "
            f"closed, this answer starts'''),
    ('''    for key, regex in (("since", factory.SINCE_RE), ("approves", factory.APPROVES_RE), ("run", factory.RUN_RE),
                           ("released", factory.RELEASED_RE)):  # fmt: skip''',
    '''    for key, regex in (("since", factory.SINCE_RE), ("approves", factory.APPROVES_RE),
                           ("run", factory.RUN_RE), ("released", factory.RELEASED_RE)):  # fmt: skip'''),
    ('''        why.append(f"{factory.HELD.as_posix()} isn't one the script wrote: the records ledger doesn't "
                       "vouch for it")  # fmt: skip''',
    '''        why.append(f"{factory.HELD.as_posix()} isn't one the script wrote: the records ledger "
                       "doesn't vouch for it")  # fmt: skip'''),
    ('''    if base is None or factory.run_digest(factory._run_fields(root, tier), factory._base_check(root, base),
                                      factory._sensitive(root, base), fast) != record["run"]:  # fmt: skip''',
    '''    if base is None or factory.run_digest(
            factory._run_fields(root, tier), factory._base_check(root, base),
            factory._sensitive(root, base), fast,
        ) != record["run"]:  # fmt: skip'''),
    ('''    if run and run != factory.run_digest(factory._run_fields(root, tier), factory._base_check(root, base),
                                     factory._sensitive(root, base),
                                     factory._base_command(root, base, "round_check")):  # fmt: skip''',
    '''    if run and run != factory.run_digest(
            factory._run_fields(root, tier), factory._base_check(root, base),
            factory._sensitive(root, base), factory._base_command(root, base, "round_check"),
        ):  # fmt: skip'''),
    ])
    EOF
    uv run --group dev ruff format plugins/factory/scripts/holding.py plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts/ && git diff --stat
Exit: 0
Output:
    2 files left unchanged
    E501 Line too long (111 > 100)
       --> plugins/factory/scripts/holding.py:145:101
        |
    143 |     sets = (
    144 |         f"the hold {opens}sets {factory._listed(on)} on its depends_on:; once they have all "
    145 |         f"closed, this answer starts {what} with no second question; it stops and asks instead if fresh can't "
        |                                                                                                     ^^^^^^^^^^^
    146 |         "bring the change up to date, if the base branch's factory config or gate has changed, "
    147 |         "or if a change it waits on was dropped."
        |

    Found 1 error.
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/holding.py"); s = p.read_text()
    old = '''        f"closed, this answer starts {what} with no second question; it stops and asks instead if fresh can't "
            "bring the change up to date, if'''
    new = '''        f"closed, this answer starts {what} with no second question; it stops and asks instead "
            "if fresh can't bring the change up to date, if'''
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ && uv run --group dev ruff check plugins/factory/scripts/ && git diff --stat
Exit: 0
Output:
    7 files left unchanged
    E501 Line too long (111 > 100)
       --> plugins/factory/scripts/holding.py:146:101
        |
    144 |         f"the hold {opens}sets {factory._listed(on)} on its depends_on:; once they have all "
    145 |         f"closed, this answer starts {what} with no second question; it stops and asks instead "
    146 |         "if fresh can't bring the change up to date, if the base branch's factory config or gate has changed, "
        |                                                                                                     ^^^^^^^^^^^
    147 |         "or if a change it waits on was dropped."
    148 |     )
        |

    Found 1 error.

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/holding.py"); s = p.read_text()
    old = '''        "if fresh can't bring the change up to date, if the base branch's factory config or gate has changed, "
            "or if a change it waits on was dropped."'''
    new = '''        "if fresh can't bring the change up to date, if the base branch's factory config or gate "
            "has changed, or if a change it waits on was dropped."'''
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ && uv run --group dev ruff check plugins/factory/scripts/ && git diff --stat && sed -n 136,152p plugins/factory/scripts/holding.py
Exit: 0
Output:
     tests/test_modules.py              | 122 +++++-
     tests/test_windows.py              |   1 +
     4 files changed, 153 insertions(+), 801 deletions(-)
        else:
            opens = ""
        what = (
            "only the spec-writer, whose draft is still shown and asked,"
            if spec_on_release
            else "this run"
        )
        sets = (
            f"the hold {opens}sets {factory._listed(on)} on its depends_on:; once they have all "
            f"closed, this answer starts {what} with no second question; it stops and asks instead "
            "if fresh can't bring the change up to date, if the base branch's factory config or gate "
            "has changed, or if a change it waits on was dropped."
        )
        hold = {"on": on, "answer": answer, "plain": plain_hold, "first": first,
                "approves": approves, "run": run}  # fmt: skip
        if not first:
            clause = (

### Call 26

Command:
    git diff -U0 plugins/factory/scripts/factory.py | grep "^+" ; wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py
Exit: 0
Output:
    +def _load_holding():
    +    """`holding.py`, beside this file: what a build waits on and the hold (`runs/held.md`,
    +    `hold`), its docstring their rules, kept apart so a change to them needn't reopen this whole
    +    file. Loaded by path, never imported, and bound to a live view of this module's globals as
    +    `factory`."""
    +    spec = importlib.util.spec_from_file_location(
    +        "factory_holding", Path(__file__).resolve().parent / "holding.py"
    +    )
    +    mod = importlib.util.module_from_spec(spec)
    +    spec.loader.exec_module(mod)
    +    mod.factory = _Names(globals())
    +    return mod
    +
    +
    +holding = _load_holding()
    +
    +
       10044 plugins/factory/scripts/factory.py
         844 plugins/factory/scripts/holding.py
       10888 total

### Call 27

Command:
    git mv tests/test_factory.py tests/test_holding.py && python3 - <<'EOF'
    import re
    from pathlib import Path
    N = """waits_on dep_states _change_trees change_texts named_paths named_symbols symbol_spans
    _md_spans _string_after _code_spans _hunks overlap_of _names_span _tracked held held_record
    held_approves held_question wait_text _measure_text wait_lines release_state spend_hold
    hold_release _pause hold_wait cmd_hold set_depends _id_key""".split()
    rx = re.compile(r"(?<![\w.])factory\.(" + "|".join(N) + r")\b(?!\.)")
    for f in ["plugins/factory/scripts/landing.py", "tests/test_holding.py", "tests/test_factory_seed.py",
              "tests/test_land.py", "tests/test_modules.py"]:
        p = Path(f); s = p.read_text()
        s2, n = rx.subn(r"factory.holding.\1", s)
        if f == "tests/test_holding.py":
            old = 'monkeypatch.setattr(factory, "_pause", pause)'
            assert s2.count(old) == 1
            s2 = s2.replace(old, 'monkeypatch.setattr(factory.holding, "_pause", pause)')
        p.write_text(s2); print(f, n)
    EOF
    uv run --group dev ruff format tests plugins && uv run --group dev ruff check tests plugins && git diff -U0 plugins/factory/scripts/landing.py | grep "^[-+]"
Exit: 0
Output:
    plugins/factory/scripts/landing.py 5
    tests/test_holding.py 45
    tests/test_factory_seed.py 6
    tests/test_land.py 1
    tests/test_modules.py 5
    4 files reformatted, 193 files left unchanged
    E501 Line too long (101 > 100)
        --> tests/test_modules.py:2131:101
         |
    2129 |     root = _wait_repo(tmp_path)
    2130 |     ids = ["288", "289", "290", "291", "777"]
    2131 |     theirs = [i for i, state, _ in factory.holding.dep_states(root, "main", ids, "008-reopen-drafts")
         |                                                                                                     ^
    2132 |               if state == "waits"]  # fmt: skip
    2133 |     a = sdlc.analyze(root)
         |

    Found 1 error.
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 28

Command:
    N='waits_on|dep_states|_change_trees|change_texts|named_paths|named_symbols|symbol_spans|_md_spans|_string_after|_code_spans|_hunks|overlap_of|_names_span|_tracked|held|held_record|held_approves|held_question|wait_text|_measure_text|wait_lines|release_state|spend_hold|hold_release|_pause|hold_wait|cmd_hold|set_depends|_id_key'; grep -rnE "factory\.($N)\b" tests plugins scripts .sdlc/*.py | grep -v "factory\.holding\.\|factory\.parking\." ; git status --short; git diff --stat
Exit: 0
Output:
    tests/test_holding.py:1206:    assert "yes, build once" in " ".join(factory.held_question.__doc__.split())
     M .sdlc/function-heat.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_factory_seed.py
    RM tests/test_factory.py -> tests/test_holding.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_windows.py
    ?? .sdlc/work/338-holding-module/
    ?? plugins/factory/scripts/holding.py
     .sdlc/function-heat.py             |   1 +
     plugins/factory/scripts/factory.py | 830 ++-----------------------------------
     plugins/factory/scripts/landing.py |  14 +-
     tests/test_factory_seed.py         |  14 +-
     tests/test_holding.py              |  94 +++--
     tests/test_land.py                 |   2 +-
     tests/test_modules.py              | 137 +++++-
     tests/test_windows.py              |   1 +
     8 files changed, 231 insertions(+), 862 deletions(-)

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_holding.py"); s = p.read_text()
    for n in ("waits_on", "cmd_hold", "held_question"):
        s = s.replace(f"factory.{n}.__doc__", f"factory.holding.{n}.__doc__")
    p.write_text(s)
    p = Path("tests/test_modules.py"); s = p.read_text()
    old = '''    theirs = [i for i, state, _ in factory.holding.dep_states(root, "main", ids, "008-reopen-drafts")
                  if state == "waits"]  # fmt: skip'''
    new = '''    theirs = [i for i, state, _ in factory.holding.dep_states(root, "main", ids,
                                                                  "008-reopen-drafts")
                  if state == "waits"]  # fmt: skip'''
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff format tests plugins && uv run --group dev ruff check tests plugins && git diff plugins/factory/scripts/landing.py
Exit: 0
Output:
    -        states = factory.dep_states(root, base, record["on"], name)
    +        states = factory.holding.dep_states(root, base, record["on"], name)
             if any(s == "waits" for _, s, _ in states):
                 continue
    -        approves = factory.held_approves(folder)
    +        approves = factory.holding.held_approves(folder)
             item: dict = {"change": name, "approves": approves}
             if approves:
                 ident = factory.DIR_RE.match(name).group(1)
                 start, _ = factory._start_out(t["tree"], ident, "build")
    -            state = None if start["refusals"] else factory.release_state(t["tree"], folder, start)
    +            state = (
    +                None
    +                if start["refusals"]
    +                else factory.holding.release_state(t["tree"], folder, start)
    +            )
                 item["starts"] = bool(state and state["starts"])
                 item["why"] = state["why"] if state else start["refusals"]
             found.append(item)
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 30

Command:
    uv run --group dev pytest -q -n auto tests/test_modules.py
Exit: 1
Output:
    .......F................................................................ [ 51%]
    ....................................................................     [100%]
    =================================== FAILURES ===================================
    __________________ test_the_docs_point_to_the_holding_module ___________________
    [gw16] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/338-holding-module/.venv/bin/python

        def test_the_docs_point_to_the_holding_module() -> None:
            """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
            its docstring: neither names a function it defines but `waits_on()` and `spend_hold()`."""
            functions = set(_functions(_tree(HOLDING_PY))) - {"waits_on", "spend_hold"}
            for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
                text = path.read_text(encoding="utf-8")
    >           assert "holding.py" in text, f"{path.name} doesn't name holding.py"
    E           AssertionError: README.md doesn't name holding.py
    E           assert 'holding.py' in '# sdlc-factory — agents for the change loop, optional\n\nA companion to the `sdlc` plugin. `sdlc` on its own is **man...he idea behind zazencodes\' "Software\nFactory for Claude Code"; no text of it is us

    tests/test_modules.py:723: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_docs_point_to_the_holding_module - Ass...
    1 failed, 139 passed in 2.04s

### Call 31

Command:
    grep -n "parking.py" plugins/factory/README.md AGENTS.md && sed -n 1000,1016p plugins/factory/README.md
Exit: 0
Output:
    AGENTS.md:403:`plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    plugins/factory/README.md:344:  are `scripts/parking.py`'s docstring.
    plugins/factory/README.md:1010:list live in `scripts/parking.py`, loaded and bound the same way. Its docstring is the park's

    Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
    `scripts/autopilot.py`, loaded and bound the same way, so `[review] sensitive` can name it too.

    The evidence check (the session's calls read from its stream, the record `agent` writes, its
    redaction, a reply's citations, the refusals' words and `evidence_problems()`, the one judge)
    lives in `scripts/evidence.py`, loaded and bound the same way. Its docstring is the evidence
    rules: change a rule there, not here.

    The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
    list live in `scripts/parking.py`, loaded and bound the same way. Its docstring is the park's
    rules and what `ready` lists: change a rule there, not here.

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, and `claude`) gets its environment from one helper,
    `child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual

### Call 32

Command:
    sed -n 398,408p AGENTS.md
Exit: 0
Output:
    (`prechecked()`, so it names `precheck` before `handback`), and the vouched answered and directed
    round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the clock only
    for a park (`now`, which its caller may give): a host's check exiting the base branch's
    `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops, by the rules
    `plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    `ready`'s list; every host command and agent session the factory starts gets its environment
    from `child_env()`, which leaves out the loops' markers and starts from `host_env()`, the
    environment without the plugin's own virtual environment that core's host commands get too (332),
    and every git call either script makes gets `git_env()`, `host_env()` with the call's own values
    over it, so a hook git fires finds the person's `python` (333);

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); s = p.read_text()
    old = """`plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    `ready`'s list; every host command"""
    new = """`plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    `ready`'s list; what a build waits on and the hold (`runs/held.md`, `hold`) live in
    `plugins/factory/scripts/holding.py`, its docstring their rules, loaded and bound the same way;
    every host command"""
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    p = Path("plugins/factory/README.md"); s = p.read_text()
    old = """rules and what `ready` lists: change a rule there, not here.
    """
    new = """rules and what `ready` lists: change a rule there, not here.

    What a build waits on (`depends_on:` and the open changes that touch what it names, with each
    overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    in `scripts/holding.py`, loaded and bound the same way. Its docstring is the hold's rules: change
    a rule there, not here.
    """
    assert s.count(old) == 1; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "docs_point"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 136 deselected in 0.32s

### Call 34

Command:
    uv run --group dev pytest -q -n auto tests/test_holding.py tests/test_modules.py tests/test_factory_seed.py tests/test_land.py tests/test_windows.py tests/test_function_heat.py
Exit: 1
Output:
                path: [
                    {"name": name, "commits": 10**6, "lines": 10**6}
                    for name, _, _ in heat.functions((ROOT / path).read_text(encoding="utf-8"))
                ]
                for path in heat.FILES
            }
            # The longest names, so whichever `rank()` keeps, the output is no longer than this.
            by_file = {path: sorted(rows, key=lambda r: -len(r["name"]))[: heat.TOP]
                       for path, rows in by_file.items()}  # fmt: skip
            text = heat.rows(by_file)
            assert len(text.splitlines()) == 2 * heat.TOP * len(heat.FILES)
    >       assert len(text) + 1 < retro.EVIDENCE_LIMIT
    E       assert (20865 + 1) < 20000
    E        +  where 20865 = len('{"name": "scripts/sdlc.py::_findings_from_text", "value": 1000000, "unit": "commits"}\n{"name": "scripts/sdlc.py::_fi..."unit": "commits"}\n{"name": "plugins/factory/scripts/autopilot.py::write_summary", "valu
    E        +  and   20000 = retro.EVIDENCE_LIMIT

    tests/test_function_heat.py:133: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
    1 failed, 721 passed in 65.83s (0:01:05)

### Call 35

Command:
    cat > /tmp/move338/heat_sizes.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    ROOT = Path.cwd()
    spec = importlib.util.spec_from_file_location("heat", ROOT / ".sdlc" / "function-heat.py")
    heat = importlib.util.module_from_spec(spec); spec.loader.exec_module(heat)
    for top in (12, 11, 10):
        by_file = {p: sorted(({"name": n, "commits": 10**6, "lines": 10**6}
                   for n, _, _ in heat.functions((ROOT / p).read_text(encoding="utf-8"))),
                   key=lambda r: -len(r["name"]))[:top] for p in heat.FILES}
        print("TOP", top, len(heat.rows(by_file)) + 1)
    EOF
    uv run --group dev python /tmp/move338/heat_sizes.py
Exit: 0
Output:
    TOP 12 20866
    TOP 11 19156
    TOP 10 17446

### Call 36

Command:
    grep -n "^SINCE_RE\|^FENCE_RE" plugins/factory/scripts/factory.py
Exit: 0
Output:
    1895:SINCE_RE = re.compile(r"^SINCE: (\S+)\s*$")
    1944:FENCE_RE = re.compile(r"^\s*(```|~~~)")
    5832:SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    8272:FENCE_RE = re.compile(r"^\s*(```|~~~)")

### Call 37

Command:
    uv run --group dev pytest -q -n auto tests/test_holding.py tests/test_modules.py tests/test_factory_seed.py tests/test_land.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 40%]
    ........................................................................ [ 50%]
    ........................................................................ [ 60%]
    ........................................................................ [ 70%]
    ........................................................................ [ 80%]
    ........................................................................ [ 90%]
    .................................................................        [100%]
    713 passed in 51.55s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_function_heat.py::test_heat_reads_every_factory_module
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.01s

### Call 39

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    399 files already formatted

### Call 40

Command:
    git diff HEAD --find-renames --stat -- tests/test_factory.py tests/test_holding.py
Exit: 0
Output:
     tests/{test_factory.py => test_holding.py} | 103 +++++++++++++++--------------
     1 file changed, 55 insertions(+), 48 deletions(-)

## Run 2

Session: f9f9d54b-5f39-453a-b10c-6787d40ac951
Task: decided

### Call 1

Command:
    cat .sdlc/work/338-holding-module/decisions.md; grep -n "^TOP\|cut so every" -B1 -A1 .sdlc/function-heat.py
Exit: 0
Output:
    # Decisions

    - [x] D1 (builder round 1, blocking): With `holding.py` in `.sdlc/function-heat.py`'s `FILES`, the heat output at its widest is 20,866 characters, over `retro.EVIDENCE_LIMIT` (20,000). Lower `TOP` from 12 to 11? Recommend lowering `TOP` to
      - OPTION: lower `TOP` to 11 — 19,156 characters at the widest, under the limit; each file shows 11 functions instead of 12
      - OPTION: raise `EVIDENCE_LIMIT` in `scripts/retro.py` — every file keeps 12 functions; it changes what core's retrospective accepts from every indicator, for one file of this repo
      - OPTION: leave `holding.py` out of `FILES` — no limit moves; `test_heat_reads_every_factory_module` fails, and R10 is unmet
      - WHY: the spec's boundary puts both `TOP` and the limit with the person; `TOP` is this repo's own indicator setting, and the limit is core's
    43-]
    44:# Each file's top, cut so every file's rows at their widest stay under the retrospective's
    45-# `EVIDENCE_LIMIT` (pinned by `tests/test_function_heat.py`).
    46:TOP = 12
    47-DEFAULT_BASE = "main"

### Call 2

Command:
    grep -rn "TOP\b" tests/test_function_heat.py | head; grep -rn "12 functions\|top 12\|TOP = 12" --include=*.md --include=*.py . | grep -v "^./.venv" | head
Exit: 0
Output:
    tests/test_function_heat.py:129:    by_file = {path: sorted(rows, key=lambda r: -len(r["name"]))[: heat.TOP]
    tests/test_function_heat.py:132:    assert len(text.splitlines()) == 2 * heat.TOP * len(heat.FILES)
    (eval):1: no matches found: --include=*.md

### Call 3

Command:
    uv run --group dev pytest -q tests/test_function_heat.py
Exit: 0
Output:
    .........                                                                [100%]
    9 passed in 2.92s

### Call 4

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 338
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/338-holding-module/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

