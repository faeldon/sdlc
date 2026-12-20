# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7ff388b3-7b7a-4e60-9635-49b4db91d6d8
Task: build

### Call 1

Command:
    ls .sdlc/work/502-tests-that-can-fail/ && cat .sdlc/work/502-tests-that-can-fail/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    The suite keeps growing (about 100 files and 107k lines, 2,248 tests on the last CI run), and
    nobody can say which tests still earn their place. In the person's words: "One of our challenges
    really is growing number of tests that we're not sure whether they are useful or not, and
    evaluating if they are tautological tests would be one of those evaluation criteria that we will
    incorporate. Maybe as part of an offline process, maybe through retrospective."

    A test earns its place only if it can fail. An audit on 2026-12-20, kept in
    `.sdlc/reports/test-audit/2026-12-20-tautologies.md` (ignored, the context for this change, with
    each test's file, line, shape and proposed fix), found:

    - **Twelve tautological tests**: each passes when the behaviour its name claims is broken. Among
      them `tests/test_evidence_record.py:2249` computes its expected value with the code under test,
      `tests/test_factory_gate.py:1414` asserts a value a catch-all makes always true,
      `tests/test_hand_gate.py:1282` greps `check.sh` where it claims what pytest is told, and
      `tests/test_git_template.py:47` asserts nothing on the Windows job that runs it.
    - **Two rules the code breaks while a source-text test claims to pin them.** Release reads the
      register (`cmd_release` → `unreleased()` → `analyze()` at `scripts/sdlc.py:8904`, which calls
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/502-tests-that-can-fail/intent.md && ls -R .sdlc/work/502-tests-that-can-fail/runs && git status --short && git log --oneline -3
Exit: 0
Output:
      narrow the rule to "release never writes the register"?
    - Retro-commit opens the memo: keep it out of `retro_report()` during `retro-commit`, or relax R12
      to what it protects (the memo is never held across retro-commit's writes)?
    - Does the retrospective's test-pruning pass gain "can it fail?" as a criterion here, or is the
      written method enough for now, with that as a later seed? The supervisor's lean: the method here,
      the retrospective later, since reading a test's worth is a judgment the script can't count.
    - Do the board's page-text tests come in, or go to a seed of their own?
    </content>
    </invoke>
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/502-tests-that-can-fail/
    fd7f1961 Close 498-bare-number-citations-match
    0206993c Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record
    7562e9b4 Close 496-deploy-test-sigkill-on-windows

### Call 3

Command:
    cat .sdlc/work/502-tests-that-can-fail/spec.md; echo ======; cat .sdlc/work/502-tests-that-can-fail/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 4

Command:
    ls .sdlc/reports/test-audit/ 2>&1; ls <path-to-clone>/.sdlc/reports/test-audit/ 2>&1; cat .sdlc/work/502-tests-that-can-fail/spec-questions.md | head -80; echo $SDLC_CPUS
Exit: 0
Output:
    ls: .sdlc/reports/test-audit/: No such file or directory
    2026-12-20-tautologies.md
    cat: .sdlc/work/502-tests-that-can-fail/spec-questions.md: No such file or directory
    1

### Call 5

Command:
    ls -la .sdlc/work/502-tests-that-can-fail/runs/; cat <path-to-clone>/.sdlc/reports/test-audit/2026-12-20-tautologies.md
Exit: 0
Output:
    or under an `if`, same-expression comparisons, `or`, negation-only tests, source and `board.html`
    reads, glob loops, platform branches), then a few hundred flagged test functions read. The bodies
    of the largest files (`test_land.py`, `test_train.py`, `test_retro.py`, `test_machine.py`,
    `test_board.py`, `test_autopilot.py`, `test_archive.py`, `test_sdlc.py`, `test_metrics.py`) were
    read only at their hits: a tautology that needs a test's meaning understood, rather than a pattern
    matched, could still be there.

    ## Method, for repeating it

    What made the audit work, worth keeping if it becomes a recurring check:

    - Ask of each test: which line of real code, deleted or inverted, makes it fail? None is a
      finding.
    - Cheap syntactic flags first (AST: assert operands that call the same function; asserts reachable
      only under a branch; `inspect.getsource` or file reads of `.py`/`.html`/`SKILL.md` in a test
      whose name claims behaviour; monkeypatched names reappearing in asserts), then read only the
      hits.
    - For a source-text test, follow the function's callees: both bugs above were rules broken one
      call down from the function the test grepped.
    - A mutation check settles a doubt: revert or invert the line and run the one test.

### Call 6

Command:
    /usr/bin/time -p uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 502 > /tmp/502-before.log 2>&1; echo "exit $?" >> /tmp/502-before.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: be31f83ug. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-502-tests-that-can-fail/7ff388b3-7b7a-4e60-9635-49b4db91d6d8/tasks/be31f83ug.out

### Call 7

Command:
    cat check.sh && sed -n 1,140p tests/test_round_gate.py
Exit: 0
Output:
        assert narrowed < every and narrowed, "some left out, some kept"
        tree = ast.parse((TESTS / "test_retro.py").read_text(encoding="utf-8"))
        takes = {
            n.name
            for n in tree.body
            if isinstance(n, ast.FunctionDef) and "tmp_path" in [a.arg for a in n.args.args]
        }
        named = {t: t.split("::")[1].split("[")[0] for t in every}
        assert {t for t in every if named[t] in takes} <= every - narrowed, "each tmp_path test goes"
        assert not [t for t in narrowed if named[t] in takes], "and no kept test takes tmp_path"


    @pytest.mark.parametrize(
        "changed", [None, "README.md", "scripts/retro.py", "README.md\ntests/test_retro.py"]
    )
    def test_rest_and_round_split_the_suite(changed) -> None:
        """484 R8: for any `SDLC_CHANGED`, `pytest --rest` collects exactly what `--round` leaves out:
        the two never overlap, and together they are the whole of what a plain run collects."""
        every = _collected(changed=changed)
        kept = _collected("--round", changed=changed)

### Call 8

Command:
    sed -n 140,400p tests/test_round_gate.py
Exit: 0
Output:
        (tmp_path / "helper_a.py").write_text("from helper_b import x\nfactory.parking\n", "utf-8")
        (tmp_path / "helper_b.py").write_text("sdlc.metrics\n", encoding="utf-8")
        sample = tmp_path / "test_sample.py"
        sample.write_text(
            "import helper_a\n"
            'mod = _load("x", ROOT / "plugins" / "factory" / "scripts" / "factory.py")\n'
            "def test_x():\n"
            "    sdlc.closing.cmd_close\n",
            encoding="utf-8",
        )
        assert loads(sample, ("tests/helper_a.py",), tmp_path) == {
            "tests/helper_a.py",
            "tests/helper_b.py",
            "plugins/factory/scripts/factory.py",
            "scripts/closing.py",
            "plugins/factory/scripts/parking.py",
        }
        assert "scripts/metrics.py" in loads(
            sample, ("tests/helper_a.py", "tests/helper_b.py"), tmp_path
        )

### Call 9

Command:
    grep -n "def test_a_call_kept_whole_names_why" -A40 tests/test_evidence_record.py; grep -n "^def _split\|^def command_parts" -A30 plugins/factory/scripts/evidence.py | head -80
Exit: 0
Output:
    938-        nonlocal sep, start
    939-        parts.append((sep, command[start:end].strip()))
    940-        sep, start = nxt, end + width
    941-
    942-    while i < n:
    943-        ch, ahead = command[i], command[i + 1 : i + 2]
    944-        if quote == "'":
    945-            quote = "" if ch == "'" else quote
    946-        elif ch == "\\":
    947-            i += 1
    948-        elif quote == "$":
    949-            quote = "" if ch == "'" else quote
    950-        elif ch == "`" or (ch == "$" and ahead == "("):
    951-            return whole, UNSPLIT_SUBSTITUTION
    952-        elif quote == '"':
    953-            quote = "" if ch == '"' else quote
    954-        elif ch in "'\"":
    955-            quote = ch
    956-        elif command.startswith(ANSI_C_OPEN, i):
    957-            quote, i = "$", i + 1

### Call 10

Command:
    grep -n "^PYTEST\|^UNSPLIT\|^factory =\|^import\|^from" tests/test_evidence_record.py | head; cat > /tmp/502split.py <<'EOF'
    import sys, importlib.util
    sys.path.insert(0, "plugins/factory/scripts")
    import evidence  # may need binding
    EOF
    uv run --quiet --group dev python -c "
    import sys; sys.path.insert(0,'tests')
    import importlib.util
    spec=importlib.util.spec_from_file_location('factory','plugins/factory/scripts/factory.py'); m=importlib.util.module_from_spec(spec); sys.modules['factory']=m; spec.loader.exec_module(m)
    PYTEST='uv run --group dev pytest -q tests/test_drafts.py'
    for s in (f'{PYTEST} 2>&1 | tail -5; ls', PYTEST, 'a && b || c'): print(m.evidence._split(s))
    "
Exit: 75
Output:
    502-tests-that-can-fail: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 11

Command:
    cat /tmp/502-before.log; cat /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-502-tests-that-can-fail/7ff388b3-7b7a-4e60-9635-49b4db91d6d8/tasks/be31f83ug.output
Exit: 75
Output:
    502-tests-that-can-fail: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 12

Command:
    tail -30 /tmp/502-before.log
Exit: 75
Output:
    502-tests-that-can-fail: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 13

Command:
    tail -30 /tmp/502-before.log
Exit: 75
Output:
    502-tests-that-can-fail: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 14

Command:
    grep -n "^PYTEST\|^UNSPLIT\|^factory =" tests/test_evidence_record.py | head; uv run --quiet --group dev python -c "
    import sys; sys.path.insert(0,'tests')
    import importlib.util
    spec=importlib.util.spec_from_file_location('factory','plugins/factory/scripts/factory.py'); m=importlib.util.module_from_spec(spec); sys.modules['factory']=m; spec.loader.exec_module(m)
    PYTEST='P'
    for s in (f'{PYTEST} 2>&1 | tail -5; ls', PYTEST, 'a && b || c'): print(m.evidence._split(s))
    "
Exit: 75
Output:
    502-tests-that-can-fail: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 15

Command:
    grep -n "real_memory\|NO_MEMORY_READING\|NO_CPU" tests/conftest.py; grep -n "def memory_pressure" -A40 plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
    1072-            import ctypes
    1073-
    1074-            class Status(ctypes.Structure):
    1075-                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong)] + [
    1076-                    (name, ctypes.c_ulonglong) for name in (
    1077-                        "ullTotalPhys", "ullAvailPhys", "ullTotalPageFile", "ullAvailPageFile",
    1078-                        "ullTotalVirtual", "ullAvailVirtual", "ullAvailExtendedVirtual",
    1079-                    )
    1080-                ]  # fmt: skip
    1081-
    1082-            status = Status()
    1083-            status.dwLength = ctypes.sizeof(Status)
    1084-            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
    1085-                return None
    1086-            return pressure_of("win32", str(status.dwMemoryLoad))
    1087-    except Exception:  # any failure to read is no reading, never a failed gate
    1088-        return None
    1089-    return None
    1090-
    1091-

### Call 16

Command:
    grep -n "def test_check_sh_takes_the_share" -B3 -A25 tests/test_hand_gate.py; grep -rn "test_check_sh_takes_the_share" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/502-tests-that-can-fail"
Exit: 0
Output:
    1303-
    1304-# A child waiting for one slot as `factory.machine_pool.machine_slots()` does at `argv[3]`'s
    1305-# level, or through `sdlc._hand_slot()` when `argv[3]` is `hand`, saying when it got it and
    1306-# holding it a moment.
    1307-WAIT_TURN = """\
    1308-import importlib.util, sys, time
    1309-from pathlib import Path
    1310-spec = importlib.util.spec_from_file_location("child", sys.argv[1])
    1311-mod = importlib.util.module_from_spec(spec)
    1312-spec.loader.exec_module(mod)
    1313-if sys.argv[3] == "hand":
    1314-    one = {"slots": 1, "gate_weight": 1}
    1315-    slot = mod._hand_slot(Path(sys.argv[2]), one, "008-reopen-drafts", 60)
    1316-else:
    1317-    one = mod.machine_pool.machine_of(1)
    tests/test_hand_gate.py:1292:def test_check_sh_takes_the_share() -> None:
    .sdlc/work/502-tests-that-can-fail/runs/spec-draft.md:21:`test_check_sh_takes_the_share` at `tests/test_hand_gate.py:1292` and
    .sdlc/work/502-tests-that-can-fail/runs/spec-draft.md:37:3. **R3.** `test_check_sh_takes_the_share` (`tests/test_hand_gate.py`) is deleted. Its claims are
    .sdlc/work/502-tests-that-can-fail/spec.md:21:`test_check_sh_takes_the_share` at `tests/test_hand_gate.py:1292` and
    .sdlc/work/502-tests-that-can-fail/spec.md:37:3. **R3.** `test_check_sh_takes_the_share` (`tests/test_hand_gate.py`) is deleted. Its claims are

### Call 17

Command:
    cat tests/test_git_template.py
Exit: 0
Output:
    def test_an_init_in_a_child_writes_no_sample_hook(tmp_path: Path) -> None:
        script = "import subprocess, sys; subprocess.run(['git', 'init', '-q', sys.argv[1]])"
        subprocess.run([sys.executable, "-c", script, str(tmp_path / "r")], check=True)
        _shape(tmp_path / "r" / ".git")


    def test_a_hook_written_into_a_new_repo_runs(tmp_path: Path) -> None:
        root = tmp_path / "r"
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        hook = root / ".git" / "hooks" / "pre-commit"
        hook.write_text("#!/bin/sh\necho refused >&2\nexit 1\n", encoding="utf-8", newline="\n")
        hook.chmod(0o755)
        done = subprocess.run(
            ["git", "-C", str(root), "commit", "-q", "--allow-empty", "-m", "x"],
            capture_output=True,
            encoding="utf-8",
        )
        if sys.platform != "win32":
            assert done.returncode == 1 and "refused" in done.stderr

### Call 18

Command:
    grep -n "reload_error\|// ---- \|need you" scripts/board.html | head -40; grep -n "def _run_cards" -B5 -A60 tests/test_board.py | head -120
Exit: 0
Output:
    5406-        {**CARD, "mode": "manual", "findings": {"fixed": 2, "open": 1}},
    5407-        {**CARD, "mode": "manual", "findings": {}},
    5408-    ]
    5409-    texts = [_text(t) for t in _run_cards("input.map(card)", cards)]
    5410-    assert all("[object Object]" not in t for t in texts), texts
    5411-    assert "2 open findings" in texts[0] and "1 open finding" in texts[1], texts[:2]
    5412-    assert "finding" not in texts[2] and "finding" not in texts[4], (texts[2], texts[4])
    5413-    assert "findings 2 fixed, 1 open" in texts[3], texts[3]
    5414-
    5415-
    5416-MACHINE = {"slots": 10, "used": 8, "by_kind": {"gate": 7, "agent": 1},
    5417-           "by_admission": {"fit": 0, "weight": 8},
    5418-           "reading": {"pressure": False, "at": "2026-12-18T10:00:00Z"}}  # fmt: skip
    5419-QUEUED = [{"change": "003-draft-export", "kind": "gate", "weight": 3, "level": "land",
    5420-           "dependents": 1, "waited": 125, "cause": "memory"}]  # fmt: skip
    5421-# `MACHINE`'s reading's `at`, as seconds: the board's served time, `st.at`, is counted from it.
    5422-READ_AT = datetime(2026, 12, 18, 10, tzinfo=UTC).timestamp()
    5423-
    5424-
    5425-# 464: the intent's macOS reading, 36.0 GB wanted of 32, in bytes, and its parts.

### Call 19

Command:
    sed -n 1690,1720p scripts/board.html; grep -n "def test_a_board_that_wont_reload_says_so_on_the_page" -A20 tests/test_board.py; grep -n "def test_the_column_rule_is_sdlcs_alone" -A40 tests/test_board.py
Exit: 0
Output:
    3668-
    3669-
    3670-def _land_steps_written(path: Path) -> set[str]:
    3671-    """Each step `path` records by name: the third argument of a `_record_land()` call."""
    3672-    import ast
    3673-
    3674-    return {
    3675-        node.args[2].value
    3676-        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
    3677-        if isinstance(node, ast.Call)
    3678-        and getattr(node.func, "id", getattr(node.func, "attr", None)) == "_record_land"
    3679-        and len(node.args) > 2
    3680-        and isinstance(node.args[2], ast.Constant)
    3681-    }
    3682-
    3683-
    3684-@pytest.mark.portable
    3685-def test_the_stops_status_reads_are_the_ones_the_factory_writes() -> None:
    3686-    """Nit 2026-11-19-6: `LAND_STOPS` has no twin in `factory.py`, so it is pinned against what
    3687-    the factory writes. Every step a landing records is on the track or a stop core reads, and

### Call 20

Command:
    sed -n 3640,3647p tests/test_board.py; grep -n "need you\|need\${need\|stale ·\|say(st\|function poll\|function say" tests/*.py docs/*.md README.md | head; grep -n "def test_the_machine_doc_quotes_what_the_code_prints\|def test_the_board_counts_holds_by_admission" tests/test_gate_queue.py
Exit: 0
Output:
            for head, lines in _sections(out).items()
            if head in (*STATES, "Needs you")
            for m in map(re.compile(r"^    (\d{3,})  ").match, lines)
            if m
        }


    def test_the_column_rule_is_sdlcs_alone(repo) -> None:
    tests/test_board.py:2395:    say = re.search(r"function say\(text, down\) \{(.*?)\n\}", script, re.S)
    tests/test_board.py:5488:        "Machinecpu stale · mem stale · 5m ago",
    tests/test_board.py:5489:        "Machinecpu stale · mem stale · 2h 0m ago",
    tests/test_board.py:5502:    assert _headline(old) == "Machinemem stale · 2h 0m ago"
    tests/test_board.py:5678:    assert "mem stale · 2h 0m ago" in _text(strip[0]), "the strip is given the served time"
    tests/test_gate_queue.py:1038:        ("`cpu stale · mem stale · 2h 0m ago`", ('"cpu stale"', '"mem stale"',
    docs/REFERENCE.md:1280:held it when it does; its one live region is the status line (`live`, `live · N need you`, or that
    docs/REFERENCE.md:1345:minutes old the figures read `cpu stale · mem stale · 2h 0m ago`, muted, with no ratio and no
    975:def test_the_board_counts_holds_by_admission(tmp_path) -> None:
    1008:def test_the_machine_doc_quotes_what_the_code_prints(tmp_path, capsys, monkeypatch) -> None:

### Call 21

Command:
    sed -n 940,1075p tests/test_gate_queue.py; sed -n 2385,2410p tests/test_board.py
Exit: 0
Output:
        assert "toLocaleTimeString()" in script
        for line in script.splitlines():
            if "toLocaleTimeString()" in line:
                assert '$("polled")' in line and '$("status")' not in line, line
        say = re.search(r"function say\(text, down\) \{(.*?)\n\}", script, re.S)
        assert say and '$("status").textContent !== text' in say.group(1), "set only when it changes"
        assert re.search(r"`live · \$\{need\} need", script)


    @pytest.mark.portable
    def test_a_column_subtitle_sits_under_its_heading() -> None:
        """2026-11-17-52: the column head is two rows, CSS alone, at every width: the heading and its
        count on the first, the `who` subtitle on a row of its own under the heading, so a wrapped
        subtitle never sits indented beside a one-line title."""
        css, script = _page_parts()

        def rule(selector: str) -> re.Match:
            return re.search(rf"(?m)^{re.escape(selector)} \{{([^}}]*)\}}", css)

        head = rule(".col-head").group(1)

### Call 22

Command:
    grep -n "^function \|^const \|^let " scripts/board.html | awk -F: '$1>700 && $1<1720'
Exit: 0
Output:
    1505:let changes = [];
    1506:let shown = null;
    1507:function render(st) {
    1639:function saying(node) {
    1645:const THEME_KEY = "sdlc-board-theme";
    1646:const COLLAPSE_KEY = "sdlc-board-collapsed:";
    1647:const DARK = window.matchMedia("(prefers-color-scheme: dark)");
    1648:function stored(key) {
    1651:function store(key, value) {
    1657:let collapsedAll = false;
    1658:let collapseKey = null;
    1659:const overrides = new Map();
    1662:function applyCollapse() {
    1675:function themeNow() {
    1678:function paintTheme() {
    1683:const chosen = stored(THEME_KEY);
    1690:function say(text, down) {
    1713:let open = null;
    1715:let doc = null;
    1717:let raw = false;

### Call 23

Command:
    sed -n 1307,1460p scripts/board.html
Exit: 0
Output:
        h("span", { class: "place" }, `${i + 1}.`), " ", h("span", { class: "num" }, changeNumber(g.change)), " ",
        h("strong", {}, `${g.kind}`), " · ",
        h("span", { class: "why" }, CAUSE_WORDS[g.cause] || CAUSE_WORDS.unknown), " · ",
        h("span", { class: "waited" }, `waited ${dur(g.waited)}`)));
      return h("div", { class: "strip" }, machineLine(m, now),
        h("div", { class: "m-part" },
          h("h2", { class: "m-head", title: "the order a freed slot goes to: landings, then urgent, then the most waited on" },
            `Gate queue · ${waiting.length}`),
          rows.length ? h("ol", { class: "rows" }, rows) : h("div", { class: "empty" }, "no step waits for a slot")));
    }

    // Why a change waits on others, in plain words (455 R32): a hold whose yes approved the run starts
    // when they land, any other hold asks then, and a change kept only by its `depends_on:` lands after.
    function waitWords(c) {
      if (!(c.held && c.held.length)) return "lands after";
      return c.held_approves ? "paused · starts when they land" : "paused · asks when they land";
    }

    // What waits on other changes (450 R7, 455 R7), from each card's `waits_on`, `held`,
    // `held_approves` and `waited` alone: one row each, the change and what it waits on, why in plain

### Call 24

Command:
    grep -n "^_FAKE_DOM\|^_CARDS_DOM\|^def _text\|^def _headline\|^def _find\|^def _attr\|^def _nodes\|^def _page_parts\|^needs_node\|^def _strip" tests/test_board.py; sed -n 5425,5520p tests/test_board.py
Exit: 0
Output:
        [old] = _strips([{"pressure": False}], READ_AT + 7200)
        assert _headline(old) == "Machinemem stale · 2h 0m ago"
        css = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        assert re.search(r"\.m-cpu\.stale, \.m-mem\.stale \{[^}]*var\(--muted\)[^}]*italic", css)


    @needs_node
    def test_the_strip_reads_cpu_and_memory_alike() -> None:
        """464 R5: the heading line says `cpu <r>×` (while the reading holds the CPU figures) and
        `mem <r>×` (`mem –` with no memory figures), joined by ` · `: the cpu span `m-cpu`, `over`
        past 1×; the memory span `m-mem`, `over` past 1× or under pressure, `critical` while the
        kernel says so. `mem ok` and `mem pressure` are gone."""
        got = _strips(
            [
                {**_cpu(0.5), **_mem(0.5)},
                {**_cpu(1.0), **_mem(1.0)},
                {**_cpu(1.17), **_mem(1.17)},
                {**_cpu(1.17), **_mem(0.5), "pressure": True},
                {**_mem(0.5), "pressure": True, "mem_critical": True},
                {"pressure": False},

### Call 25

Command:
    sed -n 2433,2515p tests/test_board.py; sed -n 1365,1375p tests/test_board.py; grep -n "Machine cpu\|binds at\|stale · mem\|GB wanted\|threads runnable\|mem –\|slots used\|gate 7\|1\. 003" plugins/factory/MACHINE.md
Exit: 0
Output:
    def _page_parts() -> tuple[str, str]:
        """The served page's stylesheet, comments dropped, and its script."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
        script = re.search(r"<script>(.*?)</script>", page, re.S).group(1)
        return re.sub(r"/\*.*?\*/", "", css, flags=re.S), script


    @pytest.mark.portable
    def test_needs_you_and_stalled_lead_at_every_width() -> None:
        """099 (2026-11-17-24), 450 R6, 455 R10: Needs you, then Stalled, lead the board in the DOM at
    102:has, as in `Machine cpu 1.2× · mem 1.1×`:
    107:  line says `mem` alone. Its hover gives the units, `42.7 threads runnable on 10 cores`, then when
    113:  figure that shows the overflow. Its hover gives the parts, as in `36.0 GB wanted of 32: 16.5 in
    115:  first reading, or a reading from an older factory) it reads `mem –`.
    122:minutes the figures read `cpu stale · mem stale · 2h 0m ago`, muted and slanted, with no ratio and
    126:kind of step holding it. Assistive tech reads it as `8 of 10 slots used`: **booked** slots, the
    131:resource that binds (memory on a tie); its hover names it, as in `memory binds at 1.1×: the meter
    135:`gate 7`, `agent 1`.
    139:`1. 003 gate · memory pressure · waited 2m`. Its weight, level, the open changes waiting on it

### Call 26

Command:
    grep -n "def test_the_hand_gate_admits_by_fixed_weight_alone" -B3 -A40 tests/test_hand_gate.py
Exit: 0
Output:
    785-        for fd in fds:
    786-            os.close(fd)
    787-    for path in (ROOT / "scripts" / "sdlc.py", ROOT / "scripts" / "factory_records.py"):
    788-        text = path.read_text(encoding="utf-8")
    789-        assert factory.MACHINE_HISTORY not in text and "getloadavg" not in text, path.name
    790-
    791-
    792-UI_TABLES = [
    793-    None,
    794-    "",
    795-    "ui = 3\n",
    796-    "[ui]\n",
    797-    '[ui]\nserve = "s {port}"\nshoot = "t {url} {out}"\npaths = ["web/"]\n',
    798-    '[ui]\nserve = "s"\nshoot = "  "\npaths = ["web/"]\n',
    799-    '[ui]\nserve = "s"\nshoot = "t"\npaths = []\npages = ["/", "/a b/"]\n',
    800-    '[ui]\nserve = "s"\nshoot = "t"\npaths = ["web/", 3]\nwidths = [[390, 844]]\n',
    801-    '[ui]\nserve = "s"\nshoot = "t"\npaths = ["web/"]\nwidths = [[0, 1]]\npages = "/"\n',
    802-    '[ui]\nserve = "s"\nshoot = "t"\npaths = ["web/"]\nwidths = [[1, true]]\nurl = "u"\n',
    803-    "[ui\n",
    804-]

### Call 27

Command:
    sed -n 180,300p tests/test_hand_gate.py; grep -n "def test_check_refuses_and_runs_nothing" -B30 -A30 tests/test_factory_gate.py | head -90
Exit: 0
Output:
    1082-    out = json.loads(capfd.readouterr().out)
    1083-    assert code == 1 and out["refusals"], out
    1084-    why = {"no base": "no base branch", "no check": "has no [commands] check", "no change": "099"}
    1085-    assert why[case] in out["refusals"][0], out
    1086-    assert not stamp.exists()
    1087-
    1088-
    1089-@pytest.mark.portable
    1090-def test_two_checks_with_one_slot_run_one_after_the_other(tmp_path) -> None:
    1091-    """155 R3: two `check` runs at once in two worktrees, in a pool of one slot: the second waits
    1092-    for the first's slot and says so."""
    1093-    root = _change(tmp_path)
    1094-    log, stamp = tmp_path / "stamps.log", tmp_path / "stamp.py"
    1095-    stamp.write_text(STAMP, encoding="utf-8")
    1096-    py = Path(sys.executable).as_posix()
    1097-    run = f'"{py}" "{stamp.as_posix()}" {{}} "{log.as_posix()}"'
    1098-    _gate_config(root, f"{run.format('start')} && sleep 1 && {run.format('end')}")
    1099-    _on_main(root, "[machine]\nslots = 1\n")
    1100-    other = _second_change(root, tmp_path)
    1101-    checks = [

### Call 28

Command:
    sed -n 1,180p tests/test_hand_gate.py | grep -n "def \|^[A-Z_]* =" ; grep -n "^def _base_check\|^def _gate\b\|^def _gate(" -A22 tests/test_hand_gate.py | head -70
Exit: 0
Output:
    175-    return code, json.loads(out) if out.strip() else None
    176-
    177-
    178-def _record(root: Path) -> str:
    179-    return (_folder(root) / sdlc.factory_records.HAND_GATE).read_text(encoding="utf-8")
    180-
    181-
    182-def test_the_gate_runs_the_base_branchs_check_never_the_checkouts(repo, capsys) -> None:
    183-    """R1: a change can't edit the gate it is judged by."""
    184-    mine = '[git]\nbase = "main"\n[commands]\ncheck = "echo mine"\n'
    185-    _write(repo / ".sdlc" / "config.toml", mine)
    186-    code, out = _gate(repo, capsys)
    187-    assert code == 0 and out["verdict"] == "PASS"
    188-    record = _record(repo)
    189-    assert "    base-ran\n" in record and "mine" not in record
    190-    assert "Command: echo base-ran\n" in record
    191-
    192-
    193-def _no_trunk(root: Path) -> None:
    194-    _write(root / ".sdlc" / "config.toml", '[git]\nbase = "gone"\n')

### Call 29

Command:
    grep -n "^def cmd_gate" -A90 scripts/sdlc.py | grep -n "refus\|return 1\|print\|_hand_gate_refusals\|def " | head -40
Exit: 0
Output:
    1:4996:def cmd_gate(root: Path, ident: str) -> int:
    7:5002-    runs a command, as `accept` does. A factory run is refused while it builds (`factory.py gate`
    12:5007-    if refusal := trunk_refusal(home, trunk):
    13:5008-        return _refused(refusal)
    16:5011-        return _refused(f"the base branch's {HOST_DIR}/config.toml doesn't parse")
    19:5014-        return _refused(f"the base branch's {HOST_DIR}/config.toml has no [commands] check")
    22:5017-        return 1
    24:5019-        return _refused(f"{folder.name} is a factory run: its gate is `factory.py gate`")
    28:5023-        return _refused(
    35:5030-        return _refused(
    74:5069-        return _refused(
    81:5076-        return _refused(
    90:5085-        return _refused(

### Call 30

Command:
    sed -n 4996,5040p scripts/sdlc.py; grep -n "^def _refused" -A8 scripts/sdlc.py; grep -n "^def trunk_refusal" -A25 scripts/sdlc.py | head -40
Exit: 0
Output:
    755-    if _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}") is None:
    756-        return f"base branch {trunk!r} doesn't exist here (git.base, {source}); set {TRUNK_KEY}"
    757-    return None
    758-
    759-
    760-def template_path(root: Path, name: str) -> tuple[Path, str]:
    761-    """The template `new` scaffolds `name` from: the host's, else the plugin's."""
    762-    host = root / HOST_DIR / "templates" / name
    763-    return (host, "host") if host.is_file() else (TEMPLATE_DIR / name, "plugin")
    764-
    765-
    766-def register_path(work: Path) -> Path:
    767-    """The register in this change folder, the one file every reader and writer names."""
    768-    return work / INBOX
    769-
    770-
    771-def doc_path(root: Path, key: str, rel: str) -> dict:
    772-    """Where a host doc is, and whether it exists. The process, review and insights docs also name
    773-    the plugin's guide to read before them (`guide`) and their `layout`, always `answers`. Only
    774-    the review stands in for a missing doc, with the guide alone: a ship with no review passes to

### Call 31

Command:
    grep -n "def test_a_round_attempt_records_its_tree_and_changed_paths" -A30 tests/test_factory_gate.py; grep -n "def worktree_tree" -A30 plugins/factory/scripts/*.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py-8103-        steps = [["add", "-A"], ["write-tree"]]
    plugins/factory/scripts/factory.py-8104-        if real.is_file():
    plugins/factory/scripts/factory.py-8105-            shutil.copyfile(real, temp)
    plugins/factory/scripts/factory.py-8106-        else:
    plugins/factory/scripts/factory.py-8107-            steps.insert(0, ["read-tree", "HEAD"])
    plugins/factory/scripts/factory.py-8108-        done = None
    plugins/factory/scripts/factory.py-8109-        for step in steps:
    plugins/factory/scripts/factory.py-8110-            _git_forget()
    plugins/factory/scripts/factory.py-8111-            try:
    plugins/factory/scripts/factory.py-8112-                done = subprocess.run(
    plugins/factory/scripts/factory.py-8113-                    ["git", "-C", str(root), *step], capture_output=True, encoding="utf-8",
    plugins/factory/scripts/factory.py-8114-                    env=git_env({"GIT_INDEX_FILE": str(temp)}),
    plugins/factory/scripts/factory.py-8115-                )  # fmt: skip
    plugins/factory/scripts/factory.py-8116-            except OSError:
    plugins/factory/scripts/factory.py-8117-                return None
    plugins/factory/scripts/factory.py-8118-            if done.returncode:
    plugins/factory/scripts/factory.py-8119-                return None
    plugins/factory/scripts/factory.py-8120-    return done.stdout.strip() or None if done else None
    plugins/factory/scripts/factory.py-8121-
    plugins/factory/scripts/factory.py-8122-

### Call 32

Command:
    grep -n "def test_both_take_holds_write_a_pid_token" -B3 -A25 tests/test_machine.py; grep -n "^def _take_hold" -A30 scripts/sdlc.py; grep -n "def _take_hold" -A30 plugins/factory/scripts/machine_pool.py plugins/factory/scripts/factory.py | head -45
Exit: 0
Output:
    plugins/factory/scripts/machine_pool.py-441-        factory._record_write(where / factory.HOLD_NAME.format(token), json.dumps(hold))
    plugins/factory/scripts/machine_pool.py-442-    except OSError:
    plugins/factory/scripts/machine_pool.py-443-        _drop_pair(where / factory.HOLD_NAME.format(token), lock, fd)
    plugins/factory/scripts/machine_pool.py-444-        return None, None
    plugins/factory/scripts/machine_pool.py-445-    return token, fd
    plugins/factory/scripts/machine_pool.py-446-
    plugins/factory/scripts/machine_pool.py-447-
    plugins/factory/scripts/machine_pool.py-448-def _clear_dead_holds(where: Path) -> None:
    plugins/factory/scripts/machine_pool.py-449-    """Remove every hold whose lock no process holds, json first: the factory's alone."""
    plugins/factory/scripts/machine_pool.py-450-    head, tail = factory.HOLD_NAME.split("{}")
    plugins/factory/scripts/machine_pool.py-451-    try:
    plugins/factory/scripts/machine_pool.py-452-        found = sorted(where.glob(factory.HOLD_GLOB))
    plugins/factory/scripts/machine_pool.py-453-    except OSError:
    plugins/factory/scripts/machine_pool.py-454-        return
    plugins/factory/scripts/machine_pool.py-455-    for path in found:
    plugins/factory/scripts/machine_pool.py-456-        lock = where / factory.HOLD_LOCK.format(path.name[len(head) : -len(tail)])
    plugins/factory/scripts/machine_pool.py-457-        if not factory._ticket_alive(lock):
    plugins/factory/scripts/machine_pool.py-458-            _drop_pair(path, lock, None)
    plugins/factory/scripts/machine_pool.py-459-
    plugins/factory/scripts/machine_pool.py-460-

### Call 33

Command:
    grep -n "def test_ship_args_and_the_fix_share_one_untracked_list" -B3 -A30 tests/test_land.py; grep -n "def _ship_args\|def _untracked_outside" -A30 plugins/factory/scripts/landing.py | head -80
Exit: 0
Output:
    3270-    """Every untracked path in `entries` for worktree `root` outside change `folder` and
    3271-    `STATE_FILES`, those the base ignores included. The folder is named by its resolved path, so a
    3272-    worktree reached through a symlink still leaves it out."""
    3273-    own = folder.resolve().relative_to(root.resolve()).as_posix() + "/"
    3274-    state = {f".sdlc/{name}" for name in STATE_FILES}
    3275-    return [p for xy, p in entries if xy == "??" and not p.startswith(own) and p not in state]
    3276-
    3277-
    3278-def _base_ignored(root: Path, paths: list[str]) -> set[str]:
    3279-    """Which of `paths` (root-relative, POSIX) the base branch's committed ignore rules ignore
    3280-    (405): every `.gitignore` in the base's tree, nested ones included, as git applies them,
    3281-    each written as the base holds it into a temporary directory that `git check-ignore
    3282-    --no-index` takes as its working tree. Never the worktree's own files, so a change can't
    3283-    widen its exemption; a file the branch's older rules list as untracked, yet the base ignores,
    3284-    can never land, and is left where it is, neither counted nor staged. Empty with no paths, no
    3285-    base, or any git step failing: the checks then refuse as before."""
    3286-    base = factory._base(root) if paths else None
    3287-    if base is None:
    3288-        return set()
    3289-    ref = f"refs/heads/{base}"

### Call 34

Command:
    sed -n 2638,2665p plugins/factory/scripts/landing.py; grep -n "_ship_args(" tests/*.py | head; grep -n "def read_snapshot\|def snapshot_path\|SNAPSHOT" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        return factory._git(root, "--literal-pathspecs", "add", "--", *paths)


    def _git_run(
        root: Path,
        args: list[str],
        *,
        input: str | None = None,
        env: dict | None = None,
        binary: bool = False,
    ) -> subprocess.CompletedProcess:
        """The one way `landing.py` starts git (326): `git -C <root> <args>`, its output captured,
        UTF-8 text unless `binary` (bytes, for a blob written back as it is), never `check`, never a
        shell, in `factory.git_env()`'s environment with `env`'s values over it (333). A command
        `factory._git_class()` calls a `write` (the commit, an amend, a rebase, a reset) empties an
    tests/test_land.py:5593:    """298 R7 (2026-12-04-37): `_ship_args()` takes its untracked list from
    tests/test_train.py:3183:    (`_ship_args()`) reads `eject` while the file is there; removed, the reading names `commit`
    1826:def snapshot_path(folder: Path, n: int) -> Path:
    1830:def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
    1835:def read_snapshot_file(path: Path) -> dict[str, str] | None:

### Call 35

Command:
    grep -n "snapshot_path\|_snapshot(\|def _landing\b\|^def _ready\|^def _change\|^def _land_repo\|base_ignored" tests/test_land.py | head -30; sed -n 1826,1850p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """`build/round-<N>.files` as path → hash, or None when there is none."""
        return read_snapshot_file(snapshot_path(folder, n))


    def read_snapshot_file(path: Path) -> dict[str, str] | None:
        """A snapshot file as path → hash, or None when there is none."""
        if not path.is_file():
            return None
        found = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            digest, sep, name = line.partition("  ")
            if sep and name:
                found[name] = digest
        return found


    def reworked(folder: Path, n: int) -> list[str] | None:
        """The paths round `n`'s build changed since round `n - 1`'s, by their snapshots: every
        changed path in round 1. None when a snapshot is missing, so the reviewers read it all."""
        now = read_snapshot(folder, n)

### Call 36

Command:
    sed -n 400,500p tests/test_land.py; sed -n 720,760p tests/test_land.py
Exit: 0
Output:
        )


    def _held(tree: Path) -> Path:
        """134: a root whose register is the change's `entries.md`, so `sdlc.py`'s own readers read
        what the landing holds for close to file."""
        held = tree.parent / f"{tree.name}-held"
        (held / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
        source = _folder(tree) / factory.landing.ENTRIES
        text = source.read_text(encoding="utf-8") if source.is_file() else ""
        (held / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")
        return held


    def _config(root: Path, text: str) -> None:
        """The base branch's `.sdlc/config.toml`, committed on main before any change is made."""
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "config")

### Call 37

Command:
    grep -n "def test_release_publish_and_measuring_never_read_the_register" -B5 -A40 tests/test_nits.py; grep -n "^def unreleased" -A45 scripts/sdlc.py
Exit: 0
Output:
    8904-        open_ids = [f"{r['id']}-{r['slug']}" for r in analyze(home)["open"]]
    8905-    # A bad registry blocks the bump the way a bad intent does: release can't tell what is due.
    8906-    reg = deprecations(home, cfg)
    8907-    units = named_units(cfg)
    8908-    if not units:
    8909-        head = _unit_head(home, cfg, release_units(cfg)[0])
    8910-        out.update(head)
    8911-        if not trunk:
    8912-            out["problems"].append(trunk_refusal(home, trunk))
    8913-        out["changes"] = _landed(home, out["since"], trunk, read)
    8914-        for rec in out["changes"]:
    8915-            out["problems"] += rec.pop("problems")
    8916-        out["open"] = open_ids
    8917-        out["problems"] += reg["problems"]
    8918-        _unit_plan(out, out["changes"], rel, reg["shims"])
    8919-        return out
    8920-
    8921-    shared = ([trunk_refusal(home, trunk)] if not trunk else []) + unit_problems(cfg)
    8922-    shared += reg["problems"]
    8923-    heads = [_unit_head(home, cfg, u) | {"name": u["name"], "paths": u["paths"]} for u in units]

### Call 38

Command:
    grep -n "^def analyze" -A80 scripts/sdlc.py | head -120
Exit: 0
Output:
    2623-                        "dir": where,
    2624-                        "kind": "missing artifact",
    2625-                        "detail": f"tier 2 at stage: {stage} has no {name}",
    2626-                    }
    2627-                )
    2628-            elif is_unfilled(folder / name) and not (
    2629-                # The factory's builder writes plan.md as its first step, and rewrites it first in
    2630-                # an upgraded run's round P: a live build's scaffold is the plan being written,
    2631-                # not one left behind.
    2632-                name == "plan.md"
    2633-                and stage == "build"
    2634-                and (factory_records.first_build(folder) or factory_records.upgraded_build(folder))
    2635-            ):
    2636-                problems.append(
    2637-                    {
    2638-                        "dir": where,
    2639-                        "kind": "unfilled artifact",
    2640-                        "detail": f"{name} is still the template at stage: {stage}",
    2641-                    }
    2642-                )

### Call 39

Command:
    sed -n 2642,2760p scripts/sdlc.py | grep -n "open\|inbox_entries\|nit_entries\|bug_entries\|return" ; grep -n "^def load_change" -A50 scripts/sdlc.py | grep -n "stage\|id\b\|slug\|def " | head -30
Exit: 0
Output:
    22:    entries = inbox_entries(root)
    52:    # One issue, one record: an entry's `Issue:` line, or an open change's `closes:`.
    76:    for detail in nit_entries(root)[1]:
    80:    bugs, bug_problems = bug_entries(root)
    90:        # A change reworks what landed, what is still open, or what was dropped and picked up.
    106:    # merges, and allocation counts the open folders and worktrees itself. Only an unreadable one
    1:1448:def load_change(
    8:1455-        "id": m.group(1),
    9:1456-        "slug": m.group(2),
    12:1459-        "stage": None,
    47:1494-    stage = str(post.get("stage") or "")
    48:1495-    if stage not in STAGES:
    49:1496-        rec["errors"].append(f"stage must be one of {'|'.join(STAGES)}, got {stage!r}")
    51:1498-        rec["stage"] = stage

### Call 40

Command:
    sed -n 1448,1500p scripts/sdlc.py; sed -n 2750,2800p scripts/sdlc.py | grep -n "open" 
Exit: 0
Output:
            post = frontmatter.load(intent)
        except Exception as e:  # malformed YAML
            rec["errors"].append(f"intent.md frontmatter won't parse: {e}")
            return rec

        tier = post.get("tier")
        if tier not in TIER_ARTIFACTS:
            rec["errors"].append(f"tier must be 1 or 2, got {tier!r}")
        else:
            rec["tier"] = int(tier)

        stage = str(post.get("stage") or "")
        if stage not in STAGES:
            rec["errors"].append(f"stage must be one of {'|'.join(STAGES)}, got {stage!r}")
        else:
            rec["stage"] = stage

        for field in ("created", "updated"):
    18:        "open": [r for r in changes if r["stage"] not in ("shipped", "dropped")],
    43:    `.claude/worktrees/`: what an open change holds before its counter reaches main. A branch with

### Call 41

Command:
    grep -n "^def cmd_unreleased\|^def cmd_release\b\|^def cmd_release(\|^def cmd_publish\|^def frontmatter_list\|^def change_dirs\|^DIR_RE\|^def inbox_entries\|^def nit_entries\|^def bug_entries" scripts/sdlc.py; grep -n "^def measure_change" -A15 scripts/closing.py
Exit: 0
Output:
    2462:def bug_entries(root: Path, words: list[str] | None = None) -> tuple[list[dict], list[str]]:
    9085:def cmd_unreleased(root: Path, metrics: bool = False) -> int:
    9210:def cmd_release(
    9663:def cmd_publish(root: Path, check_only: bool = False) -> int:
    658:def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:
    659-    """What a change cost, as a summary and its `Sdlc-*` trailer lines: from this repo's
    660-    transcripts when `metrics.transcripts` allows and they hold the change, else what history gives
    661-    (elapsed since `created`, the way of running), saying why. Never raises: measuring must never
    662-    stop a change landing. The summary's `errors` hold raw exception text for the person running
    663-    close (`_lead_line()`), shown in its report and never turned into a trailer line."""
    664-    settings = cfg["metrics"]
    665-    folder = f"{sdlc.work_rel(main)}/{branch}"
    666-    text = sdlc._git(main, "show", f"{branch}:{folder}/intent.md") or ""
    667-    decision = sdlc.factory_records.DECISION_FILE
    668-    decided = sdlc._git(main, "cat-file", "-e", f"{branch}:{folder}/{decision}")
    669-    way = "factory" if decided is not None else "manual"
    670-    try:
    671-        post = frontmatter.loads(text)
    672-        tier = int(post.get("tier") or 2)
    673-        created = date.fromisoformat(str(post.get("created")))

### Call 42

Command:
    sed -n 9085,9100p scripts/sdlc.py; sed -n 9210,9235p scripts/sdlc.py; sed -n 9663,9690p scripts/sdlc.py; sed -n 1418,1440p scripts/sdlc.py; sed -n 1819,1840p scripts/sdlc.py
Exit: 0
Output:
        not through YAML, which takes a padded id for octal (`012` is 10) and a version for a float
        (`1.10` is 1.1): the plugin's own keys are ids and names, never numbers."""
        entry = _frontmatter_entry(text, key)
        return None if entry is None else entry[1]


    def depends_on(text: str) -> list[str]:
        """The ids on an intent's `depends_on:` line: `[003, 012]`, `003`, or a block list."""
        return frontmatter_list(text, "depends_on") or []


    def reworks(text: str) -> list[str]:
        """The ids on an intent's `reworks:` line, the earlier changes it fixes, read as
        `depends_on:` is."""
        return frontmatter_list(text, "reworks") or []


    def open_questions(body: str) -> int:
        """Bullets under `## Open questions` that aren't struck through. Closing a question means
        striking it and saying how it went (`- ~~Question?~~ Resolved: ...`), as the intent template

### Call 43

Command:
    grep -n "def test_retro_commit_never_opens_the_memo" -B3 -A25 tests/test_retro.py; grep -n "^def git_memo\|^_GIT_MEMO" -A30 scripts/sdlc.py | head -50; grep -n "^def cmd_retro_commit" -A10 scripts/retro.py scripts/sdlc.py | head -20
Exit: 0
Output:
    1028-    """No memo for the `with` block, whatever is open outside it (429 R12): a host's command runs
    1029-    under it, since it may move a ref the memo can't see. The outer memo is put back emptied on
    1030-    the way out, an exception included. `factory.py`'s `git_memo_off()`."""
    1031-    global _GIT_MEMO
    1032-    outer, _GIT_MEMO = _GIT_MEMO, None
    1033-    try:
    1034-        yield
    1035-    finally:
    1036-        if outer is not None:
    scripts/retro.py:7135:def cmd_retro_commit(root: Path, today: date | None = None) -> int:
    scripts/retro.py-7136-    """Record a retrospective: one commit, `Retrospective YYYY-MM-DD`, holding the direction doc,
    scripts/retro.py-7137-    the register, the product doc's outcomes, and the report it writes itself, and nothing else,
    scripts/retro.py-7138-    so main is never left dirty. The day's insights draft (`insights_rel()`), when there is one, is
    scripts/retro.py-7139-    rendered into the report's `{{insights}}`, never committed, and removed once the commit is
    scripts/retro.py-7140-    made (189 R6); the day's experience draft (`experience_rel()`) the same way, into
    scripts/retro.py-7141-    `{{experience}}` (190 R5).
    scripts/retro.py-7142-    Every refusal is found before anything is written, the draft's problems included."""
    scripts/retro.py-7143-    home = sdlc.main_root(root)
    scripts/retro.py-7144-    cfg, _, _ = sdlc.load_config(home)
    scripts/retro.py-7145-    stamp = (today or date.today()).isoformat()

### Call 44

Command:
    sed -n 7145,7275p scripts/retro.py; grep -n "def test_.*retro_commit" tests/test_retro.py | head -20
Exit: 0
Output:
            report["done"].append("draft removed")
        if experience is not None:
            (home / felt_at).unlink(missing_ok=True)
            report["done"].append("experience draft removed")
        return emit(0)
    885:def test_retro_commit_refuses_a_register_entry_it_removed(tmp_path: Path, capsys) -> None:
    913:def test_retro_commit_writes_the_report_it_would_print(tmp_path: Path) -> None:
    926:def test_retro_commit_refuses_a_report_already_there(tmp_path: Path, capsys) -> None:
    1163:def test_retro_commit_takes_an_uncited_goal(tmp_path: Path, capsys) -> None:
    1318:def test_retro_commit_refuses_a_doc_that_drops_an_open_id(tmp_path, capsys, new, refused) -> None:
    1343:def test_retro_commit_refuses_dropping_an_open_proposed_intent(
    2129:def test_retro_commit_refuses_a_changed_test_file(tmp_path: Path, capsys) -> None:
    2452:def test_retro_commit_takes_the_product_doc_too(tmp_path: Path, capsys) -> None:
    2470:def test_retro_commit_refuses_a_product_doc_that_drops_an_open_outcome(tmp_path, capsys) -> None:
    6940:def test_retro_commit_refuses_an_insight_missing_a_field(tmp_path: Path, capsys) -> None:
    6961:def test_retro_commit_refuses_a_seed_the_register_lacks(tmp_path, capsys, fields, why) -> None:
    6976:def test_retro_commit_renders_the_insights_and_removes_the_draft(tmp_path, capsys) -> None:
    7097:def test_retro_commit_renders_the_rating_and_removes_its_draft(tmp_path, capsys) -> None:
    7148:def test_retro_commit_refuses_an_experience_draft_without_an_answer(tmp_path, capsys) -> None:
    7921:def test_retro_commit_never_opens_the_memo() -> None:

### Call 45

Command:
    sed -n 905,930p tests/test_retro.py; grep -n "^def _repo\|^def _commit_retro\|^def _retro_ready\|^def _memo_window" -A15 tests/test_retro.py | head -60
Exit: 0
Output:
    6574-    text = _report(root)
    6575-    assert re.findall(r"^## (.+)$", text, re.M) == SECTIONS
    6576-    assert "{{" not in text
    --
    7800:def _memo_window(root: Path, n: int) -> None:
    7801-    """`n` factory changes, each with the records a run leaves and one bug against it (the first
    7802-    citing its F1), and one change built by hand."""
    7803-    bugs = []
    7804-    for i in range(n):
    7805-        name = f"{i + 1:03d}-draft-part{i}"
    7806-        _factory(root, name, {
    7807-            "decision.md": READY, "findings.md": MEMO_FINDINGS,
    7808-            "build/round-1.md": "# Round 1\n\nBuilt.\n",
    7809-            "runs/costs.jsonl": _row("b", 1.0, task="build", round=1) + "\n",
    7810-            "runs/ejections.jsonl": json.dumps(
    7811-                {"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\n",
    7812-        }, trailers=(*FACTORY, "Sdlc-Runtime: plugin=1.9.0"))  # fmt: skip
    7813-        cites = f"F1 of {name[:3]} saw it.\n" if i == 0 else ""
    7814-        bugs.append(
    7815-            f"## [2026-10-1{i % 9}-{i + 1}] [bug] Bug {i}\n\nWhat happens.\n{cites}\n"

### Call 46

Command:
    sed -n 1,30p tests/test_prompts.py; grep -n "SDLC_RECORD_PROMPTS" -B15 -A15 tests/test_prompts.py
Exit: 0
Output:
    596-def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    597-    """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
    598-    told = _render(name, tmp_path, monkeypatch)
    599-    path = RECORDED / f"{name}.txt"
    600:    if os.environ.get("SDLC_RECORD_PROMPTS"):
    601-        path.parent.mkdir(exist_ok=True)
    602-        path.write_text(told, encoding="utf-8", newline="\n")
    603-    assert told == path.read_text(encoding="utf-8")
    604-
    605-
    606-def test_every_recorded_copy_is_a_case() -> None:
    607-    """A recorded copy no case renders is a branch the golden test no longer covers."""
    608-    assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)
    609-
    610-
    611-# ---------------------------------------------------------------- the files themselves
    612-
    613-
    614-# Sentences only a prompt says: one from each file, found in the script's source only if a prompt
    615-# was left in code.

### Call 47

Command:
    git grep -n "SDLC_RECORD_PROMPTS\|before the move" -- . ':!.sdlc/work' | head; grep -n "^## \|^### " docs/CONTRIBUTING.md | head -60
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3816:    move has no commit before the move to go back to that holds its work."""
    plugins/factory/scripts/landing.py:4677:        # uncommitted (422): once a landing commit holds it, a reset to before the move would
    scripts/sdlc.py:1367:# good: a repo's changes from before the move keep their numbers and their `Close` commits.
    tests/test_land.py:5111:    assert _git(tree, "rev-parse", "HEAD") == landed, "back where it was before the move"
    tests/test_land.py:5119:    to the commit before the move, which would take the work off the branch."""
    tests/test_prompts.py:5:The recorded copies in `tests/prompts/` were written by the script as it was before the move
    tests/test_prompts.py:6:(`SDLC_RECORD_PROMPTS=1`), and the golden test runs against any copy of the script named by
    tests/test_prompts.py:32:# The tests of the files themselves: the script before the move has none to test.
    tests/test_prompts.py:600:    if os.environ.get("SDLC_RECORD_PROMPTS"):
    9:## Working from a clone
    40:### When a change lands
    76:## The gate
    158:### A scratch folder for the suite
    184:## The skills' cases
    226:## How a change is made here
    262:## Design philosophy
    294:## Layout
    318:## Writing a tracker
    394:## Releasing

### Call 48

Command:
    git grep -n "tests/prompts\|recorded cop" -- docs README.md AGENTS.md plugins/factory/README.md | head; sed -n 76,184p docs/CONTRIBUTING.md
Exit: 0
Output:
    file as it is made.

    `SDLC_SCRATCH` moves it. Set it to an existing folder in the environment the gate runs in, and
    `check.sh` points `TMPDIR` there, so pytest's own numbered `pytest-of-<user>/pytest-N` folders go
    under it, one a run, and gates side by side never share or wipe one another's. Every gate that
    runs `check.sh` passes it through, the factory's and `sdlc.py gate` included. Unset or empty,
    nothing changes, as in CI. Set to a path that isn't a folder that can be written, `check.sh`
    refuses before any step runs. The variable is this repo's own gate's, never a host's.

    - **macOS:** an APFS volume of its own, made once (Disk Utility, or `diskutil apfs addVolume
      <container> APFS Scratch`, the container `diskutil list` shows), with its file events and
      Spotlight off: an empty `.fseventsd/no_log` at its root (`mkdir /Volumes/Scratch/.fseventsd &&
      touch /Volumes/Scratch/.fseventsd/no_log`, then unmount and mount it again) and
      `sudo mdutil -i off /Volumes/Scratch`. Then `export SDLC_SCRATCH=/Volumes/Scratch`.
    - **Linux:** a folder on disk, when `/tmp` is a tmpfs (`findmnt /tmp` says so):
      `mkdir -p <path> && export SDLC_SCRATCH=<path>`.
    - **Windows:** a Dev Drive (Settings → System → Storage → Disks & volumes), which Defender scans
      in its performance mode, and `SDLC_SCRATCH` set to a folder on it.

    ## The skills' cases

### Call 49

Command:
    wc -l tests/test_factory_docs.py tests/test_factory_edits.py tests/test_indicators.py tests/test_output_checks.py tests/test_patch_round.py tests/train_driver.py tests/test_config_resolution.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_suite_shape.py; for f in tests/test_factory_docs.py tests/test_factory_edits.py tests/test_indicators.py tests/test_output_checks.py tests/test_patch_round.py tests/train_driver.py tests/test_config_resolution.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_suite_shape.py; do echo "$f: $(git log -1 --format='%h %s' -- $f)"; done
Exit: 0
Output:
         406 tests/test_factory_edits.py
         635 tests/test_indicators.py
         491 tests/test_output_checks.py
         533 tests/test_patch_round.py
         301 tests/train_driver.py
         574 tests/test_config_resolution.py
         948 tests/test_factory_depth.py
        2273 tests/test_factory_seed.py
         159 tests/test_suite_shape.py
        6758 total
    tests/test_factory_docs.py: 6b74a86a3 Answers are built before landing, and the landing never edits code
    tests/test_factory_edits.py: 6b74a86a3 Answers are built before landing, and the landing never edits code
    tests/test_indicators.py: 6b74a86a3 Answers are built before landing, and the landing never edits code
    tests/test_output_checks.py: a02469b02 An empty `serves: []` list reads as no `serves:` line
    tests/test_patch_round.py: a3cbb494 A landing reuses a change's green build gate when the base moved by the register alone
    tests/train_driver.py: 6b74a86a3 Answers are built before landing, and the landing never edits code
    tests/test_config_resolution.py: a3cbb494 A landing reuses a change's green build gate when the base moved by the register alone
    tests/test_factory_depth.py: 8e11ace0c Factory agents' effort by rule, and Fable only on the person's word
    tests/test_factory_seed.py: 20db2be0 The spec-writer reads the supervisor's design notes from the discussion, kept out of the repo
    tests/test_suite_shape.py: f9218371 Move the factory's machine slot and admission code into its own module

### Call 50

Command:
    sed -n 1,80p tests/test_nits.py; grep -ln "cmd_release(" tests/*.py
Exit: 0
Output:
    slug: reopen-drafts
    tier: 1
    impact:
    stage: plan
    created: 2026-10-01
    updated: 2026-10-01
    idea:
    depends_on:
    ---

    # 001 — Reopen drafts
    """


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
    tests/test_deprecations.py
    tests/test_push.py
    tests/test_release_units.py
    tests/test_release.py

### Call 51

Command:
    sed -n 80,120p tests/test_nits.py; grep -n "^def _\|^[A-Z_]* = " tests/test_release.py | head -40
Exit: 0
Output:
    53:def _git(root: Path, *args: str) -> str:
    60:def _repo(tmp_path: Path, version: str = "0.4.2", config: str = CONFIG, tag: bool = True) -> Path:
    75:def _ship(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
    88:def _close(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
    95:def _unreleased(root: Path) -> dict:
    99:def _run(capsys, fn, *args) -> tuple[int, dict]:
    104:def _state(root: Path) -> tuple[str, str, str]:
    111:def _measured(root: Path, name: str) -> None:
    284:def _adopted_later(tmp_path: Path) -> tuple[Path, str]:
    422:SECTION = "## 0.5.0 — 2026-11-17\n\n- 002 Reopen (minor)\n"
    441:def _changelogged(tmp_path: Path, text: str) -> Path:
    517:def _locked(tmp_path: Path, after_bump: str) -> Path:
    575:def _released(tmp_path: Path, capsys, publish: str | None = None) -> tuple[Path, Path]:
    646:def _ref(root: Path, ref: str) -> str | None:
    726:def _status(root: Path, capsys, monkeypatch) -> str:
    753:def _changes(*impacts: str, closed: str = "2026-11-01") -> list[dict]:
    757:RULES = {"due_after_changes": 5, "due_after_days": 14}
    822:def _prepared(tmp_path: Path, prepare: str, publish: str | None = None) -> Path:
    831:BUILD = "mkdir -p dist && touch dist/pkg-{version}.tgz && ls dist"
    919:def _remote(tmp_path: Path, root: Path) -> Path:

### Call 52

Command:
    sed -n 34,130p tests/test_release.py
Exit: 0
Output:
    def _measured(root: Path, name: str) -> None:
        """A closed change whose `Close` commit carries close's measured numbers."""
        _ship(root, name, "minor")
        _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
        trailers = "Sdlc-Mode: manual\nSdlc-Totals: elapsed=30 agent=20 response=10 stops=4 required=4"
        _git(root, "commit", "-q", "-m", f"Close {name}", "-m", trailers)


    @pytest.mark.parametrize("cmd", ["unreleased", "release"])
    def test_each_change_s_measured_numbers_print_only_when_asked(
        cmd: str, tmp_path: Path, capsys
    ) -> None:
        """R1, R2: no skill reads a change's `metrics`, so neither listing prints them unless asked;
        the full records still build the release, and `--metrics` puts them back."""
        root = _repo(tmp_path)
        _measured(root, "002-reopen-drafts")
        assert _unreleased(root)["changes"][0]["metrics"]["mode"] == "manual", "the records keep it"
        run = {
            "unreleased": lambda **kw: sdlc.cmd_unreleased(root, **kw),
            "release": lambda **kw: sdlc.cmd_release(root, check_only=True, **kw),

### Call 53

Command:
    sed -n 2180,2200p scripts/sdlc.py; grep -n "inbox_entries(\|nit_entries(\|bug_entries(\|register_path(" scripts/sdlc.py scripts/closing.py scripts/metrics.py | head -40
Exit: 0
Output:
    scripts/sdlc.py:2667:    register = f"{rel}/{register_path(work_dir(root)).name}"
    scripts/sdlc.py:2717:    for detail in nit_entries(root)[1]:
    scripts/sdlc.py:2721:    bugs, bug_problems = bug_entries(root)
    scripts/sdlc.py:3548:    nits, problems = nit_entries(root)
    scripts/sdlc.py:3565:    return {"path": _shown(register_path(work_dir(root)), root), "nits": nits, "problems": problems}
    scripts/sdlc.py:3647:    entries = {e["id"]: e for e in inbox_entries(home)}
    scripts/sdlc.py:3732:    bugs, problems = bug_entries(root, words)
    scripts/sdlc.py:3740:    out: dict = {"path": _shown(register_path(work_dir(root)), root), "severities": words,
    scripts/sdlc.py:6328:    ideas = register_path(path.parent)
    scripts/sdlc.py:10343:    entries = inbox_entries(home)
    scripts/sdlc.py:10396:    entries = [e for e in inbox_entries(home) if not is_nit(e) and e.get("id")]
    scripts/sdlc.py:10518:    ideas = [e for e in inbox_entries(home) if not is_nit(e)]
    scripts/sdlc.py:10519:    nits = nit_entries(home)[0]
    scripts/sdlc.py:10912:    register = register_path(work_dir(home))
    scripts/sdlc.py:11083:    tree_register = register_path(work_dir(root))
    scripts/sdlc.py:11254:    register = f"{work_rel(home)}/{register_path(work_dir(home)).name}"
    scripts/sdlc.py:11261:            for path in [register_path(work), *sorted(work.glob(f"*/{ENTRIES}"))]:
    scripts/sdlc.py:14418:    bugs = [b for b in bug_entries(home, words)[0] if b["id"] not in fixing]
    scripts/closing.py:899:    register = sdlc.register_path(sdlc.work_dir(main))
    scripts/closing.py:1379:        reg = f"{sdlc.work_rel(main)}/{sdlc.register_path(sdlc.work_dir(main)).name}"

### Call 54

Command:
    uv run --group dev pytest -q tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register 2>&1 | tail -30
Exit: 0
Output:
                                                      ^^^^^^^^^^^^^
    scripts/sdlc.py:2663: in analyze
        entries = inbox_entries(root)
                  ^^^^^^^^^^^^^^^^^^^
    tests/test_nits.py:257: in <lambda>
        monkeypatch.setattr(sdlc, name, lambda *a, _n=name, **k: refuse(_n))
                                                                 ^^^^^^^^^^
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    what = 'inbox_entries'

        def refuse(what: str):
            reads.append(what)
    >       raise AssertionError(f"read the register: {what}")
    E       AssertionError: read the register: inbox_entries

    tests/test_nits.py:254: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register
    1 failed in 4.73s

### Call 55

Command:
    grep -n '\["open"\]\|"open":\|u\.get("open")\|\bopen_ids\b' scripts/sdlc.py | sed -n 1,40p
Exit: 0
Output:
    8893:        "open": [],
    8903:    if open_ids is None:
    8904:        open_ids = [f"{r['id']}-{r['slug']}" for r in analyze(home)["open"]]
    8916:        out["open"] = open_ids
    8963:    out.update(changes=listed + untouched, open=open_ids, problems=shared)
    10400:        if item["status"] != "open":
    10714:                          "open": seed is not None, "change": taker.get(t)})  # fmt: skip
    13585:    for rec in analyze(home)["open"]:
    13891:    for rec in a["open"]:
    14093:    if bugs and bugs["open"]:
    14236:    return [f"{r['id']}-{r['slug']}" for r in a["open"]] + [
    14247:    for rec in a["open"]:
    14279:        found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    14313:    for rec in a["open"] + a["ready"]:
    14320:    for rec in a["open"]:
    14398:    for rec in a["open"]:
    14406:    open_ids = [f"{r['id']}-{r['slug']}" for r in a["open"]]
    14408:    a["release"] = unreleased(home, cfg, open_ids, read=versioned)
    14415:    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    14417:    fixing = {f for r in a["open"] for f in r.get("fixes") or []}

### Call 56

Command:
    sed -n 8860,8877p scripts/sdlc.py; sed -n 1570,1590p scripts/sdlc.py
Exit: 0
Output:
        if opened_by and opened_by != list(OPENED_BY):
            rec["errors"].append(f"opened_by: must be {'|'.join(OPENED_BY)}, got {opened_by!r}")
        rec["opened_by"] = opened_by[0] if opened_by == list(OPENED_BY) else None
        # The bugs a change fixes, by id, each an open `[bug]` in its own checkout's register until
        # ship removes it with the fix.
        rec["fixes"] = frontmatter_list(text, "fixes") or []
        if rec["fixes"] and rec["stage"] not in ("shipped", "dropped"):
            open_bugs = {e["id"] for e in inbox_entries(checkout_of(path)) if is_bug(e)}
            for f in rec["fixes"]:
                if not ENTRY_ID_RE.match(f):
                    rec["errors"].append(f"fixes: {f!r} isn't an id: name each bug by its YYYY-MM-DD-n")
                elif f not in open_bugs:
                    rec["errors"].append(
                        f"fixes: {f!r} isn't a [bug] in "
                        f"{work_rel(root)}/{register_path(path.parent).name}"
                    )
        # The tracker issues the change closes when it lands, whatever their kind, by number: those
        # triage attached to it, and those its seed or bug carried on an `Issue:` line.
        for value in frontmatter_list(text, "closes") or []:
            if not value.isdigit():

### Call 57

Command:
    uv run --group dev pytest -q tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register tests/test_nits.py::test_release_reads_the_open_changes_as_analyze_does 2>&1 | tail -30
Exit: 0
Output:
          "origin": null,
          "proposed": [],
          "findings": null,
          "landed": null,
          "close_sha": "067c358",
          "close_date": "2026-12-20",
          "close_at": "2026-12-20T22:10:56+08:00"
        }
      ],
      "notes": "",
      "refusals": [
        "002-trim-output: impact must be one of major|minor|patch|none, got '' in 310cbc4"
      ],
      "done": [],
      "skipped": [],
      "undo": null
    }
    =========================== short test summary info ============================
    FAILED tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register
    1 failed, 1 passed in 24.52s

### Call 58

Command:
    uv run --group dev pytest -q tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register tests/test_nits.py::test_release_reads_the_open_changes_as_analyze_does 2>&1 | tail -30
Exit: 75
Output:
    502-tests-that-can-fail: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 59

Command:
    uv run --group dev pytest -q tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register tests/test_nits.py::test_release_reads_the_open_changes_as_analyze_does 2>&1 | tail -30
Exit: 75
Output:
    502-tests-that-can-fail: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 60

Command:
    sed -n 860,905p tests/test_retro.py
Exit: 75
Output:
    502-tests-that-can-fail: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 61

Command:
    uv run --group dev pytest -q tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register tests/test_nits.py::test_release_reads_the_open_changes_as_analyze_does tests/test_retro.py::test_retro_commit_never_holds_the_memo_across_its_writes 2>&1 | tail -30
Exit: 0
Output:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
    tests/test_retro.py:78: in _repo
        root.mkdir()
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = PosixPath('<tmp>/pytest-of-<user>/pytest-3332/test_retro_commit_never_holds_0/plain/repo')
    mode = 511, parents = False, exist_ok = False

        def mkdir(self, mode=0o777, parents=False, exist_ok=False):
            """
            Create a new directory at this given path.
            """
            try:
    >           os.mkdir(self, mode)
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3332/test_retro_commit_never_holds_0/plain/repo'

    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1311: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_retro_commit_never_holds_the_memo_across_its_writes
    1 failed, 2 passed in 16.87s

### Call 62

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_retro_commit_never_holds_the_memo_across_its_writes 2>&1 | tail -20
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.06s

### Call 63

Command:
    uv run --group dev pytest -q tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: read the register: inbox_entries
    1 failed in 0.86s

### Call 64

Command:
    uv run --group dev pytest -q tests/test_nits.py::test_release_reads_the_open_changes_as_analyze_does 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: assert ['001-reopen-...06-no-intent'] == ['001-reopen-...06-no-intent']
    E
    E         At index 1 diff: '003-old-idea' != '004-no-stage'
    E         Left contains one more item: '006-no-intent'
    E         Use -v to get more diff

### Call 65

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_retro_commit_never_holds_the_memo_across_its_writes 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: [('add', True), ('commit', True)]
    E       assert [('add', True...ommit', True)] == [('add', Fals...mmit', False)]
    E
    E         At index 0 diff: ('add', True) != ('add', False)
    E         Use -v to get more diff

### Call 66

Command:
    uv run --group dev pytest -q tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register tests/test_nits.py::test_release_reads_the_open_changes_as_analyze_does tests/test_retro.py::test_retro_commit_never_holds_the_memo_across_its_writes
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 1.12s

### Call 67

Command:
    uv run --group dev pytest -q tests/test_round_gate.py -k "check" 2>&1 | tail -15
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 13 deselected in 4.64s

### Call 68

Command:
    uv run --group dev python -I /tmp/502-mut/mutate_check.py <path-to-clone>/.claude/worktrees/502-tests-that-can-fail
Exit: 1
Output:
    set -euo pipefail deleted: failed ['stops[0]', 'stops[1]', 'stops[2]', 'stops[3]']
    validate . deleted: failed ['runs_every_step', 'gives_the_share', 'round_alone', 'stops[3]', 'stops[4]']
    validate plugins/factory deleted: failed ['runs_every_step', 'gives_the_share', 'round_alone', 'stops[4]']
    pytest told --round always: failed ['runs_every_step', 'gives_the_share', 'stops[2]', 'stops[3]', 'stops[4]']
    SDLC_CPUS ignored: failed []
    worksteal dropped: failed ['runs_every_step', 'gives_the_share', 'round_alone', 'stops[2]', 'stops[3]', 'stops[4]']
    survived: ['SDLC_CPUS ignored']

### Call 69

Command:
    uv run --group dev python -I /tmp/502-mut/mutate_check.py <path-to-clone>/.claude/worktrees/502-tests-that-can-fail
Exit: 1
Output:
    set -euo pipefail deleted: failed ['stops[0]', 'stops[1]', 'stops[2]', 'stops[3]']
    validate . deleted: failed ['runs_every_step', 'gives_the_share', 'round_alone', 'stops[3]', 'stops[4]']
    validate plugins/factory deleted: failed ['runs_every_step', 'gives_the_share', 'round_alone', 'stops[4]']
    pytest told --round always: failed ['runs_every_step', 'gives_the_share', 'stops[2]', 'stops[3]', 'stops[4]']
    SDLC_CPUS ignored: failed ['gives_the_share']
    worksteal dropped: failed ['runs_every_step', 'gives_the_share', 'round_alone', 'stops[2]', 'stops[3]', 'stops[4]']
    rest exec left (falls through): failed []
    survived: ['rest exec left (falls through)']

### Call 70

Command:
    uv run --group dev python -I /tmp/502-mut/mutate_check.py <path-to-clone>/.claude/worktrees/502-tests-that-can-fail
Exit: 0
Output:
    set -euo pipefail deleted: failed ['stops[0]', 'stops[1]', 'stops[2]', 'stops[3]']
    validate . deleted: failed ['runs_every_step', 'gives_the_share', 'round_alone', 'stops[3]', 'stops[4]']
    validate plugins/factory deleted: failed ['runs_every_step', 'gives_the_share', 'round_alone', 'stops[4]']
    pytest told --round always: failed ['runs_every_step', 'gives_the_share', 'stops[2]', 'stops[3]', 'stops[4]']
    SDLC_CPUS ignored: failed ['gives_the_share']
    worksteal dropped: failed ['runs_every_step', 'gives_the_share', 'round_alone', 'stops[2]', 'stops[3]', 'stops[4]']
    rest exec left (falls through): failed ['rest_alone']
    survived: []

### Call 71

Command:
    grep -n "^def _hand_slot" -A40 scripts/sdlc.py | grep -n "weight" 
Exit: 0
Output:
    4:4649-    """Hold a gate's weight in the machine's pool (`machine`, `_machine_at()`'s) for the `with`
    7:4652-    `normal` gate ticket of its weight with its dependents (`_hand_dependents()`), its slots taken
    13:4658-    `wait` without its weight, `SlotTimeout`, or `MemoryTimeout` when its slots were free but
    23:4668-    slots, need = machine["slots"], machine["gate_weight"]

### Call 72

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_admits_by_fixed_weight_alone 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    1 passed in 0.87s

### Call 73

Command:
    grep -n 'slots, need = machine\["slots"\], machine\["gate_weight"\]' -B3 -A3 scripts/sdlc.py
Exit: 0
Output:
    4665-    if not where:
    4666-        yield None, 0.0
    4667-        return
    4668:    slots, need = machine["slots"], machine["gate_weight"]
    4669-    what = "a gate slot" if need == 1 else f"{need} gate slots"
    4670-    start, fds, taken, token, ticket_fd = time.monotonic(), [], None, None, None
    4671-    cause = None
    --
    5071-            "judged, run it again"
    5072-        )
    5073-    except SlotTimeout:
    5074:        slots, need = machine["slots"], machine["gate_weight"]
    5075-        what = "gate slot" if need == 1 else f"{need} gate slots"
    5076-        return _refused(
    5077-            f"no {what} came free in {_wait_text(SLOT_WAIT)} (a pool of {slots}): "

### Call 74

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_the_hand_gate_admits_by_fixed_weight_alone 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: CaptureResult(out='{
    E               "change": "008-reopen-drafts",
    E               "attempt": 1,
    E               "verdict": "PASS",

### Call 75

Command:
    grep -n "^def _one_change" -A25 scripts/sdlc.py
Exit: 0
Output:
    3365-        return None
    3366-    if len(matches) > 1:
    3367-        print(f"⚠  {ident!r} is ambiguous: {', '.join(p.name for p in matches)}", file=sys.stderr)
    3368-        return None
    3369-    return matches[0]
    3370-
    3371-
    3372-def cmd_sync(root: Path, ident: str | None) -> int:
    3373-    """Mirror a change to its tracker as it is now, and say what changed, as JSON. Never creates
    3374-    an issue and never touches the change's folder. Exit 0 when it synced or there was nothing to
    3375-    sync (no tracker, one with no live view, no issue yet); 1 when the tracker refused."""
    3376-    if ident is None:
    3377-        here = _git(root, "branch", "--show-current") or ""
    3378-        ident = here if DIR_RE.match(here) else None
    3379-    if not ident:
    3380-        print("⚠  no change named, and this checkout isn't on an NNN-slug branch", file=sys.stderr)
    3381-        return 1
    3382-    path = _one_change(root, ident)
    3383-    if path is None:
    3384-        return 1

### Call 76

Command:
    uv run --group dev pytest -q tests/test_hand_gate.py::test_gate_refuses_and_writes_nothing tests/test_hand_gate.py::test_the_hand_gate_admits_by_fixed_weight_alone 2>&1 | grep -E "^E  +(AssertionError|assert)|passed|failed" | head -20
Exit: 0
Output:
    8 passed in 2.07s

### Call 77

Command:
    uv run --group dev pytest -q "tests/test_hand_gate.py::test_gate_refuses_and_writes_nothing[factory]" 2>&1 | grep -E "^E  +(AssertionError|assert)|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: CaptureResult(out='{
    E       assert 0 == 1
    1 failed in 0.44s

### Call 78

Command:
    uv run --group dev pytest -q "tests/test_hand_gate.py::test_gate_refuses_and_writes_nothing[factory]" 2>&1 | grep -E "^E  +(AssertionError|assert)|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: the check ran
    E       assert not True
    1 failed in 0.48s

### Call 79

Command:
    git diff --stat && git diff scripts/sdlc.py | head -60
Exit: 0
Output:
         """Every change landed on main since the current version's tag, from history, with the bump
         they add up to. Read-only. `next` is set only when nothing stands in the way of a release.
    -    `open_ids`, when the caller has them, saves analyzing the changes twice; `read=False` lists
    -    without reading intents, which is all `status` needs while nothing is configured.
    +    `open_ids`, when the caller has them (`status`), saves reading the changes twice; without
    +    them, the open changes come from the change folders alone (`_open_change_names()`), never
    +    through `analyze()`, which reads the register; `read=False` lists without reading intents,
    +    which is all `status` needs while nothing is configured.

         In a repo with `[[release.unit]]`, the same for each unit under `units`, from the changes
         whose diff touches its paths since its own tag, and the changes that touch none under
    @@ -8901,7 +8920,7 @@ def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: b
         }
         trunk = cfg["git"]["base"]
         if open_ids is None:
    -        open_ids = [f"{r['id']}-{r['slug']}" for r in analyze(home)["open"]]
    +        open_ids = _open_change_names(home)
         # A bad registry blocks the bump the way a bad intent does: release can't tell what is due.
         reg = deprecations(home, cfg)
         units = named_units(cfg)

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    t = p.read_text(encoding="utf-8")
    end = t.index('"""', 3) + 3
    new = '''"""The factory's agent prompts: every task's prompt, on fixtures, is the text in its recorded copy,
    the text the script sent when its prompts moved into `plugins/factory/prompts/` (164) as each
    change since has re-recorded it, and a prompt file that doesn't match what the script fills is
    refused before any session starts.

    The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
    whenever a prompt is meant to change, and reviewed in the diff, since a recorded run fails after
    writing them, never passing for a checked one (502 R14). The golden test runs against any copy of
    the script named by `SDLC_FACTORY_UNDER_TEST`, so it can be rerun against the base branch's own: a
    copy recorded from changed code that differs from the base's output fails there. Each case calls
    `_task()` or `_land_task()` on a change folder with a crafted loop state, the git and train
    boundaries fixed, so the only values that vary by run are the temp root and the script's own
    path, each replaced by a mark before comparing.
    """'''
    p.write_text(new + t[end:], encoding="utf-8", newline="\n")
    EOF
    sed -n 1,16p tests/test_prompts.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 19, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
    """The factory's agent prompts: every task's prompt, on fixtures, is the text the script sent before
    its prompts moved into `plugins/factory/prompts/` (164), and a prompt file that doesn't match what
    the script fills is refused before any session starts.

    The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
    whenever a prompt is meant to change, and reviewed in the diff, since a recorded run fails after
    writing them, never passing for a checked one (502 R14). The golden test runs against any copy of
    the script named by `SDLC_FACTORY_UNDER_TEST`, so it can be rerun against the base branch's own: a
    copy recorded from changed code that differs from the base's output fails there. Each case calls `_task()`
    or `_land_task()` on a change folder with a crafted loop state, the git and train boundaries fixed,
    so the only values that vary by run are the temp root and the script's own path, each replaced by
    a mark before comparing.
    """

    from __future__ import annotations

### Call 81

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    t = p.read_text(encoding="utf-8")
    end = t.index('"""', 3) + 3
    new = '''"""The factory's agent prompts: every task's prompt, on fixtures, is the text in its recorded copy,
    the text the script sent when its prompts moved into `plugins/factory/prompts/` (164) as each
    change since has re-recorded it, and a prompt file that doesn't match what the script fills is
    refused before any session starts.

    The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
    whenever a prompt is meant to change, and reviewed in the diff, since a recorded run fails after
    writing them, never passing for a checked one (502 R14). The golden test runs against any copy of
    the script named by `SDLC_FACTORY_UNDER_TEST`, so it can be rerun against the base branch's own: a
    copy recorded from changed code that differs from the base's output fails there. Each case calls
    `_task()` or `_land_task()` on a change folder with a crafted loop state, the git and train
    boundaries fixed, so the only values that vary by run are the temp root and the script's own
    path, each replaced by a mark before comparing.
    """'''
    p.write_text(new + t[end:], encoding="utf-8", newline="\n")
    EOF
    sed -n 1,15p tests/test_prompts.py
Exit: 0
Output:
    """The factory's agent prompts: every task's prompt, on fixtures, is the text in its recorded copy,
    the text the script sent when its prompts moved into `plugins/factory/prompts/` (164) as each
    change since has re-recorded it, and a prompt file that doesn't match what the script fills is
    refused before any session starts.

    The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
    whenever a prompt is meant to change, and reviewed in the diff, since a recorded run fails after
    writing them, never passing for a checked one (502 R14). The golden test runs against any copy of
    the script named by `SDLC_FACTORY_UNDER_TEST`, so it can be rerun against the base branch's own: a
    copy recorded from changed code that differs from the base's output fails there. Each case calls
    `_task()` or `_land_task()` on a change folder with a crafted loop state, the git and train
    boundaries fixed, so the only values that vary by run are the temp root and the script's own
    path, each replaced by a mark before comparing.
    """

### Call 82

Command:
    uv run --group dev pytest -q tests/test_prompts.py -k "recorded" 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 85%]
    ............                                                             [100%]
    84 passed, 20 deselected in 0.36s

### Call 83

Command:
    uv run --group dev pytest -q tests/test_prompts.py::test_a_recorded_copy_fails_the_run_that_wrote_it 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       Failed: DID NOT RAISE Failed
    1 failed in 0.13s

### Call 84

Command:
    grep -n "^PYTEST\|^UNSPLIT" -A3 tests/test_evidence_record.py | head; uv run --group dev python -c "
    import sys; sys.path.insert(0,'tests')
    from factory_helpers import factory
    import test_evidence_record as t
    for s in (f'{t.PYTEST} 2>&1 | tail -5; ls', t.PYTEST, 'a && b || c'): print(repr(s), factory.evidence._split(s))
    "
Exit: 0
Output:
    1366:PYTEST = "uv run --group dev pytest -q tests/test_a.py"
    1367-
    1368-
    1369-def test_a_cd_into_the_session_s_own_checkout_is_satisfied(tmp_path) -> None:
    --
    2244:PYTEST = "uv run pytest -q t.py"
    2245-# Each shape `command_parts()` keeps whole, with the reason its refusal names.
    2246:UNSPLIT = (
    2247-    (f"n=$({PYTEST} | tail -1); echo $n", "UNSPLIT_SUBSTITUTION"),
    2248-    (f"echo `{PYTEST}`; ls", "UNSPLIT_SUBSTITUTION"),
    'uv run pytest -q t.py 2>&1 | tail -5; ls' ([('', 'uv run pytest -q t.py 2>&1'), ('|', 'tail -5'), (';', 'ls')], None)
    'uv run pytest -q t.py' ([('', 'uv run pytest -q t.py')], None)
    'a && b || c' ([('', 'a'), ('&&', 'b'), ('||', 'c')], None)

### Call 85

Command:
    sed -n 957,1000p plugins/factory/scripts/evidence.py | grep -n '"||"\|"&&"\|cut(' 
Exit: 0
Output:
    43:            cut(i, "||" if ahead == "|" else "|", 2 if ahead == "|" else 1)

### Call 86

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_call_kept_whole_names_why 2>&1 | grep -E "^E |passed|failed" | head -3; git stash list | head -0
Exit: 1
Output:
    E           AssertionError: a && b || c
    E           assert ([('', 'a'), ...'| c')], None) == ([('', 'a'), ..., 'c')], None)
    E
    head: illegal line count -- 0

### Call 87

Command:
    git diff --stat plugins/ && uv run --group dev pytest -q tests/test_evidence_record.py::test_a_call_kept_whole_names_why
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.13s

### Call 88

Command:
    grep -n "^import sys\|^import" tests/test_factory_gate.py | head; grep -n "MACOS_PRESSURE =" plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_factory_gate.py::test_this_machine_reads_without_an_error
Exit: 0
Output:
    10:import hashlib
    11:import json
    12:import os
    13:import re
    14:import subprocess
    15:import sys
    16:import tempfile
    17:import time
    20:import orphans
    21:import pytest
    6693:MACOS_PRESSURE = ("sysctl", "-n", "kern.memorystatus_vm_pressure_level")
    .                                                                        [100%]
    1 passed in 0.17s

### Call 89

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_this_machine_reads_without_an_error 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
            failed reading is None is `test_a_failed_reading_is_none`'s."""
    E       AssertionError: assert None in (True, False)
    E        +  where None = <function memory_pressure at 0x1076b9bc0>()

### Call 90

Command:
    git diff --stat plugins/ && uv run --group dev pytest -q tests/test_factory_gate.py::test_this_machine_reads_without_an_error
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.21s

### Call 91

Command:
    grep -n "^from factory_helpers\|^def _git\|_git," tests/test_factory_gate.py | head -5; uv run --group dev pytest -q tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths 2>&1 | tail -3
Exit: 0
Output:
    22:from factory_helpers import (
    39:    _git,
    .                                                                        [100%]
    1 passed in 0.68s

### Call 92

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert ['README.md'] == ['.sdlc/work/...ADME.md', ...]
    E
    E         At index 0 diff: 'README.md' != '.sdlc/work/008-reopen-drafts/build/round-1.evidence.md'

### Call 93

Command:
    git diff --stat plugins/ && uv run --group dev pytest -q tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.74s

### Call 94

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_git_template.py")
    t = p.read_text(encoding="utf-8")
    old = '''def test_a_hook_written_into_a_new_repo_runs(tmp_path: Path) -> None:
    '''
    new = '''@pytest.mark.skipif(sys.platform == "win32", reason="git for Windows runs no hook's shebang here")
    def test_a_hook_written_into_a_new_repo_runs(tmp_path: Path) -> None:
    '''
    assert old in t
    t = t.replace(old, new)
    old2 = '''    if sys.platform != "win32":
            assert done.returncode == 1 and "refused" in done.stderr
    '''
    new2 = '''    assert done.returncode == 1 and "refused" in done.stderr


    def test_the_hook_test_skips_on_windows_and_asserts_plainly() -> None:
        """502 R4: the hook test is skipped on Windows, where this `portable` module also runs, never
        passed there with nothing asserted: its skip names `win32`, and none of its asserts sits under
        a platform branch."""
        tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
        [test] = [
            n for n in tree.body
            if isinstance(n, ast.FunctionDef) and n.name == "test_a_hook_written_into_a_new_repo_runs"
        ]  # fmt: skip
        skips = [
            d for d in test.decorator_list
            if isinstance(d, ast.Call) and ast.unparse(d.func) == "pytest.mark.skipif"
        ]  # fmt: skip
        assert [ast.unparse(d.args[0]) for d in skips] == ["sys.platform == 'win32'"], skips
        branches = [n for n in ast.walk(test) if isinstance(n, ast.If | ast.IfExp)]
        assert not [b for b in branches if "platform" in ast.unparse(b.test)], "a platform branch"
        assert any(isinstance(n, ast.Assert) for n in test.body), "an assert at the test's top level"
    '''
    assert old2 in t
    t = t.replace(old2, new2)
    t = t.replace("import os\n", "import ast\nimport os\n", 1)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_git_template.py
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 0.42s

### Call 95

Command:
    uv run --group dev pytest -q tests/test_git_template.py::test_the_hook_test_skips_on_windows_and_asserts_plainly 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
            passed there with nothing asserted: its skip names `win32`, and none of its asserts sits under
    E       AssertionError: []
    E       assert [] == ["sys.platform == 'win32'"]

### Call 96

Command:
    uv run --group dev pytest -q tests/test_git_template.py
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 0.27s

### Call 97

Command:
    grep -n "^import os" tests/test_machine.py; uv run --group dev pytest -q tests/test_machine.py::test_both_take_holds_write_a_pid_token 2>&1 | tail -3
Exit: 0
Output:
    10:import os
    .                                                                        [100%]
    1 passed in 0.37s

### Call 98

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_both_take_holds_write_a_pid_token 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    1 passed in 0.32s

### Call 99

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_both_take_holds_write_a_pid_token 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E               AssertionError: ('sdlc', '43619-dba0861f')
    E               assert '43619' == '43625'
    E

### Call 100

Command:
    git diff scripts/sdlc.py | grep "^[-+] " ; uv run --group dev pytest -q tests/test_machine.py::test_both_take_holds_write_a_pid_token
Exit: 0
Output:
    +    reads. The frontmatter is parsed as `load_change()` parses it, so the two can't part."""
    +    names = []
    +    for path in change_dirs(home):
    +        try:
    +            stage = str(frontmatter.load(path / "intent.md").get("stage") or "")
    +        except Exception:  # no intent, or frontmatter that won't parse: no stage read
    +            stage = ""
    +        if stage not in ("shipped", "dropped"):
    +            names.append(path.name)
    +    return names
    -    `open_ids`, when the caller has them, saves analyzing the changes twice; `read=False` lists
    -    without reading intents, which is all `status` needs while nothing is configured.
    +    `open_ids`, when the caller has them (`status`), saves reading the changes twice; without
    +    them, the open changes come from the change folders alone (`_open_change_names()`), never
    +    through `analyze()`, which reads the register; `read=False` lists without reading intents,
    +    which is all `status` needs while nothing is configured.
    -        open_ids = [f"{r['id']}-{r['slug']}" for r in analyze(home)["open"]]
    +        open_ids = _open_change_names(home)
    .                                                                        [100%]
    1 passed in 0.25s

### Call 101

Command:
    uv run --group dev pytest -q tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    1 passed in 0.82s

### Call 102

Command:
    uv run --group dev pytest -q tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: untracked outside the change's folder, not in the build's snapshot: debug.log
    E       assert "untracked outside the change's folder, not in the build's snapshot: debug.log" is None
    1 failed in 0.36s

### Call 103

Command:
    git diff --stat plugins/ && uv run --group dev pytest -q tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.27s

### Call 104

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_board_that_wont_reload_says_so_on_the_page 2>&1 | grep -E "^E |passed|failed|skipped" | head -5
Exit: 0
Output:
    E   NameError: name 'needs_node' is not defined

### Call 105

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text(encoding="utf-8")
    start = t.index("@needs_node\ndef test_a_board_that_wont_reload_says_so_on_the_page")
    end = t.index("\n\n\nFIXTURE = ", start)
    block = t[start:end]
    t = t[:start] + t[end + 3:]
    anchor = "\n\n\nMACHINE = {"
    i = t.index(anchor)
    t = t[:i] + "\n\n\n" + block + t[i:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "def test_a_board_that_wont_reload\|^FIXTURE = \|^MACHINE = " tests/test_board.py; sed -n 1910,1920p tests/test_board.py; uv run --group dev pytest -q tests/test_board.py::test_a_board_that_wont_reload_says_so_on_the_page 2>&1 | grep -E "^E |passed|failed|skipped" | head -5
Exit: 0
Output:
    1916:FIXTURE = ROOT / "tests" / "fixtures" / "board"
    5412:def test_a_board_that_wont_reload_says_so_on_the_page() -> None:
    5434:MACHINE = {"slots": 10, "used": 8, "by_kind": {"gate": 7, "agent": 1},
        finally:
            server.shutdown()
            server.server_close()


    @pytest.mark.portable
    FIXTURE = ROOT / "tests" / "fixtures" / "board"


    @pytest.mark.portable
    def test_the_board_fixture_stops_as_the_factory_writes() -> None:
    E     File "<path-to-clone>/.claude/worktrees/502-tests-that-can-fail/tests/test_board.py", line 1916
    E       FIXTURE = ROOT / "tests" / "fixtures" / "board"
    E       ^^^^^^^
    E   SyntaxError: invalid syntax

### Call 106

Command:
    sed -n 5405,5434p tests/test_board.py; uv run --group dev pytest -q tests/test_board.py::test_a_board_that_wont_reload_says_so_on_the_page 2>&1 | grep -E "^E |passed|failed|skipped" | head -5
Exit: 0
Output:
        states = [
            {"reload_error": "SyntaxError: board.py line 3", "changes": need},
            {"reload_error": None, "changes": need},
            {"reload_error": None, "changes": need[1:]},
            {"changes": need[2:]},
        ]
        assert _run_cards("input.map(statusLine)", states) == [
            {"text": "stale · SyntaxError: board.py line 3", "stale": True},
            {"text": "live · 2 need you", "stale": False},
            {"text": "live · 1 needs you", "stale": False},
            {"text": "live", "stale": False},
        ]
        _, script = _page_parts()
        poll = re.search(r"^async function poll\(\) \{(.*?)^\}$", script, re.S | re.M).group(1)
        assert "const line = statusLine(st);" in poll and "say(line.text, line.stale);" in poll


    MACHINE = {"slots": 10, "used": 8, "by_kind": {"gate": 7, "agent": 1},
               "by_admission": {"fit": 0, "weight": 8},
    1 passed in 0.67s

### Call 107

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_board_that_wont_reload_says_so_on_the_page 2>&1 | grep -E "^E |passed|failed|skipped" | head -3
Exit: 0
Output:
    E       AssertionError: assert [{'text': 'li...tale': False}] == [{'text': 'st...tale': False}]
    E
    E         At index 0 diff: {'text': 'live · SyntaxError: board.py line 3', 'stale': True} != {'text': 'stale · SyntaxError: board.py line 3', 'stale': True}

### Call 108

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_column_rule_is_sdlcs_alone tests/test_board.py::test_status_places_each_change_under_its_board_column tests/test_board.py::test_a_board_that_wont_reload_says_so_on_the_page 2>&1 | tail -2; grep -n "def test_status_places_each_change_under_its_board_column" -A25 tests/test_board.py | head -40
Exit: 0
Output:
    3794-        if state != "landing":
    3795-            made[_factory_at_state(repo, state, f"08{n}-fac-{state}")] = state
    3796-    made[_landing_at(repo, "gate", stage="test", name="084-fac-landing").name] = "landing"
    3797-    spec = _worktree(repo, "095-hand-spec", 2, "plan")
    3798-    _write(spec / "spec.md", "# spec\n\n## Requirements\n\n- R1. Written.\n")
    3799-    made["095-hand-spec"] = "needs-you"
    3800-    made[_stopped_run(repo, "085-fac-stopped").name] = "needs-you"
    3801-    # 245 R8: an escalated change ship works on, and one at ship's question.
    3802-    made[_escalated(repo, "086-fac-shipping", "test").name] = "landing"
    3803-    _ship_marker(repo, "086-fac-shipping", "gate")
    3804-    made[_escalated(repo, "087-fac-asking", "test").name] = "needs-you"
    3805-    _ship_marker(repo, "087-fac-asking", "asking")
    3806-    cards = _cards(repo)
    3807-    out, _ = _status(repo, monkeypatch, capsys)
    3808-    placed = _placed(out)
    3809-    for name, state in made.items():
    3810-        assert cards[name]["column"] == state, (name, cards[name]["column"])
    3811-        assert placed[name[:3]] == LABEL[state], (name, placed.get(name[:3]))
    3812-
    3813-

### Call 109

Command:
    grep -n 'entry\["column"\] = sdlc.column(entry)' scripts/board.py
Exit: 0
Output:
    650:    entry["column"] = sdlc.column(entry)

### Call 110

Command:
    uv run --group dev pytest -q tests/test_board.py::test_status_places_each_change_under_its_board_column 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: ('080-fac-planned', 'building')
    E           assert 'building' == 'planned'
    E

### Call 111

Command:
    git diff --stat scripts/board.py; grep -n "^from\|^import" tests/test_gate_queue.py | head -20; grep -n "portable\|pytestmark" tests/test_gate_queue.py | head
Exit: 0
Output:
    15:import sys
    16:import threading
    17:import time
    18:from pathlib import Path
    20:import pytest
    21:from factory_helpers import (
    174:import importlib.util, sys, time
    175:from pathlib import Path
    188:import importlib.util, sys, time
    189:from pathlib import Path
    79:@pytest.mark.portable
    92:@pytest.mark.portable
    108:@pytest.mark.portable
    114:@pytest.mark.portable
    156:@pytest.mark.portable
    418:@pytest.mark.portable
    648:@pytest.mark.portable
    681:@pytest.mark.portable
    757:@pytest.mark.portable
    1255:@pytest.mark.portable

### Call 112

Command:
    sed -n 21,40p tests/test_gate_queue.py
Exit: 0
Output:
    from factory_helpers import (
        FACTORY_PY,
        NAME,
        ROOT,
        _build_report,
        _change,
        _gate_config,
        _git,
        factory,
        sdlc,
    )

    RECORDS_PY = ROOT / "scripts" / "factory_records.py"


    def _load(name: str, path: Path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

### Call 113

Command:
    grep -n "def test_the_machine_doc_quotes_what_the_code_prints" -A60 tests/test_gate_queue.py | sed -n 25,60p
Exit: 0
Output:
    1051-    flat = " ".join(page.split())
    1052-    hand = f"NNN-slug: {gate}, up to {sdlc._wait_text(sdlc.SLOT_WAIT)}"
    1053-    told = (f"NNN-slug: {gate}", f"NNN-slug: {agent}", place, room, f"NNN-slug: {memory}", hand)
    1054-    for said in told:
    1055-        assert f"`{said}`" in flat, said
    1056-
    1057-
    1058-AT = "2026-12-18T12:07:00Z"
    1059-CPU = {"load": 11.7, "cores": 10, "stalled": False}
    1060-
    1061-
    1062-@pytest.mark.parametrize(
    1063-    ("written", "got"),
    1064-    [
    1065-        (CPU, CPU),
    1066-        ({"load": 0, "cores": 1, "stalled": True}, {"load": 0, "cores": 1, "stalled": True}),
    1067-        # An older factory's reading: no CPU keys, still read.
    1068-        ({}, {"load": None, "cores": None, "stalled": None}),
    1069-        # Each figure checked alone, as `read_hold()` checks `cores`.
    1070-        ({"load": True, "cores": 10, "stalled": False}, {**CPU, "load": None}),

### Call 114

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_the_strip_as_the_board_builds_it tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints tests/test_gate_queue.py::test_the_board_counts_holds_by_admission 2>&1 | grep -E "^E |passed|failed" | head -10
Exit: 0
Output:
    3 passed in 0.48s

### Call 115

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_the_strip_as_the_board_builds_it tests/test_gate_queue.py::test_the_board_counts_holds_by_admission 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed" | head -10
Exit: 0
Output:
    E           AssertionError: ('1. 003 gate · memory pressure · waited 2m', '1. 003 gate memory pressure · waited 2m')
    E           assert '1. 003 gate ...e · waited 2m' == '1. 003 gate ...e · waited 2m'
    E       AssertionError: {'tag': 'div', 'attrs': {'class': 'meter', 'role': 'img', 'aria-label': '3 of 10 slots used', 'title': 'slots by measu...{'tag': 'span', 'attrs': {'class': 'cell'}, 'kids': []}, {'tag': 'span', 'attrs': {'class': 'ce
    E       assert 'slots by mea...ixed weight 2' == 'slots by mea...ixed weight 1'
    2 failed in 0.29s

### Call 116

Command:
    git diff scripts/board.html && uv run --group dev pytest -q tests/test_gate_queue.py::test_the_machine_doc_quotes_the_strip_as_the_board_builds_it tests/test_gate_queue.py::test_the_board_counts_holds_by_admission tests/test_gate_queue.py::test_the_machine_doc_quotes_what_the_code_prints
Exit: 0
Output:
    +  return { text: need ? `live · ${need} need${need === 1 ? "s" : ""} you` : "live", stale: false };
    +}
     // ---- end cards

     let last = "";
    @@ -1699,10 +1708,8 @@ async function poll() {
         if (!res.ok) throw new Error(res.status);
         const st = await res.json();
         render(st);
    -    const need = st.changes.filter((c) => c.column === "needs-you").length;
    -    // board.py changed under the server and wouldn't load: what shows is the code it had.
    -    say(st.reload_error ? `stale · ${st.reload_error}`
    -      : need ? `live · ${need} need${need === 1 ? "s" : ""} you` : "live", Boolean(st.reload_error));
    +    const line = statusLine(st);
    +    say(line.text, line.stale);
         $("polled").textContent = new Date().toLocaleTimeString();
       } catch (e) {
         say("the board isn't answering: is `sdlc.py board` still running?", true);
    ...                                                                      [100%]
    3 passed in 0.46s

### Call 117

Command:
    sed -n 1,60p tests/test_board.py | grep -n "^import\|^from\|_load\|^[a-z_]* = " ; grep -rn "^from test_\|^import test_" tests/*.py | head
Exit: 0
Output:
    16:import sys
    17:import threading
    18:import time
    19:import urllib.error
    20:import urllib.parse
    21:import urllib.request
    22:from datetime import UTC, date, datetime
    23:from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    24:from pathlib import Path
    26:import pytest
    31:def _load(name: str, path: Path):
    38:sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    39:factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    40:board = sdlc._load_board()
    tests/test_evidence_record.py:17:from test_prompts import Case, _reviewed
    tests/test_evidence_record.py:18:from test_prompts import factory as prompted
    tests/test_factory_loop.py:52:from test_evidence_record import HOST_PATTERN, base_redacts
    tests/test_gate_queue.py:32:from test_board import MACHINE, MEM, QUEUED, READ_AT, _cpu, _nodes, _run_cards, _text, needs_node
    tests/test_stalled.py:20:from test_factory_sweep import HOLD_LOCK, SCRIPTS, _age, _args, _folder
    tests/test_supervisor.py:18:from test_holding import _close, _host, _open, _waits, _write

### Call 118

Command:
    sed -n 140,250p tests/test_factory_docs.py; grep -n "^def docs_review" -A40 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    1630-
    1631-def docs_stale(root: Path, base: str, docs: list[str]) -> list[str]:
    1632-    """Each line of `docs` naming a path the diff deletes or renames, as `<doc>:<line> names
    1633-    <path>, deleted` or `…, renamed to <path>`: `sdlc.py context`'s `stale`, worked out here from
    1634-    the same `--name-status -M` reading, since this script never imports that one."""
    1635-    fork = _git(root, "merge-base", base, "HEAD")
    1636-    rows = (_git(root, "diff", "--name-status", "-M", fork) or "") if fork else ""
    1637-    gone = []
    1638-    for row in rows.splitlines():
    1639-        cols = row.split("\t")
    1640-        if cols[0][:1] == "D" and len(cols) == 2:
    1641-            gone.append((cols[1], "deleted"))
    1642-        elif cols[0][:1] == "R" and len(cols) == 3:
    1643-            gone.append((cols[1], f"renamed to {cols[2]}"))
    1644-    out = []
    1645-    for doc in docs:
    1646-        path = root / doc
    1647-        text = path.read_text(encoding="utf-8", errors="replace") if path.is_file() else ""
    1648-        for n, line in enumerate(text.splitlines(), start=1):
    1649-            out += [f"{doc}:{n} names {p}, {how}" for p, how in gone if p in line]

### Call 119

Command:
    sed -n 130,160p tests/test_factory_loop.py; grep -n "^FULL\|FULL =" tests/test_factory_docs.py; grep -n "def max_runs" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    def test_start_checks_the_tier_and_stage(tmp_path, capsys, tier, stage, purpose, ok) -> None:
        root = _change(tmp_path, tier, stage)
        code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
        assert (code == 0) is ok and (not out["refusals"]) is ok, out["refusals"]
    1527:def max_runs(cfg: dict) -> int:
    1528-    """The most agent runs one build can take, at the full depth: the builder, the approver, and
    1529-    each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An
    1530-    upper bound to show before a person approves the cost, whatever depth the diff turns out to
    1531-    need. The docs reviewer is counted in every round, and with `[ui]` complete the UI reviewers
    1532-    too, since any round's diff can call them in."""
    1533-    ui = len(UI_REVIEWERS) if ui_complete(cfg.get("ui", {})) else 0
    1534-    return 2 + cfg["rounds"] * (len(cfg["reviewers"]) + ui + 1 + 2 + GATE_FIXES)
    1535-
    1536-
    1537-# The base branch's review lists, read here because the factory's cached copy has no `sdlc.py`.
    1538-SDLC_CONFIG = Path(".sdlc") / "config.toml"
    1539-
    1540-
    1541-def _base(root: Path) -> str | None:
    1542-    """The branch a change lands on: `[git] base` in the main checkout's `.sdlc/config.toml`

### Call 120

Command:
    grep -n "FULL\|Path(" tests/test_factory_docs.py | head; uv run --group dev pytest -q tests/test_factory_docs.py 2>&1 | tail -3
Exit: 0
Output:
    14:    FULL,
    61:    cfg = factory.load_config(Path("/nonexistent"))[0]
    ...................................                                      [100%]
    35 passed in 2.65s

### Call 121

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py -k "naming or same_rule" 2>&1 | grep -E "^FAILED|passed|failed" | head -8
Exit: 0
Output:
    FAILED tests/test_factory_docs.py::test_a_doc_naming_a_changed_path_calls_it_in
    FAILED tests/test_factory_docs.py::test_ship_and_the_factory_join_by_the_same_rule[[docs]\nreviewed = ["site/*.md"]\n-files2-tests/unit/test_a.py-True]
    FAILED tests/test_factory_docs.py::test_ship_and_the_factory_join_by_the_same_rule[[docs]\nreviewed = ["site/*.md"]\n-files6-tests/test_b.py-True]
    3 failed, 5 passed, 27 deselected in 1.25s

### Call 122

Command:
    git diff --stat plugins/; sed -n 1,60p tests/test_factory_edits.py; sed -n 70,100p tests/test_factory_edits.py; sed -n 240,260p tests/test_factory_edits.py
Exit: 0
Output:
        """378 R2: `tell` appends a row with `from` and `sha256` for `decisions.md`, before its write;
        the row vouches for no record, the ledger as written included, and reads as no closes."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        _tell(root, capsys, "Keep the screen.")
        ledger = factory._slot_dir(root) / factory.RECORDS_LEDGER
        rows = [factory.json.loads(x) for x in ledger.read_text(encoding="utf-8").splitlines()]
        [row] = [r for r in rows if r.get("record") == "decisions.md"]
        text = (folder / "decisions.md").read_text(encoding="utf-8")
        assert row == {"change": NAME, "record": "decisions.md", "from": "missing",
                       "sha256": factory._record_digest(text), "id": "R1"}  # fmt: skip
        assert not factory.vouched(root, folder, folder / "decisions.md")
        assert not factory.vouched_text(root, folder, "decisions.md", text)
        assert factory.recorded_closes(folder) == []


    @pytest.mark.usefixtures("as_the_person")
    @pytest.mark.portable
    def test_a_direction_told_mid_session_is_no_agent_edit(tmp_path, capsys, monkeypatch):
        """378 R3: a builder session during which the person's direction is told (`tell`, run where

### Call 123

Command:
    grep -n "def _record_digest" -A6 plugins/factory/scripts/factory.py; grep -n "^import\|^from" tests/test_factory_edits.py
Exit: 0
Output:
    5448:def _record_digest(text: str) -> str:
    5449-    """A record's hash: sha256 of its text with `\\r\\n` read as `\\n`, so a CRLF checkout of
    5450-    the same record reads alike."""
    5451-    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()
    5452-
    5453-
    5454-def _ledger_line(change: str, record: str, text: str) -> str:
    8:from __future__ import annotations
    10:from pathlib import Path
    12:import pytest
    13:from factory_helpers import NAME, _build_report, _change, _git, _round, _run, _verdicts, factory

### Call 124

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_edits.py")
    t = p.read_text(encoding="utf-8")
    reps = [
    ("from pathlib import Path\n", "import hashlib\nfrom pathlib import Path\n"),
    ('''    _session(monkeypatch, edit, "VERDICT: PASS\\n")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0 and "problem" not in out, out
        assert not (folder / factory.EDITED).exists()''',
    '''    calls = _session(monkeypatch, edit, "VERDICT: PASS\\n")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0 and "problem" not in out, out
        assert len(calls) == 1, "the reviewer's session ran, and edited the ledger in it"
        assert (folder / "decisions.md").read_text(encoding="utf-8") == LEDGER
        assert not (folder / factory.EDITED).exists()'''),
    ('''                   "sha256": factory._record_digest(text), "id": "R1"}  # fmt: skip''',
    '''                   "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                       "id": "R1"}  # fmt: skip'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | tail -2
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed in 2.59s

### Call 125

Command:
    sed -n 215,240p tests/test_factory_edits.py
Exit: 0
Output:
        assert code == 0, out


    @pytest.mark.usefixtures("as_the_person")
    @pytest.mark.portable
    def test_tell_keeps_its_row_when_the_words_file_cannot_be_removed(tmp_path, capsys, monkeypatch):
        """438 (nit 2026-12-18-7): the direction is written, so a words file that can't be removed
        after it is left behind, never a crash that would have the person send it twice."""
        root = _change(tmp_path, stage="build")
        real = Path.unlink

        def unlink(self, *args, **kwargs):
            if self.name == "tell.md":
                raise PermissionError("held open")
            return real(self, *args, **kwargs)

        monkeypatch.setattr(Path, "unlink", unlink)
        _tell(root, capsys, "Keep the screen.")
        text = (_folder(root) / "decisions.md").read_text(encoding="utf-8")
        assert "R1 (person, direction): Keep the screen." in text

### Call 126

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py::test_tell_keeps_its_row_when_the_words_file_cannot_be_removed 2>&1 | tail -2; sed -n 1,30p tests/test_output_checks.py; sed -n 240,270p tests/test_output_checks.py; sed -n 340,380p tests/test_output_checks.py
Exit: 0
Output:
    # ---------------------------------------------------------------- R6: inbox-commit's entries

    GOOD_BUG = "## [2026-10-02-1] [bug] It breaks\n\nWhat happens.\n\nSeverity: high\n"
    GOOD_IDEA = "## [2026-10-03-1] [idea] Keep drafts longer\n\nA reopened tab shows them.\n"


    def _register(tmp_path: Path, *entries: str) -> Path:
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        _write_register(root, *entries)
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _write_register(root: Path, *entries: str) -> None:
        text = "# Inbox\n\n" + "\n".join(entries)
        (root / ".sdlc" / "work" / "inbox.md").write_text(text, "utf-8", newline="\n")

### Call 127

Command:
    grep -n "^def artifact_gaps" -A70 scripts/sdlc.py | grep -n "writing\|stage\|dropped\|first_build\|upgraded" ; grep -n '"gap"' scripts/sdlc.py | head
Exit: 0
Output:
    7:1700-    (filled, but while the factory is writing it). `at` is `sync`, `ship` or `vet`: it decides
    8:1701-    only whether the spec and plan are owed whatever the stage. Writes nothing."""
    29:1722-    stage = (frontmatter_list(text, "stage") or [""])[0]
    43:1736-    if at == "ship" or stage in SPEC_REQUIRED_FROM:
    56:1749-    if at == "ship" or stage in PLAN_REQUIRED_FROM:
    58:1751-        writing = factory_records.first_build(path) or factory_records.upgraded_build(path)
    61:1754-        elif is_unfilled(plan) and not (stage == "build" and writing):
    2661:                problems.append({"dir": where, "kind": "gap", "detail": detail})

### Call 128

Command:
    sed -n 1745,1760p scripts/sdlc.py; sed -n 2650,2665p scripts/sdlc.py; grep -n "^def _change\|^def _repo\|^def _gaps\|^def _edit" -A14 tests/test_output_checks.py | head -70
Exit: 0
Output:
    126-
    127-
    128-REMOVALS = [
    129-    ("origin: self\n", "", "origin", "origin: missing"),
    --
    285:def _repo(tmp_path: Path, tier: int = 1) -> tuple[Path, Path]:
    286-    root = tmp_path / "repo"
    287-    root.mkdir()
    288-    _git(root, "init", "-q", "-b", "main")
    289-    folder = _change(root, tier)
    290-    _git(root, "add", "-A")
    291-    _git(root, "commit", "-q", "-m", "start")
    292-    return root, folder
    293-
    294-
    295-class _Tracker:
    296-    def __init__(self) -> None:
    297-        self.calls: list[str] = []
    298-
    299-    def sync(self, change: dict) -> dict:

### Call 129

Command:
    grep -n "^DROPPED =\|^REACHED =\|^PLAN_REQUIRED_FROM" scripts/sdlc.py; sed -n 30,60p tests/test_output_checks.py
Exit: 0
Output:
    serves: [O1]
    origin: self
    ---

    # 042 — Keep drafts

    > Stage 1: why this change is worth making.

    ## Problem

    Drafts vanish when the tab closes.

    ## Outcome

    A reopened tab shows the draft.

    ## Affected

    - **Area:** the editor
    - **Files & components:** `drafts.py`

### Call 130

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_output_checks.py")
    t = p.read_text(encoding="utf-8")
    reps = [
    ('''def test_a_plan_the_factory_is_still_writing_is_no_gap(tmp_path: Path, monkeypatch) -> None:
        folder = _change(tmp_path, 2)
        template = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
        (folder / "plan.md").write_text(template, encoding="utf-8")
        monkeypatch.setattr(sdlc.factory_records, "first_build", lambda folder: True)
        assert _gaps(folder, "vet") == []''',
    '''@pytest.mark.parametrize(
        ("stage", "first", "upgraded", "gap"),
        [("build", True, False, False), ("build", False, True, False), ("test", True, True, True)],
        ids=["first-build", "upgraded-build", "past-build"],
    )
    def test_a_plan_the_factory_is_still_writing_is_no_gap(
        tmp_path: Path, monkeypatch, stage, first, upgraded, gap
    ) -> None:
        """A plan still the template is the factory's builder writing it, in a run's first build or
        an upgraded run's round, at `stage: build` alone; past it, a gap (502 R18)."""
        folder = _change(tmp_path, 2, stage)
        template = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
        (folder / "plan.md").write_text(template, encoding="utf-8")
        monkeypatch.setattr(sdlc.factory_records, "first_build", lambda folder: first)
        monkeypatch.setattr(sdlc.factory_records, "upgraded_build", lambda folder: upgraded)
        want = [("plan", "plan.md is still the template")] if gap else []
        assert _gaps(folder, "vet") == want'''),
    ('''def test_vet_leaves_a_dropped_or_scaffold_change_alone(tmp_path) -> None:
        root, folder = _repo(tmp_path)
        template = (ROOT / "templates" / "intent.md").read_text(encoding="utf-8")
        (folder / "intent.md").write_text(template.replace("stage: plan", "stage: plan"), "utf-8")
        assert [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "gap"] == []''',
    '''def test_vet_leaves_a_dropped_or_scaffold_change_alone(tmp_path) -> None:
        """A change still the intent's scaffold, and one dropped with no `origin:`, report no gap: a
        dropped change owes only its reason (502 R18)."""
        root, folder = _repo(tmp_path)
        template = (ROOT / "templates" / "intent.md").read_text(encoding="utf-8")
        (folder / "intent.md").write_text(template, "utf-8")
        assert [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "gap"] == []
        dropped = INTENT.format(tier=1, stage="dropped").replace("origin: self\\n", "dropped_at: build\\n")
        (folder / "intent.md").write_text(dropped + "\\n## Dropped\\n\\nNo longer needed.\\n", "utf-8")
        assert [p for p in sdlc.analyze(root)["problems"] if p["dir"].endswith(folder.name)] == []
        (folder / "intent.md").write_text(dropped.replace("stage: dropped", "stage: build"), "utf-8")
        assert [p["kind"] for p in sdlc.analyze(root)["problems"]] == ["gap"], "the control"'''),
    ('''"""The output checks (428): what `sync`, `ship`, `close`, `inbox-commit` and `vet` refuse or
    report in a change's artifacts or the register, whoever wrote them, each gap naming the skill step
    that supplies it."""''',
    '''"""The output checks (428): what `sync`, `ship`, `inbox-commit` and `vet` refuse or report in a
    change's artifacts or the register, whoever wrote them, each gap naming the skill step that
    supplies it. Close's refusals of the same gaps are `tests/test_archive.py`'s."""'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:60]
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_output_checks.py 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: the control
    E       assert ['gap', 'gap'] == ['gap']
    E
    E         Left contains one more item: 'gap'
    E         Use -v to get more diff
    1 failed, 42 passed in 1.41s

### Call 131

Command:
    uv run --group dev pytest -q tests/test_output_checks.py 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    43 passed in 1.37s

### Call 132

Command:
    grep -n "origin: missing\|artifact_gaps\|def test_close_refuses.*gap\|def test_close.*intent" tests/test_archive.py | head
Exit: 0
Output:
    1119:    assert code == 1 and any("origin: missing" in r for r in out["refusals"]), out
    1171:        f"{folder.name}/intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it "
    1178:def test_close_refuses_a_held_entry_with_a_gap(tmp_path, gh, capsys) -> None:

### Call 133

Command:
    grep -n "def test_autopilot_never_runs_a_patch_round" -A22 tests/test_autopilot.py; sed -n 155,190p tests/test_patch_round.py; sed -n 228,262p tests/test_patch_round.py
Exit: 0
Output:
        prompt, target, append = planned
        assert target == factory.patch_path(folder, 1, "report") and append is False
        assert "\nD1: Page at 50? → 100\n" in prompt, prompt
        assert "R1: name the flag keep_drafts" in prompt and "- BUILT: D<n>" in prompt, prompt
        for task, role in (("patch-fix", "builder"), ("patch-review", "code"),
                           ("patch-mend", "builder")):  # fmt: skip
            told = factory._task(root, folder, {"round": None}, task, role, None)
            assert isinstance(told, str) and "patch-verdicts says 'build'" in told, told

        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        for task in factory.PATCH_TASKS:
            code, out = _run(
                capsys, factory.cmd_agent, root, "008", task,
                "code" if task.endswith(("review", "mend")) else None, None,
            )  # fmt: skip
            assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], (task, out)
        purposes = {t: factory.purpose_of(t, "builder", None, 1, None, []) for t in factory.PATCH_TASKS}
        assert purposes == {"patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework",
                            "patch-mend": "mend"}  # fmt: skip
        assert set(purposes.values()) <= set(factory.PURPOSES)

### Call 134

Command:
    sed -n 782,800p tests/test_autopilot.py
Exit: 0
Output:
        code, out = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
        for task in factory.PATCH_TASKS:
            role = "code" if task.endswith(("review", "mend")) else None
            code, out = _run(capsys, factory.cmd_agent, root, "008", task, role, None)
            assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], (task, out)
        code, out = _run(capsys, factory.cmd_patch_verdicts, root, "008", True)
        assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
        code, out = _run(capsys, factory.cmd_patch_verdicts, root, "008", False)
        assert code == 0 and out["next"] == "build", out
        assert _files(folder) == before, "nothing a refusal reached was written"

        named = {t[0] for steps in ap.AUTOPILOT_STEPS.values() for t in steps}
        tasks = {t[t.index("--task") + 1] for steps in ap.AUTOPILOT_STEPS.values() for t in steps
                 if "--task" in t}  # fmt: skip
        assert not named & {"patch", "patch-verdicts"}, named
        assert not tasks & set(factory.PATCH_TASKS), tasks
        assert all("--patch" not in t for steps in ap.AUTOPILOT_STEPS.values() for t in steps)

### Call 135

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py")
    t = p.read_text(encoding="utf-8")
    reps = [
    ('''    diff is read against) and each untracked path outside the folder. Refused, writing nothing,
        in an agent's session, under autopilot, with words that aren't a ticked `(person, patch)`
        line, without words when there is nothing to build, while a round runs, and where `start`
        offers none."""''',
    '''    diff is read against) and each untracked path outside the folder. Refused, writing nothing,
        in an agent's session, with words that aren't a ticked `(person, patch)` line, without words
        when there is nothing to build, while a round runs, and where `start` offers none. Under
        autopilot it is `test_autopilot.py::test_autopilot_never_runs_a_patch_round`'s (502 R18)."""'''),
    ('''    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "s-1")
        assert _patch(root, capsys, "R1")[0] == 1
        monkeypatch.delenv(factory.AGENT_SESSION_ENV)
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _patch(root, capsys, "R1")
        assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT]
        monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
        code, out = _patch(root, capsys, "R9")''',
    '''    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "s-1")
        code, out = _patch(root, capsys, "R1")
        assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
        monkeypatch.delenv(factory.AGENT_SESSION_ENV)
        code, out = _patch(root, capsys, "R9")'''),
    ('''def test_patch_tasks_run_only_in_turn_and_never_under_autopilot(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R11: each patch task runs only at the step `patch-verdicts` names, the builder's prompt
        naming each answer with its words, the kept lines and the direction's words, and asking for a
        `BUILT` line; each is refused under autopilot; their purposes are the existing ones."""''',
    '''def test_patch_tasks_run_only_in_turn(tmp_path, capsys) -> None:
        """R11: each patch task runs only at the step `patch-verdicts` names, the builder's prompt
        naming each answer with its words, the kept lines and the direction's words, and asking for a
        `BUILT` line; their purposes are the existing ones. That each is refused under autopilot is
        `test_autopilot.py::test_autopilot_never_runs_a_patch_round`'s (502 R18)."""'''),
    ('''
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        for task in factory.PATCH_TASKS:
            code, out = _run(
                capsys, factory.cmd_agent, root, "008", task,
                "code" if task.endswith(("review", "mend")) else None, None,
            )  # fmt: skip
            assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], (task, out)
        purposes''',
    '''    purposes'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:70]
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | grep -E "^E |passed|failed" | head -8; grep -n "_run\b\|_run(" tests/test_patch_round.py | head -3
Exit: 0
Output:
    13 passed in 7.01s
    20:    _run,
    47:    return _run(capsys, factory.cmd_start, root, "008", "build", model)
    51:    return _run(capsys, factory.cmd_patch, root, "008", words)

### Call 136

Command:
    git grep -n "test_patch_tasks_run_only_in_turn_and_never_under_autopilot\|test_status_reports_a_missing_base_and_check_doesnt" -- . ':!.sdlc/work'; sed -n 455,480p tests/test_config_resolution.py
Exit: 0
Output:
        """Status says so, since every change would refuse to start; `vet --strict` counts no
        problem for a repo that simply has no commit on `main` yet."""
        import sys

        root = _repo_on(tmp_path, "master")
        monkeypatch.chdir(root)
        monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
        capsys.readouterr()
        sdlc.main()
        assert "git.base: no base branch" in capsys.readouterr().out
        monkeypatch.setattr(sys, "argv", ["sdlc.py", "vet", "--strict"])
        assert sdlc.main() == 0
        assert "no base branch" not in capsys.readouterr().out


    def test_the_configured_base_wins_over_one_detected(tmp_path: Path, capsys):
        root = _repo_on(tmp_path, "main")
        _git(root, "branch", "trunk")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text('[git]\nbase = "trunk"\n', encoding="utf-8")

### Call 137

Command:
    sed -n 1,30p tests/test_factory_depth.py; sed -n 225,250p tests/test_factory_depth.py; sed -n 340,420p tests/test_factory_depth.py
Exit: 0
Output:
        )
        assert said in _question(_change(tmp_path, 2, "design"), capsys)
        start = {"reviewers": ["code"], "rounds": 3, "ui": {}, "max_runs": 9, "mode": "auto"}
        assert said in factory.run_clauses(start, None, [])


    def _question(root: Path, capsys) -> str | None:
        _, out = _run(capsys, factory.cmd_start, root, "008", "build")
        return out["question"]


    def test_start_words_the_build_question_without_a_spec(tmp_path, capsys) -> None:
        """The plain form, word for word as the skill held it: no gate, no sensitive list, no `[ui]`."""
        root = _change(tmp_path, 1, "plan")
        assert _question(root, capsys) == (
            f"Run the factory on {NAME}: the builder plans and builds it, with no gate configured, "
            "code, security, test and behaviour review it in up to 3 rounds, "
            + TAIL
            + " (yes / change the reviewers or rounds / no)"
        )

### Call 138

Command:
    grep -n "def test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full" -A30 tests/test_factory_depth.py
Exit: 0
Output:
    929-    """271 R11: with `[light] rounds` equal to `rounds`, or no sensitive list, neither the
    930-    question nor the preview names a docs round, which can't happen there."""
    931-    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    932-    root = _change(tmp_path / "equal", 1, "plan", config=config)
    933-    _on_base(root, "rounds = 2\n")
    934-    out = _preview(root, capsys)
    935-    assert "(or code and behaviour in up to 2 rounds when the diff touches no" in out["question"]
    936-    assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]
    937-    out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
    938-    assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]
    939-
    940-
    941-def test_readme_names_the_docs_round() -> None:
    942-    """271 R13: the *Depth follows risk* bullet says when a light run gets its docs round and
    943-    when it exhausts."""
    944-    text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
    945-    bullet = text.split("**Depth follows risk.**")[1].split("### ")[0]
    946-    assert "one docs-only round" in bullet and "the docs reviewer alone" in bullet
    947-    assert "`[light] rounds` is below `rounds`" in bullet
    948-    assert "exhausts" in bullet and "a docs round that strays" in bullet.lower()

### Call 139

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    t = p.read_text(encoding="utf-8")
    reps = [
    ('''No agent runs: an answer round's `agent` call gets a stand-in `_claude()`. Read against the code
    it loads by 339.
    """''',
    '''No agent runs: an answer round's `agent` call gets a stand-in `_claude()`. Read against the code
    it loads by 339, and again by 502.
    """'''),
    ('''    models = {factory.model_for(r, cfg, 1, "light") for r in factory.SCALED}''',
    '''    models = {
            factory.model_for(r, cfg, tier, level)
            for r in factory.SCALED
            for tier in (1, 2)
            for level in ("light", "full")
        }'''),
    ('''    assert cfg["reviewers"] == ["behaviour"] and warnings == []
        assert factory.max_runs(factory.load_config(tmp_path / "none")[0]) == 29
    ''',
    '''    assert cfg["reviewers"] == ["behaviour"] and warnings == []
    '''),
    ('''def test_build_question_names_the_precheck(tmp_path, capsys) -> None:
        """308 R9: the build's yes names the `precheck` step its run takes, in the run clauses
        `build_question()` and `seed_question()` share."""
        said = (
            "its acceptance checks run before stage: test when every command is on the read-only list"
        )
        assert said in _question(_change(tmp_path, 2, "design"), capsys)
        start = {"reviewers": ["code"], "rounds": 3, "ui": {}, "max_runs": 9, "mode": "auto"}
        assert said in factory.run_clauses(start, None, [])


    ''', ''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:70]
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    74 passed in 15.73s

### Call 140

Command:
    sed -n 560,610p tests/test_factory_seed.py; sed -n 1195,1250p tests/test_factory_seed.py; sed -n 2245,2275p tests/test_factory_seed.py
Exit: 0
Output:
        `factory.py`, only the seed and spec code uses the names that hold them."""
        import ast

        prompts = FACTORY_PY.parent.parent / "prompts"
        files = [p for p in prompts.glob("*.md") if p.name != "spec.md"]
        files += list((ROOT / "scripts").rglob("*.py"))
        files += [p for p in FACTORY_PY.parent.glob("*.py") if p != FACTORY_PY]
        assert FACTORY_PY.parent / "landing.py" in files and FACTORY_PY.parent / "autopilot.py" in files
        assert ROOT / "scripts" / "board.py" in files
        named = [p.name for p in files if NOTES_RE.search(p.read_text(encoding="utf-8"))]
        assert named == []
        helpers = {"CHANGE_NOTES", "SEED_NOTES", "_notes", "notes_part", "notes_refusal"}
        tree = ast.parse(FACTORY_PY.read_text(encoding="utf-8"))
        users = {
            node.name
            for node in tree.body
            if isinstance(node, ast.FunctionDef)
            and any(isinstance(n, ast.Name) and n.id in helpers for n in ast.walk(node))
        }
        assert users and users <= NOTES_CODE, users - NOTES_CODE

### Call 141

Command:
    grep -n "^def seed_question" -A45 plugins/factory/scripts/factory.py | grep -n "yes /\|return\|answers" ; grep -n "NOTES_RE =" -A3 tests/test_factory_seed.py
Exit: 0
Output:
    34:13172-    answers = (
    35:13173-        "yes / edit the intent / revise a requirement / change the tier"
    37:13175-        else "yes / edit the intent / change the tier / no"
    39:13177-    return f"{question} ({answers})"
    46:13184-        return []
    2240:NOTES_RE = re.compile(
    2241-    r"CHANGE_NOTES|SEED_NOTES|reports/notes|notes_part|notes_refusal|(?i:design notes)"
    2242-)
    2243-# The code that may name the notes (486 R12): the seed and spec code, and its three helpers.

### Call 142

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text(encoding="utf-8")
    reps = [
    ('''@pytest.mark.portable
    @pytest.mark.parametrize("tier", [1, 2])
    def test_seed_question_offers_two_to_four_answers(tier) -> None:
        """A group with a setup command, the longest form, still offers two to four answers."""
        start = {**_start(tier), "ids": [IDEA, FILED, BUG]}
        q = factory.seed_question(start, "./check.sh", [], "serving no outcome", "self", "local",
                                  setup="make deps")  # fmt: skip
        answers = q.rsplit(" (", 1)[1].rstrip(")").split(" / ")
        assert 2 <= len(answers) <= 4 and answers[0] == "yes", answers


    ''', ''),
    ('''    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0, out
        name = out["change"]
        number = name.split("-")[0]
        tree, change = _change_of(root, name)
        for step in (''',
    '''    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0, out
        name = out["change"]
        number = name.split("-")[0]
        tree, change = _change_of(root, name)
        opened = factory.frontmatter((change / "intent.md").read_text(encoding="utf-8"))
        assert opened["depends_on"] == "[007]", "open-seed writes the hold's line itself (502 R18)"
        for step in ('''),
    ('''    assert factory.holding.held(change) == ["007"]
        assert not (change / "runs" / "builder.sessions").exists()
    ''',
    '''    assert factory.holding.held(change) == ["007"]
    '''),
    ('''    """486 R12: no prompt file but the spec's, no core script (the board, the factory records and
        the trackers included), and neither `landing.py` nor `autopilot.py` names the notes; in
        `factory.py`, only the seed and spec code uses the names that hold them."""
        import ast

        prompts = FACTORY_PY.parent.parent / "prompts"
        files = [p for p in prompts.glob("*.md") if p.name != "spec.md"]''',
    '''    """486 R12: no prompt file but the spec's, no agent's definition but the spec-writer's (502
        R18), no core script (the board, the factory records and the trackers included), and neither
        `landing.py` nor `autopilot.py` names the notes; in `factory.py`, only the seed and spec code
        uses the names that hold them."""
        import ast

        prompts = FACTORY_PY.parent.parent / "prompts"
        agents = FACTORY_PY.parent.parent / "agents"
        files = [p for p in prompts.glob("*.md") if p.name != "spec.md"]
        files += [p for p in agents.glob("*.md") if p.name != "spec-writer.md"]
        assert agents / "builder.md" in files'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a[:70]
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "notes or held_seed_opens or seed_question" 2>&1 | grep -E "^E |passed|failed|skipped" | head -8
Exit: 0
Output:
    22 passed, 68 deselected in 18.86s

### Call 143

Command:
    grep -n "^def seed_preview" -A25 plugins/factory/scripts/factory.py | grep -n "build_preview\|def \|sensitive"; grep -n "^def build_preview" -A3 plugins/factory/scripts/factory.py; grep -n "seed_preview(" plugins/factory/scripts/*.py
Exit: 0
Output:
    1:13189:def seed_preview(
    9:13197-    then `build_preview()`'s run, cut to `PREVIEW_LINES`; the skill shows all of it above, the
    2317:def build_preview(
    2318-    start: dict, check: str | None, spec: str | None = None, sensitive: list[str] = (),
    2319-    waits: list[dict] | None = None, note: str | None = None,
    2320-) -> str:  # fmt: skip
    plugins/factory/scripts/factory.py:13189:def seed_preview(
    plugins/factory/scripts/factory.py:13309:    preview the script words (`seed_question()`, `seed_preview()`), for the group `entry.md` holds
    plugins/factory/scripts/factory.py:13416:    out["preview"] = seed_preview(

### Call 144

Command:
    sed -n 13189,13230p plugins/factory/scripts/factory.py; sed -n 13400,13425p plugins/factory/scripts/factory.py
Exit: 0
Output:
        )  # fmt: skip
        out["waits_on"] = waits
        out["warnings"] += warned
        if out["waits_on"]:
            run = run_digest(_run_fields(main, tier, folder, fable), check, _sensitive(main, base),
                             _base_command(main, base, "round_check"))  # fmt: skip
            out["question"], out["hold"] = holding.held_question(
                out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True,
                spec_on_release=hold_only, run=run,
            )  # fmt: skip
        out["preview"] = seed_preview(
            text, spec, out, check, setup=setup, waits=waits or None, notes=out["notes"]
        )
        if out["fable"]:
            out["fable"]["preview"] = out["preview"]
        shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,
                 "ids": ids, "setup": setup, "hold_only": hold_only,
                 "notes": _sha(notes) if notes.is_file() else None}  # fmt: skip
        (folder / SEED_SHOWN).write_text(json.dumps(shown) + "\n", encoding="utf-8", newline="\n")
        return emit(out)

### Call 145

Command:
    sed -n 120,140p tests/train_driver.py; sed -n 180,195p tests/train_driver.py; grep -n "retried" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
                    again = reask or mend
                    if again is not None:
                        again(folder, n, role)
                    else:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                    with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n} reask\n")
            elif nxt == "close":
                code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
    132:# fault of the change's, so a train step that meets it is run again (`_run_retried()`), and a
    3461:                failed_in_rebase=factory._rebasing(root), retried=None)  # fmt: skip
    3475:    if not mine.get("failed") and mine.get("fault_cause") != "refusal" and not mine.get("retried"):
    3477:    mine.update(failed=None, failed_print=None, failed_in_rebase=None, retried=None)
    3635:    train-resolve`, then `resolve --continue`, the agent skipped when `replayed` or `retried`),
    3920:            # A refusal whose worktree changed since is retried at its step (400 R8): the step's
    3927:            mine.update(failed=None, failed_print=None, retried=bool(mine.get("failed_in_rebase")),
    3950:            # `retried`: a refused `--continue` whose cause was removed in this same rebase, whose
    3954:                        retried=bool(mine.get("retried")))  # fmt: skip
    4645:                failed=None, failed_print=None, failed_in_rebase=None, retried=None,

### Call 146

Command:
    grep -rn "reask=" tests/*.py | grep -v "^tests/train_driver.py" | head; grep -n "reask" tests/train_driver.py
Exit: 0
Output:
    tests/test_prompts.py:335:    state = _reviewed(1, next="stop", way="reask", reask=[role], problems=problems)
    24:     "arbitrate", "mend", "reask", "close", "stop", "done"}
    74:    reask=None,
    86:    `runs/mended` as `agent --task land-mend` records it; `reask(folder, n, role)` the reply a
    88:    `agent --task land-reask` records it (264); `checks(folder, n)` the approver's
    183:        elif nxt == "reask":
    185:            for role in out["verdict"]["reask"]:
    186:                again = reask or mend
    193:                    f.write(f"{role} land-{n} reask\n")

### Call 147

Command:
    sed -n 66,95p tests/train_driver.py
Exit: 0
Output:
        strict: bool = False,
        limit: int = 80,
        until=None,
    ) -> list[dict]:
        """Run the train as the land skill did, step by step, in process. With `begin`, first begin
        one over those worktrees' changes `by` auto or person, unless one is under way.
        `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed`;
        `review(folder, n, role)` a verdict (PASS by default); `arbitrate(folder, verdict)` the
        arbiter's answer (every change dropped by default);
        `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
        `runs/mended` as `agent --task land-mend` records it; `reask(folder, n, role)` the reply a
        fresh session gives when the person chose to ask it afresh (`mend`'s by default), recorded as
        `agent --task land-reask` records it (264); `checks(folder, n)` the approver's
        judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
        HARMLESS` by default). A `commit` runs what the reading says
        comes `before` it (`accept`, `cases`); an `eject` runs `--eject` whatever its cause. With
        `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
        failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
        every reading, an `eject`'s with what `--eject` printed as `did`."""
        if begin is not None and factory.read_train(root) is None:

### Call 148

Command:
    sed -n 3630,3640p plugins/factory/scripts/landing.py; grep -n '"retried"\|retried' plugins/factory/scripts/landing.py | sed -n 1,30p | grep -n "out\[\|reading\|\"retried\":" 
Exit: 0
Output:
        changes in `ready`'s order, refused while one is under way (R19), with the person's own
        impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3). The plain
        reading names the step the skill takes next and the change it is for, writing the state file
        alone: `commit` (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve
        <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
        train-resolve`, then `resolve --continue`, the agent skipped when `replayed` or `retried`),
        `gate` (`gate <NNN> --land`, at the tip or a bisected prefix), `eject` (`train --eject <NNN>`,
        with its `reason` and `cause`: `gate`, `review` or `refusal`, a refusal read again at its step
        once its worktree's print has changed, 400 R8), `accept`, `review`, `arbitrate` and
        `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `stop`
        (`train --stop`, with its `reason`) or `done`.
    11:4913:    if nxt == "resolve" and (reading.get("replayed") or reading.get("retried")):

### Call 149

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "resolve or retried or replay or conflict" 2>&1 | tail -3
Exit: 0
Output:
    .........................                                                [100%]
    25 passed in 71.65s (0:01:11)

### Call 150

Command:
    ! git grep -n "test_check_sh_takes_the_share\|test_retro_commit_never_opens_the_memo\|test_seed_question_offers_two_to_four_answers\|test_build_question_names_the_precheck\|test_the_full_depth_counts_docs_in_every_round\|test_patch_tasks_run_only_in_turn_and_never_under_autopilot\|test_status_reports_a_missing_base_and_check_doesnt" -- . ':!.sdlc/work'
Exit: 0
Output:
    (Bash completed with no output)

### Call 151

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    373 |     dropped = INTENT.format(tier=1, stage="dropped").replace("origin: self\n", "dropped_at: build\n")
        |                                                                                                     ^
    374 |     (folder / "intent.md").write_text(dropped + "\n## Dropped\n\nNo longer needed.\n", "utf-8")
    375 |     assert [p for p in sdlc.analyze(root)["problems"] if p["dir"].endswith(folder.name)] == []
        |

    SIM102 Use a single `if` statement instead of nested `if` statements
        --> tests/test_retro.py:7930:9
         |
    7929 |       def run(args, *a, **k):
    7930 | /         if isinstance(args, list) and args[:3] == ["git", "-C", str(root)] and len(args) > 3:
    7931 | |             if args[3] in ("add", "commit"):
         | |____________________________________________^
    7932 |                   writes.append((args[3], sdlc._GIT_MEMO is not None))
    7933 |           return real_run(args, *a, **k)
         |
    help: Combine `if` statements using `and`

    Found 6 errors.
    [*] 2 fixable with `--fix` (1 unsafe fix available with `--fix --unsafe-fixes`).

### Call 152

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def rep(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, a[:60]); t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    rep("tests/test_factory_docs.py", [("from factory_helpers import (\n    FULL,\n", "from factory_helpers import (\n")])
    rep("tests/test_gate_queue.py", [("from test_board import MACHINE, MEM, QUEUED,", "from test_board import MACHINE, QUEUED,")])
    rep("tests/test_nits.py", [("import inspect\n", ""), ("import importlib.util\n", "import contextlib\nimport importlib.util\n"),
     ("    try:\n        sdlc.analyze(root)\n    except AssertionError:\n        pass\n", "    with contextlib.suppress(AssertionError):\n        sdlc.analyze(root)\n")])
    rep("tests/test_output_checks.py", [('    dropped = INTENT.format(tier=1, stage="dropped").replace("origin: self\\n", "dropped_at: build\\n")\n',
     '    dropped = INTENT.format(tier=1, stage="dropped")\n    dropped = dropped.replace("origin: self\\n", "dropped_at: build\\n")\n')])
    rep("tests/test_retro.py", [('''        if isinstance(args, list) and args[:3] == ["git", "-C", str(root)] and len(args) > 3:
                if args[3] in ("add", "commit"):
                    writes.append((args[3], sdlc._GIT_MEMO is not None))''',
    '''        if isinstance(args, list) and args[:3] == ["git", "-C", str(root)] and len(args) > 3:  # noqa: SIM102
                if args[3] in ("add", "commit"):
                    writes.append((args[3], sdlc._GIT_MEMO is not None))''')])
    EOF
    echo done
Exit: 0
Output:
    done

### Call 153

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    432 files already formatted

### Call 154

Command:
    git status --short
Exit: 0
Output:
     M tests/test_config_resolution.py
     M tests/test_evidence_record.py
     M tests/test_factory_depth.py
     M tests/test_factory_docs.py
     M tests/test_factory_edits.py
     M tests/test_factory_gate.py
     M tests/test_factory_seed.py
     M tests/test_gate_queue.py
     M tests/test_git_template.py
     M tests/test_hand_gate.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_nits.py
     M tests/test_output_checks.py
     M tests/test_patch_round.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_round_gate.py
     M tests/train_driver.py
    ?? .sdlc/work/502-tests-that-can-fail/

### Call 155

Command:
    awk 'NR<=4913 && /^def /{f=$0} NR==4913{print f}' plugins/factory/scripts/landing.py
Exit: 0
Output:
    def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:

### Call 156

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    for path, a, b in [
     (".sdlc/work/502-tests-that-can-fail/notes.md", "(`landing.py`'s `_run_one()` reading\n  at its `resolve` step)", "(`landing.py`'s `_run_plan()` at its\n  `resolve` step)"),
     ("tests/train_driver.py", "skips the resolver for both (`landing.py`'s `cmd_train()`, 502 R18).", "skips the resolver for both (`landing.py`'s `_run_plan()`, 502 R18)."),
    ]:
        p = Path(path); t = p.read_text(encoding="utf-8"); assert t.count(a) == 1, a; p.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 157

Command:
    uv run --group dev pytest -q -n 1 tests/test_round_gate.py tests/test_nits.py tests/test_prompts.py tests/test_git_template.py tests/test_hand_gate.py tests/test_gate_queue.py tests/test_evidence_record.py tests/test_factory_docs.py tests/test_factory_edits.py tests/test_output_checks.py tests/test_patch_round.py tests/test_config_resolution.py tests/test_factory_depth.py tests/test_machine.py tests/test_board.py tests/test_factory_gate.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 93%]
    ........................................................................ [ 96%]
    .........................................................                [100%]
    1789 passed, 68 skipped in 490.85s (0:08:10)

### Call 158

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 502 2>&1 | grep -E "passed|failed|error|Error|FAILED|✔|would reformat" | head -20
Exit: 0
Output:
    All checks passed!
    7467 passed, 69 skipped in 428.76s (0:07:08)

### Call 159

Command:
    notes=.sdlc/work/502-tests-that-can-fail/notes.md && for f in tests/test_factory_docs.py tests/test_factory_edits.py tests/test_indicators.py tests/test_output_checks.py tests/test_patch_round.py tests/train_driver.py tests/test_config_resolution.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_suite_shape.py; do grep -Eq "^- \`$f\`: (merged|rewritten|moved|deleted|kept)\." "$notes" || { echo "no disposition: $f"; exit 1; }; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 160

Command:
    grep -q '^### A test that can fail$' docs/CONTRIBUTING.md && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'It asserts on its own stand-in.' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'Its expected value comes from the code under test.' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "Its assertion can't fail." && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'It reads source text where the claim is behaviour.' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "Its fake's output is exactly what it asserts" && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'Its name claims X, but nothing in it would notice X breaking.'
Exit: 0
Output:
    (Bash completed with no output)

### Call 161

Command:
    notes=.sdlc/work/502-tests-that-can-fail/notes.md && for t in test_a_call_kept_whole_names_why test_this_machine_reads_without_an_error test_check_sh_takes_the_share test_a_hook_written_into_a_new_repo_runs test_a_board_that_wont_reload_says_so_on_the_page test_the_column_rule_is_sdlcs_alone test_the_hand_gate_admits_by_fixed_weight_alone test_gate_refuses_and_writes_nothing test_the_board_counts_holds_by_admission test_a_round_attempt_records_its_tree_and_changed_paths test_both_take_holds_write_a_pid_token test_ship_args_and_the_fix_share_one_untracked_list; do grep -q "| \`$t\`" "$notes" || { echo "no row: $t"; exit 1; }; done && grep -Eq '^Tests before: [0-9]+ tests .* in [0-9.]+s' "$notes" && grep -Eq '^Tests after: [0-9]+ tests .* in [0-9.]+s' "$notes"
Exit: 0
Output:
    (Bash completed with no output)

### Call 162

Command:
    uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -B2 -A6 "502" | head -30
Exit: 75
Output:
    502-tests-that-can-fail: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 163

Command:
    uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -B2 -A6 "502" | head -30
Exit: 0
Output:
    (Bash completed with no output)

### Call 164

Command:
    git grep -n "five steps\|every step ran" -- docs README.md AGENTS.md check.sh
Exit: 0
Output:
    check.sh:3:# so a green finish means every step ran and passed.
    docs/CONTRIBUTING.md:145:stand-ins for `uv` and `claude` that log each step: a plain run takes all five steps in order, and
    docs/REFERENCE.md:608:**Taking a release** is five steps, which `sdlc.py update` prints for this repo and

### Call 165

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 502
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/502-tests-that-can-fail/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 166

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/502-tests-that-can-fail/notes.md")
    t = p.read_text(encoding="utf-8")
    start = t.index("Tests after:")
    end = t.index("other gates ran beside both.") + len("other gates ran beside both.")
    new = """Tests after: 7536 tests (7467 passed, 69 skipped) in 453.42s, the same command on the same
    machine after the last edit (an earlier run after the last code edit read 428.76s). Nine tests
    more: R13's eight runs of `check.sh` and R4's, R9's, R14's and R16's new tests, and the two new
    cases of `test_output_checks.py`'s plan test, fourteen, less the five the change deleted (R3's,
    and three in the drifted files, one of them two cases). The time is a reading of a shared
    machine, not a figure this change moved: other gates ran beside both."""
    p.write_text(t[:start] + new + t[end:], encoding="utf-8", newline="\n")
    EOF
    sed -n 40,49p .sdlc/work/502-tests-that-can-fail/notes.md
Exit: 0
Output:
    Tests before: 7527 tests (7458 passed, 69 skipped) in 539.45s, one run of `factory.py check 502`
    on a gate's share of this machine, before the first edit.
    Tests after: 7536 tests (7467 passed, 69 skipped) in 453.42s, the same command on the same
    machine after the last edit (an earlier run after the last code edit read 428.76s). Nine tests
    more: R13's eight runs of `check.sh` and R4's, R9's, R14's and R16's new tests, and the two new
    cases of `test_output_checks.py`'s plan test, fourteen, less the five the change deleted (R3's,
    and three in the drifted files, one of them two cases). The time is a reading of a shared
    machine, not a figure this change moved: other gates ran beside both.

### Call 167

Command:
    notes=.sdlc/work/502-tests-that-can-fail/notes.md && for t in test_a_call_kept_whole_names_why test_this_machine_reads_without_an_error test_check_sh_takes_the_share test_a_hook_written_into_a_new_repo_runs test_a_board_that_wont_reload_says_so_on_the_page test_the_column_rule_is_sdlcs_alone test_the_hand_gate_admits_by_fixed_weight_alone test_gate_refuses_and_writes_nothing test_the_board_counts_holds_by_admission test_a_round_attempt_records_its_tree_and_changed_paths test_both_take_holds_write_a_pid_token test_ship_args_and_the_fix_share_one_untracked_list; do grep -q "| \`$t\`" "$notes" || { echo "no row: $t"; exit 1; }; done && grep -Eq '^Tests before: [0-9]+ tests .* in [0-9.]+s' "$notes" && grep -Eq '^Tests after: [0-9]+ tests .* in [0-9.]+s' "$notes"
Exit: 0
Output:
    (Bash completed with no output)

