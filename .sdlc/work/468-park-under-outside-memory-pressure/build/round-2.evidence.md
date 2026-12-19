# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a858d9a2-e764-41f3-afa3-727f45f03f69
Task: rework

### Call 1

Command:
    grep -n "culprit\|MACHINE_STALE\|nowrap\|function machineLine\|m-head\|m-culprit" scripts/board.html | head -50; grep -n "def culprit_line\|MACHINE_STALE\|culprit" scripts/sdlc.py | head
Exit: 0
Output:
    267:  overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
    271:  overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0;
    357:.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
    1322:const MACHINE_STALE_SECONDS = 300;
    1355:// Who holds the memory (468 R15), in `status`'s words (`sdlc.py`'s `culprit_line()`): while the
    1358:function culpritLine(r) {
    1374:// than `MACHINE_STALE_SECONDS` by `now`, the time the state was served (`st.at`), reads `cpu
    1376:function machineLine(m, now) {
    1380:  const stale = age > MACHINE_STALE_SECONDS;
    1393:  const culprit = culpritLine(r);
    1394:  const culpritSpan = culprit ? h("span", { class: "m-culprit" }, culprit) : null;
    1409:      h("div", { class: "m-headline" }, h("h2", { class: "m-head" }, "Machine"),
    1411:          culpritSpan ? " · " : null, culpritSpan)),
    1443:      h("h2", { class: "m-head", title: "the order a freed slot goes to: landings, then urgent, then the most waited on" },
    1466:    h("h2", { class: "m-head" }, `Waiting on others · ${waits.length}`),
    13867:def culprit_line(reading: dict) -> str | None:
    13926:    culprit = culprit_line(reading)
    13927:    if m and (m["used"] or m.get("rules") or culprit):
    13948:        if culprit:
    13949:            print(f"    {culprit}")

### Call 2

Command:
    sed -n 170,230p scripts/board.html && sed -n 1315,1420p scripts/board.html && sed -n 13850,13955p scripts/sdlc.py && grep -n "MACHINE_STALE\|def machine_use\|stale" scripts/sdlc.py | head -30
Exit: 0
Output:
            if m.get("rules"):
                print(f"    ⚠  {m['rules']}")

        # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
        rel = a.get("release")
        shims = rel.get("deprecations", {}) if rel else {}
    3947:    # stale, and only on the run after it failed.
    4461:    `at`, `words`, `names`, `until`, `points` and `stale` (a `lands:` change neither among
    4476:    keys = ("id", "at", "words", "names", "until", "points", "stale")
    4489:    stale = "  (stale: its change is gone: instruct --close it)" if line["stale"] else ""
    4491:            f"  · until {line['until']}{points}{stale}")  # fmt: skip
    4494:def machine_use(home: Path, trunk: str | None = None) -> dict:
    7546:        out["why"] = "no review round is recorded (round 1, a stale one, or no --shipping)"
    10741:# as `stale` (the code it names has moved on) or as `wontfix` (true, but not worth doing).
    10745:    "nit": ("duplicate", "stale", "wontfix"),
    13664:    folder has both: a CLAUDE.md importing AGENTS.md can still say things of its own. `stale`:
    13711:    stale = []
    13717:                    stale.append(
    13732:        "stale": stale,
    14203:    # Here, not in `analyze()`: a stale base is a nudge, and `vet --strict` refuses on any problem.

### Call 3

Command:
    grep -rn "MACHINE_STALE_SECONDS\|culprit" tests/ | head -30; grep -n "def _run_time" -A12 scripts/factory_records.py
Exit: 75
Output:
    468-park-under-outside-memory-pressure: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 4

Command:
    grep -rn "MACHINE_STALE_SECONDS\|culprit" tests/ | head -30; grep -n "def _run_time" -A12 scripts/factory_records.py
Exit: 0
Output:
    tests/test_board.py:6766:        [span] = _culprits(tree)
    tests/test_board.py:6769:    none = _strips([{**culprit, "pressure": False}, {**_mem(1.1), "pressure": True}])
    tests/test_board.py:6770:    assert not any(_culprits(t) for t in none), "a span with no pressure or no culprit"
    tests/test_board.py:6772:    assert '"m-culprit"' in body.group(1) and "innerHTML" not in body.group(1)
    tests/test_sdlc.py:3811:def test_read_reading_keeps_the_factorys_own_and_the_culprit() -> None:
    tests/test_sdlc.py:3830:def test_status_names_the_culprit_under_pressure(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_sdlc.py:3846:def test_status_names_no_culprit_without_it(tmp_path: Path, capsys, monkeypatch, reading) -> None:
    1938:def _run_time(value: object) -> datetime | None:
    1939-    try:
    1940-        return datetime.strptime(value, RUN_TIME_FORMAT).replace(tzinfo=UTC)
    1941-    except (TypeError, ValueError):
    1942-        return None
    1943-
    1944-
    1945-def _json_rows(text: str) -> list[dict]:
    1946-    rows = []
    1947-    for line in text.splitlines():
    1948-        try:
    1949-            row = json.loads(line)
    1950-        except ValueError:

### Call 5

Command:
    sed -n 5265,5310p tests/test_board.py; sed -n 6700,6775p tests/test_board.py; sed -n 3800,3870p tests/test_sdlc.py
Exit: 0
Output:
    @pytest.mark.parametrize("reading", [
        {"pressure": False, "mem_own": GIB, "mem_outside": CULPRIT},
        {"pressure": True},
    ])  # fmt: skip
    def test_status_names_no_culprit_without_it(tmp_path: Path, capsys, monkeypatch, reading) -> None:
        """468 R14: no pressure, or no `mem_outside`, and the line isn't printed."""
        root = _repo(tmp_path)
        _machine_reading(root, **reading)
        text = _status_text(root, capsys, monkeypatch)
        assert "memory held by" not in text and "■ Machine" not in text, text


    def test_status_prints_no_control_character_of_a_name(tmp_path: Path, capsys, monkeypatch) -> None:
        """468 R14: a stand-in name carrying control characters reaches the terminal without them."""
        root = _repo(tmp_path)
        _machine_reading(root, mem_own=0, mem_outside={"name": "exa\x1b[2Jmple\x07", "bytes": GIB})
        text = _status_text(root, capsys, monkeypatch)
        assert "memory held by exa[2Jmple, 1.0 GB" in text, text
        assert "\x1b" not in text and "\x07" not in text

### Call 6

Command:
    grep -n "R14\|R15\|stale" .sdlc/work/468-park-under-outside-memory-pressure/spec.md | head; cat .sdlc/work/468-park-under-outside-memory-pressure/reviews/round-1/verified.md | head -60
Exit: 0
Output:
    34:R8. A parked agent step holds the run until its retry. When `verdicts` names, for the same round, a step an agent park stands in front of (any `TASK_STEP` step), it names `parked` until the park's retry. From the retry on it names the st
    46:R14. `factory_records.read_reading()` keeps `mem_own` (a whole number, 0 or more) and `mem_outside` (`name` a non-empty string with C0 and C1 control characters dropped, cut to 64; `bytes` a whole number, 0 or more). Anything else in the
    48:R15. Under the same condition, the board's Machine strip shows the same words in an `m-culprit` span after the memory figure, fresh or stale (a stale strip already says its age), built with `h()` and `textContent`. A test in `tests/test_
    64:**Parking the step.** `cmd_agent()` reads memory before `agent_hold()`, for `TASK_STEP`'s tasks alone (R6, R7). Outside pressure goes to `parking._agent_busy()`, the twin of `_gate_busy()`, which writes the park on `OUTSIDE_BUSY` through
    68:**Showing the cause.** `read_reading()` keeps the two new fields, cleaned. `status` and the board name the process and the factory's own share while the last reading says pressure (R14, R15). The park record itself names only `OUTSIDE_BU
    - KEPT: ux: C1: scripts/board.html:1409: the culprit text sits in the nowrap Machine headline (CSS line 188-189). `.m-gauge` has `min-width: max-content`, so the long line widens the gauge instead of wrapping.
    - KEPT: ux: C2: scripts/board.html:1359: `culpritLine` never checks `stale`, so the board names a process beside `mem stale` after the pressure may have ended. `culprit_line()` in sdlc.py:13867 has no age check either. `status` prints the a
    - KEPT: docs: C3: docs/REFERENCE.md:972-973: this change adds a third park line, `memory held outside the factory`, and the paragraph doesn't cover it. The gap comes from this change's new behaviour, not from old doc text, so `untouched` do
    - KEPT: docs: C4: docs/REFERENCE.md:1286: the Machine paragraph doesn't mention the new `memory held by <name>` line, which `status` prints (sdlc.py:13948) and the board's strip shows. The same reasoning as C3 applies.

    ## Notes
    - Bash refused every call with exit 75, "the machine's slots stayed short", so I could only read files. I ran no grep, test or diff.
    - I read board.html 175-205 and 1335-1419, and sdlc.py 13840-13980.
    - I couldn't confirm that no `.m-culprit` CSS rule exists. If one already sets `white-space: normal` on a wrapping line, C1 would need a narrower fix.
    - I didn't read the REFERENCE.md lines for C3 and C4. I kept them on the strength of the change text and the code that prints the new line. Reading them would settle whether the docs already cover it.

### Call 7

Command:
    grep -n "m-culprit\|_headline\|def _strips\|def _figs" tests/test_board.py | head; grep -n "\.m-part\|\.strip {" -A3 scripts/board.html | head -20
Exit: 0
Output:
    5250:def _figs(tree, cls: str = "") -> list[dict]:
    5257:def _headline(tree) -> str:
    5287:    assert [_headline(t) for t in got] == [
    5300:        assert "×" not in _headline(stale), "no ratio for a stale reading"
    5303:    assert _headline(old) == "Machinemem stale · 2h 0m ago"
    5325:    assert [_headline(t) for t in got] == [
    5379:    assert _headline(got[5]) == "Machinemem –"
    6750:    return [n for n in _nodes(tree, "span") if n["attrs"].get("class") == "m-culprit"]
    6756:    `m-culprit` span after the memory figure, fresh or stale; without pressure, or without the
    168:.strip {
    169-  display: grid; grid-template-columns: minmax(220px, 1fr) minmax(0, 1.6fr) minmax(0, 1.4fr);
    170-  gap: 8px 20px; align-items: start; padding: 10px 16px; font-size: 12px;
    171-  background: var(--panel); border-bottom: 1px solid var(--line);
    --
    174:  .strip { grid-template-columns: 1fr; }
    175-}
    176:.m-part { display: flex; flex-direction: column; gap: 4px; min-width: 0; }
    177-.m-head {
    178-  margin: 0; font-size: 11px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase;
    179-  color: var(--muted);

### Call 8

Command:
    sed -n 5240,5262p tests/test_board.py
Exit: 0
Output:
        """`machineLine()` on `MACHINE` with each of `readings` (each over `MACHINE`'s own, None for
        no reading at all), served at `now`."""
        machines = [{**MACHINE, "reading": None if r is None else {**MACHINE["reading"], **r}}
                    for r in readings]  # fmt: skip
        return _run_cards(f"input.map(m => machineLine(m, {now}))", machines)


    def _figs(tree, cls: str = "") -> list[dict]:
        """The heading line's figure spans (`m-cpu`, `m-mem`), each node, those starting `cls`."""
        return [n for n in _nodes(tree, "span")
                if n["attrs"].get("class", "").startswith(("m-cpu", "m-mem"))
                and n["attrs"]["class"].startswith(cls)]  # fmt: skip


    def _headline(tree) -> str:
        [line] = [n for n in _nodes(tree, "div") if n["attrs"].get("class") == "m-headline"]
        return _text(line)


    def _bars(tree) -> list[dict]:

### Call 9

Command:
    grep -n "def _nodes" -A10 tests/test_board.py | head -14; grep -n "children" tests/test_board.py | head -5
Exit: 75
Output:
    468-park-under-outside-memory-pressure: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 10

Command:
    grep -n "def _nodes" -A10 tests/test_board.py | head -14; grep -n '\["children"\]\|"kids"' tests/test_board.py | head -5
Exit: 0
Output:
    2397:def _nodes(tree, tag: str | None = None) -> list[dict]:
    2398-    found = []
    2399-    for n in tree if isinstance(tree, list) else [tree]:
    2400-        if isinstance(n, dict):
    2401-            if tag is None or n["tag"] == tag:
    2402-                found.append(n)
    2403-            found += _nodes(n["kids"], tag)
    2404-    return found
    2405-
    2406-
    2407-def _text(tree) -> str:
    2403:            found += _nodes(n["kids"], tag)
    2412:    return _text(tree["kids"])
    2477:    items = [n for n in ul["kids"] if isinstance(n, dict)]
    2480:    assert [_text(n) for n in _nodes(items[1]["kids"], "li")] == ["nested"]
    5264:    return [{**n["kids"][0]["attrs"], "title": n["attrs"].get("title")}

### Call 11

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py -k test_machine_line_names_the_culprit
Exit: 1
Output:
            culprit = {**_mem(1.1), "mem_own": round(1.4 * GiB), "mem_outside": CULPRIT}
            fresh, stale = _run_cards(
                "input.ages.map(a => machineLine(input.m, input.at + a))",
                {"m": {**MACHINE, "reading": {**MACHINE["reading"], **culprit, "pressure": True}},
                 "at": READ_AT, "ages": [60, 7200]},
            )  # fmt: skip
            for tree in (fresh, stale):
                [span] = _culprits(tree)
                assert _text(span) == said, _text(span)
    >           assert said not in _headline(tree), "the culprit is out of the nowrap headline"
    E           AssertionError: the culprit is out of the nowrap headline
    E           assert 'memory held... hold 1.4 GB' not in 'Machinemem ... hold 1.4 GB'
    E
    E             'memory held by exa...n steps hold 1.4 GB' is contained here:
    E               Machinemem 1.1× · memory held by examplecached, 8.1 GB; the factory's own steps hold 1.4 GB

    tests/test_board.py:6771: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_machine_line_names_the_culprit - AssertionEr...
    1 failed, 620 deselected in 0.73s

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text(encoding="utf-8")
    def rep(a, b):
        global s
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    rep(""".m-cpu.stale, .m-mem.stale { color: var(--muted); font-style: italic; }
    """, """.m-cpu.stale, .m-mem.stale { color: var(--muted); font-style: italic; }
    /* Who holds the memory (468 R15): a line of its own under the gauge, wrapping, since the headline
       is `nowrap` and the gauge as wide as its slots; muted and slanted as the figures are once stale. */
    .m-culprit { color: var(--wait); white-space: normal; overflow-wrap: anywhere; }
    .m-culprit.stale { color: var(--muted); font-style: italic; }
    """)
    rep("""  const culpritSpan = culprit ? h("span", { class: "m-culprit" }, culprit) : null;""",
        """  const culpritSpan = culprit ? h("span", { class: stale ? "m-culprit stale" : "m-culprit" }, culprit) : null;""")
    rep("""        h("span", { class: "m-figs" }, cpuSpan, cpuSpan ? " · " : null, memSpan,
              culpritSpan ? " · " : null, culpritSpan)),""",
        """        h("span", { class: "m-figs" }, cpuSpan, cpuSpan ? " · " : null, memSpan)),""")
    rep("""        h("div", { class: `fill ${binds}`, style: `width: ${Math.round(Math.min(high, 1) * 100)}%` })) : null),
        kinds.length""", """        h("div", { class: `fill ${binds}`, style: `width: ${Math.round(Math.min(high, 1) * 100)}%` })) : null),
        culpritSpan,
        kinds.length""")
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    grep -n "468 R15\|the resource that binds (R8); then a legend" scripts/board.html
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 24, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
    1355:// Who holds the memory (468 R15), in `status`'s words (`sdlc.py`'s `culprit_line()`): while the
    1373:// the resource that binds (R8); then a legend of the kinds holding slots. 459, R6: a reading older

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text(encoding="utf-8")
    def rep(a, b):
        global s
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    rep(""".m-cpu.stale, .m-mem.stale { color: var(--muted); font-style: italic; }
    """, """.m-cpu.stale, .m-mem.stale { color: var(--muted); font-style: italic; }
    /* Who holds the memory (468 R15): a line of its own under the gauge, wrapping, since the headline
       is `nowrap` and the gauge as wide as its slots; muted and slanted as the figures are once stale. */
    .m-culprit { color: var(--wait); white-space: normal; overflow-wrap: anywhere; }
    .m-culprit.stale { color: var(--muted); font-style: italic; }
    """)
    rep("""  const culpritSpan = culprit ? h("span", { class: "m-culprit" }, culprit) : null;""",
        """  const culpritSpan = culprit ? h("span", { class: stale ? "m-culprit stale" : "m-culprit" }, culprit) : null;""")
    rep("""        h("span", { class: "m-figs" }, cpuSpan, cpuSpan ? " · " : null, memSpan,
              culpritSpan ? " · " : null, culpritSpan)),""",
        """        h("span", { class: "m-figs" }, cpuSpan, cpuSpan ? " · " : null, memSpan)),""")
    rep("""        h("div", { class: `fill ${binds}`, style: `width: ${Math.round(Math.min(high, 1) * 100)}%` })) : null),
        kinds.length""", """        h("div", { class: `fill ${binds}`, style: `width: ${Math.round(Math.min(high, 1) * 100)}%` })) : null),
        culpritSpan,
        kinds.length""")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)
    EOF
    sed -n 1370,1382p scripts/board.html
Exit: 0
Output:
    // wide as its slots (`--slots`, R9): a heading line, `Machine` on the left and, at the meter's
    // right edge, `cpu <r>×`, the load over the cores, only while the reading holds both, never a
    // stand-in, and `mem <r>×`, memory wanted over has (`mem –` with none), joined by ` · `, each in
    // the wait colour past 1×, memory's also under the kernel's pressure and the stop colour at its
    // critical level, each hover its units, parts and when it was read (R5, R7); a meter of the
    // slots, each filled by the kind of step holding it, labelled by the slots used, its title the
    // split by how each was admitted (366 R13); one bar, filled to the higher ratio and coloured by
    // the resource that binds (R8); then a legend of the kinds holding slots. 459, R6: a reading older
    // than `MACHINE_STALE_SECONDS` by `now`, the time the state was served (`st.at`), reads `cpu
    // stale · mem stale · <age> ago`, muted, with no ratio and no bar; a fresh one shows no age.
    function machineLine(m, now) {
      if (!m) return null;
      const r = m.reading;

### Call 14

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py -k "culprit or machine or strip or agent_park_reads"
Exit: 0
Output:
    .....................                                                    [100%]
    21 passed, 600 deselected in 32.10s

### Call 15

Command:
    grep -n "def _ago" -A12 scripts/sdlc.py | head -16
Exit: 0
Output:
    6830:def _ago(seconds: float) -> str:
    6831-    """`12m`, `5h` or `3d`: how long ago, roughly."""
    6832-    minutes = max(int(seconds // 60), 0)
    6833-    if minutes < 60:
    6834-        return f"{minutes}m"
    6835-    return f"{minutes // 60}h" if minutes < 24 * 60 else f"{minutes // (24 * 60)}d"
    6836-
    6837-
    6838-def _gb(size: int, whole: bool = False) -> str:
    6839-    """`size` bytes in GB of 2³⁰ to one decimal (464 R10), as the board's `gb()` says it; with
    6840-    `whole`, a trailing `.0` dropped, as a memory's has reads (`of 32`)."""
    6841-    said = f"{size / 2**30:.1f}"
    6842-    return said.removesuffix(".0") if whole else said

### Call 16

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py -k test_status_dates_the_culprit_line
Exit: 1
Output:
        @pytest.mark.parametrize("figures", [{}, {"mem_wanted": None, "mem_has": None}])
        def test_status_dates_the_culprit_line(tmp_path: Path, capsys, monkeypatch, figures) -> None:
            """468 R14, round 1's C2: the culprit line is never shown as current without its age. The
            Machine heading above it says how long ago the reading was taken, with or without the
            reading's memory figures."""
            root = _repo(tmp_path)
            at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 7200))
            _machine_reading(root, at=at, mem_own=0, mem_outside=CULPRIT, **figures)
            lines = _status_text(root, capsys, monkeypatch).splitlines()
            at = next(i for i, ln in enumerate(lines) if ln.startswith("■ Machine"))
    >       assert lines[at].endswith(" · 2h ago"), lines[at]
    E       AssertionError: ■ Machine
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x10bafcda0>(' · 2h ago')
    E        +    where <built-in method endswith of str object at 0x10bafcda0> = '■ Machine'.endswith

    <path-to-clone>/.claude/worktrees/468-park-under-outside-memory-pressure/tests/test_sdlc.py:3852: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_status_dates_the_culprit_line[figures1] - Ass...
    1 failed, 1 passed, 345 deselected in 1.83s

### Call 17

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py -k "culprit or machine or Machine"
Exit: 75
Output:
    468-park-under-outside-memory-pressure: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 18

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py -k "culprit or machine or Machine"
Exit: 75
Output:
    468-park-under-outside-memory-pressure: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 19

Command:
    grep -n "Parked under memory held outside the factory" plugins/factory/README.md
Exit: 0
Output:
    548:- **Parked under memory held outside the factory.** When the kernel reports memory pressure, the

### Call 20

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py -k "culprit or machine or Machine"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 340 deselected in 0.99s

### Call 21

Command:
    grep -n "culprit\|R15\|R14" .sdlc/work/468-park-under-outside-memory-pressure/plan.md; cat .sdlc/work/468-park-under-outside-memory-pressure/notes.md
Exit: 0
Output:
    94:  `test_status_names_the_culprit_under_pressure`, `test_status_names_no_culprit_without_it`,
    97:- R15: `test_machine_line_names_the_culprit` in `tests/test_board.py`.
    # Notes

    > The builder's notes on the change: what it noticed on the way that this change leaves alone,
    > each an unticked line for a later change to weigh.

    ## Left for later

    - [ ] After an `agent` that parked, autopilot's `build`/`fix`/`rework` steps still run their
      `snapshot` (`AUTOPILOT_STEPS`), which writes `build/round-<N>.files` for a round nothing built
      yet. It is harmless, since the next real build snapshots over it, but it is a write a parked
      step needn't make; `autopilot.py` is left unchanged here, as the spec says (R17).
    - [ ] A gate attempt that isn't busy removes `runs/parked.md` whatever its step (`_gate_step()`),
      so it would also remove an agent park. They can't both be live, since an agent park stands only
      in front of a step that starts a session, but the gate could check `PARKED: gate` first.
    - [ ] Reviewers start together: one that reads no outside pressure removes the agent park a
      sibling just wrote (`drop_agent_park()`). The next `verdicts` names `review` with that role
      missing, and its `agent` reads memory again, so nothing is lost, but the park's `ATTEMPTS`
      restarts at 1.

### Call 22

Command:
    sed -n 33,37p .sdlc/work/468-park-under-outside-memory-pressure/plan.md; sed -n 92,98p .sdlc/work/468-park-under-outside-memory-pressure/plan.md
Exit: 0
Output:
    - `scripts/sdlc.py`: `park_line()` for `OUTSIDE_BUSY`; `print_status()`'s Machine section under
      outside pressure.
    - `scripts/board.html`: `machineLine()`'s `m-culprit` span; the `.flag` rule split into
      `.reg-problem` and `.deploy-failed` (R19).
    - `plugins/factory/skills/build/SKILL.md`: an `agent` printing `parked` started no session.
      in `tests/test_metrics.py`.
    - R14: `test_read_reading_keeps_the_factorys_own_and_the_culprit`,
      `test_status_names_the_culprit_under_pressure`, `test_status_names_no_culprit_without_it`,
      `test_status_prints_no_control_character_of_a_name` in `tests/test_sdlc.py`; the reading tables
      in `tests/test_gate_queue.py` give the two new keys as None.
    - R15: `test_machine_line_names_the_culprit` in `tests/test_board.py`.
    - R16: `test_process_names_stay_out_of_the_commit` in `tests/test_metrics.py`.

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/468-park-under-outside-memory-pressure/plan.md")
    s = p.read_text(encoding="utf-8")
    def rep(a, b):
        global s
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    rep("""  outside pressure.
    - `scripts/board.html`: `machineLine()`'s `m-culprit` span; the""",
    """  outside pressure, its heading dated whenever the culprit's line shows (round 1).
    - `scripts/board.html`: `machineLine()`'s `m-culprit` span, on a wrapping line of its own under
      the gauge and muted once the reading is stale (round 1); the""")
    rep("""  `test_status_prints_no_control_character_of_a_name` in `tests/test_sdlc.py`;""",
    """  `test_status_prints_no_control_character_of_a_name`, `test_status_dates_the_culprit_line` in
      `tests/test_sdlc.py`;""")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)
    n = Path(".sdlc/work/468-park-under-outside-memory-pressure/notes.md")
    t = n.read_text(encoding="utf-8")
    t += """
    ## Round 1

    - [ ] The ux reviewer's C2 asked to drop the culprit once the reading is stale. R15 says the
      board shows it "fresh or stale (a stale strip already says its age)", and R14 prints it while
      the last reading says pressure, with no age bound. So the board now mutes a stale culprit as
      it mutes `cpu stale · mem stale`, and `status` dates its Machine heading whenever it prints the
      culprit, rather than leave the line out. Dropping it past `MACHINE_STALE_SECONDS` would need
      R14 and R15 changed (raised as a decision in round 1's report).
    """
    with open(n, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 24

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 468
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/468-park-under-outside-memory-pressure/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it run

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

