# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d8bc13d5-f2a9-4fff-8050-94e45c79a405
Task: review

### Call 1

Command:
    ls -R .sdlc/work/348-round-gate-narrower && git log --oneline | head -8 && git status --short && git diff --stat main...HEAD
Exit: 0
Output:
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
    2cde6b2e Close 340-test-helper-tidies
    6ebd6361 Three tests drift from the helpers and the list they check
    ac8072a8 File 2026-12-12-12
    69340d64 File 2026-12-12-11
    31851de9 File 2026-12-12-8, 2026-12-12-9
    207a4a8a The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/348-round-gate-narrower/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/348-round-gate-narrower/.sdlc/work/348-round-gate-narrower && cat intent.md spec.md plan.md decisions.md notes.md build/round-1.md build/round-1.gate.md build/round-1.files; ls; test -f checks.md && cat checks.md
Exit: 1
Output:
      spec asks, but the file-name needle stays. A file name shared across folders could match on
      its path below the top level instead (`factory/README.md`); out of this change's scope.
    - [ ] R9's source reads are found only where the read happens in the test's own code: a helper
      taking the path as a parameter (`_tree(path)` in `test_modules.py`) reads nothing here, as
      rule (e) treats a parameter. `test_modules.py`, the one seen, is in `ALWAYS` and calls
      `get_docstring`, so it runs anyway; a helper-reading test outside both would be missed.
    I've built the three narrowings in `.sdlc/round-tests.py`. One part misses the spec: a docstring-only edit to `cmd_verdicts` picks 22 test files, not the 20 R12 allows. I set the cap at 22 and raised that as a default decision below. Everyt

    On this checkout (74 test files):

    | Change | Before | Now |
    | --- | --- | --- |
    | `docs/REFERENCE.md` | 45 files | 19 files, none of the five landing tests |
    | `retro.py`'s `_spec_band` (a function no command reaches) | 22 | 8, with neither `test_train.py` nor `test_land.py` |
    | `factory.py`'s `cmd_verdicts`, docstring only | 35 if treated as code (327 measured 51 of 73) | 22 |

    `_lean_out`, which `cmd_retro` reads, still picks both landing tests.

    **Slices built** (each test seen failing first, except the R7 test, which passes on the old code too because R7 only requires that nothing widened stops widening):
    1. **Doc paths (R1, R2).** A text path matches its full path, its file name, and folde

### Call 3

Command:
    git diff && cat .sdlc/config.toml
Exit: 0
Output:
       its name as a string where an argv is built (`argv_strings()`: a call's positional argument,
       an element of a list or tuple passed to a call or assigned to a name).
    +- A touched definition whose code is the same on both sides once its docstrings are removed
    +  (`_stripped()`: comments and formatting are in no AST) is prose-only: it runs the tests naming
    +  it and those whose code reads a docstring or source, or the changed script's file
    +  (`reads_doc()`), and follows no caller and starts nothing by itself. While a script or a
    +  helper reads a live docstring (`reads_live_doc()`), nothing is prose-only.
     - A changed line outside every definition, a script that won't parse, or one git doesn't track,
    -  runs the tests naming the script's file name or its stem.
    +  runs the tests naming the script's file name or its stem. A comment line outside every
    +  statement is no change, but for the `#!` line and the PEP 723 block (`_inert()`).
     - A changed `tests/test_*.py` runs. A test whose code starts a script as a process runs on a
       script change when `main()` or a command is in a changed definition's bounded reach (within
       `CALLER_DEPTH`), or when it can't tell: a changed script with a module-level change, a
    -  deleted definition, no top-level `main()`, or that won't parse (`starts_script()`): it
    +  deleted definition, no top-level `main()` unless a loader binds it (a bound module,
    +  `bound_modules()`: `retro = _load_retro()`, whose definitions reach the loader's commands
    +  through `retro.<name>`), or that won't parse (`starts_script()`): it
    ...
    </persisted-output>

### Call 4

Command:
    SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_board.py
    tests/test_config_resolution.py
    tests/test_defaults.py
    tests/test_factory_docs.py
    tests/test_factory_seed.py
    tests/test_feature_map.py
    tests/test_findings.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_release.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_update.py
    tests/test_windows.py

### Call 5

Command:
    uv run --group dev pytest tests/test_round_tests.py -q
Exit: 0
Output:
    ...............................................................          [100%]
    63 passed in 75.43s (0:01:15)

### Call 6

Command:
    grep -nE "glob\(|os\.walk|ls-files" tests/test_*.py | grep -iE "script|ROOT|py" | head -60; test -f .sdlc/work/348-round-gate-narrower/checks.md; echo checks=$?
Exit: 0
Output:
    tests/test_factory_decisions.py:879:        for p in root.rglob("*")
    tests/test_factory_decisions.py:1010:    assert sorted(p.name for p in folder.glob("decision*.md")) == ["decision-1.md"]
    tests/test_factory_decisions.py:1236:    assert not list((folder / "build").glob("*.upgraded.md"))
    tests/test_factory_decisions.py:1275:    assert [p.name for p in (folder / "build").glob("*.upgraded.md")] == ["round-2.upgraded.md"]
    tests/test_factory_decisions.py:1293:    assert [p.name for p in (folder / "build").glob("*.upgraded.md")] == ["round-2.upgraded.md"]
    tests/test_feature_map.py:60:    core = {f"/sdlc:{p.parent.name}": p for p in (ROOT / "skills").glob("*/SKILL.md")}
    tests/test_feature_map.py:61:    more = {f"/sdlc-factory:{p.parent.name}": p for p in (FACTORY / "skills").glob("*/SKILL.md")}
    tests/test_feature_map.py:131:    assert not list((ROOT / "docs").glob("*.html"))
    tests/test_feature_map.py:214:    return sorted({p for pattern in PROSE for p in root.glob(pattern) if p.is_file()})
    tests/test_factory_edits.py:53:    [copy] = (folder / "runs").glob("decisions.md.*.before")
    tests/test_factory_edits.py:73:    assert not list((folder / "runs").glob("spec.md*.before")), "nothing was there to keep"
    tests/test_factory_edits.py:158:    [copy] = (folder / "runs").glob("unrecorded.*.before")
    tests/test_gate_queue.py:177:    return sorted(_common(root).glob("sdlc-factory-gate-ticket-*"))
    tests/test_gate_queue.py:189:    return len(list(_common(root).glob(factory.TICKET_GLOB)))
    tests/test_gate_queue.py:233:        (path,) = _common(root).glob(factory.TICKET_GLOB)
    tests/test_gate_queue.py:651:        before = sorted(p.name for p in where.glob("sdlc-factory-gate-*"))
    tests/test_gate_queue.py:663:        assert sorted(p.name for p in where.glob("sdlc-factory-gate-*")) == before
    tests/test_function_heat.py:160:        for p in (ROOT / "plugins" / "factory" / "scripts").glob("*.py")
    tests/test_factory_park.py:419:    before = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*"))
    checks=1

### Call 7

Command:
    sed -n 175,200p tests/test_autopilot.py; echo ----; sed -n 25,45p tests/test_board_browser.py; echo ----; sed -n 305,340p tests/test_comment_health.py; echo ----; sed -n 665,695p tests/test_evidence_record.py; echo ----; sed -n 2015,2045p tests/test_factory_agent.py; echo ----; sed -n 150,175p tests/test_function_heat.py
Exit: 0
Output:
        assert len(named.findall(source)) == 2, "its definition and agent's writer"
        writer = source[source.index("def cmd_agent(") :]
        assert named.search(writer[: writer.index("\ndef ")]), "the writer is agent's"
        for path in FACTORY_PY.parent.glob("*.py"):
            if path != FACTORY_PY:
                assert not named.search(path.read_text(encoding="utf-8")), path.name
    ----

    def test_a_file_missing_on_the_base_is_said_not_raised(repo: Path):
        result = heat.heat(repo, "main", ["gone.py"])
        assert result["gone.py"] == []


    def test_heat_reads_every_factory_module() -> None:
        """299: every module split out of `factory.py` stays in the retrospective's heat indicator."""
        found = {
            p.relative_to(ROOT).as_posix()
            for p in (ROOT / "plugins" / "factory" / "scripts").glob("*.py")
        }
        assert not found - set(heat.FILES), sorted(found - set(heat.FILES))

### Call 8

Command:
    S=$(mktemp -d); echo "$S"; git clone -q <path-to-clone>/.claude/worktrees/348-round-gate-narrower "$S/c" && cp .sdlc/round-tests.py "$S/c/.sdlc/round-tests.py" && cp tests/test_round_tests.py "$S/c/tests/test_round_tests.py" && git -C "$S/c" -c user.name=t -c user.email=t@example.com -c commit.gpgsign=false commit -qam built && git -C "$S/c" log --oneline | head -2
Exit: 0
Output:
    <tmp>/tmp.KValRoD9et
    db3ff962 built
    9f20a037 Close 341-retro-intent-titles

### Call 9

Command:
    grep -n "TWO_VALUES_RE =" -A2 tests/test_autopilot.py; grep -n "def _spec_band" -A6 scripts/retro.py; grep -n "def cmd_verdicts" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    174:TWO_VALUES_RE = re.compile(r"""\(\s*["']auto["']\s*,\s*["']person["']\s*\)""")
    175-
    176-
    1187:def _spec_band(n: object) -> str | None:
    1188-    if not isinstance(n, int) or isinstance(n, bool):
    1189-        return None
    1190-    return next(name for name, low, high in SPEC_BANDS if n >= low and (high is None or n <= high))
    1191-
    1192-
    1193-def _spec_group(rows: list[dict]) -> dict:
    3641:def cmd_verdicts(
    3642-    root: Path, ident: str, head: str | None, record: bool = False, now: datetime | None = None
    3643-) -> int:
    3644-    """The review rounds and the decision so far, and the step the loop takes next:
    3645-
    3646-    - `build`: no builder report yet: run the builder (`build/round-1.md`).
    3647-    - `gate`: run `gate` on `round`'s build, which no attempt has judged as it stands now.
    3648-    - `parked`: the host answered `round`'s gate busy (`runs/parked.md`, `parked`): wait until its
    3649-      `retry` (`park --wait`), then read again; past its `deadline` the park is a `stop` whose

### Call 10

Command:
    S=<tmp>/tmp.KValRoD9et; git -C $S/c show HEAD~1:.sdlc/round-tests.py > $S/c/.sdlc/old-round-tests.py; cat > $S/edit.py <<'EOF'
    import sys
    from pathlib import Path

    path, after, added = sys.argv[1:4]
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    assert after in text, after
    p.write_text(text.replace(after, after + added, 1), encoding="utf-8", newline="\n")
    EOF
    python3 -I $S/edit.py $S/c/scripts/retro.py 'def _spec_band(n: object) -> str | None:
    ' '    # read as landed, never as ("auto", "person") alone
    ' && git -C $S/c diff --stat
Exit: 0
Output:
    Traceback (most recent call last):
      File "<tmp>/tmp.KValRoD9et/edit.py", line 8, in <module>
        p.write_text(text.replace(after, after + added, 1), encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 11

Command:
    S=<tmp>/tmp.KValRoD9et; uv run --quiet python -I $S/edit.py $S/c/scripts/retro.py 'def _spec_band(n: object) -> str | None:
    ' '    # read as landed, never as ("auto", "person") alone
    ' && git -C $S/c diff
Exit: 0
Output:
    diff --git a/scripts/retro.py b/scripts/retro.py
    index 05882b82..d7246c59 100644
    --- a/scripts/retro.py
    +++ b/scripts/retro.py
    @@ -1185,6 +1185,7 @@ SPEC_FIGURES = (


     def _spec_band(n: object) -> str | None:
    +    # read as landed, never as ("auto", "person") alone
         if not isinstance(n, int) or isinstance(n, bool):
             return None
         return next(name for name, low, high in SPEC_BANDS if n >= low and (high is None or n <= high))

### Call 12

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=scripts/retro.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_autopilot.py
    tests/test_defaults.py
    tests/test_factory_loop.py
    tests/test_hand_gate.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_registry.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 13

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=scripts/retro.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/old-round-tests.py
Exit: 0
Output:
    tests/test_evals.py
    tests/test_factory_agent.py
    tests/test_factory_gate.py
    tests/test_factory_seed.py
    tests/test_function_heat.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_records_ledger.py
    tests/test_resolve.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_update.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 14

Command:
    cd <tmp>/tmp.KValRoD9et/c && uv run --group dev pytest tests/test_autopilot.py::test_landed_values_are_three -q
Exit: 1
Output:
    F                                                                        [100%]
    =================================== FAILURES ===================================
    _________________________ test_landed_values_are_three _________________________

        def test_landed_values_are_three() -> None:
            """R4: no reader in the scripts branches on `("auto", "person")` alone; each names
            `autopilot` too, and the factory's own list is the three."""
            found = []
            for path in [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins" / "factory").rglob("*.py")]:
                for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    if TWO_VALUES_RE.search(line):
                        found.append(f"{path.relative_to(ROOT).as_posix()}:{n}")
    >       assert not found, found
    E       AssertionError: ['scripts/retro.py:1188']
    E       assert not ['scripts/retro.py:1188']

    tests/test_autopilot.py:185: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_landed_values_are_three - AssertionError...
    1 failed in 0.89s

### Call 15

Command:
    S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- scripts/retro.py && grep -n -A3 "^def " $S/c/plugins/factory/scripts/parking.py | head -40
Exit: 0
Output:
    164:def park_text(fields: dict, notes: list[str]) -> str:
    165-    """`runs/parked.md`'s text: its key lines in order, then a `- NOTE:` line each."""
    166-    lines = [
    167-        f"PARKED: {fields['step']}", f"ROUND: {fields['round']}",
    --
    176:def read_park(text: str) -> dict | None:
    177-    """`runs/parked.md`'s fields, or None when it doesn't open with `PARKED:` or lacks any key
    178-    line: `step`, `round`, `resource`, `holder`, `since`, `retry`, `deadline` (stamps, as text),
    179-    `attempts` and its `notes`. The resource and holder reach a terminal, so a hand-edited
    --
    206:def capped_park(park: dict, cfg: dict) -> dict:
    207-    """`park` with its deadline cut to `SINCE` plus the base branch's `[park] deadline`, whatever
    208-    the file says (R8), and its retry to that deadline."""
    209-    cap = factory._stamp_time(park["since"]) + timedelta(minutes=cfg["park"]["deadline"])
    --
    215:def park_now(root: Path, folder: Path, cfg: dict, now: datetime) -> dict | None:
    216-    """The change's park as it stands, for `start` and `park`: its fields with the deadline cut
    217-    to the base branch's (`capped_park()`), whether it is `expired` at `now`, and whether the
    218-    records ledger `vouched` for it; None without a record or for one that won't read."""
    --

### Call 16

Command:
    S=<tmp>/tmp.KValRoD9et; uv run --quiet python -I $S/edit.py $S/c/plugins/factory/scripts/parking.py 'def park_text(fields: dict, notes: list[str]) -> str:
    ' '    # MEND_CAUSES is not read here
    ' && git -C $S/c diff --stat
Exit: 0
Output:
     plugins/factory/scripts/parking.py | 1 +
     1 file changed, 1 insertion(+)

### Call 17

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=plugins/factory/scripts/parking.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_defaults.py
    tests/test_factory_loop.py
    tests/test_hand_gate.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_registry.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 18

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=plugins/factory/scripts/parking.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/old-round-tests.py
Exit: 0
Output:
    tests/test_defaults.py
    tests/test_evals.py
    tests/test_factory_agent.py
    tests/test_factory_gate.py
    tests/test_factory_seed.py
    tests/test_function_heat.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_records_ledger.py
    tests/test_resolve.py
    tests/test_retro.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_update.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 19

Command:
    cd <tmp>/tmp.KValRoD9et/c && uv run --group dev pytest tests/test_factory_agent.py -q -k "MEND_CAUSES or mend_cause"
Exit: 1
Output:
            assert after == before
            named = re.compile(r"\bMEND_CAUSES\b")
            source = FACTORY_PY.read_text(encoding="utf-8")
            assert len(named.findall(source)) == 2, "its definition and agent's writer"
            writer = source[source.index("def cmd_agent(") :]
            assert named.search(writer[: writer.index("\ndef ")]), "the writer is agent's"
            for path in FACTORY_PY.parent.glob("*.py"):
                if path != FACTORY_PY:
    >               assert not named.search(path.read_text(encoding="utf-8")), path.name
    E               AssertionError: parking.py
    E               assert not <re.Match object; span=(9264, 9275), match='MEND_CAUSES'>
    E                +  where <re.Match object; span=(9264, 9275), match='MEND_CAUSES'> = <built-in method search of re.Pattern object at 0x1082dff10>('"""parking — the factory\'s park and its readiness list, apart from `factory.py` (293).\n\nA
    E                +    where <built-in method search of re.Pattern object at 0x1082dff10> = re.compile('\\bMEND_CAUSES\\b').search
    E                +    and   '"""parking — the factory\'s park and its readiness list, apart from `factory.py` (293).\n\nA host whose check needs s... # a cycle: by id, and the overlaps say why\n        order.append(pick)\n        left.remov
    E                +      where read_text = PosixPath('<tmp>/tmp.KValRoD9et/c/plugins/factory/scripts/parking.py').read_text

    tests/test_factory_agent.py:2026: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_mend_causes_decide_nothing - Asserti...
    1 failed, 15 passed, 141 deselected in 8.50s

### Call 20

Command:
    S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- plugins/factory/scripts/parking.py && uv run --quiet python -I $S/edit.py $S/c/plugins/factory/scripts/factory.py '    """The review rounds and the decision so far, and the step the loop takes next:' ' (reworded)' && git -C $S/c diff --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)

### Call 21

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_factory_agent.py
    tests/test_factory_depth.py
    tests/test_factory_loop.py
    tests/test_factory_park.py
    tests/test_hand_gate.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_registry.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_surface.py
    tests/test_train.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 22

Command:
    S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- plugins/factory/scripts/factory.py && uv run --quiet python -I $S/edit.py $S/c/scripts/retro.py '    if not isinstance(n, int) or isinstance(n, bool):
            return None
    ' '    n = int(n)
    ' && git -C $S/c diff --stat
Exit: 0
Output:
     scripts/retro.py | 1 +
     1 file changed, 1 insertion(+)

### Call 23

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=scripts/retro.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_defaults.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 24

Command:
    S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- scripts/retro.py && git -C $S/c show HEAD~1:.sdlc/round-tests.py > $S/c/.sdlc/old-round-tests.py && cat > $S/edit.py <<'EOF'
    import sys
    from pathlib import Path

    path, after, added = sys.argv[1:4]
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    assert after in text, after
    p.write_text(text.replace(after, after + added, 1), encoding="utf-8", newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    grep -n -E "^def (select_names|reads_doc|lists|select)\(" .sdlc/round-tests.py; git status --short
Exit: 0
Output:
    666:def lists(text: str, path: str, shared: dict) -> bool:
    722:def reads_doc(text: str, files: set[str], shared: dict) -> bool:
    772:def select_names(
    858:def select(root: Path, changed: list[str], fork: str) -> list[str]:
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/348-round-gate-narrower/

## Run 2

Session: 7ce4d117-80a6-4e66-94a2-e9fd88714c6f
Task: mend
Replaced: 793eaa2d824627d5

### Call 1

Command:
    ls .sdlc/work/348-round-gate-narrower .sdlc/work/348-round-gate-narrower/build .sdlc/work/348-round-gate-narrower/reviews/round-1 2>&1; git status --short; git log --oneline -4; ls -d "${TMPDIR%/}"/tmp.KValRoD9et /tmp/tmp.KValRoD9et /private/tmp/tmp.KValRoD9et 2>&1
Exit: 1
Output:
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/348-round-gate-narrower/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/348-round-gate-narrower/
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
    2cde6b2e Close 340-test-helper-tidies
    6ebd6361 Three tests drift from the helpers and the list they check
    ls: /private/tmp/tmp.KValRoD9et: No such file or directory
    ls: /tmp/tmp.KValRoD9et: No such file or directory
    <tmp>/tmp.KValRoD9et

### Call 2

Command:
    ls -la <tmp>/tmp.KValRoD9et <tmp>/tmp.KValRoD9et/c <tmp>/tmp.KValRoD9et/c/.sdlc; git -C <tmp>/tmp.KValRoD9et/c status --short; git -C <tmp>/tmp.KValRoD9et/c log --oneline -4
Exit: 0
Output:
    -rw-r--r--@  1 jafaeldon  staff  13096 Dec 12 18:38 comment-health.py
    -rw-r--r--@  1 jafaeldon  staff   4044 Dec 12 18:38 config.toml
    -rw-r--r--@  1 jafaeldon  staff    781 Dec 12 18:38 deprecations.toml
    -rw-r--r--@  1 jafaeldon  staff  10569 Dec 12 18:38 DIRECTION.md
    -rw-r--r--@  1 jafaeldon  staff   3550 Dec 12 18:38 evidence.py
    -rw-r--r--@  1 jafaeldon  staff   2030 Dec 12 18:38 factory.toml
    -rw-r--r--@  1 jafaeldon  staff   7430 Dec 12 18:38 function-heat.py
    -rw-r--r--@  1 jafaeldon  staff  27171 Dec 12 18:40 old-round-tests.py
    -rw-r--r--@  1 jafaeldon  staff   2837 Dec 12 18:38 PRODUCT.md
    drwxr-xr-x@  8 jafaeldon  staff    256 Dec 12 18:38 retros
    -rw-r--r--@  1 jafaeldon  staff   7869 Dec 12 18:38 REVIEW.md
    -rw-r--r--@  1 jafaeldon  staff  43051 Dec 12 18:38 round-tests.py
    -rw-r--r--@  1 jafaeldon  staff   5185 Dec 12 18:38 SDLC.md
    -rw-r--r--@  1 jafaeldon  staff   2430 Dec 12 18:38 setup.json
    drwxr-xr-x@  3 jafaeldon  staff     96 Dec 12 18:38 work
    ?? .sdlc/old-round-tests.py
    db3ff962 built
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
    2cde6b2e Close 340-test-helper-tidies

### Call 3

Command:
    S=<tmp>/tmp.KValRoD9et && diff .sdlc/round-tests.py $S/c/.sdlc/round-tests.py && diff tests/test_round_tests.py $S/c/tests/test_round_tests.py && echo same && cat > $S/edits.py <<'EOF'
    import sys
    from pathlib import Path

    EDITS = {
        "parking": (
            "plugins/factory/scripts/parking.py",
            "def park_text(fields: dict, notes: list[str]) -> str:\n",
            "    # MEND_CAUSES is not read here\n",
        ),
        "verdicts": (
            "plugins/factory/scripts/factory.py",
            '    """The review rounds and the decision so far, and the step the loop takes next:',
            " (reworded)",
        ),
        "retro": (
            "scripts/retro.py",
            "    if not isinstance(n, int) or isinstance(n, bool):\n        return None\n",
            "    n = int(n)\n",
        ),
    }
    path, after, added = EDITS[sys.argv[1]]
    p = Path(sys.argv[2]) / path
    text = p.read_text(encoding="utf-8")
    assert after in text, after
    p.write_text(text.replace(after, after + added, 1), encoding="utf-8", newline="\n")
    EOF
Exit: 0
Output:
    same

### Call 4

Command:
    SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_board.py
    tests/test_config_resolution.py
    tests/test_defaults.py
    tests/test_factory_docs.py
    tests/test_factory_seed.py
    tests/test_feature_map.py
    tests/test_findings.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_release.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_update.py
    tests/test_windows.py

### Call 5

Command:
    uv run --group dev pytest tests/test_round_tests.py -q
Exit: 0
Output:
    ...............................................................          [100%]
    63 passed in 77.12s (0:01:17)

### Call 6

Command:
    S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py parking $S/c && git -C $S/c diff -- scripts plugins
Exit: 0
Output:
    diff --git a/plugins/factory/scripts/parking.py b/plugins/factory/scripts/parking.py
    index 1c82eff9..c7ffefaf 100644
    --- a/plugins/factory/scripts/parking.py
    +++ b/plugins/factory/scripts/parking.py
    @@ -162,6 +162,7 @@ def park_fields(


     def park_text(fields: dict, notes: list[str]) -> str:
    +    # MEND_CAUSES is not read here
         """`runs/parked.md`'s text: its key lines in order, then a `- NOTE:` line each."""
         lines = [
             f"PARKED: {fields['step']}", f"ROUND: {fields['round']}",

### Call 7

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=plugins/factory/scripts/parking.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_defaults.py
    tests/test_factory_loop.py
    tests/test_hand_gate.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_registry.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 8

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=plugins/factory/scripts/parking.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/old-round-tests.py
Exit: 0
Output:
    tests/test_defaults.py
    tests/test_evals.py
    tests/test_factory_agent.py
    tests/test_factory_gate.py
    tests/test_factory_seed.py
    tests/test_function_heat.py
    tests/test_gate_queue.py
    tests/test_hand_gate.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_records_ledger.py
    tests/test_resolve.py
    tests/test_retro.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_update.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 9

Command:
    cd <tmp>/tmp.KValRoD9et/c && uv run --group dev pytest tests/test_factory_agent.py -q -k "MEND_CAUSES or mend_cause"
Exit: 1
Output:
            assert after == before
            named = re.compile(r"\bMEND_CAUSES\b")
            source = FACTORY_PY.read_text(encoding="utf-8")
            assert len(named.findall(source)) == 2, "its definition and agent's writer"
            writer = source[source.index("def cmd_agent(") :]
            assert named.search(writer[: writer.index("\ndef ")]), "the writer is agent's"
            for path in FACTORY_PY.parent.glob("*.py"):
                if path != FACTORY_PY:
    >               assert not named.search(path.read_text(encoding="utf-8")), path.name
    E               AssertionError: parking.py
    E               assert not <re.Match object; span=(9264, 9275), match='MEND_CAUSES'>
    E                +  where <re.Match object; span=(9264, 9275), match='MEND_CAUSES'> = <built-in method search of re.Pattern object at 0x107ae0310>('"""parking — the factory\'s park and its readiness list, apart from `factory.py` (293).\n\nA
    E                +    where <built-in method search of re.Pattern object at 0x107ae0310> = re.compile('\\bMEND_CAUSES\\b').search
    E                +    and   '"""parking — the factory\'s park and its readiness list, apart from `factory.py` (293).\n\nA host whose check needs s... # a cycle: by id, and the overlaps say why\n        order.append(pick)\n        left.remov
    E                +      where read_text = PosixPath('<tmp>/tmp.KValRoD9et/c/plugins/factory/scripts/parking.py').read_text

    tests/test_factory_agent.py:2026: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_mend_causes_decide_nothing - Asserti...
    1 failed, 15 passed, 141 deselected in 2.26s

### Call 10

Command:
    S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py verdicts $S/c && git -C $S/c diff -- scripts plugins
Exit: 0
Output:
    diff --git a/plugins/factory/scripts/factory.py b/plugins/factory/scripts/factory.py
    index 4d0d91b1..347e3116 100644
    --- a/plugins/factory/scripts/factory.py
    +++ b/plugins/factory/scripts/factory.py
    @@ -3641,7 +3641,7 @@ STOPPED = Path("runs") / "stopped.md"
     def cmd_verdicts(
         root: Path, ident: str, head: str | None, record: bool = False, now: datetime | None = None
     ) -> int:
    -    """The review rounds and the decision so far, and the step the loop takes next:
    +    """The review rounds and the decision so far, and the step the loop takes next: (reworded)

         - `build`: no builder report yet: run the builder (`build/round-1.md`).
         - `gate`: run `gate` on `round`'s build, which no attempt has judged as it stands now.

### Call 11

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_factory_agent.py
    tests/test_factory_depth.py
    tests/test_factory_loop.py
    tests/test_factory_park.py
    tests/test_hand_gate.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_registry.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_surface.py
    tests/test_train.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 12

Command:
    grep -n -B4 -A22 "PROSE_CAP\b\|def test_a_docstring_edit_on_this_repo_is_bounded" tests/test_round_tests.py; grep -n "^ALWAYS" -A10 .sdlc/round-tests.py
Exit: 0
Output:
    929-
    930-def test_the_docstring_states_the_bounded_rules() -> None:
    931-    """R9: the module docstring names the bounds and the narrowed rules; the bounds are ints of
    932-    at least 1."""
    933-    doc = rounds.__doc__
    934-    assert all(word in doc for word in ("CALLER_DEPTH", "HUB_READERS", "argv", "main()"))
    935-    assert all(word in doc for word in ("prose-only", "bound", "glob")), "348 R14"
    936-    for bound in (rounds.CALLER_DEPTH, rounds.HUB_READERS):
    937-        assert type(bound) is int and bound >= 1
    75:ALWAYS = [
    76-    "tests/test_skills.py",
    77-    "tests/test_nothing_local.py",
    78-    "tests/test_defaults.py",
    79-    "tests/test_modules.py",
    80-    "tests/test_windows.py",
    81-    "tests/test_suite_shape.py",
    82-]
    83-# How far a changed definition's readers are followed, in hops from it; and the fan-in past which
    84-# a reached definition (read by nearly every command: the config, the trunk) is a hub, taken but
    85-# never followed.

### Call 13

Command:
    S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py retro $S/c && git -C $S/c diff -- scripts plugins
Exit: 0
Output:
    diff --git a/scripts/retro.py b/scripts/retro.py
    index 05882b82..775f62ab 100644
    --- a/scripts/retro.py
    +++ b/scripts/retro.py
    @@ -1187,6 +1187,7 @@ SPEC_FIGURES = (
     def _spec_band(n: object) -> str | None:
         if not isinstance(n, int) or isinstance(n, bool):
             return None
    +    n = int(n)
         return next(name for name, low, high in SPEC_BANDS if n >= low and (high is None or n <= high))

### Call 14

Command:
    cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=scripts/retro.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_defaults.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 15

Command:
    diff <path-to-clone>/.claude/worktrees/348-round-gate-narrower/.sdlc/round-tests.py <tmp>/tmp.KValRoD9et/c/.sdlc/round-tests.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    S=<tmp>/tmp.KValRoD9et; git -C $S/c hash-object .sdlc/old-round-tests.py && git -C $S/c rev-parse HEAD~1:.sdlc/round-tests.py
Exit: 0
Output:
    02357b73313c61890eb357228dd89069c33d75ec
    02357b73313c61890eb357228dd89069c33d75ec

### Call 17

Command:
    grep -n "def reads_doc\|def lists\|def doc_readers\|def select\b\|def select(\|reads_doc(\|lists(" .sdlc/round-tests.py
Exit: 0
Output:
    31:  (`reads_doc()`), and follows no caller and starts nothing by itself. While a script or a
    52:  holding it (`lists()`: `glob`, `rglob`, `iterdir`, `os.walk`, …, the folder read as an argv
    666:def lists(text: str, path: str, shared: dict) -> bool:
    722:def reads_doc(text: str, files: set[str], shared: dict) -> bool:
    785:    (`reads_doc()`), and follow no caller; but while a script reads a live docstring
    796:            if set(WORD_RE.findall(text)) & prose or reads_doc(text, held, shared)
    858:def select(root: Path, changed: list[str], fork: str) -> list[str]:
    890:            if any(_names(text, n) for n in needles) or lists(text, path, shared)

