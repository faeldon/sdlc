# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 73b7556b-ff2c-45fd-ac88-d3073fab01e1
Task: review

### Call 1

Command:
    cd .sdlc/work/348-round-gate-narrower && ls -R . && cat intent.md spec.md checks.md decisions.md
Exit: 1
Output:
    ## Verification

    Unattended, which plan.md's Tests section implements:

    - `uv run --group dev pytest tests/test_round_tests.py -q`: every test passes, R1–R14's new tests included.
    - `./check.sh`: green. Ruff, the formatter check, the full suite and both `claude plugin validate --strict`.
    - `SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py`: prints `ALWAYS` plus only files naming `REFERENCE.md` or listing it. None of `test_train.py`, `test_land.py`, `test_archi
    - The plan records the R12 count for `cmd_verdicts` and the R6 definition's picks as the figures the intent asked for, next to today's 51 of 73.

    The person's, after landing: the next factory rounds on a `retro.py` or docs change in this repo show a gate attempt well under the 20–22 minutes 341–344 took, in its `build/round-<N>.gate.md`.

    cat: checks.md: No such file or directory
    # Decisions

    - [ ] D1 (builder round 1, default): R12's cap: keep it at the measured 22 rather than the spec's 20? Going ahead with 22 (`PROSE_CAP`) unless told otherwise.
      - OPTION: cap at 22 — every file is picked for a reason R9 names (6 `ALWAYS`, 3 naming `cmd_verdicts`, 8 reading a docstring or source, 5 reading `factory.py`'s text or bytes); still well under 35 as a code change and 51 in 327
      - OPTION: narrow R9 to reach 20, e.g. count a `__doc__` read only when it is on the changed script's own module — drops `test_metrics.py` (`metrics.__doc__`) and `test_host_cases.py` (`sdlc.…__doc__`); deciding which module a chain belong
      - WHY: the spec says to pin the measured count if it is lower; it came out higher, and reaching 20 would mean changing R9 itself
    - [ ] D2 (builder round 2, default): R12's cap: keep it at the measured 27 rather than the spec's 20? Going ahead with 27 (`PROSE_CAP`) unless told otherwise. This is D1's figure, updated, not a new call.

### Call 2

Command:
    cat .sdlc/work/348-round-gate-narrower/build/round-2.md .sdlc/work/348-round-gate-narrower/build/round-2.files; git log --oneline main..HEAD; git status --short
Exit: 0
Output:
    **`plan.md`:** now has the new figures, the cap at 27 under D1, and a Round 1 section on these fixes.

    **`notes.md`:** I replaced the old helper-parameter line. A parameter is now read within its own module, but not when the function lives in a `tests/` helper module and the call is in a test file. Rule (e)'s `_starts()` still reads no param

    - DECISION: [default] R12's cap: keep it at the measured 27 rather than the spec's 20? Going ahead with 27 (`PROSE_CAP`) unless told otherwise. This is D1's figure, updated, not a new call.

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q -n auto tests/test_round_tests.py
    $ uv run --quiet --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --quiet --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
    $ uv run --group dev pytest -q -n auto tests/test_windows.py tests/test_suite_shape.py tests/test_nothing_local.py tests/test_modules.py tests/test_defaults.py
    $ SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py
    2a5485e794c93a5a8054e05d64fdfc722c0c428802d58075197e90ed6725a283  .sdlc/round-tests.py
    5d6677799b0172cd5b2ae5e4e118bdf7674b195bc89765e41f34745fd31c7bc6  tests/test_round_tests.py
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
    ?? .sdlc/work/348-round-gate-narrower/

### Call 3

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

### Call 4

Command:
    uv run --group dev pytest tests/test_round_tests.py -q -n auto
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................................................................    [100%]
    69 passed in 90.38s (0:01:30)

### Call 5

Command:
    S=$(mktemp -d) && echo "$S" && git clone -q <path-to-clone>/.claude/worktrees/348-round-gate-narrower "$S/c" && cp <path-to-clone>/.claude/worktrees/348-round-gate-narrower/.sdlc/round-tests.py "$S/c/.sdlc/round-tests.py" && cp <path-to-clone>/.claude/worktrees/348-round-gate-narrower/tests/test_round_tests.py "$S/c/tests/test_round_tests.py" && git -C "$S/c" commit -qam build && git -C "$S/c" rev-parse --short HEAD && grep -n "def park_text\|def cmd_verdicts\|def _spec_band" -A6 "$S/c/plugins/factory/scripts/parking.py" "$S/c/plugins/factory/scripts/factory.py" "$S/c/scripts/retro.py"
Exit: 0
Output:
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/parking.py-165-    """`runs/parked.md`'s text: its key lines in order, then a `- NOTE:` line each."""
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/parking.py-166-    lines = [
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/parking.py-167-        f"PARKED: {fields['step']}", f"ROUND: {fields['round']}",
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/parking.py-168-        f"RESOURCE: {fields['resource']}", f"HOLDER: {fields['holder']}",
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/parking.py-169-        f"SINCE: {fields['since']}", f"RETRY: {fields['retry']}",
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/parking.py-170-        f"DEADLINE: {fields['deadline']}", f"ATTEMPTS: {fields['attempts']}",
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/factory.py:3641:def cmd_verdicts(
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/factory.py-3642-    root: Path, ident: str, head: str | None, record: bool = False, now: datetime | None = None
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/factory.py-3643-) -> int:
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/factory.py-3644-    """The review rounds and the decision so far, and the step the loop takes next:
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/factory.py-3645-
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/factory.py-3646-    - `build`: no builder report yet: run the builder (`build/round-1.md`).
    <tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/factory.py-3647-    - `gate`: run `gate` on `round`'s build, which no attempt has judged as it stands now.
    <tmp>/tmp.UuHsqEu4Po/c/scripts/retro.py:1187:def _spec_band(n: object) -> str | None:
    <tmp>/tmp.UuHsqEu4Po/c/scripts/retro.py-1188-    if not isinstance(n, int) or isinstance(n, bool):
    <tmp>/tmp.UuHsqEu4Po/c/scripts/retro.py-1189-        return None
    <tmp>/tmp.UuHsqEu4Po/c/scripts/retro.py-1190-    return next(name for name, low, high in SPEC_BANDS if n >= low and (high is None or n <= high))
    <tmp>/tmp.UuHsqEu4Po/c/scripts/retro.py-1191-
    <tmp>/tmp.UuHsqEu4Po/c/scripts/retro.py-1192-
    <tmp>/tmp.UuHsqEu4Po/c/scripts/retro.py-1193-def _spec_group(rows: list[dict]) -> dict:

### Call 6

Command:
    grep -nE "read_text|read_bytes|open\(" tests/test_*.py | grep -iE "script|__file__|SDLC|FACTORY|SCRIPT|\.py\b|MODULE|source|LANDING|RETRO|BOARD|CLOSING|AUTOPILOT" | grep -v "test_round_tests" | head -80; grep -nE "(scripts|SCRIPTS)\b.*(glob|iterdir)|glob\(\"\*\.py\"\)|getsource|ast\.parse" tests/*.py | grep -v test_round_tests | head -60
Exit: 0
Output:
    tests/test_sdlc.py:1962:    tree = ast.parse(source)
    tests/test_sdlc.py:2032:    stems = {p.stem for p in TRACKERS.glob("*.py") if not p.stem.startswith("_")}
    tests/test_suite_shape.py:22:    for node in ast.walk(ast.parse(source)):
    tests/test_windows.py:35:    *sorted((REPO / "scripts" / "trackers").glob("*.py")),
    tests/test_windows.py:214:        tree = ast.parse(path.read_text(encoding="utf-8") if isinstance(path, Path) else path)
    tests/test_windows.py:347:    return sorted(line for fn in _portable_tests(ast.parse(source)) for line in _unencoded_in(fn))
    tests/test_windows.py:400:    tree = ast.parse(source)
    tests/test_windows.py:401:    shared_fns = _module_functions(ast.parse(shared)) if shared else {}
    tests/test_windows.py:431:TESTS = sorted((REPO / "tests").glob("*.py"))
    tests/test_windows.py:539:        *(REPO / "scripts").rglob("*.py"),
    tests/test_windows.py:540:        *(REPO / "plugins" / "factory" / "scripts").rglob("*.py"),
    tests/test_windows.py:541:        *(REPO / ".sdlc").glob("*.py"),
    tests/test_windows.py:548:    dropped from `SCRIPTS` fails here even while the glob above would miss its absence."""
    tests/test_windows.py:557:        tree = ast.parse(script.read_text(encoding="utf-8"))
    tests/test_windows.py:590:    tree = ast.parse(path.read_text(encoding="utf-8"))
    tests/test_train.py:2202:        re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.landing._train_reading))
    tests/test_train.py:2205:        emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
    tests/test_train.py:2207:    verdicts = inspect.getsource(factory.landing.land_verdict)
    tests/test_train.py:4285:    tree = ast.parse(path.read_text(encoding="utf-8"))
    tests/test_work_folder.py:115:    tree = ast.parse(source)

### Call 7

Command:
    sed -n 355,372p tests/test_factory_park.py; sed -n 35,46p tests/test_registry.py; grep -n "_tree(\|^SCRIPTS\|^RUN_STATE\|run_state\b.*=" tests/test_factory_park.py tests/test_registry.py | head; sed -n 920,930p tests/test_hand_gate.py; sed -n 185,196p tests/test_retro.py; sed -n 175,186p tests/test_autopilot.py
Exit: 0
Output:
    def _defined(path: Path) -> set[str]:
        import ast

        names = set()
        for node in ast.parse(path.read_text(encoding="utf-8")).body:
            if isinstance(node, ast.FunctionDef | ast.ClassDef):
                names.add(node.name)
            elif isinstance(node, ast.Assign):


    def test_landed_values_are_three() -> None:
        """R4: no reader in the scripts branches on `("auto", "person")` alone; each names
        `autopilot` too, and the factory's own list is the three."""
        found = []
        for path in [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins" / "factory").rglob("*.py")]:
            for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if TWO_VALUES_RE.search(line):
                    found.append(f"{path.relative_to(ROOT).as_posix()}:{n}")
        assert not found, found
        assert factory.BY_VALUES == ("auto", "person", "autopilot")

### Call 8

Command:
    S=<tmp>/tmp.UuHsqEu4Po; git -C $S/c show HEAD~1:.sdlc/round-tests.py > $S/c/.sdlc/old-round-tests.py; git -C <path-to-clone>/.claude/worktrees/348-round-gate-narrower show main:.sdlc/round-tests.py > $S/c/.sdlc/old-round-tests.py
    cat > $S/edits.py <<'EOF'
    import sys
    from pathlib import Path
    which, root = sys.argv[1], Path(sys.argv[2])
    def sub(path, old, new):
        p = root / path
        t = p.read_text()
        assert t.count(old) >= 1, (path, old)
        p.write_text(t.replace(old, new, 1))
    if which == "parking":
        sub("plugins/factory/scripts/parking.py", "    lines = [\n        f\"PARKED", "    # MEND_CAUSES is not read here\n    lines = [\n        f\"PARKED")
    elif which == "verdicts":
        sub("plugins/factory/scripts/factory.py", '"""The review rounds and the decision so far, and the step the loop takes next:', '"""The review rounds and the decision so far, and the step the loop takes next, reworded:')
    elif which == "retro":
        sub("scripts/retro.py", "def _spec_band(n: object) -> str | None:\n", "def _spec_band(n: object) -> str | None:\n    n = n\n")
    EOF
    echo ok; ls $S/c/tests/*.py | grep -v /test_; grep -nE "read_text|read_bytes|open\(|glob|getsource" $(ls $S/c/tests/*.py | grep -v /test_) | head -20
Exit: 0
Output:
    <tmp>/tmp.UuHsqEu4Po/c/tests/uv_run.py
    <tmp>/tmp.UuHsqEu4Po/c/tests/conftest.py:23:    """Every copy of `factory.py` and `sdlc.py` the test modules loaded by path (each a global of
    <tmp>/tmp.UuHsqEu4Po/c/tests/conftest.py:56:st = json.load(open(path)) if os.path.exists(path) else {"issues": [], "calls": []}
    <tmp>/tmp.UuHsqEu4Po/c/tests/conftest.py:62:    json.dump(st, open(path, "w"))
    <tmp>/tmp.UuHsqEu4Po/c/tests/conftest.py:244:        json.loads(state.read_text(encoding="utf-8"))
    <tmp>/tmp.UuHsqEu4Po/c/tests/conftest.py:278:with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
    <tmp>/tmp.UuHsqEu4Po/c/tests/conftest.py:310:    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
    <tmp>/tmp.UuHsqEu4Po/c/tests/factory_helpers.py:158:    text = reply.read_text(encoding="utf-8") if text is None else text
    <tmp>/tmp.UuHsqEu4Po/c/tests/factory_helpers.py:282:    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    <tmp>/tmp.UuHsqEu4Po/c/tests/factory_helpers.py:293:    return factory.read_step(_step(root).read_text(encoding="utf-8"))
    <tmp>/tmp.UuHsqEu4Po/c/tests/factory_helpers.py:333:    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
    <tmp>/tmp.UuHsqEu4Po/c/tests/factory_helpers.py:374:    text = intent.read_text(encoding="utf-8").replace("tier: 1", "tier: 2")
    <tmp>/tmp.UuHsqEu4Po/c/tests/factory_helpers.py:376:    spec = (ROOT / "templates" / "spec.md").read_text(encoding="utf-8")
    <tmp>/tmp.UuHsqEu4Po/c/tests/factory_helpers.py:378:    plan = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
    <tmp>/tmp.UuHsqEu4Po/c/tests/train_driver.py:183:                with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
    <tmp>/tmp.UuHsqEu4Po/c/tests/train_driver.py:194:                with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
    <tmp>/tmp.UuHsqEu4Po/c/tests/train_driver.py:246:plan = json.loads(Path(os.environ["TRAIN_AGENTS"]).read_text(encoding="utf-8"))
    <tmp>/tmp.UuHsqEu4Po/c/tests/train_driver.py:251:lines = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
    <tmp>/tmp.UuHsqEu4Po/c/tests/train_driver.py:269:with open(os.environ["TRAIN_AGENTS_LOG"], "a", encoding="utf-8") as f:
    <tmp>/tmp.UuHsqEu4Po/c/tests/train_driver.py:311:        return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

### Call 9

Command:
    S=<tmp>/tmp.UuHsqEu4Po; cd $S/c && for w in parking verdicts retro; do git checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py $w $S/c && f=$(git diff --name-only -- scripts plugins) && SDLC_CHANGED=$f SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py > $S/new-$w.txt && SDLC_CHANGED=$f SDLC_FORK=HEAD uv run --quiet --script .sdlc/old-round-tests.py > $S/old-$w.txt && echo "== $w ($f) new $(wc -l < $S/new-$w.txt) old $(wc -l < $S/old-$w.txt)" && cat $S/new-$w.txt && echo "-- only old:" && comm -13 $S/new-$w.txt $S/old-$w.txt | tr '\n' ' ' && echo; done; git checkout -q -- scripts plugins
Exit: 0
Output:
    -- only old:
    tests/test_adoption.py tests/test_evals.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_factory_edits.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_factory_ui.py tests/test_gate_queue.py tests/
    == retro (scripts/retro.py) new       14 old       23
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_board_browser.py
    tests/test_comment_health.py
    tests/test_defaults.py
    tests/test_feature_map.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_preflight.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_windows.py
    -- only old:
    tests/test_adoption.py tests/test_evals.py tests/test_factory_agent.py tests/test_factory_gate.py tests/test_factory_seed.py tests/test_function_heat.py tests/test_gate_queue.py tests/test_hand_gate.py tests/test_land.py tests/test_records_
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 10

Command:
    grep -nE "__file__\)?\.read_(text|bytes)|FACTORY_SCRIPT\.read|\.SCRIPT\.read|getsourcefile|ls-files.*\.py|\"grep\"" tests/test_*.py | grep -v test_round_tests | head -30
Exit: 0
Output:
    tests/test_autopilot.py:2927:    script = factory.FACTORY_SCRIPT.read_bytes()
    tests/test_hand_gate.py:1162:    text = Path(module.__file__).read_text(encoding="utf-8")

### Call 11

Command:
    SDLC_CHANGED=guide/review.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_archive.py
    tests/test_config_resolution.py
    tests/test_defaults.py
    tests/test_feature_map.py
    tests/test_findings.py
    tests/test_modules.py
    tests/test_nothing_local.py
    tests/test_round_tests.py
    tests/test_setup_lifecycle.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_windows.py

### Call 12

Command:
    S=<tmp>/tmp.UuHsqEu4Po; git -C $S/c checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py parking $S/c && git -C $S/c diff -- scripts plugins
Exit: 0
Output:
    diff --git a/plugins/factory/scripts/parking.py b/plugins/factory/scripts/parking.py
    index 1c82eff9..9975ab76 100644
    --- a/plugins/factory/scripts/parking.py
    +++ b/plugins/factory/scripts/parking.py
    @@ -163,6 +163,7 @@ def park_fields(

     def park_text(fields: dict, notes: list[str]) -> str:
         """`runs/parked.md`'s text: its key lines in order, then a `- NOTE:` line each."""
    +    # MEND_CAUSES is not read here
         lines = [
             f"PARKED: {fields['step']}", f"ROUND: {fields['round']}",
             f"RESOURCE: {fields['resource']}", f"HOLDER: {fields['holder']}",

### Call 13

Command:
    cd <tmp>/tmp.UuHsqEu4Po/c && SDLC_CHANGED=plugins/factory/scripts/parking.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py
Exit: 0
Output:
    tests/test_factory_agent.py
    tests/test_factory_loop.py
    tests/test_feature_map.py
    tests/test_function_heat.py
    tests/test_hand_gate.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_land.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_nothing_local.py
    tests/test_preflight.py
    tests/test_registry.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_suite_shape.py
    tests/test_train.py
    tests/test_windows.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/348-round-gate-narrower

### Call 14

Command:
    cd <tmp>/tmp.UuHsqEu4Po/c && uv run --group dev pytest tests/test_factory_agent.py -q -k test_mend_causes_decide_nothing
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
    E               assert not <re.Match object; span=(9351, 9362), match='MEND_CAUSES'>
    E                +  where <re.Match object; span=(9351, 9362), match='MEND_CAUSES'> = <built-in method search of re.Pattern object at 0x108f52f20>('"""parking — the factory\'s park and its readiness list, apart from `factory.py` (293).\n\nA
    E                +    where <built-in method search of re.Pattern object at 0x108f52f20> = re.compile('\\bMEND_CAUSES\\b').search
    E                +    and   '"""parking — the factory\'s park and its readiness list, apart from `factory.py` (293).\n\nA host whose check needs s... # a cycle: by id, and the overlaps say why\n        order.append(pick)\n        left.remov
    E                +      where read_text = PosixPath('<tmp>/tmp.UuHsqEu4Po/c/plugins/factory/scripts/parking.py').read_text

    tests/test_factory_agent.py:2026: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_mend_causes_decide_nothing - Asserti...
    1 failed, 156 deselected in 3.64s

