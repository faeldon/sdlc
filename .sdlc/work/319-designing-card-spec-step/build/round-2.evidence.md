# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b55745ee-02d5-40cf-91da-0b853ffaed6e
Task: rework

### Call 1

Command:
    grep -n "person, revise\|(person, recheck\|REVISE_RE\|revise" scripts/factory_records.py | head -20; grep -n "person, revise\|def.*revise\|REVISE" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    54:# The person's words for a revised spec draft, in `decisions.md`: `R<k>` ids of their own, never a
    56:REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    6650:REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    7128:            return f"{revise} isn't a `- [x] {revise} (person, revise): …` line in decisions.md"
    9318:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    9341:            f"{revise} isn't a `- [x] {revise} (person, revise): …` line in decisions.md"

### Call 2

Command:
    grep -n "def next_action" scripts/board.py; sed -n "$(grep -n 'def next_action' scripts/board.py | cut -d: -f1),+140p" scripts/board.py | grep -n "spec\|plan\|stage ==\|factory\|return" | head -60
Exit: 0
Output:
    104:        return f"sdlc.py gate {entry['id']}, once its gate's fault is fixed"
    106:        return f"{decide}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
    107:    if entry.get("decision") and stage == "test":
    108:        return "/sdlc:ship, or /sdlc-factory:land with the others ready"
    109:    if entry["mode"] == "factory" and stage in ("design", "build") and entry.get("built"):
    110:        return "the factory is building it: wait for its decision"
    113:        return f"the gate is red: read build/gate.md, fix it, then sdlc.py gate {entry['id']}"
    115:        # A change held until what it waits on lands (291): the wait, then the factory's build.
    116:        return step
    117:    if stage == "plan":
    118:        return "/sdlc:spec" if tier == 2 else "plan mode, then build it"
    119:    if stage == "design":
    120:        return "plan mode, then build it"
    121:    if stage == "build":
    122:        return "build it, then /sdlc:ship"
    123:    return "/sdlc:ship"
    130:        return None
    134:        return None
    137:        return None
    138:    return target

### Call 3

Command:
    sed -n 980,1002p scripts/board.py; grep -n "PRECEDENCE\|^BOTH" tests/test_board.py | head
Exit: 0
Output:
            return "the factory is building it: wait for its decision"
        gate = entry.get("gate")
        if gate and gate["current"] and gate["verdict"] == "FAIL":
            return f"the gate is red: read build/gate.md, fix it, then sdlc.py gate {entry['id']}"
        if step := sdlc.held_step(entry):
            # A change held until what it waits on lands (291): the wait, then the factory's build.
            return step
        if stage == "plan":
            return "/sdlc:spec" if tier == 2 else "plan mode, then build it"
        if stage == "design":
            return "plan mode, then build it"
        if stage == "build":
            return "build it, then /sdlc:ship"
        return "/sdlc:ship"


    1410:PRECEDENCE = [
    1470:BOTH = {
    1511:    [(PRECEDENCE[i], PRECEDENCE[j]) for i in range(len(PRECEDENCE))
    1512:     for j in range(i, len(PRECEDENCE))],

### Call 4

Command:
    sed -n 1400,1560p tests/test_board.py
Exit: 0
Output:
        """2026-11-17-70: the next step follows the `needs you:` line, so an escalation that still
        needs `decide D2` names it before ship or land; one with nothing to decide names ship."""
        folder = _escalated(repo, "033-esc-open", "test", commit=["src/h.py"])
        _write(folder / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): page at 50 → decided: 50\n"
               "- [ ] D2 (builder round 1, blocking): keep drafts 30 days?\n")  # fmt: skip
        card = _cards(repo)["033-esc-open"]
        assert card["needs"] == ["decide D2"] and card["column"] == "needs-you"
        assert card["next"] == (
            "/sdlc-factory:decide 033 for D2, then /sdlc:ship, or /sdlc-factory:land with the others "
            "ready"
        )
        _write(folder / "decisions.md", TICKED)
        card = _cards(repo)["033-esc-open"]
        assert card["needs"] == [] and card["next"].startswith("/sdlc:ship")


    @pytest.mark.portable
    def test_a_decision_counts_on_the_track_only_at_its_stage(repo) -> None:
        """Nit 2026-11-17-22: a change put back to `build` with its `decision.md` still there shows

### Call 5

Command:
    grep -n "def test_an_upgrade_pauses_the_step_track" -A30 tests/test_board.py; grep -n "^PAUSES" -A3 scripts/factory_records.py
Exit: 0
Output:
    872-    a run with none reads as before."""
    873-    stuck, line = "code: src/a.py:1: rename a", "R4: judged by eye, no test can show it"
    874-    folder = _run_at(repo, "approve", rnd=2)
    875-    card = _cards(repo)["016-draft-tags"]
    876-    assert card["progress"]["early"] is None
    877-    assert card["progress"]["steps"][-1]["label"] == "approve"
    878-    out = {"next": "approve", "round": 2, "limit": 3, "reviewers": FULL, "stuck": [stuck],
    879-           "untestable": [line]}  # fmt: skip
    880-    _write(folder / factory.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
    881-    card = _cards(repo)["016-draft-tags"]
    882-    progress = card["progress"]
    883-    assert progress["early"] == {"stuck": [stuck], "untestable": [line]}
    884-    assert _states(card) == TRACKS["approve"] and progress["step"] == "approve"
    885-    assert progress["steps"][-1]["label"] == "approve (stuck, untestable)"
    886-    out["untestable"] = []
    887-    _write(folder / factory.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
    171:PAUSES = ("decide", "move", "upgrade", "spec")
    172-# A run upgraded to Tier 2 part way: `build/round-<P>.upgraded.md`, round P the upgraded run's
    173-# first, which `upgraded_build()` reads.
    174-UPGRADED_FILE_RE = re.compile(r"^round-(\d+)\.upgraded\.md$")

### Call 6

Command:
    sed -n 800,856p tests/test_board.py
Exit: 0
Output:
    @pytest.mark.portable
    @pytest.mark.parametrize("step", list(TRACKS))
    def test_a_factory_card_shows_its_step_track(repo, step) -> None:
        """R4: the record's step is current, those before it done, those after it to do."""
        _run_at(repo, step, None if step in ("decide", "done") else 1, after="review")
        progress = _cards(repo)["016-draft-tags"]["progress"]
        assert [s["name"] for s in progress["steps"]] == list(board.TRACK)
        assert [s["state"] for s in progress["steps"]] == TRACKS[step]
        assert progress["step"] == step and progress["limit"] == 3
        labels = {s["name"]: s["label"] for s in progress["steps"]}
        assert (labels["gate"] == "fixing") == (step == "fix")
        if step in ("decide", "done"):
            assert progress["elapsed"] is None and progress["fraction"] is None, "no bar"
        else:
            assert progress["elapsed"] >= 0 and progress["round"] == 1


    @pytest.mark.portable
    @pytest.mark.parametrize("step", ["upgrade", "spec"])

### Call 7

Command:
    uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track -q 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: assert ('paused' == 'current'
    E
    E         - current
    E         + paused)
    E       AssertionError: assert ('spec' == 'build'
    E
    E         - build
    E         + spec)
    E       AssertionError: assert ('spec' == 'build'
    E
    E         - build
    E         + spec)
    3 failed in 9.57s

### Call 8

Command:
    grep -n '^DECISIONS\|"decisions.md"' scripts/factory_records.py | head -5; sed -n 9318,9345p plugins/factory/scripts/factory.py
Exit: 0
Output:
        folder = seed_folder(main, seed)
        rel = folder.relative_to(main).as_posix()
        text, meta, title = _seed_draft(folder)
        refusals = []
        if not folder.is_dir():
            refusals.append(f"no seed folder {rel}: run seed {seed} first")
        elif text is None:
            refusals.append(f"no draft intent.md in {rel}: draft the intent first")
        elif meta.get("tier") != "2":
            refusals.append(f"the draft is tier {meta.get('tier')}: only a Tier 2 has a spec")
        if not refusals and (why := prompt_refusal("spec")):
            refusals.append(why)
        words = read_revision(folder, revise) if revise and not refusals else None
        if revise and not refusals and words is None:
            refusals.append(
                f"{revise} isn't a `- [x] {revise} (person, revise): …` line in decisions.md"
            )
        sessions = folder / "runs" / "spec-writer.sessions"
        resumed = bool(revise or recheck)
        ids = sessions.read_text(encoding="utf-8").split() if sessions.is_file() else []

### Call 9

Command:
    grep -n "specifying\` while the newest" -B2 -A4 scripts/factory_records.py
Exit: 0
Output:
    1831-    heading title), `tier` (the draft's `tier:` line, as text), `state` and `since`, and
    1832-    `problems`, one line for each file that won't read. `state` is one of SEED_STATES, by the rule
    1833:    `specifying()` applies to a change: `intent` with no draft; `specifying` while the newest
    1834-    spec-writer session has no `runs/costs.jsonl` row and its sessions file is younger than
    1835-    AGENT_TIMEOUT at `now` (`since` that file's mtime); `waits` for a Tier 1's draft, or a Tier 2's
    1836-    `runs/spec-draft.md`; else `undrafted`. A draft whose tier won't read follows a Tier 2's rule.
    1837-    Never raises on a file's contents."""

### Call 10

Command:
    ls plugins/factory/skills/ && uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step -q
Exit: 1
Output:
            running or its draft in."""
            folder = _change(repo, "029-spec-upgraded", 2, "plan", "Upgraded")
            _write(folder / "spec.md", "# spec\n\n<Numbered requirements.>\n<Design.>\n")
            _write(folder / "runs" / "builder.sessions", "s-0\n")
            _write(folder / "runs" / "spec-writer.sessions", "s-1\n")
            out = {"next": "spec", "round": 2, "limit": 3, "reviewers": FULL}
            _write(folder / factory.STEP, factory.step_text(out, "2026-11-17T10:00:00Z", "upgrade"))
            if drafted:
                _write(folder / "runs" / "costs.jsonl", '{"session": "s-1", "role": "spec-writer"}\n')
                _write(folder / "runs" / "spec-draft.md", "# d\n")
            progress = _cards(repo)["029-spec-upgraded"]["progress"]
    >       assert progress["kind"] == "build" and progress["step"] == "spec" and progress["paused"]
                   ^^^^^^^^^^^^^^^^
    E       TypeError: 'NoneType' object is not subscriptable

    tests/test_board.py:1068: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track[False]
    FAILED tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track[True]
    2 failed, 200 passed, 54 skipped in 11.82s

### Call 11

Command:
    uv run --group dev pytest tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track tests/test_board.py::test_a_designing_card_shows_its_spec_step -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 8.96s

### Call 12

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py tests/test_board_browser.py tests/test_factory_seed.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .....ss...sss...s....ssss....................................s..s......s [ 11%]
    .......................................ss..s...sss............ss....ss.s [ 22%]
    ssss.ss..................sss................sssssss........sss.....s.ss. [ 33%]
    ss....s..........sss.................................................... [ 44%]
    .....................................................................ss. [ 55%]
    ........................................................................ [ 66%]
    ........................................................................ [ 78%]
    ........................................................................ [ 89%]
    ......................................................................   [100%]
    592 passed, 54 skipped in 151.14s (0:02:31)

### Call 13

Command:
    uv run --group dev ruff check scripts/board.py scripts/factory_records.py tests/test_board.py && uv run --group dev ruff format --check scripts/board.py scripts/factory_records.py tests/test_board.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unformatted: File would be reformatted
       --> scripts/factory_records.py:508:21
        |
    507 |             and any(
        -                 map(REVISION_RE.match,
        -                     ledger.read_text(encoding="utf-8", errors="replace").splitlines())
    508 +                 map(
    509 +                     REVISION_RE.match,
    510 +                     ledger.read_text(encoding="utf-8", errors="replace").splitlines(),
    511 +                 )
    512 |             )  # fmt: skip
        |

    1 file would be reformatted, 2 files already formatted

### Call 14

Command:
    uv run --group dev ruff check scripts/board.py scripts/factory_records.py tests/test_board.py && uv run --group dev ruff format --check scripts/board.py scripts/factory_records.py tests/test_board.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

### Call 15

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py tests/test_factory_seed.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .s.....s..sss.s.s..s.s.s.s.s............................................ [ 11%]
    ....s..........................s.s..........................sss....s.s.s [ 22%]
    ssssssssss.s.s.s..................s.s.s......s.s.s....s.s.s.....s.ssss.. [ 33%]
    ......s..s.ss........................................................... [ 45%]
    ........................................................................ [ 56%]
    ......ss................................................................ [ 67%]
    ........................................................................ [ 78%]
    ........................................................................ [ 90%]
    ...............................................................          [100%]
    585 passed, 54 skipped in 89.88s (0:01:29)

