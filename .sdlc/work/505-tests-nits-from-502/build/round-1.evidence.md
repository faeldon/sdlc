# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 389f3de8-1230-4627-a9f7-739063237a13
Task: build

### Call 1

Command:
    ls .sdlc/work/505-tests-nits-from-502 && cat .sdlc/work/505-tests-nits-from-502/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Give the driver's reask branch `_recorded(reply)` and drive one landing reask in a test.
    - Derive the driver's steps from `inspect.getsource(drive_train)`, through its
      `nxt == "<step>"` branches, and check that set against `TRAIN_STEPS`.
    - Add the change-number case to the seed routing test.
    - Rework or remove the "unlisted" half.
    - Write the four indicator unit tests from each function's docstring.

    Nits taken in: 2026-12-20-44, 2026-12-20-45, 2026-12-20-47, 2026-12-20-48, 2026-12-20-49.

    ## Open questions

    - For the "unlisted" half: is there a setup with no sensitive list in which a broken rule would
      name a docs round, or should that half simply be removed?
    - Does anything outside `test_train.py` import `DRIVER_STEPS`? If so, it stays, checked against
      the branches.
    ?? .sdlc/work/505-tests-nits-from-502/
    6905e334 Release 2.1.0
    5acc8ef1 Close 503-remove-older-deploy-shim
    1171e604 Remove the older-deploy-record shim

### Call 2

Command:
    wc -l tests/train_driver.py && cat tests/train_driver.py && grep -rn "DRIVER_STEPS\|drive_train\|reask=" tests | grep -v "^tests/train_driver.py" | head -40
Exit: 0
Output:
    tests/test_train.py:1712:    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:1723:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:1740:    drive_train(factory, root, capsys, resolve=_resolving)
    tests/test_train.py:1760:    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:1794:    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:1851:    readings = drive_train(factory, root, capsys)
    tests/test_train.py:1869:    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:1884:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:1909:    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:1931:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:1983:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:2017:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:2046:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:2068:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:2083:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:2212:    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:2229:    readings = drive_train(factory, root, capsys, resolve=_carrying)
    tests/test_train.py:2250:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
    tests/test_train.py:2266:        readings = drive_train(factory, root, capsys, resolve=_carrying)
    tests/test_train.py:2277:    drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")

### Call 3

Command:
    grep -n "land-reask\|reask\|_ladder\|land_reask" tests/test_train.py | head -40; grep -n "def test_the_train_driver_takes_every_step_a_reading_names" -A25 tests/test_train.py
Exit: 0
Output:
    2783-    for steps in (factory.train._train_gate, factory.train._train_build):
    2784-        emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
    2785-    emitted |= {"checks"}  # `checks_clearance()`'s `step`, named through `done()`
    2786-    verdicts = inspect.getsource(factory.landing.land_verdict)
    2787-    emitted |= set(re.findall(r'out\["next"\](?:, out\["\w+"\])? = \(?\s*"(\w+)"', verdicts))
    2788-    emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
    2789-    emitted.discard("pass")  # a passing round goes on to the next change, never a step
    2790-    assert {"commit", "stack", "gate", "build", "review", "close", "done"} <= emitted
    2791-    assert emitted <= set(factory.train.TRAIN_STEPS), emitted - set(factory.train.TRAIN_STEPS)
    2792-    assert set(factory.train.TRAIN_STEPS) <= DRIVER_STEPS
    2793-    covered = set(factory.train.RUN_STEPS) | set(factory.train.RUN_STOPS) | {"done"}
    2794-    assert covered == set(factory.train.TRAIN_STEPS), covered ^ set(factory.train.TRAIN_STEPS)
    2795-    # 185: `accept` is both, the loop's own step while cleared and the person's while not.
    2796-    assert set(factory.train.RUN_STEPS) & set(factory.train.RUN_STOPS) == {"accept"}
    2797-    own = [f"def _{name}(" for name in ("drive", "land_train")]  # never this test's own text
    2798-    for path in (ROOT / "tests").glob("test_*.py"):
    2799-        text = path.read_text(encoding="utf-8")
    2800-        assert not any(d in text for d in own), path.name
    2801-
    2802-

### Call 4

Command:
    sed -n 1470,1530p tests/test_train.py; grep -n "def _recorded" -A15 tests/factory_helpers.py
Exit: 0
Output:
    ) -> tuple[Path, list[Path]]:
        """Two ready changes that edit README's first line: stacking the second conflicts. `extra` is
        more the second writes, which merges without a conflict."""
        root = _repo(tmp_path, check)
    180:def _recorded(reply: Path, text: str | None = None) -> None:
    181-    """A vouched evidence record for the reply at `reply`, in a change's folder, written by
    182-    `write_evidence_record()` from the calls the reply says it ran (`said_calls()`), as `agent`
    183-    writes one from a real session: a reply filed by hand is judged on its record, since 280
    184-    judges no reply without one. A reply that owes no record is left as it is."""
    185-    folder = next(p for p in reply.parents if p.parent.name == "work")
    186-    record = factory.evidence.evidence_record(folder, reply)
    187-    if record is None:
    188-        return
    189-    root = folder.parents[2]
    190-    if record.is_file():
    191-        record.unlink()
    192-    text = reply.read_text(encoding="utf-8") if text is None else text
    193-    factory.evidence.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))
    194-
    195-

### Call 5

Command:
    grep -n "def land_verdict" -A90 plugins/factory/scripts/landing.py | grep -n "mend\|reask" | head -40
Exit: 0
Output:
    12:3372-    # Kept apart as they're added, by the role that mends each, as `loop_state()` keeps them: a
    15:3375-    mendable: dict[str, list[str]] = {}
    29:3389-            mendable.setdefault(role, []).append(problem)
    35:3395-                mendable.setdefault(role, []).append(problem)
    40:3400-            mendable.setdefault(role, []).extend(found)
    50:3410-        mendable["arbiter"] = wrong
    51:3411-    # Each role is mended once a landing round, then asked afresh once (264), counted apart from
    52:3412-    # every build round's: `left` has a mend left, `spent` a reask left.
    53:3413-    owed = {role: found for role, found in mendable.items() if found}
    54:3414-    mends, reasks = land_mended(folder, n), land_reasked(folder, n)
    55:3415-    left = [r for r in owed if r not in mends]
    56:3416-    spent = [r for r in owed if r in mends and r not in reasks]
    59:3419-    # never mended, whatever the round has settled.
    89:3449-           "problems": problems, "mend": [], "reask": []}  # fmt: skip

### Call 6

Command:
    grep -n "def _three\|def _begin" -A12 tests/test_train.py | head -40; grep -n "def land_mended\|def land_reasked" -A12 plugins/factory/scripts/*.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/landing.py-199-    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    plugins/factory/scripts/landing.py-200-    pairs = (line.partition(" ") for line in lines)
    plugins/factory/scripts/landing.py-201-    return {
    plugins/factory/scripts/landing.py-202-        factory.run_records.RENAMED.get(r, r) for r, _, rnd in pairs if rnd.strip() == f"land-{n}"
    plugins/factory/scripts/landing.py-203-    }
    plugins/factory/scripts/landing.py-204-
    plugins/factory/scripts/landing.py-205-
    plugins/factory/scripts/landing.py:206:def land_reasked(folder: Path, n: int) -> set[str]:
    plugins/factory/scripts/landing.py-207-    """The roles `agent` has asked afresh in landing round `n` (264), from the
    plugins/factory/scripts/landing.py-208-    `<role> land-<n> reask` lines of `runs/mended`, which `land_mended()` skips."""
    plugins/factory/scripts/landing.py-209-    path = folder / factory.run_records.MENDED
    plugins/factory/scripts/landing.py-210-    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    plugins/factory/scripts/landing.py-211-    want = [f"land-{n}", factory.REASK]
    plugins/factory/scripts/landing.py-212-    return {
    plugins/factory/scripts/landing.py-213-        factory.run_records.RENAMED.get(p[0], p[0]) for p in map(str.split, lines) if p[1:] == want
    plugins/factory/scripts/landing.py-214-    }
    plugins/factory/scripts/landing.py-215-
    plugins/factory/scripts/landing.py-216-
    plugins/factory/scripts/landing.py-217-def cases_failures(record: dict | None) -> dict[str, list[str]]:
    plugins/factory/scripts/landing.py-218-    """Each failed case in a run's `scope.json` and the graders that failed in its runs, in

### Call 7

Command:
    grep -n "def test_start_routes_a_seed_to_its_form" -B3 -A40 tests/test_factory_seed.py; grep -n "def test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full" -B3 -A50 tests/test_factory_depth.py
Exit: 0
Output:
    930-    """271 R11: with `[light] rounds` equal to `rounds`, or no sensitive list, neither the
    931-    question nor the preview names a docs round, which can't happen there."""
    932-    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    933-    root = _change(tmp_path / "equal", 1, "plan", config=config)
    934-    _on_base(root, "rounds = 2\n")
    935-    out = _preview(root, capsys)
    936-    assert "(or code and behaviour in up to 2 rounds when the diff touches no" in out["details"]
    937-    assert "docs-only" not in out["details"] and "docs-only" not in out["preview"]
    938-    out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
    939-    assert "docs-only" not in out["details"] and "docs-only" not in out["preview"]
    940-
    941-
    942-def test_readme_names_the_docs_round() -> None:
    943-    """271 R13: the *Depth follows risk* bullet says when a light run gets its docs round and
    944-    when it exhausts."""
    945-    text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
    946-    bullet = text.split("**Depth follows risk.**")[1].split("### ")[0]
    947-    assert "one docs-only round" in bullet and "the docs reviewer alone" in bullet
    948-    assert "`[light] rounds` is below `rounds`" in bullet
    949-    assert "exhausts" in bullet and "a docs round that strays" in bullet.lower()

### Call 8

Command:
    grep -n "def cli_start" -A20 plugins/factory/scripts/factory.py; sed -n 860,928p tests/test_factory_depth.py; grep -n "docs-only\|def _on_base\|def _preview" -A6 tests/test_factory_depth.py | head -60
Exit: 0
Output:
    911:    """271 R9: the docs round's rework says it is the docs-only round, names the kept changes'
    912-    paths as all it may edit, and hands no nits."""
    913-    root = _docs_run(tmp_path, capsys, [README_KEPT])
    914-    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-2" / "code.md"
    915-    review.write_text(review.read_text() + "- NIT: src/a.py:9: a long line {style S med}\n")
    916-    assert factory.run_state.cheap_nits(_verdicts(root, capsys)["rounds"][-1]), "a cheap nit"
    917-    state = _verdicts(root, capsys)
    --
    923:    assert "docs-only round" in prompt and "edit README.md alone" in prompt, prompt
    924-    # The script's own path is the checkout's, whose name may hold any word: never the prompt's.
    925-    words = prompt.replace(factory.FACTORY_SCRIPT.as_posix(), "<factory-script>")
    926-    assert "nits" not in words, words
    927-
    928-
    929-def test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full(tmp_path, capsys):
    --
    937:    assert "docs-only" not in out["details"] and "docs-only" not in out["preview"]
    938-    out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
    939:    assert "docs-only" not in out["details"] and "docs-only" not in out["preview"]
    940-

### Call 9

Command:
    grep -n "docs-only\|def docs_round_offered\|def docs_round" plugins/factory/scripts/*.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1981:def docs_round(
    plugins/factory/scripts/factory.py:2085:DOCS_ROUND_CLAUSE = ", plus one docs-only round"

### Call 10

Command:
    grep -n "DOCS_ROUND_CLAUSE\|DOCS_ROUND_WHEN\|docs_offered\|def light_offered" plugins/factory/scripts/factory.py | head; sed -n 2080,2100p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # What the build question and its preview add after the light depth's rounds where a light run
    # can take its docs round (271).
    DOCS_ROUND_CLAUSE = ", plus one docs-only round"


    def _docs_round_can(start: dict) -> bool:
        """Whether a light run can take its docs round (`docs_round()`): `[light] rounds` below
        `rounds`, as `start` reads them."""
        return start["light"]["rounds"] < start["rounds"]


    # The fields of a run a build's yes approves, as its question and preview name them (303 R2): with
    # the base branch's `[commands] check` (and `round_check`, when set) and `[review] sensitive`,
    # `run_digest()` hashes them.
    RUN_KEYS = (
        "tier", "reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui", "efforts_at",
        "fable",
    )  # fmt: skip

### Call 11

Command:
    sed -n 2195,2265p plugins/factory/scripts/factory.py
Exit: 0
Output:
        archive and the round, or, with `upgraded`, its record and `spec`, the spec.md it wrote. The
        docs round is named where the question names it (`_docs_round_can()`), with a `sensitive`
        list; with a hold, a `Waits on:` line first for each of `waits`. Cut to `PREVIEW_LINES`: the
        skill shows all of it above; a `note` (`shell_note()`) is its last line, after the cut."""
        gate = (
            f"Gate: {check}, on each build before any reviewer (up to 2 fixes a round)"
            if check
            else "Gate: no gate configured"
        )
        light = start["light"]
        rounds = (
            f"Rounds: full, up to {start['rounds']} ({_listed(start['reviewers'])}); light, up to "
            f"{light['rounds']} ({_listed(light['reviewers'])})"
            f"{DOCS_ROUND_CLAUSE if sensitive and _docs_round_can(start) else ''}; at most "
            f"{start['max_runs']} agent runs"
        )
        lines = [*holding.wait_lines(waits), gate, rounds]
        for level in ("full", "light"):
            models, efforts = start["models_at"][level], (start.get("efforts_at") or {}).get(level, {})
            lines.append(f"Models, {level}: " + ", ".join(

### Call 12

Command:
    grep -n "def _change" -A20 tests/test_factory_depth.py tests/factory_helpers.py | grep -n "config\|sensitive" | head; grep -n "rounds" plugins/factory/defaults/factory.toml 2>/dev/null | head; grep -rn "DEFAULT.*rounds\|\"rounds\": " plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    6:tests/factory_helpers.py-109-    config: str | None = None,
    11:tests/factory_helpers.py-114-    if config is not None:
    13:tests/factory_helpers.py-116-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    plugins/factory/scripts/factory.py:317:    "rounds": 3,
    plugins/factory/scripts/factory.py:318:    "light": {"reviewers": ["code"], "rounds": 2},
    plugins/factory/scripts/factory.py:979:        "rounds": DEFAULTS["rounds"],
    plugins/factory/scripts/factory.py:984:            "rounds": light["rounds"],
    plugins/factory/scripts/factory.py:1735:    light = {"reviewers": light_reviewers(cfg, tier), "rounds": cfg["light"]["rounds"]}
    plugins/factory/scripts/factory.py:1755:            "reviewers": list(chosen["reviewers"]), "rounds": chosen["rounds"]}  # fmt: skip
    plugins/factory/scripts/factory.py:2134:        "tier": tier, "reviewers": cfg["reviewers"], "rounds": cfg["rounds"],

### Call 13

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full 2>&1 | tail -8
Exit: 0
Output:
    E         ?           +++++++++
    E           Models, full: spec-writer opus high, builder opus medium, code sonnet medium, security opus high, test sonnet medium, behaviour sonnet medium, ui sonnet medium, ux sonnet medium, docs sonnet medium, arbiter sonnet medium, approv
    E           Models, light: spec-writer opus high, builder opus medium, code sonnet medium, security opus high, test sonnet medium, behaviour sonnet medium, ui sonnet medium, ux sonnet medium, docs sonnet medium, arbiter sonnet medium, appro

    tests/test_factory_depth.py:939: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full
    1 failed in 1.03s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full 2>&1 | grep -E "test_factory_depth.py:[0-9]+|passed|failed"
Exit: 0
Output:
    tests/test_factory_depth.py:939: AssertionError
    1 failed in 1.72s

### Call 15

Command:
    git diff --stat && cat scripts/indicators.py | head -60 && grep -n "^def \|^[A-Z_]* = " scripts/indicators.py
Exit: 0
Output:
    517:def drifted_tests(
    567:INDICATOR_HEAD = ("Indicator", "Unit", "Value", "Last retrospective", "Change")
    568:HEADER = "| " + " | ".join(INDICATOR_HEAD) + " |"
    570:NAME_MAX = 200
    571:UNIT_MAX = 40
    574:def _finite(value: float) -> bool:
    582:def _one_line(value: object, most: int) -> bool:
    586:def host_rows(output: str) -> tuple[list[dict] | None, str | None]:
    628:def cell(text: str) -> str:
    633:def number(value: float) -> str:
    640:def signed(change: float | None) -> str:
    651:def _cells(line: str) -> list[str]:
    667:def _parsed(text: str) -> float | None:
    677:def report_rows(
    702:def _day(value: object) -> date | None:
    710:def repeat_runs(
    745:def rework_chains(links: list[tuple[str, str]], least: int = 2) -> list[list[str]]:
    769:BULLET_KEY_RE = re.compile(r"- \*\*(.+?)\*\*(?: \(\d+\))?$")
    772:def bullet_leads(units: list[tuple[str, str]]) -> list[str]:
    777:def prompt_keys(units: list[tuple[str, str]], prompt: re.Pattern) -> list[str]:

### Call 16

Command:
    sed -n 700,800p scripts/indicators.py; head -40 tests/test_indicators.py; grep -n "repeat_runs\|rework_chains\|bullet_leads\|prompt_keys" tests/*.py scripts/*.py | grep -v "^scripts/indicators.py"
Exit: 0
Output:
    @pytest.mark.parametrize(
        ("path", "kind"),
        [
            ("tests/test_drafts.py", "tests"),
            ("pkg/test/helpers.py", "tests"),
            ("spec/drafts_spec.rb", "tests"),
            ("src/__tests__/drafts.js", "tests"),
            ("test_drafts.py", "tests"),
            ("drafts_test.go", "tests"),
            ("src/drafts.test.ts", "tests"),
            ("src/drafts.spec.ts", "tests"),
            ("docs/test_guide.md", "tests"),
            ("README.md", "docs"),
            ("guide/process.rst", "docs"),
            ("notes/usage.adoc", "docs"),
    scripts/retro.py:4984:            items += [f"{path}: {k}" for k in indicators.prompt_keys(units, sdlc.PROMPT_RE)]
    scripts/retro.py:4986:            items += indicators.bullet_leads(units)
    scripts/retro.py:5042:    found = indicators.repeat_runs(touched, REPEAT_LEAST, REPEAT_DAYS, skip) if enough else []
    scripts/retro.py:5043:    chains = indicators.rework_chains([(r["change"], r["reworks"]) for r in rework])

### Call 17

Command:
    grep -n "^PROMPT_RE\|REPEAT_LEAST =\|REPEAT_DAYS =" scripts/sdlc.py scripts/retro.py; tail -30 tests/test_indicators.py
Exit: 0
Output:
    def test_a_cell_escapes_what_a_table_would_split_on() -> None:
        assert indicators.cell("a|b\\c") == "a\\|b\\\\c"
        assert [indicators.number(v) for v in (3, 3.0, 0.25, -2)] == ["3", "3", "0.25", "-2"]
        assert [indicators.signed(v) for v in (3, -2, 0, 0.5, None)] == ["+3", "−2", "0", "+0.5", "—"]


    def test_report_rows_reads_any_table_by_its_header_and_key_columns() -> None:
        """184 R7: one parser reads the indicator table and the scorecard's, each by its own header,
        keyed by the columns named and reading the column asked for."""
        head = ("Pillar", "Role", "Figure", "Unit", "Value", "n", "Trend")
        text = (
            "| Pillar | Role | Figure | Unit | Value | n | Trend |\n|---|---|---|---|---|---|---|\n"
            "| Speed | headline | Median lead time, factory | minutes | 76 | 6 | unknown |\n"
            "| Cost | headline | Median dollars | USD | — | 0 | unknown |\n\n" + TABLE
        )
        assert indicators.report_rows(text, head, keys=(0, 2), value=4) == {
            ("Speed", "Median lead time, factory"): 76, ("Cost", "Median dollars"): None,
        }  # fmt: skip
        assert indicators.report_rows(text, head, keys=(0, 2), value=5)[("Cost", "Median dollars")] == 0
        assert indicators.report_rows(text) == indicators.report_rows(TABLE)

### Call 18

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_landing_reask_with_no_mend_writes_a_vouched_reply 2>&1 | grep -E "^E  |test_train.py:[0-9]+|passed|failed" | head -15
Exit: 0
Output:
    1 passed in 4.76s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_landing_reask_with_no_mend_writes_a_vouched_reply 2>&1 | grep -E "^E  |test_train.py:[0-9]+|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert (['001-aa'] == ['001-aa', '002-bb']
    E
    E         Right contains one more item: '002-bb'
    E         Use -v to get more diff)
    tests/test_train.py:1547: AssertionError
    1 failed in 4.25s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_landing_reask_with_no_mend_writes_a_vouched_reply
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 25.38s

### Call 21

Command:
    grep -n "^import\|^from train_driver" tests/test_train.py
Exit: 0
Output:
    13:import contextlib
    14:import importlib.util
    15:import inspect
    16:import io
    17:import json
    18:import os
    19:import re
    20:import shutil
    21:import signal
    22:import subprocess
    23:import sys
    24:import threading
    25:import time
    29:import in_process
    30:import intents
    31:import pytest
    33:from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified
    3645:import pathlib, sys, time

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    t = t.replace("from train_driver import DRIVER_STEPS, asked,", "from train_driver import asked,", 1)
    p.write_text(t, newline="\n") if False else p.write_bytes(t.encode())
    p = Path("tests/train_driver.py"); t = p.read_text()
    old = '''# Every `next` a reading names that the driver takes, `done` and `stop` included.
    DRIVER_STEPS = frozenset(
        {"commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
         "arbitrate", "mend", "reask", "close", "stop", "done"}
    )  # fmt: skip


    '''
    assert old in t
    p.write_bytes(t.replace(old, "").encode())
    EOF
    grep -rn "DRIVER_STEPS" . --include=*.py --include=*.md | grep -v "^./.sdlc/work/505-tests-nits-from-502"
Exit: 0
Output:
    (eval):18: no matches found: --include=*.py

### Call 23

Command:
    git grep -n "DRIVER_STEPS"; sed -n 15,22p tests/train_driver.py
Exit: 0
Output:
    .sdlc/work/inbox.md:122:Left undone by 502-tests-that-can-fail, filed as a nit when it landed: `tests/test_train.py`'s `TRAIN_STEPS <= DRIVER_STEPS` compares two lists kept by hand: a step added to both with no branch in the driver passes.
    import json
    import os
    from pathlib import Path

    from factory_helpers import _recorded

    def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
        capsys.readouterr()

### Call 24

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.57s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: {'checks'}
    E       assert {'accept', 'a...'commit', ...} <= {'accept', 'a...'commit', ...}
    E
    E         Extra items in the left set:
    E         'checks'

### Call 26

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.18s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.25s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form 2>&1 | grep -E "^E  |test_factory_seed.py:[0-9]+|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: assert ([] == [(PosixPath('...ec', 'fable')]
    E
    E         Right contains one more item: (PosixPath('<tmp>/pytest-of-<user>/pytest-3445/test_start_routes_a_seed_to_it0'), '008', 'spec', 'fable')
    E         Use -v to get more diff)
    tests/test_factory_seed.py:761: AssertionError

### Call 29

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.46s

### Call 30

Command:
    cat >> tests/test_indicators.py <<'EOF'


    def test_repeat_runs_counts_least_changes_within_days() -> None:
        """A path three changes touched within seven days is a run, its longest run's changes in
        close order and its span; one a day further apart, or two changes, is none. A path `skip`
        names, and a change whose date doesn't read, are left out."""
        touched = [
            ("001", "2026-12-01", ["src/a.py", "src/b.py", "docs/x.md"]),
            ("002", "2026-12-04", ["src/a.py", "src/b.py", "docs/x.md"]),
            ("003", "2026-12-08", ["src/a.py", "docs/x.md"]),
            ("004", "2026-12-09", ["src/b.py"]),
            ("005", "someday", ["src/b.py"]),
        ]
        skip = lambda path: path.startswith("docs/")  # noqa: E731
        assert indicators.repeat_runs(touched, 3, 7, skip) == [
            {"path": "src/a.py", "changes": ["001", "002", "003"], "days": 7},
        ]
        assert indicators.repeat_runs(touched, 3, 6, skip) == [], "a day too far apart"
        assert indicators.repeat_runs(touched, 4, 7, skip) == [], "too few changes"
        rows = indicators.repeat_runs(touched, 2, 7, _none)
        assert [(r["path"], r["changes"]) for r in rows] == [
            ("docs/x.md", ["001", "002", "003"]),
            ("src/a.py", ["001", "002", "003"]),
            ("src/b.py", ["002", "004"]),
        ], "the most changes first, then by path; 005's date doesn't read"


    def test_rework_chains_needs_least_links() -> None:
        """C reworks B, which reworks A: two links, a chain at `least` 2, oldest first; a single link
        is none, and a loop is no chain."""
        links = [("003", "002"), ("002", "001"), ("005", "004")]
        assert indicators.rework_chains(links) == [["001", "002", "003"]]
        assert indicators.rework_chains(links, least=3) == []
        assert indicators.rework_chains(links, least=1) == [["001", "002", "003"], ["004", "005"]]
        assert indicators.rework_chains([("a", "b"), ("b", "a")]) == []


    def test_bullet_leads_reads_each_bold_lead_in_order() -> None:
        units = [
            ("Ship > - **Run the gate**", "- **Run the gate** before the review."),
            ("Ship > a paragraph", "Prose."),
            ("Ship > - **Ask once** (2)", "- **Ask once** again."),
            ("Ship > - **not a lead** trailing", "text"),
        ]
        assert indicators.bullet_leads(units) == ["Run the gate", "Ask once"]


    def test_prompt_keys_names_each_prompt_by_its_block() -> None:
        """Each prompt line once, named by its block's key; a block with none is left out."""
        prompt = re.compile(r"^<[^>]", re.M)
        units = [
            ("Process > Tests", "<how you test>\n<what you run>"),
            ("Process > Review", "Each change is reviewed."),
            ("Process > Ship", "Ship it.\n<when it ships>"),
        ]
        assert indicators.prompt_keys(units, prompt) == [
            "Process > Tests", "Process > Tests", "Process > Ship",
        ]  # fmt: skip
    EOF
    grep -n "^import re" tests/test_indicators.py || sed -n 5,10p tests/test_indicators.py
Exit: 0
Output:
    from __future__ import annotations

    import ast
    import importlib.util
    from pathlib import Path

### Call 31

Command:
    uv run --group dev pytest -q tests/test_indicators.py -k "repeat_runs or rework_chains or bullet_leads or prompt_keys" 2>&1 | grep -E "^E  |test_indicators.py:[0-9]+|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: the most changes first, then by path; 005's date doesn't read
    E       assert [('docs/x.md'...001', '002'])] == [('docs/x.md'...002', '004'])]
    E
    E         At index 2 diff: ('src/b.py', ['001', '002']) != ('src/b.py', ['002', '004'])
    E         Use -v to get more diff
    tests/test_indicators.py:657: AssertionError
    1 failed, 3 passed, 93 deselected in 0.07s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_indicators.py -k "repeat_runs or rework_chains or bullet_leads or prompt_keys"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 93 deselected in 0.06s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_indicators.py -k "repeat_runs or rework_chains or bullet_leads or prompt_keys" 2>&1 | grep -E "^E   |test_indicators.py:[0-9]+|passed|failed" | grep -v "^E    " 
Exit: 0
Output:
    tests/test_indicators.py:651: AssertionError
    tests/test_indicators.py:668: AssertionError
    tests/test_indicators.py:681: AssertionError
    tests/test_indicators.py:692: AssertionError
    4 failed, 93 deselected in 0.08s

### Call 34

Command:
    git status --short && git diff --stat -- scripts plugins
Exit: 0
Output:
     M tests/test_factory_depth.py
     M tests/test_factory_seed.py
     M tests/test_indicators.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/505-tests-nits-from-502/

### Call 35

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_landing_reask_with_no_mend_writes_a_vouched_reply tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names tests/test_train.py::test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full tests/test_indicators.py
Exit: 0
Output:
    ........................................................................ [ 70%]
    ..............................                                           [100%]
    102 passed in 8.08s

### Call 36

Command:
    uv run --group dev ruff check tests && uv run --group dev ruff format --check tests
Exit: 0
Output:
    All checks passed!
    180 files already formatted

### Call 37

Command:
    ! git grep -n "DRIVER_STEPS" -- tests docs README.md plugins scripts AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

