# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6ddf0287-92a1-4ac3-8205-fd19601cf1b4
Task: build

### Call 1

Command:
    ls .sdlc/work/481-ansi-c-split-and-gate-jobs-param && cat .sdlc/work/481-ansi-c-split-and-gate-jobs-param/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      Splitting on `\n` alone keeps the record's text exactly what the session ran.

    ## Approach

    In `evidence.py`, teach the quote scanning `_split()` and `_still_open()` share that `$'` opens an
    ANSI-C quote, in which `\` escapes the next character and `'` alone closes it. Reuse what
    `_command_words()` already knows (477) rather than a second rule. Then write and read a recorded
    call's lines with `text.split("\n")` rather than `splitlines()` (`_indented()`, and the parser
    that strips `EVIDENCE_INDENT`), so a U+2028 or `\x1c` stays inside its line. Add tests for
    `$'it\'s'` splitting, `_still_open()` on it, and a recorded `$'\u2028'` call that a citation
    matches, each failing first. Show that an existing record fixture reads unchanged.

    Separately, drop `gate_jobs` from the six slot functions and the `machine` dict, in `factory.py`
    and in `factory_records.py`'s copies together, with every caller (`sdlc.py`'s hand gate
    included). Rewrite or remove the tests that pass a turn count, keeping what they prove for the
    one-turn pool. `tests/test_modules.py`'s pins and the full gate show nothing else moved.
    ?? .sdlc/work/481-ansi-c-split-and-gate-jobs-param/
    393a2b25 Close 479-findings-never-hold-a-change
    cb91beb3 An informational finding never holds a change in Needs you; the landing lists it and its yes records it as seen
    403cb2a7 Close 475-retire-gate-jobs

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py && grep -n "def \|splitlines\|EVIDENCE_INDENT" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    1056:def _expected_run(
    1090:def _flipped(exit: int, flip: bool) -> str | None:
    1135:def _refused(call: dict) -> bool:
    1150:def _hook_refused(call: dict) -> bool:
    1163:def _reads_a_file(command: str) -> bool:
    1178:def _refused_why(refusals: list[dict], key: str, rest: str | None, name: str) -> str | None:
    1191:def _ran_in(calls: list[dict], key: str, own: str, name: str) -> bool:
    1209:def _unsplit_run(calls: list[dict], key: str, name: str) -> tuple[dict, str] | None:
    1227:def _copied(text: str, calls: list[dict], cited: list[str], own: str, name: str) -> bool:
    1241:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    1282:    printed = {_command_key(line) for call in recorded for line in call["output"].splitlines()}
    1288:    def lookup(key: str) -> tuple:
    1371:def write_evidence_record(
    1395:    k = sum(1 for line in before.splitlines() if line.startswith("## Run ")) + 1
    1417:def _result_text(content: object) -> str:
    1430:def session_calls(stdout: str) -> list[dict] | None:
    1442:    for line in stdout.splitlines():
    1484:def _not_executed(events: list[dict]) -> set[str]:
    1503:def _read_result(call: dict, block: dict) -> None:
    1520:        echoed = [m.group(1) for m in map(EXIT_RE.match, text.splitlines()) if m]

### Call 3

Command:
    sed -n 180,450p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        """Each `## Run` of an evidence record, oldest first, as `{"run", "session", "task",
        "replaced"}`, a run with no call included: its header read back (337 R6), `replaced` None
        when it has no `Replaced:` line."""
        runs: list[dict] = []
        header = False
        for line in text.splitlines():
            if line.startswith("## Run "):
                runs.append({"run": len(runs) + 1, "session": None, "task": None, "replaced": None})
                header = True
            elif line.startswith("### Call "):
                header = False
            elif header and (m := RUN_FIELD_RE.match(line)):
                runs[-1][m.group(1).lower()] = m.group(2).strip()
        return runs


    def citations_digest(cited: list[str]) -> str:
        """The digest a reply's citations are known by (337 R6): the first 16 hex characters of a
        sha256 over its distinct `_command_key()`s, sorted and newline-joined, so order, repeats and
        runs of whitespace aside, the same citations give the same digest."""

### Call 4

Command:
    sed -n 450,600p plugins/factory/scripts/evidence.py && sed -n 745,970p plugins/factory/scripts/evidence.py
Exit: 0
Output:
                    return whole, UNSPLIT_BACKGROUND
            elif ch in ";\n":
                if ch == "\n":
                    command = _blank_lines_dropped(command, i)
                    n = len(command)
                cut(i, ";", 1)
            i += 1
        if quote:
            return whole, UNSPLIT_QUOTE
        if pending:
            return whole, UNSPLIT_HEREDOC
        parts.append((sep, command[start:].strip()))
        if parts[-1][1] == "" and parts[-1][0] == ";":
            parts.pop()
        if not parts or any(not text for _, text in parts):
            return whole, UNSPLIT_EMPTY
        return parts, None


    def _pipefail(parts: list[tuple[str, str]], before: int) -> bool:

### Call 5

Command:
    grep -rn "read_evidence_record\|record_runs\|evidence_run_text\|_indented" plugins scripts --include=*.py | grep -v "def " && sed -n 1371,1416p plugins/factory/scripts/evidence.py
Exit: 75
Output:
    481-ansi-c-split-and-gate-jobs-param: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 6

Command:
    grep -rn "read_evidence_record\|record_runs\|evidence_run_text\|_indented" plugins scripts --include=*.py | grep -v "def " && sed -n 1371,1416p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        k = sum(1 for line in before.splitlines() if line.startswith("## Run ")) + 1
        shapes = factory.evidence_redact(root)
        told = evidence_run_text(k, session, task, redacted_calls(calls, shapes), replaced)
        run = factory._placeholders(factory._own_folder(told, folder.name), root)
        text = before + run
        factory._vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    # The shell tools a session may be given (330): `Bash`, or `PowerShell` where it is the primary
    # shell on Windows. Each call of either is read by the same rules, and a record never says which.
    SHELL_TOOLS = ("Bash", "PowerShell")
    # A shell call's failure as Claude Code's stream gives it: its result's first line, when the
    # result is an error (`tests/fixtures/stream-bash-calls.jsonl`, `eval-trace-no-git.jsonl`).
    EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
    # The habit of echoing a command's exit (`; echo "exit: $?"`, either quote, any spacing), which
    # makes the whole call exit 0: such a call's exit is the last `exit:` line it printed (244 R3).
    ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")

### Call 7

Command:
    sed -n 1227,1290p plugins/factory/scripts/evidence.py && grep -n "def vouched\|def _vouch\|def _digest\|def file_digest" -A15 plugins/factory/scripts/factory.py | grep -n "read_\|open(\|def " 
Exit: 0
Output:
        if cited is None:
            return [f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                    "`$ <command>`"]  # fmt: skip
        cited = [_redacted(command, shapes) for command in cited]
        printed = {_command_key(line) for call in recorded for line in call["output"].splitlines()}
        last = {_command_key(call["command"]): call for call in calls}
        own = _own_checkout(root)
        problems, citing, cited_home = [], 0, {own, BARE_CLONE}
        copied = _copied(record_text, calls, cited, own, folder.name)

        def lookup(key: str) -> tuple:
            """Citation `key`'s run, `(key, rest, call, part, flip, why)`: as `_expected_run()` finds
            it, else as the rest of a `cd` home, `why` the latest refusal's when only refused calls
    1:5445:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    7:5451-def _append_ledger(root: Path, line: str) -> None:
    13:5457-    fd = os.open(where / RECORDS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    18:5474:def vouched(root: Path, folder: Path, path: Path) -> bool:
    23:5479-        text = path.read_text(encoding="utf-8")
    29:5485:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    37:5493-        lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()

### Call 8

Command:
    grep -rn "gate_jobs\|gate_turns\|HAND_TWO" --include=*.py --include=*.md --include=*.toml . | grep -v "^./.sdlc/work/\|^./.sdlc/reports\|CHANGELOG" 
Exit: 0
Output:
    .sdlc/work/481-ansi-c-split-and-gate-jobs-param/intent.md:83:  `tests/test_hand_gate.py`, `tests/test_gate_queue.py` and the others that pass `gate_jobs`.
    .sdlc/work/481-ansi-c-split-and-gate-jobs-param/intent.md:115:Separately, drop `gate_jobs` from the six slot functions and the `machine` dict, in `factory.py`
    scripts/factory_records.py:2669:def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
    scripts/factory_records.py:2672:        weight = max(1, (slots * GATE_SHARE[0] // GATE_SHARE[1]) // max(1, gate_jobs))
    scripts/factory_records.py:2682:def gate_turns(slots: int, gate_jobs: int) -> range:
    scripts/factory_records.py:2683:    """`factory.py`'s `gate_turns()`: the slots one of which every gate on its fixed weight
    scripts/factory_records.py:2685:    return range(0, min(slots, max(1, gate_jobs)))
    scripts/factory_records.py:2688:def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
    scripts/factory_records.py:2691:        return range(step_weight("gate", slots, gate_jobs) - 1, slots)
    scripts/factory_records.py:2696:    kind: str, weight: int, left: set[int], slots: int, gate_jobs: int, *, turn: bool = True
    scripts/factory_records.py:2701:        return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
    scripts/factory_records.py:2702:    turns = gate_turns(slots, gate_jobs)
    scripts/factory_records.py:2714:    queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    scripts/factory_records.py:2722:        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
    scripts/factory_records.py:2729:            left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
    scripts/sdlc.py:4126:    cores; `gate_jobs`, the gates' turns, which no config sets (475), so 1; and `gate_weight`. A
    scripts/sdlc.py:4140:    return {"slots": slots, "gate_jobs": 1, "gate_weight": weight}
    scripts/sdlc.py:4625:    plan = factory_records.take_plan(queue, mine, set(free), machine["slots"], machine["gate_jobs"])
    scripts/sdlc.py:4681:            mine = factory_records.slot_pick("gate", need, set(free), slots, machine["gate_jobs"])
    scripts/sdlc.py:12555:    "gate_jobs": {"now": "[machine] slots", "until": "1.16.0", "default": 1},

### Call 9

Command:
    sed -n 1270,1305p plugins/factory/scripts/factory.py && sed -n 6290,6300p plugins/factory/scripts/factory.py && sed -n 6460,6535p plugins/factory/scripts/factory.py && sed -n 7110,7210p plugins/factory/scripts/factory.py
Exit: 0
Output:
        With no measure or no reading as it enters it admits by the fixed weight exactly as before,
        and a reading that fails mid-wait falls back to it for good (R5, R8). Its hold and its use
        row say `admitted`; its share stays the fixed weight's (R10). A gate the cores check governs
        (admitted by fit, `held` 0) takes no turn, its ticket saying `turn: false`, until a fallback
        to the fixed weight, which takes one again (370 R1, R5)."""
        where = _slot_dir(root)
        limit = SLOT_WAIT if wait is None else wait
        slots, jobs = machine["slots"], machine["gate_jobs"]
        weight = step_weight(kind, slots, jobs)
        need = max(0, weight - held)
        used = {
            "step": step or ("agent" if kind == "ui-agent" else kind),
            "kind": "agent" if kind == "ui-agent" else kind, "level": level,
            "share": machine_share(weight, slots), "weight": need, "nested": held, "pool": slots,
            "admitted": "weight",
        }  # fmt: skip
        # Its mode, decided once as it enters (366 R5): `fit` only with a measure for its step and
        # level and a CPU reading now; else `weight`, today's, with no CPU read past this one.
        # `seen`, the last CPU reading it took, is kept with each memory reading (449), never read
        # for it: a step admitted by weight reads none, and keeps none.

### Call 10

Command:
    grep -n "\bjobs\b\|machine_of(" plugins/factory/scripts/factory.py | head -50; grep -n "machine_of\|gate_jobs\|\bjobs\b" scripts/sdlc.py | head; sed -n 4115,4142p scripts/sdlc.py; sed -n 2660,2735p scripts/factory_records.py
Exit: 0
Output:
        """`factory.py`'s `take_plan()`: the slots ticket `mine` takes now, or None while it waits;
        a fit gate ahead waiting for cores keeps a free turn from those behind it, but from no check
        inside an agent's session (`strict`), which no ticket waiting for cores holds back."""
        left = set(free)
        for ticket in queue:
            turn = ticket.get("turn", True)
            avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
            if ticket["token"] == mine:
                return avail if len(avail) >= ticket["weight"] else None
            if strict and (len(avail) < ticket["weight"] or ticket.get("cause") == "cpu"):
                continue
            left -= set(avail)
            if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
                left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
        return None


    def read_urgent(text: str) -> set[str]:
        """`factory.py`'s `read_urgent()`: the changes marked urgent; none when it won't read."""
        try:

### Call 11

Command:
    grep -rn "step_weight(\|gate_turns(\|slot_range(\|slot_pick(\|take_plan(\|_use_text(\|_take_place(\|machine_of(\|\"gate_jobs\"\|jobs" tests/*.py | grep -v "test_setup_lifecycle" | wc -l; grep -rln "step_weight(\|gate_turns(\|slot_range(\|slot_pick(\|take_plan(\|_use_text(\|_take_place(\|machine_of(\|gate_jobs" tests/
Exit: 0
Output:
         205
    tests/test_factory_park.py
    tests/test_unrun.py
    tests/test_factory_ui.py
    tests/test_board.py
    tests/test_gate_queue.py
    tests/test_setup_lifecycle.py
    tests/test_factory_gate.py
    tests/test_hand_gate.py
    tests/test_machine.py
    tests/test_modules.py
    tests/test_factory_loop.py

### Call 12

Command:
    grep -rln "_ansi_c\|477" tests/ ; grep -n "477\|^def \|^from\|^import\|^[A-Z_]* = " tests/test_evidence_record.py | head -80
Exit: 0
Output:
    860:def test_a_call_splits_into_its_parts() -> None:
    881:def test_a_comment_ends_at_its_newline() -> None:
    908:def test_a_command_after_a_comment_line_counts_as_run(tmp_path) -> None:
    925:def test_a_blank_line_ends_a_part() -> None:
    943:def test_a_command_after_a_blank_line_counts_as_run(tmp_path) -> None:
    954:def test_a_call_splits_around_a_heredoc() -> None:
    995:def test_a_cited_heredoc_and_the_line_after_it_count_as_run(tmp_path, monkeypatch) -> None:
    1047:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    1052:def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    1078:def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    1114:def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:
    1128:ABSENT = 'git grep -n "old-name" -- docs'
    1131:def test_a_negated_citation_expects_a_non_zero_exit(tmp_path) -> None:
    1163:def test_a_negated_citation_of_a_part(tmp_path) -> None:
    1182:def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
    1199:PROBE = "python3 -I -c \"\nimport json\nprint(json.dumps({1: 2}))\nprint('done')\n\""
    1202:def test_a_multi_line_citation_reads_as_it_ran(tmp_path) -> None:
    1237:def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
    1258:def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
    1287:def test_a_placeholder_citation_matches_its_checkouts_run(tmp_path) -> None:

### Call 13

Command:
    grep -n "ansi\|\$'" tests/test_evidence_record.py | head -30; sed -n 277,330p tests/test_evidence_record.py; sed -n 660,700p tests/test_evidence_record.py
Exit: 0
Output:
            factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
        return factory.evidence.evidence_problems(root, folder, path, role)


    @pytest.mark.portable
    def test_no_old_rules_remain() -> None:
        """280: the old rules' judge and its read allowlist are gone from every factory script, and
        nothing names them."""
        for path in sorted(SCRIPTS.glob("*.py")):
            text = path.read_text(encoding="utf-8")
            for name in ("read_evidence(", "is_read(", "_simple_read("):
                assert name not in text, (path.name, name)
        for name in ("read_evidence", "is_read", "READS"):
            assert not hasattr(factory, name), name


    TYPED = "Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"


    def test_a_typed_exit_never_passes(tmp_path, capsys, monkeypatch) -> None:

### Call 14

Command:
    sed -n 1047,1052p tests/test_evidence_record.py; sed -n 2300,2370p tests/test_evidence_record.py; wc -l tests/test_evidence_record.py
Exit: 0
Output:
        decoded = f"printf '%s\\n' $'{NBSP}' | od -c"
        assert _parted(tmp_path, escaped, [_call(decoded, 0)], "behaviour") == []
        assert _parted(tmp_path, decoded, [_call(escaped, 0)], "behaviour") == []
        assert _parted(tmp_path, "grep -c $'\\u00a0' f", [_call(f"ls && grep -c $'{NBSP}' f", 0)]) == []
        quoted = f"grep -c 'a{NBSP}b' f"
        assert _parted(tmp_path, quoted, [_call(f"ls && {quoted}", 0)]) == []
        found = _parted(tmp_path, "grep -c $'\\u00a1' f", [_call(f"grep -c $'{NBSP}' f", 0)])
        assert found == [
            f"build/round-1.md: `grep -c $'\\u00a1' f`: {ev.CITED_NEVER_RAN}; it ran "
            "`grep -c $'\\u00a0' f`"
        ], found
        found = _parted(tmp_path, "grep -c 'a b' f", [_call(quoted, 0)])
        assert found == [
            f"build/round-1.md: `grep -c 'a b' f`: {ev.CITED_NEVER_RAN}; it ran `grep -c 'a\\u00a0b' f`"
        ], found
        found = _parted(tmp_path, quoted, [_call(f"n=$({quoted})", 0)])
        assert len(found) == 1 and ev.CITED_UNSPLIT in found[0], found
        assert found[0].startswith("build/round-1.md: `grep -c 'a\\u00a0b' f`: "), found
        assert "`n=$(grep -c 'a\\u00a0b' f)`" in found[0], found
        2372 tests/test_evidence_record.py

### Call 15

Command:
    ls tests/fixtures | head -50; grep -rl "### Call 1" tests/fixtures evals 2>/dev/null | head
Exit: 0
Output:
    close-output.json
    eval-trace-no-git.jsonl
    evidence-327-behaviour.evidence.md
    evidence-327-behaviour.md
    evidence-part-behaviour.evidence.md
    evidence-part-behaviour.md
    harness-help.txt
    harness-init.jsonl
    land-record-cases.json
    opening-cases.json
    output-checks
    plugin-list.json
    shell-prefix
    stream-bash-calls.jsonl
    stream-hook-refusal.jsonl
    stream-powershell-calls.jsonl
    stream-two-replies.jsonl
    verified-in-own-words
    tests/fixtures/evidence-327-behaviour.evidence.md
    tests/fixtures/evidence-part-behaviour.evidence.md

### Call 16

Command:
    cat >> tests/test_evidence_record.py <<'PYEOF'


    # ---------------------------------------------------------------- 481: `$'…'` split, and its record


    @pytest.mark.portable
    def test_an_ansi_c_word_splits_where_the_shell_does() -> None:
        """481: `_split()` and `_still_open()` read a `$'…'` word by ANSI-C quoting, where a `\\`
        escapes the next character, so `\\'` closes nothing; a `$'` inside `"…"` or after a `\\` opens
        no such word; and a citation of it is read to its line's end, not on past it."""
        ev = factory.evidence
        call = "echo $'it\\'s' && true"
        assert ev._split(call) == ([("", "echo $'it\\'s'"), ("&&", "true")], None)
        assert not ev._still_open("echo $'it\\'s'")
        assert ev._still_open("echo $'it\\'s")
        assert ev._split("printf $'a\\\\' ; ls") == ([("", "printf $'a\\\\'"), (";", "ls")], None)
        assert ev._split("echo $'(x) `y` # z' | wc -c") == (
            [("", "echo $'(x) `y` # z'"), ("|", "wc -c")], None
        )  # fmt: skip
        assert ev._split("echo \"$'\" && true") == ([("", "echo \"$'\""), ("&&", "true")], None)
        assert ev._split("echo \\$'a\\' && true") == ([("", "echo \\$'a\\'"), ("&&", "true")], None)
        assert not ev._still_open("echo \\$'a\\'")
        reply = f"Done.\n\n## Evidence\n\n$ {call}\n$ ls\n"
        assert ev.cited_commands(reply) == [call, "ls"]


    # The characters `str.splitlines()` breaks a line at that the shell doesn't (481), but for `\r`,
    # which every reader's universal newlines turn into `\n` anyway.
    INLINE_BREAKS = ["\u2028", "\u2029", "\x85", "\x1c", "\x1d", "\x1e", "\x0b", "\x0c"]


    @pytest.mark.portable
    def test_a_line_break_inside_a_call_stays_in_its_line() -> None:
        """481: a recorded call holding a character `splitlines()` breaks at but the shell doesn't is
        written on the lines the shell sees, and read back as it ran, its output too; a record holding
        none of them, each fixture included, reads and is written as `splitlines()` had it."""
        ev = factory.evidence
        calls = [
            _call(f"printf '%s' 'a{ch}b' && echo $'{ch}'", 0, f"out{ch}put\nnext") for ch in INLINE_BREAKS
        ]
        text = ev.evidence_run_text(1, "s-1", "build", calls)
        got = ev.read_evidence_record(text)
        assert [c["command"] for c in got] == [c["command"] for c in calls]
        assert [c["output"] for c in got] == [c["output"] for c in calls]
        assert ev.record_runs(text) == [{"run": 1, "session": "s-1", "task": "build", "replaced": None}]
        plain = [_call("cat <<'EOF'\na\r\nb\rc\n\nEOF", 0, "x\r\ny\n\n"), _call("ls", 1)]
        old = ev.evidence_run_text(1, "s-1", "build", plain)
        for record in [old, *(FIXTURES.glob("*.evidence.md"))]:
            record = record if isinstance(record, str) else record.read_text(encoding="utf-8")
            assert ev._lines(record) == record.splitlines()
        for text in ("", "a", "a\n", "a\n\n", "a\r\nb\rc", "\n"):
            assert ev._lines(text) == text.splitlines(), text


    def test_a_citation_of_a_line_separator_matches_its_call(tmp_path) -> None:
        """481: a call the session recorded with a U+2028 (or any of `INLINE_BREAKS`) in it, decoded
        from a `$'…'` word, is matched by a citation of its escape and by one of the character
        itself, whole or as a part; a near miss is still never run."""
        ev = factory.evidence
        for ch in INLINE_BREAKS:
            escaped = f"printf '%s' $'\\u{ord(ch):04x}' | od -c"
            decoded = f"printf '%s' $'{ch}' | od -c"
            assert _parted(tmp_path, escaped, [_call(decoded, 0)], "behaviour") == [], repr(ch)
            assert _parted(tmp_path, decoded, [_call(decoded, 0)], "behaviour") == [], repr(ch)
            assert _parted(tmp_path, f"grep -c '{ch}' f", [_call(f"ls && grep -c '{ch}' f", 0)]) == []
        found = _parted(tmp_path, "printf $'\\u2029'", [_call("printf $'\u2028'", 0)])
        assert len(found) == 1 and ev.CITED_NEVER_RAN in found[0], found
    PYEOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "481 or ansi_c_word_splits or line_break_inside or line_separator" 2>&1 | tail -30
Exit: 0
Output:
            """481: a call the session recorded with a U+2028 (or any of `INLINE_BREAKS`) in it, decoded
            from a `$'…'` word, is matched by a citation of its escape and by one of the character
            itself, whole or as a part; a near miss is still never run."""
            ev = factory.evidence
            for ch in INLINE_BREAKS:
                escaped = f"printf '%s' $'\\u{ord(ch):04x}' | od -c"
                decoded = f"printf '%s' $'{ch}' | od -c"
    >           assert _parted(tmp_path, escaped, [_call(decoded, 0)], "behaviour") == [], repr(ch)
    E           AssertionError: '\u2028'
    E           assert ["reviews/rou...' ' | od -c`"] == []
    E
    E             Left contains one more item: "reviews/round-1/behaviour.md: `printf '%s' $'\\u2028' | od -c`: the session never ran it; it ran `printf '%s' $' ' | od -c`"
    E             Use -v to get more diff

    tests/test_evidence_record.py:2435: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_an_ansi_c_word_splits_where_the_shell_does
    FAILED tests/test_evidence_record.py::test_a_line_break_inside_a_call_stays_in_its_line
    FAILED tests/test_evidence_record.py::test_a_citation_of_a_line_separator_matches_its_call
    3 failed, 95 deselected in 1.31s

### Call 17

Command:
    python3 - <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text(encoding="utf-8")
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)

    rep('''def _indented(text: str) -> list[str]:
        return [EVIDENCE_INDENT + line if line else "" for line in text.splitlines()]
    ''', '''# The line breaks a record and a reply are read at (481): `\\n`, and `\\r\\n` and `\\r`, which a
    # text read's universal newlines make `\\n` anyway, but none of the other characters
    # `str.splitlines()` breaks at (U+2028, U+2029, U+0085, U+001C to U+001E, `\\v`, `\\f`), which the
    # shell reads inside its line.
    LINE_BREAK_RE = re.compile(r"\\r\\n|\\r|\\n")


    def _lines(text: str) -> list[str]:
        """`text`'s lines as the shell sees them (481): `str.splitlines()`'s, a break ending the text
        opening no line, but broken only at `LINE_BREAK_RE`, so a text holding none of the other
        characters it breaks at gives exactly its lines."""
        lines = LINE_BREAK_RE.split(text)
        return lines[:-1] if lines[-1] == "" else lines


    def _indented(text: str) -> list[str]:
        return [EVIDENCE_INDENT + line if line else "" for line in _lines(text)]
    ''')
    rep('''    calls: list[dict] = []
        run, field, call = 0, None, None
        for line in text.splitlines():''', '''    calls: list[dict] = []
        run, field, call = 0, None, None
        for line in _lines(text):''')
    rep('''    header = False
        for line in text.splitlines():''', '''    header = False
        for line in _lines(text):''')
    rep('''    k = sum(1 for line in before.splitlines() if line.startswith("## Run ")) + 1''',
        '''    k = sum(1 for line in _lines(before) if line.startswith("## Run ")) + 1''')
    rep('''    lines = text.splitlines()
        stripped = [line.strip() for line in lines]
        if EVIDENCE not in stripped:''', '''    lines = _lines(text)
        stripped = [line.strip() for line in lines]
        if EVIDENCE not in stripped:''')

    # _still_open
    rep('''    """Whether `command`, read so far, goes on past its last line, as the shell would read it
        (263): a `\\\\` ending it, a `'` or `"` quote not yet closed, by the quote rules
        `command_parts()` applies, or''', '''    """Whether `command`, read so far, goes on past its last line, as the shell would read it
        (263): a `\\\\` ending it, a `'`, `"` or `$'` quote not yet closed, by the quote rules
        `command_parts()` applies (`$'…'` by ANSI-C's, 481), or''')
    rep('''            if quote == "'":
                    quote = "" if ch == "'" else quote
                elif ch == "\\\\":
                    i += 1
                elif quote == '"':
                    quote = "" if ch == '"' else quote
                elif ch in "'\\"":
                    quote = ch
                elif line.startswith("<<<", i):''', '''            if quote == "'":
                    quote = "" if ch == "'" else quote
                elif ch == "\\\\":
                    i += 1
                elif quote == "$":
                    quote = "" if ch == "'" else quote
                elif quote == '"':
                    quote = "" if ch == '"' else quote
                elif ch in "'\\"":
                    quote = ch
                elif line.startswith(ANSI_C_OPEN, i):
                    quote, i = "$", i + 1
                elif line.startswith("<<<", i):''')
    # _split
    rep('''        if quote == "'":
                quote = "" if ch == "'" else quote
            elif ch == "\\\\":
                i += 1
            elif ch == "`" or (ch == "$" and ahead == "("):
                return whole, UNSPLIT_SUBSTITUTION
            elif quote == '"':
                quote = "" if ch == '"' else quote
            elif ch in "'\\"":
                quote = ch
    ''', '''        if quote == "'":
                quote = "" if ch == "'" else quote
            elif ch == "\\\\":
                i += 1
            elif quote == "$":
                quote = "" if ch == "'" else quote
            elif ch == "`" or (ch == "$" and ahead == "("):
                return whole, UNSPLIT_SUBSTITUTION
            elif quote == '"':
                quote = "" if ch == '"' else quote
            elif ch in "'\\"":
                quote = ch
            elif command.startswith(ANSI_C_OPEN, i):
                quote, i = "$", i + 1
    ''')
    rep('''HEREDOC_RE = re.compile(r"<<(-?)\\s*(['\\"]?)([A-Za-z_][\\w.-]*)\\2")
    ''', '''HEREDOC_RE = re.compile(r"<<(-?)\\s*(['\\"]?)([A-Za-z_][\\w.-]*)\\2")
    # What opens an ANSI-C quote outside any other (481): inside it, as `_quoted_words()` reads it
    # (477), a `\\\\` escapes the character after it and a `'` alone closes it. `_split()` and
    # `_still_open()` keep it as their quote `$`.
    ANSI_C_OPEN = "$'"
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    git diff --stat && uv run --group dev pytest -q tests/test_evidence_record.py -k "ansi_c_word_splits or line_break_inside or line_separator" 2>&1 | tail -30
Exit: 0
Output:
            """481: a call the session recorded with a U+2028 (or any of `INLINE_BREAKS`) in it, decoded
            from a `$'…'` word, is matched by a citation of its escape and by one of the character
            itself, whole or as a part; a near miss is still never run."""
            ev = factory.evidence
            for ch in INLINE_BREAKS:
                escaped = f"printf '%s' $'\\u{ord(ch):04x}' | od -c"
                decoded = f"printf '%s' $'{ch}' | od -c"
    >           assert _parted(tmp_path, escaped, [_call(decoded, 0)], "behaviour") == [], repr(ch)
    E           AssertionError: '\u2028'
    E           assert ["reviews/rou...' ' | od -c`"] == []
    E
    E             Left contains one more item: "reviews/round-1/behaviour.md: `printf '%s' $'\\u2028' | od -c`: the session never ran it; it ran `printf '%s' $' ' | od -c`"
    E             Use -v to get more diff

    tests/test_evidence_record.py:2435: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_an_ansi_c_word_splits_where_the_shell_does
    FAILED tests/test_evidence_record.py::test_a_line_break_inside_a_call_stays_in_its_line
    FAILED tests/test_evidence_record.py::test_a_citation_of_a_line_separator_matches_its_call
    3 failed, 95 deselected in 0.40s

### Call 18

Command:
    uv run --group dev python - <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text(encoding="utf-8")
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (old, s.count(old))
        s = s.replace(old, new)

    rep('''def _indented(text: str) -> list[str]:
        return [EVIDENCE_INDENT + line if line else "" for line in text.splitlines()]
    ''', '''# The line breaks a record and a reply are read at (481): `\\n`, and `\\r\\n` and `\\r`, which a
    # text read's universal newlines make `\\n` anyway, but none of the other characters
    # `str.splitlines()` breaks at (U+2028, U+2029, U+0085, U+001C to U+001E, `\\v`, `\\f`), which the
    # shell reads inside its line.
    LINE_BREAK_RE = re.compile(r"\\r\\n|\\r|\\n")


    def _lines(text: str) -> list[str]:
        """`text`'s lines as the shell sees them (481): `str.splitlines()`'s, a break ending the text
        opening no line, but broken only at `LINE_BREAK_RE`, so a text holding none of the other
        characters it breaks at gives exactly its lines."""
        lines = LINE_BREAK_RE.split(text)
        return lines[:-1] if lines[-1] == "" else lines


    def _indented(text: str) -> list[str]:
        return [EVIDENCE_INDENT + line if line else "" for line in _lines(text)]
    ''')
    rep('''    calls: list[dict] = []
        run, field, call = 0, None, None
        for line in text.splitlines():''', '''    calls: list[dict] = []
        run, field, call = 0, None, None
        for line in _lines(text):''')
    rep('''    header = False
        for line in text.splitlines():''', '''    header = False
        for line in _lines(text):''')
    rep('''    k = sum(1 for line in before.splitlines() if line.startswith("## Run ")) + 1''',
        '''    k = sum(1 for line in _lines(before) if line.startswith("## Run ")) + 1''')
    rep('''    lines = text.splitlines()
        stripped = [line.strip() for line in lines]
        if EVIDENCE not in stripped:''', '''    lines = _lines(text)
        stripped = [line.strip() for line in lines]
        if EVIDENCE not in stripped:''')

    rep('''    """Whether `command`, read so far, goes on past its last line, as the shell would read it
        (263): a `\\\\` ending it, a `'` or `"` quote not yet closed, by the quote rules
        `command_parts()` applies, or''', '''    """Whether `command`, read so far, goes on past its last line, as the shell would read it
        (263): a `\\\\` ending it, a `'`, `"` or `$'` quote not yet closed, by the quote rules
        `command_parts()` applies (`$'…'` by ANSI-C's, 481), or''')
    rep('''            if quote == "'":
                    quote = "" if ch == "'" else quote
                elif ch == "\\\\":
                    i += 1
                elif quote == '"':
                    quote = "" if ch == '"' else quote
                elif ch in "'\\"":
                    quote = ch
                elif line.startswith("<<<", i):''', '''            if quote == "'":
                    quote = "" if ch == "'" else quote
                elif ch == "\\\\":
                    i += 1
                elif quote == "$":
                    quote = "" if ch == "'" else quote
                elif quote == '"':
                    quote = "" if ch == '"' else quote
                elif ch in "'\\"":
                    quote = ch
                elif line.startswith(ANSI_C_OPEN, i):
                    quote, i = "$", i + 1
                elif line.startswith("<<<", i):''')
    rep('''        if quote == "'":
                quote = "" if ch == "'" else quote
            elif ch == "\\\\":
                i += 1
            elif ch == "`" or (ch == "$" and ahead == "("):
                return whole, UNSPLIT_SUBSTITUTION
            elif quote == '"':
                quote = "" if ch == '"' else quote
            elif ch in "'\\"":
                quote = ch
    ''', '''        if quote == "'":
                quote = "" if ch == "'" else quote
            elif ch == "\\\\":
                i += 1
            elif quote == "$":
                quote = "" if ch == "'" else quote
            elif ch == "`" or (ch == "$" and ahead == "("):
                return whole, UNSPLIT_SUBSTITUTION
            elif quote == '"':
                quote = "" if ch == '"' else quote
            elif ch in "'\\"":
                quote = ch
            elif command.startswith(ANSI_C_OPEN, i):
                quote, i = "$", i + 1
    ''')
    rep('''HEREDOC_RE = re.compile(r"<<(-?)\\s*(['\\"]?)([A-Za-z_][\\w.-]*)\\2")
    ''', '''HEREDOC_RE = re.compile(r"<<(-?)\\s*(['\\"]?)([A-Za-z_][\\w.-]*)\\2")
    # What opens an ANSI-C quote outside any other (481): inside it, as `_quoted_words()` reads it
    # (477), a `\\\\` escapes the character after it and a `'` alone closes it. `_split()` and
    # `_still_open()` keep it as their quote `$`.
    ANSI_C_OPEN = "$'"
    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    git diff --stat && uv run --group dev pytest -q tests/test_evidence_record.py -k "ansi_c_word_splits or line_break_inside or line_separator" 2>&1 | tail -30
Exit: 0
Output:
            """481: a recorded call holding a character `splitlines()` breaks at but the shell doesn't is
            written on the lines the shell sees, and read back as it ran, its output too; a record holding
            none of them, each fixture included, reads and is written as `splitlines()` had it."""
            ev = factory.evidence
            calls = [
                _call(f"printf '%s' 'a{ch}b' && echo $'{ch}'", 0, f"out{ch}put\nnext") for ch in INLINE_BREAKS
            ]
            text = ev.evidence_run_text(1, "s-1", "build", calls)
            got = ev.read_evidence_record(text)
            assert [c["command"] for c in got] == [c["command"] for c in calls]
    >       assert [c["output"] for c in got] == [c["output"] for c in calls]
    E       AssertionError: assert ['out\nput\nn...t\nnext', ...] == ['out\u2028pu...t\nnext', ...]
    E
    E         At index 0 diff: 'out\nput\nnext' != 'out\u2028put\nnext'
    E         Use -v to get more diff

    tests/test_evidence_record.py:2416: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_line_break_inside_a_call_stays_in_its_line
    1 failed, 2 passed, 95 deselected in 1.21s

### Call 19

Command:
    grep -n 'output = call\["output"\].rstrip("\\n").splitlines()\|for line in call\["output"\].splitlines()}' plugins/factory/scripts/evidence.py
Exit: 0
Output:
    399:        output = call["output"].rstrip("\n").splitlines()[-EVIDENCE_TAIL:]
    1309:    printed = {_command_key(line) for call in recorded for line in call["output"].splitlines()}

### Call 20

Command:
    uv run --group dev ruff format tests/test_evidence_record.py plugins/factory/scripts/evidence.py && uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_factory_agent.py 2>&1 | tail -5
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    ........................................................................ [ 26%]
    ........................................................................ [ 53%]
    ........................................................................ [ 80%]
    ......................................................                   [100%]
    270 passed in 15.00s

### Call 21

Command:
    sed -n 84,104p tests/test_machine.py; sed -n 172,460p tests/test_machine.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(slots, jobs)
        room = slots - machine["gate_weight"] + 1
        with ExitStack() as stack:
            for n in range(room):
                stack.enter_context(factory.machine_slots(root, machine, f"0{n:02}-agent", "agent"))
            _full(root, machine, "agent", "099-agent")
            with factory.machine_slots(root, machine, "001-agent", "gate", held=1) as (_, waited):
                assert waited == 0.0, "a check inside an agent waited behind the agents"


    KINDS = ["gate", "accept", "agent", "ui-agent"]


    @pytest.mark.parametrize("kind", KINDS)
    def test_memory_pressure_holds_every_kind(tmp_path, monkeypatch, capsys, kind) -> None:
        """R10: a step of any kind that finds its weight free under pressure lets it go and waits on
        memory, past the wait `MemoryWaitExpired`, holding nothing; with nothing free, memory is
        never read, and the wait is a slot wait."""
        root = _repo(tmp_path)

### Call 22

Command:
    sed -n 1,30p tests/test_machine.py | grep -n import
Exit: 0
Output:
    5:from __future__ import annotations
    7:import importlib.util
    8:import json
    9:import os
    10:import re
    11:import shlex
    12:import subprocess
    13:import sys
    14:import threading
    15:from contextlib import ExitStack, contextmanager, suppress
    16:from datetime import datetime, timedelta
    17:from pathlib import Path
    19:import pytest
    20:from factory_helpers import (

### Call 23

Command:
    uv run --group dev python - <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text(encoding="utf-8")
    s = s.replace("import importlib.util\nimport json\n", "import importlib.util\nimport inspect\nimport json\n", 1)
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev pytest -q tests/test_machine.py::test_no_slot_function_takes_gate_jobs 2>&1 | tail -4
Exit: 0
Output:
    tests/test_machine.py:184: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_no_slot_function_takes_gate_jobs - Asserti...
    1 failed in 0.46s

### Call 24

Command:
    uv run --group dev python - <<'PYEOF'
    from pathlib import Path

    def edit(path, pairs):
        p = Path(path)
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, old, s.count(old))
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")

    edit("plugins/factory/scripts/factory.py", [
    ('''def machine_of(slots: int, gate_jobs: int = 1) -> dict:
        """The machine's budget a step reads: `slots`, `gate_jobs` and a gate's weight in the pool.
        No config sets `gate_jobs` (475): it is one but where a pure test passes its own."""
        slots = max(1, slots)
        return {"slots": slots, "gate_jobs": gate_jobs,
                "gate_weight": step_weight("gate", slots, gate_jobs)}  # fmt: skip


    # What a gate (or an accept) weighs: three quarters of the pool (355 R2), shared by `gate_jobs`,
    # which no config sets: one (475).
    GATE_SHARE''',
    '''def machine_of(slots: int) -> dict:
        """The machine's budget a step reads: `slots` and a gate's weight in the pool. The gates'
        turns are one, which no config sets (475), so no key holds them (481)."""
        slots = max(1, slots)
        return {"slots": slots, "gate_weight": step_weight("gate", slots)}


    # What a gate (or an accept) weighs: three quarters of the pool (355 R2).
    GATE_SHARE'''),
    ('''def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
        """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
        pool's `GATE_SHARE` divided by `gate_jobs` (one, since no config sets it, 475), an agent 1,''',
    '''def step_weight(kind: str, slots: int) -> int:
        """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
        pool's `GATE_SHARE`, an agent 1,'''),
    ('''        weight = max(1, (slots * GATE_SHARE[0] // GATE_SHARE[1]) // max(1, gate_jobs))
        elif kind == "agent":''', '''        weight = max(1, slots * GATE_SHARE[0] // GATE_SHARE[1])
        elif kind == "agent":'''),
    ('''def gate_turns(slots: int, gate_jobs: int) -> range:
        """The gates' turns (355 R2): the first `gate_jobs` slots, one of which every gate on its fixed
        weight holds, so one such gate more than `gate_jobs` never starts; no config sets it, so the
        factory's is one turn, slot 0 (475). A gate admitted by fit takes no turn (370): its cores
        already bound it. Pure; `factory_records.py` keeps a copy, pinned."""
        return range(0, min(slots, max(1, gate_jobs)))


    def slot_range(kind: str, slots: int, gate_jobs: int) -> range:''',
    '''def gate_turns(slots: int) -> range:
        """The gates' turn (355 R2): slot 0, which every gate on its fixed weight holds, so a second
        such gate never starts beside it; one turn, which no config sets (475, 481). A gate admitted by
        fit takes no turn (370): its cores already bound it. Pure; `factory_records.py` keeps a copy,
        pinned."""
        return range(0, min(slots, 1))


    def slot_range(kind: str, slots: int) -> range:'''),
    ('''        return range(step_weight("gate", slots, gate_jobs) - 1, slots)
        return range(0, slots)


    def slot_pick(
        kind: str, weight: int, left: set[int], slots: int, gate_jobs: int, *, turn: bool = True
    ) -> list[int]:
        """The slots of `left` a ticket of `kind` would take, at most `weight`, best first: an agent''',
    '''        return range(step_weight("gate", slots) - 1, slots)
        return range(0, slots)


    def slot_pick(
        kind: str, weight: int, left: set[int], slots: int, *, turn: bool = True
    ) -> list[int]:
        """The slots of `left` a ticket of `kind` would take, at most `weight`, best first: an agent'''),
    ('''        return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
        turns = gate_turns(slots, gate_jobs)
        first = []
        if kind == "gate" and turn:
            first = [k for k in turns if k in left][:1]
            if not first:
                return []
        rest = [k for k in range(turns.stop, slots) if k in left]
        rest += [k for k in turns if k in left and k not in first]
        return (first + rest)[:weight]


    def take_plan(
        queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    ) -> list[int] | None:
        """The slots ticket `mine` takes now, or None while it waits (355 R5): `queue` in''',
    '''        return [k for k in reversed(slot_range(kind, slots)) if k in left][:weight]
        turns = gate_turns(slots)
        first = []
        if kind == "gate" and turn:
            first = [k for k in turns if k in left][:1]
            if not first:
                return []
        rest = [k for k in range(turns.stop, slots) if k in left]
        rest += [k for k in turns if k in left and k not in first]
        return (first + rest)[:weight]


    def take_plan(
        queue: list[dict], mine: str, free: set[int], slots: int, strict: bool = False
    ) -> list[int] | None:
        """The slots ticket `mine` takes now, or None while it waits (355 R5): `queue` in'''),
    ('''        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)
            if ticket["token"] == mine:
                return avail if len(avail) >= ticket["weight"] else None
            if strict and (len(avail) < ticket["weight"] or ticket.get("cause") == "cpu"):
                continue
            left -= set(avail)
            if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
                left -= set(slot_pick("gate", 1, left, slots, gate_jobs))
        return None


    def gate_dependents(''',
    '''        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, turn=turn)
            if ticket["token"] == mine:
                return avail if len(avail) >= ticket["weight"] else None
            if strict and (len(avail) < ticket["weight"] or ticket.get("cause") == "cpu"):
                continue
            left -= set(avail)
            if ticket["kind"] == "gate" and not turn and ticket.get("cause") == "cpu":
                left -= set(slot_pick("gate", 1, left, slots))
        return None


    def gate_dependents('''),
    ('''def _use_text(kind: str, free: list[int], slots: int, gate_jobs: int) -> str:''',
     '''def _use_text(kind: str, free: list[int], slots: int) -> str:'''),
    ('''    room = slot_range(kind, slots, gate_jobs)
        busy = sum''', '''    room = slot_range(kind, slots)
        busy = sum'''),
    ('''    fds: list[int], queue: list[dict], mine: str, slots: int, gate_jobs: int, strict: bool
    ) -> tuple[list[int] | None, list[int]]:''', '''    fds: list[int], queue: list[dict], mine: str, slots: int, strict: bool
    ) -> tuple[list[int] | None, list[int]]:'''),
    ('''    plan = take_plan(queue, mine, set(free), slots, gate_jobs, strict)''',
     '''    plan = take_plan(queue, mine, set(free), slots, strict)'''),
    ('''    slots, jobs = machine["slots"], machine["gate_jobs"]
        weight = step_weight(kind, slots, jobs)''', '''    slots = machine["slots"]
        weight = step_weight(kind, slots)'''),
    ('''_take_place(fds, queue, token, slots, jobs, held > 0)''', '''_take_place(fds, queue, token, slots, held > 0)'''),
    ('''slot_pick(kind, need, set(free), slots, jobs, turn=turn)''', '''slot_pick(kind, need, set(free), slots, turn=turn)'''),
    ('''_use_text(kind, free, slots, jobs)''', '''_use_text(kind, free, slots)'''),
    ('''    weight = step_weight(kind, machine["slots"], machine["gate_jobs"])''', '''    weight = step_weight(kind, machine["slots"])'''),
    ('''    weight = step_weight("agent", machine["slots"], machine["gate_jobs"])''', '''    weight = step_weight("agent", machine["slots"])'''),
    ('''    weight = step_weight("accept", machine["slots"], machine["gate_jobs"])''', '''    weight = step_weight("accept", machine["slots"])'''),
    ])

    edit("scripts/factory_records.py", [
    ('''def step_weight(kind: str, slots: int, gate_jobs: int) -> int:''', '''def step_weight(kind: str, slots: int) -> int:'''),
    ('''        weight = max(1, (slots * GATE_SHARE[0] // GATE_SHARE[1]) // max(1, gate_jobs))''',
     '''        weight = max(1, slots * GATE_SHARE[0] // GATE_SHARE[1])'''),
    ('''def gate_turns(slots: int, gate_jobs: int) -> range:
        """`factory.py`'s `gate_turns()`: the slots one of which every gate on its fixed weight
        holds; a gate admitted by fit takes no turn."""
        return range(0, min(slots, max(1, gate_jobs)))


    def slot_range(kind: str, slots: int, gate_jobs: int) -> range:''',
    '''def gate_turns(slots: int) -> range:
        """`factory.py`'s `gate_turns()`: the one slot every gate on its fixed weight holds; a gate
        admitted by fit takes no turn."""
        return range(0, min(slots, 1))


    def slot_range(kind: str, slots: int) -> range:'''),
    ('''        return range(step_weight("gate", slots, gate_jobs) - 1, slots)''', '''        return range(step_weight("gate", slots) - 1, slots)'''),
    ('''    kind: str, weight: int, left: set[int], slots: int, gate_jobs: int, *, turn: bool = True''',
     '''    kind: str, weight: int, left: set[int], slots: int, *, turn: bool = True'''),
    ('''        return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
        turns = gate_turns(slots, gate_jobs)''', '''        return [k for k in reversed(slot_range(kind, slots)) if k in left][:weight]
        turns = gate_turns(slots)'''),
    ('''    queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False''',
     '''    queue: list[dict], mine: str, free: set[int], slots: int, strict: bool = False'''),
    ('''        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, gate_jobs, turn=turn)''',
     '''        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, turn=turn)'''),
    ('''            left -= set(slot_pick("gate", 1, left, slots, gate_jobs))''', '''            left -= set(slot_pick("gate", 1, left, slots))'''),
    ])

    edit("scripts/sdlc.py", [
    ('''    cores; `gate_jobs`, the gates' turns, which no config sets (475), so 1; and `gate_weight`. A''',
     '''    cores, and `gate_weight`; the gates' turns are one, which no config sets (475, 481). A'''),
    ('''    weight = factory_records.step_weight("gate", slots, 1)
        return {"slots": slots, "gate_jobs": 1, "gate_weight": weight}''',
     '''    weight = factory_records.step_weight("gate", slots)
        return {"slots": slots, "gate_weight": weight}'''),
    ('''factory_records.take_plan(queue, mine, set(free), machine["slots"], machine["gate_jobs"])''',
     '''factory_records.take_plan(queue, mine, set(free), machine["slots"])'''),
    ('''factory_records.slot_pick("gate", need, set(free), slots, machine["gate_jobs"])''',
     '''factory_records.slot_pick("gate", need, set(free), slots)'''),
    ])
    PYEOF
    grep -n "gate_jobs" plugins/factory/scripts/factory.py scripts/factory_records.py scripts/sdlc.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:301:    "gate_jobs": {"now": "[machine] slots"},
    plugins/factory/scripts/factory.py:6295:# stay, under the names `gate_jobs` slots had, so a process of an older version shares the pool;
    plugins/factory/scripts/factory.py:6296:# the gates' turns, which `gate_jobs` once counted, are fixed at one (475).
    scripts/sdlc.py:12555:    "gate_jobs": {"now": "[machine] slots", "until": "1.16.0", "default": 1},

### Call 25

Command:
    grep -rn "step_weight(\|gate_turns(\|slot_range(\|slot_pick(\|take_plan(\|_use_text(\|_take_place(\|machine_of(\|\"gate_jobs\"\]" scripts plugins --include=*.py | grep -v "def "; uv run --group dev pytest -q tests/test_machine.py::test_no_slot_function_takes_gate_jobs 2>&1 | tail -2
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6490:    turns = gate_turns(slots)
    plugins/factory/scripts/factory.py:6507:    Each ticket ahead claims, of the free slots, those `slot_pick()` gives it, up to its weight,
    plugins/factory/scripts/factory.py:6519:        avail = slot_pick(ticket["kind"], ticket["weight"], left, slots, turn=turn)
    plugins/factory/scripts/factory.py:6526:            left -= set(slot_pick("gate", 1, left, slots))
    plugins/factory/scripts/factory.py:7120:    room = slot_range(kind, slots)
    plugins/factory/scripts/factory.py:7137:    """The slots `take_plan()` gives ticket `mine` now, held, and every slot found free: each slot
    plugins/factory/scripts/factory.py:7141:    plan = take_plan(queue, mine, set(free), slots, strict)
    plugins/factory/scripts/factory.py:7157:    the weight `step_weight(kind, ...)`, less `held`, what the step's caller already holds (an
    plugins/factory/scripts/factory.py:7160:    the dependents `gate_dependents()` counts once, and takes its slots only when `take_plan()`
    plugins/factory/scripts/factory.py:7197:    weight = step_weight(kind, slots)
    plugins/factory/scripts/factory.py:7262:            taken, free = _take_place(fds, queue, token, slots, held > 0)
    plugins/factory/scripts/factory.py:7270:            mine = slot_pick(kind, need, set(free), slots, turn=turn)
    plugins/factory/scripts/factory.py:7342:                    print(f"{change}: waiting for {what} ({_use_text(kind, free, slots)})",
    plugins/factory/scripts/factory.py:7539:    share of the pool, rounded up, never below 1 and never above `fixed`, `step_weight()`'s, so
    plugins/factory/scripts/factory.py:7540:    `slot_range()`'s room for a check inside an agent still holds."""
    plugins/factory/scripts/factory.py:10918:    weight = step_weight(kind, machine["slots"])
    plugins/factory/scripts/factory.py:11010:    weight = step_weight("agent", machine["slots"])
    plugins/factory/scripts/factory.py:12960:    weight = step_weight("accept", machine["slots"])
    .                                                                        [100%]
    1 passed in 0.40s

### Call 26

Command:
    mkdir -p /tmp/481 && cat > /tmp/481/strip.py <<'PYEOF'
    import ast, re, sys
    from pathlib import Path

    IDX = {"step_weight": 2, "gate_turns": 1, "slot_range": 2, "slot_pick": 4, "take_plan": 4,
           "_use_text": 3, "_take_place": 4, "machine_of": 1}

    for path in sys.argv[1:]:
        p = Path(path)
        s = p.read_text(encoding="utf-8")
        lines = s.splitlines(keepends=True)
        starts = [0]
        for ln in lines:
            starts.append(starts[-1] + len(ln))
        off = lambda l, c: starts[l - 1] + len(lines[l - 1][:c].encode("utf-8").decode("utf-8", "ignore")) if False else starts[l - 1] + len(lines[l - 1].encode("utf-8")[:c].decode("utf-8"))
        cuts = []
        for node in ast.walk(ast.parse(s)):
            if not isinstance(node, ast.Call):
                continue
            f = node.func
            name = f.attr if isinstance(f, ast.Attribute) else f.id if isinstance(f, ast.Name) else None
            if name not in IDX or len(node.args) <= IDX[name]:
                continue
            k = IDX[name]
            prev, arg = node.args[k - 1], node.args[k]
            cuts.append((off(prev.end_lineno, prev.end_col_offset), off(arg.end_lineno, arg.end_col_offset)))
        for a, b in sorted(cuts, reverse=True):
            s = s[:a] + s[b:]
        n = len(cuts)
        s2 = re.sub(r'"gate_jobs": \d+, ', "", s)
        p.write_text(s2, encoding="utf-8", newline="\n")
        print(path, n, "calls")
    PYEOF
    uv run --group dev python /tmp/481/strip.py tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_factory_loop.py tests/test_board.py tests/test_unrun.py tests/test_modules.py && git diff --stat tests && grep -n "gate_jobs\|\bjobs\b" tests/*.py | grep -v test_setup_lifecycle
Exit: 0
Output:
    tests/test_machine.py:335:def test_the_slot_ranges_keep_room_for_a_check(slots, jobs) -> None:
    tests/test_machine.py:351:@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (3, 1), (10, 1), (10, 2), (64, 3)])
    tests/test_machine.py:352:def test_the_weight_copies_are_the_factorys(slots, jobs) -> None:
    tests/test_machine.py:378:@pytest.mark.parametrize(("slots", "jobs"), [(10, 1), (10, 2), (16, 3)])
    tests/test_machine.py:379:def test_a_gate_with_no_turn_takes_slots_past_the_turns(mod, slots, jobs) -> None:
    tests/test_machine.py:435:@pytest.mark.parametrize(("slots", "jobs"), [(4, 1), (8, 2), (10, 3)])
    tests/test_machine.py:436:def test_gate_jobs_still_bounds_the_gates_at_once(tmp_path, monkeypatch, slots, jobs) -> None:
    tests/test_machine.py:437:    """R2: `gate_jobs` gates run side by side in the pool, each on its turn, and one more waits,
    tests/test_machine.py:443:        for n in range(jobs):
    tests/test_machine.py:454:@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (4, 1), (10, 1), (10, 2), (16, 1)])
    tests/test_machine.py:455:def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots, jobs) -> None:
    tests/test_machine.py:892:    def place(fds, queue, mine, slots, gate_jobs, strict):
    tests/test_machine.py:893:        return real(fds, queue, mine, slots, gate_jobs, False)
    tests/test_machine.py:3728:    """370 R3: under `gate_jobs = 1`, two gates admitted by fit whose cores fit together both
    tests/test_machine.py:3745:    """370 R4: in a pool of 10 under `gate_jobs = 3` (turns 0 to 2, a fixed gate 2 slots), a
    tests/test_modules.py:975:    first entry a dict unpacks, values over it (`{**child_env(jobs), **extra}`, 321); None when
    tests/test_modules.py:1010:    `gate_jobs`, one argument; the setup and the UI commands pass none, so they are never given an
    tests/test_modules.py:1025:    assert not shared, f"child_env() is given no jobs in {shared}: they take the share"
    tests/test_modules.py:1026:    assert not unshared, f"child_env() is given jobs in {unshared}: they take no SDLC_CPUS"
    tests/test_upstream.py:490:    assert sdlc.upstream._cut_host("quiz the jobs", specifics) == ("quiz the jobs", True)

### Call 27

Command:
    sed -n 300,470p tests/test_machine.py
Exit: 0
Output:
                assert waited == 0.0 and slot == slots - 1


    @pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (4, 1), (10, 1), (10, 2), (16, 1)])
    def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots, jobs) -> None:
        """R6, R7: agent sessions together hold at most `slots - gate_weight + 1` slots; with them
        all held and no gate, a check inside one of them starts at once."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(slots)
        room = slots - machine["gate_weight"] + 1
        with ExitStack() as stack:
            for n in range(room):
                stack.enter_context(factory.machine_slots(root, machine, f"0{n:02}-agent", "agent"))
            _full(root, machine, "agent", "099-agent")
            with factory.machine_slots(root, machine, "001-agent", "gate", held=1) as (_, waited):
                assert waited == 0.0, "a check inside an agent waited behind the agents"


    KINDS = ["gate", "accept", "agent", "ui-agent"]

### Call 28

Command:
    uv run --group dev python - <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text(encoding="utf-8")
    pairs = [
    ('''    assert cfg["machine"] == {"slots": 12, "gate_jobs": 1, "gate_weight": 9}, base''',
     '''    assert cfg["machine"] == {"slots": 12, "gate_weight": 9}, base'''),
    ('''    assert "gate_jobs" not in out and out["machine"]["gate_jobs"] == 1, out''',
     '''    assert "gate_jobs" not in out and "gate_jobs" not in out["machine"], out'''),
    ('''# Each pool size, with `gate_jobs` 1 and 2: the gate (and accept), agent and UI agent weights.
    WEIGHTS = [
        (1, 1, 1, 1, 1),
        (1, 2, 1, 1, 1),
        (2, 1, 1, 1, 2),
        (2, 2, 1, 1, 2),
        (10, 1, 7, 1, 2),
        (10, 2, 3, 1, 2),
        (64, 1, 48, 1, 2),
        (64, 2, 24, 1, 2),
    ]


    @pytest.mark.portable
    @pytest.mark.parametrize(("slots", "jobs", "gate", "agent", "ui"), WEIGHTS)
    def test_step_weights_are_the_plugins(slots, jobs, gate, agent, ui) -> None:
        """R3: a pure function of the pool and `gate_jobs`, each weight between 1 and the pool."""
        w = factory.step_weight
        assert w("gate", slots, jobs) == w("accept", slots, jobs) == gate
        assert w("agent", slots, jobs) == agent and w("ui-agent", slots, jobs) == ui
        with pytest.raises(ValueError):
            w("build", slots, jobs)''',
    '''# Each pool size: the gate (and accept), agent and UI agent weights.
    WEIGHTS = [
        (1, 1, 1, 1),
        (2, 1, 1, 2),
        (10, 7, 1, 2),
        (64, 48, 1, 2),
    ]


    @pytest.mark.portable
    @pytest.mark.parametrize(("slots", "gate", "agent", "ui"), WEIGHTS)
    def test_step_weights_are_the_plugins(slots, gate, agent, ui) -> None:
        """R3: a pure function of the pool, each weight between 1 and the pool."""
        w = factory.step_weight
        assert w("gate", slots) == w("accept", slots) == gate
        assert w("agent", slots) == agent and w("ui-agent", slots) == ui
        with pytest.raises(ValueError):
            w("build", slots)'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(10, 1), (10, 2), (16, 3)])
    def test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back(mod, slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [10, 16])
    def test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back(mod, slots) -> None:'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(4, 1), (10, 1), (10, 2), (10, 3), (64, 3)])
    def test_gate_jobs_gates_fit_and_one_more_waits(mod, slots, jobs) -> None:
        """R2: each gate holds one of the first `gate_jobs` slots, its turn, so `gate_jobs` gates
        start side by side in a pool with room for more, and one more waits; an accept, with no turn
        of its own, still starts."""
        gate, free = mod.step_weight("gate", slots), set(range(slots))
        for n in range(jobs):
            plan = mod.take_plan([_t(f"g{n}", "gate", gate)], f"g{n}", free, slots)
            assert plan is not None and plan[0] == n, plan
            free -= set(plan)
        assert len(free) >= 1''',
    '''@pytest.mark.parametrize("slots", [4, 10, 64])
    def test_one_gate_fits_and_one_more_waits(mod, slots) -> None:
        """R2, 481: a gate on its fixed weight holds the one turn, slot 0, so a second waits in a pool
        with room for more; an accept, with no turn of its own, still starts."""
        gate, free = mod.step_weight("gate", slots), set(range(slots))
        plan = mod.take_plan([_t("g0", "gate", gate)], "g0", free, slots)
        assert plan is not None and plan[0] == 0, plan
        free -= set(plan)
        assert len(free) >= 1'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (2, 1), (4, 1), (10, 1), (10, 2), (64, 3)])
    def test_the_slot_ranges_keep_room_for_a_check(slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [1, 2, 4, 10, 64])
    def test_the_slot_ranges_keep_room_for_a_check(slots) -> None:'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (3, 1), (10, 1), (10, 2), (64, 3)])
    def test_the_weight_copies_are_the_factorys(slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [1, 3, 10, 64])
    def test_the_weight_copies_are_the_factorys(slots) -> None:'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(10, 1), (10, 2), (16, 3)])
    def test_a_gate_with_no_turn_takes_slots_past_the_turns(mod, slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [10, 16])
    def test_a_gate_with_no_turn_takes_slots_past_the_turns(mod, slots) -> None:'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(4, 1), (8, 2), (10, 3)])
    def test_gate_jobs_still_bounds_the_gates_at_once(tmp_path, monkeypatch, slots, jobs) -> None:
        """R2: `gate_jobs` gates run side by side in the pool, each on its turn, and one more waits,
        though the pool has slots to spare."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(slots)
        with ExitStack() as stack:
            for n in range(jobs):
                slot, waited = stack.enter_context(
                    factory.machine_slots(root, machine, f"00{n}-gate", "gate")
                )
                assert waited == 0.0 and slot == n, "a gate's first slot is its turn"
            _full''',
    '''@pytest.mark.parametrize("slots", [4, 8, 10])
    def test_one_turn_bounds_the_gates_at_once(tmp_path, monkeypatch, slots) -> None:
        """R2, 481: one gate on its fixed weight runs on the one turn, and one more waits, though the
        pool has slots to spare."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(slots)
        with ExitStack() as stack:
            slot, waited = stack.enter_context(factory.machine_slots(root, machine, "000-gate", "gate"))
            assert waited == 0.0 and slot == 0, "a gate's first slot is its turn"
            _full'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (4, 1), (10, 1), (10, 2), (16, 1)])
    def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [1, 4, 10, 16])
    def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots) -> None:'''),
    ('''    def place(fds, queue, mine, slots, gate_jobs, strict):
            return real(fds, queue, mine, slots, gate_jobs, False)''',
    '''    def place(fds, queue, mine, slots, strict):
            return real(fds, queue, mine, slots, False)'''),
    ]
    for old, new in pairs:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    sed -n 3715,3800p tests/test_machine.py
Exit: 0
Output:
            got = real(where, mine)
            turns.extend(t["turn"] for t in got if t["change"] == "008-x")
            return got

        monkeypatch.setattr(factory, "gate_queue_at", queue)
        with ExitStack() as stack:
            fd = os.open(_common(root) / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
            with (
                pytest.raises(factory.SlotWaitExpired),
                factory.machine_slots(root, machine, "008-x", "gate"),
            ):
                raise AssertionError("it ran without a turn on its fixed weight")
        assert turns[0] is False and turns[-1] is True, turns
        assert "008-x: waiting for 7 gate slots" in capsys.readouterr().err


    def test_a_check_inside_an_agent_keeps_its_turn(tmp_path, monkeypatch) -> None:
        """370 R6: a check inside an agent's session admitted by fit writes `turn: true` and picks

### Call 29

Command:
    grep -n 'cfg\["machine"\] ==' tests/test_machine.py
Exit: 0
Output:
    101:    assert cfg["machine"] == {"slots": 12, "gate_weight": 9}, base

### Call 30

Command:
    uv run --group dev python - <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text(encoding="utf-8")
    pairs = [
    ('''    assert "gate_jobs" not in out and out["machine"]["gate_jobs"] == 1, out''',
     '''    assert "gate_jobs" not in out and "gate_jobs" not in out["machine"], out'''),
    ('''# Each pool size, with `gate_jobs` 1 and 2: the gate (and accept), agent and UI agent weights.
    WEIGHTS = [
        (1, 1, 1, 1, 1),
        (1, 2, 1, 1, 1),
        (2, 1, 1, 1, 2),
        (2, 2, 1, 1, 2),
        (10, 1, 7, 1, 2),
        (10, 2, 3, 1, 2),
        (64, 1, 48, 1, 2),
        (64, 2, 24, 1, 2),
    ]


    @pytest.mark.portable
    @pytest.mark.parametrize(("slots", "jobs", "gate", "agent", "ui"), WEIGHTS)
    def test_step_weights_are_the_plugins(slots, jobs, gate, agent, ui) -> None:
        """R3: a pure function of the pool and `gate_jobs`, each weight between 1 and the pool."""
        w = factory.step_weight
        assert w("gate", slots, jobs) == w("accept", slots, jobs) == gate
        assert w("agent", slots, jobs) == agent and w("ui-agent", slots, jobs) == ui
        with pytest.raises(ValueError):
            w("build", slots, jobs)''',
    '''# Each pool size: the gate (and accept), agent and UI agent weights.
    WEIGHTS = [
        (1, 1, 1, 1),
        (2, 1, 1, 2),
        (10, 7, 1, 2),
        (64, 48, 1, 2),
    ]


    @pytest.mark.portable
    @pytest.mark.parametrize(("slots", "gate", "agent", "ui"), WEIGHTS)
    def test_step_weights_are_the_plugins(slots, gate, agent, ui) -> None:
        """R3: a pure function of the pool, each weight between 1 and the pool."""
        w = factory.step_weight
        assert w("gate", slots) == w("accept", slots) == gate
        assert w("agent", slots) == agent and w("ui-agent", slots) == ui
        with pytest.raises(ValueError):
            w("build", slots)'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(10, 1), (10, 2), (16, 3)])
    def test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back(mod, slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [10, 16])
    def test_one_agent_on_the_lowest_agent_slot_never_holds_a_gate_back(mod, slots) -> None:'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(4, 1), (10, 1), (10, 2), (10, 3), (64, 3)])
    def test_gate_jobs_gates_fit_and_one_more_waits(mod, slots, jobs) -> None:
        """R2: each gate holds one of the first `gate_jobs` slots, its turn, so `gate_jobs` gates
        start side by side in a pool with room for more, and one more waits; an accept, with no turn
        of its own, still starts."""
        gate, free = mod.step_weight("gate", slots), set(range(slots))
        for n in range(jobs):
            plan = mod.take_plan([_t(f"g{n}", "gate", gate)], f"g{n}", free, slots)
            assert plan is not None and plan[0] == n, plan
            free -= set(plan)
        assert len(free) >= 1''',
    '''@pytest.mark.parametrize("slots", [4, 10, 64])
    def test_one_gate_fits_and_one_more_waits(mod, slots) -> None:
        """R2, 481: a gate on its fixed weight holds the one turn, slot 0, so a second waits in a pool
        with room for more; an accept, with no turn of its own, still starts."""
        gate, free = mod.step_weight("gate", slots), set(range(slots))
        plan = mod.take_plan([_t("g0", "gate", gate)], "g0", free, slots)
        assert plan is not None and plan[0] == 0, plan
        free -= set(plan)
        assert len(free) >= 1'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (2, 1), (4, 1), (10, 1), (10, 2), (64, 3)])
    def test_the_slot_ranges_keep_room_for_a_check(slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [1, 2, 4, 10, 64])
    def test_the_slot_ranges_keep_room_for_a_check(slots) -> None:'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (3, 1), (10, 1), (10, 2), (64, 3)])
    def test_the_weight_copies_are_the_factorys(slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [1, 3, 10, 64])
    def test_the_weight_copies_are_the_factorys(slots) -> None:'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(10, 1), (10, 2), (16, 3)])
    def test_a_gate_with_no_turn_takes_slots_past_the_turns(mod, slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [10, 16])
    def test_a_gate_with_no_turn_takes_slots_past_the_turns(mod, slots) -> None:'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(4, 1), (8, 2), (10, 3)])
    def test_gate_jobs_still_bounds_the_gates_at_once(tmp_path, monkeypatch, slots, jobs) -> None:
        """R2: `gate_jobs` gates run side by side in the pool, each on its turn, and one more waits,
        though the pool has slots to spare."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(slots)
        with ExitStack() as stack:
            for n in range(jobs):
                slot, waited = stack.enter_context(
                    factory.machine_slots(root, machine, f"00{n}-gate", "gate")
                )
                assert waited == 0.0 and slot == n, "a gate's first slot is its turn"
            _full''',
    '''@pytest.mark.parametrize("slots", [4, 8, 10])
    def test_one_turn_bounds_the_gates_at_once(tmp_path, monkeypatch, slots) -> None:
        """R2, 481: one gate on its fixed weight runs on the one turn, and one more waits, though the
        pool has slots to spare."""
        root = _repo(tmp_path)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(slots)
        with ExitStack() as stack:
            slot, waited = stack.enter_context(factory.machine_slots(root, machine, "000-gate", "gate"))
            assert waited == 0.0 and slot == 0, "a gate's first slot is its turn"
            _full'''),
    ('''@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (4, 1), (10, 1), (10, 2), (16, 1)])
    def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots, jobs) -> None:''',
    '''@pytest.mark.parametrize("slots", [1, 4, 10, 16])
    def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots) -> None:'''),
    ('''    def place(fds, queue, mine, slots, gate_jobs, strict):
            return real(fds, queue, mine, slots, gate_jobs, False)''',
    '''    def place(fds, queue, mine, slots, strict):
            return real(fds, queue, mine, slots, False)'''),
    ('''    """370 R3: under `gate_jobs = 1`, two gates''', '''    """370 R3: under the one turn, two gates'''),
    ]
    for old, new in pairs:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev pytest -q -n 4 tests/test_machine.py 2>&1 | tail -15
Exit: 0
Output:
                            print(line, file=sys.stderr, flush=True)
                        if time.monotonic() - start >= limit:
                            charge(None)
                            row(False)
                            bare = what.split(" ", 1)[1] if need == 1 else what
    >                       raise SlotWaitExpired(round(time.monotonic() - start, 1), bare)
    E                       factory_under_test.SlotWaitExpired: no 7 gate slots came free in 0.5s

    plugins/factory/scripts/factory.py:7354: SlotWaitExpired
    ----------------------------- Captured stderr call -----------------------------
    003-b: waiting for 7 gate slots (8 of 10 in use)
    003-b: place 1 in line for 7 gate slots (land; 0 open changes wait on it; waited 0s)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn
    1 failed, 428 passed in 20.43s

### Call 31

Command:
    uv run --group dev python - <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text(encoding="utf-8")
    start = s.index("def test_a_gate_on_its_fixed_weight_still_waits_for_a_turn(")
    end = s.index("def test_a_fit_gate_that_falls_back_needs_a_turn_again(")
    new = '''def test_a_gate_on_its_fixed_weight_still_waits_for_a_turn(tmp_path, monkeypatch, capsys) -> None:
        """370 R4, 481: in a pool of 10 (one turn, a fixed gate 7 slots), a fixed gate and a fit gate
        both start, the fixed gate on the turn and the fit gate on none; with the turn held and nine
        slots free, a second gate on its fixed weight (no history at its level) waits for it."""
        root, _ = _fit_pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(10)
        _seed(root, "gate", "normal", 0.5)
        _readings(monkeypatch, 0.0)
        with ExitStack() as stack:
            for change, level in (("001-a", "land"), ("002-f", "normal")):
                _, waited = stack.enter_context(
                    factory.machine_slots(root, machine, change, "gate", level)
                )
                assert waited == 0.0, change
            assert 0 in _mine(root, "001-a")["slots"] and len(_mine(root, "001-a")["slots"]) == 7
            fit = _mine(root, "002-f")
            assert fit["admitted"] == "fit" and 0 not in fit["slots"], fit
        with ExitStack() as stack:
            fd = os.open(_common(root) / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT)
            stack.callback(os.close, fd)
            assert factory._try_lock(fd)
            with (
                pytest.raises(factory.SlotWaitExpired),
                factory.machine_slots(root, machine, "009-d", "gate", "land"),
            ):
                raise AssertionError("a second gate on its fixed weight ran with no turn free")
        assert "009-d: waiting for 7 gate slots (1 of 10 in use)" in capsys.readouterr().err


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev pytest -q tests/test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.91s

### Call 32

Command:
    sed -n 605,640p tests/test_hand_gate.py; sed -n 722,745p tests/test_hand_gate.py; sed -n 815,840p tests/test_hand_gate.py; sed -n 325,345p tests/test_factory_ui.py; sed -n 1000,1030p tests/test_modules.py; git diff tests/test_factory_loop.py tests/test_hand_gate.py | head -80
Exit: 0
Output:
     if sys.argv[3] == "hand":
    -    one = {"slots": 1, "gate_jobs": 1, "gate_weight": 1}
    +    one = {"slots": 1, "gate_weight": 1}
         slot = mod._hand_slot(Path(sys.argv[2]), one, "008-reopen-drafts", 60)
     else:
         one = mod.machine_of(1, 1)
    @@ -1469,7 +1469,7 @@ def test_a_hand_gate_with_no_turn_free_never_reads_memory(repo, capsys, monkeypa
         monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
         reads = []
         monkeypatch.setattr(sdlc, "memory_pressure", lambda: reads.append(1) or True)
    -    machine = {"slots": 10, "gate_jobs": 1, "gate_weight": 7}
    +    machine = {"slots": 10, "gate_weight": 7}
         taken = os.open(_common(repo) / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
         try:
             assert sdlc._try_lock(taken)
    @@ -1516,7 +1516,7 @@ def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch)

     # ---------------------------------------------------------------- 374: the hand gate on the board

    -HAND_FOUR = {"slots": 4, "gate_jobs": 1, "gate_weight": 3}

### Call 33

Command:
    grep -n "machine_of(1, 1)\|HAND_TWO" tests/*.py; sed -n 1440,1468p tests/test_hand_gate.py
Exit: 0
Output:
        def drop() -> None:
            _until(lambda: _tickets_in(repo) == 2)
            factory._drop_ticket(where, token, fd)

        thread = threading.Thread(target=drop)
        try:
            assert sdlc._try_lock(taken)
            thread.start()
            with sdlc._hand_slot(repo, HAND_TWO, NAME, 60) as (slot, waited):
                assert (slot, waited) == (1, 0.0)
        finally:
            thread.join(timeout=30)
            os.close(taken)
        assert capsys.readouterr().err == ""
        assert _ticket_count(repo) == 0


    def test_a_hand_gate_with_no_turn_free_never_reads_memory(repo, capsys, monkeypatch) -> None:
        """355 R10: `_hand_slot()` as `machine_slots()`: with the only gate turn held and the rest of
        the pool free, it waits on the slot and gives up on it, never reading memory."""

### Call 34

Command:
    uv run --group dev python - <<'PYEOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new, n in pairs:
            assert s.count(old) == n, (path, old, s.count(old))
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("tests/test_hand_gate.py", [
    ("""# A pool of one slot, as `sdlc._machine_at()` gives it, or of two with two gate turns, each gate
    # weighing one: built by hand, since no config sets the turns now (475), to keep `_hand_slot()`'s
    # slot code exercised past one turn.
    """, """# A pool of one slot, as `sdlc._machine_at()` gives it, or of two, each gate weighing one on the
    # one turn, slot 0 (475, 481): built by hand, to keep `_hand_slot()`'s slot code exercised past
    # one slot.
    """, 1),
    ("factory.machine_of(1, 1)", "factory.machine_of(1)", 1),
    ("mod.machine_of(1, 1)", "mod.machine_of(1)", 1),
    ('''    """317, for 309 R12: `_hand_slot()` as `machine_slots()`: two slots, one held, a live ticket
        ahead dropped just after the hand gate's own appears. Within `SLOT_GRACE` it takes the free slot
        with no wait and says nothing; with no grace it would say it waits."""
        monkeypatch.setattr(sdlc, "SLOT_GRACE", 5.0)
        where = _common(repo)
        taken = os.open(where / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)''',
    '''    """317, for 309 R12: `_hand_slot()` as `machine_slots()`: two slots, the one past the turn
        held, a live ticket ahead dropped just after the hand gate's own appears. Within `SLOT_GRACE`
        it takes the free turn with no wait and says nothing; with no grace it would say it waits."""
        monkeypatch.setattr(sdlc, "SLOT_GRACE", 5.0)
        where = _common(repo)
        taken = os.open(where / sdlc.SLOT_NAME.format(1), os.O_RDWR | os.O_CREAT, 0o644)''', 1),
    ('''        with sdlc._hand_slot(repo, HAND_TWO, NAME, 60) as (slot, waited):
                assert (slot, waited) == (1, 0.0)''', '''        with sdlc._hand_slot(repo, HAND_TWO, NAME, 60) as (slot, waited):
                assert (slot, waited) == (0, 0.0)''', 1),
    ('''    for slots, jobs in ((1, 1), (10, 1), (10, 3)):''', '''    for slots in (1, 10, 64):''', 1),
    ('''        seen.append((ours["slots"], ours["gate_jobs"], ours["gate_weight"]))
        assert seen == [*[(12, 1, 9)] * 9, (4, 1, 3), (20, 1, 15), *[(12, 1, 9)] * 5]  # fmt: skip''',
    '''        assert "gate_jobs" not in ours, text
            seen.append((ours["slots"], ours["gate_weight"]))
        assert seen == [*[(12, 9)] * 9, (4, 3), (20, 15), *[(12, 9)] * 5]  # fmt: skip''', 1),
    ])
    edit("tests/test_factory_gate.py", [("factory.machine_of(1, 1)", "factory.machine_of(1)", 1)])
    edit("tests/test_gate_queue.py", [("factory.machine_of(1, 1)", "factory.machine_of(1)", 2),
      ("under `gate_jobs = 1` before", "under the one turn before", 1)])
    edit("tests/test_factory_park.py", [("under `gate_jobs = 1` before", "under the one turn before", 1)])
    edit("tests/test_factory_ui.py", [('''    jobs = factory.machine_of(1)["gate_jobs"]
    ''', "", 1)])
    edit("tests/test_modules.py", [("""pass it the share of
        `gate_jobs`, one argument;""", """pass it the share, one
        argument;""", 1)])
    PYEOF
    grep -n "\bjobs\b" tests/test_factory_ui.py tests/test_hand_gate.py tests/test_machine.py tests/test_gate_queue.py tests/test_factory_park.py tests/test_factory_gate.py; sed -n 35,42p tests/test_factory_park.py
Exit: 0
Output:
    @pytest.fixture(autouse=True)
    def _one_slot(monkeypatch) -> None:
        """A pool of one slot unless a test sets `[machine] slots` (355): every gate here weighs 1, as
        under the one turn before the machine's budget, whatever this machine's cores."""
        monkeypatch.setattr(factory, "usable_cores", lambda: 1)

### Call 35

Command:
    uv run --group dev python - <<'PYEOF'
    from pathlib import Path
    for f in ("tests/test_factory_park.py", "tests/test_gate_queue.py"):
        p = Path(f); s = p.read_text(encoding="utf-8")
        old = "every gate here weighs 1, as\n    under the one turn before the machine's budget, whatever this machine's cores."
        assert s.count(old) == 1, f
        s = s.replace(old, "every gate here weighs 1, as\n    before the machine's budget, whatever this machine's cores.")
        p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev ruff format . && uv run --group dev ruff check . && git diff --stat
Exit: 0
Output:
    1 file reformatted, 423 files left unchanged
    E501 Line too long (118 > 100)
       --> plugins/factory/scripts/evidence.py:773:101
        |
    771 |     """Whether `command`, read so far, goes on past its last line, as the shell would read it
    772 |     (263): a `\\` ending it, a `'`, `"` or `$'` quote not yet closed, by the quote rules
    773 |     `command_parts()` applies (`$'…'` by ANSI-C's, 481), or an unquoted `<<WORD` heredoc whose body no line `WORD` has
        |                                                                                                     ^^^^^^^^^^^^^^^^^^
    774 |     ended yet (any indentation of that line allowed, since a reply may indent its citation)."""
    775 |     quote, ends = "", []
        |

    Found 1 error.

### Call 36

Command:
    grep -n "split at an unquoted" plugins/factory/scripts/evidence.py; sed -n 1,80p plugins/factory/scripts/evidence.py | grep -n "splitlines\|quote\|ANSI\|\$'" 
Exit: 0
Output:
    883:    its pipeline stages and chained commands, split at an unquoted `|`, `&&`, `||`, `;` or

### Call 37

Command:
    sed -n 881,887p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    def command_parts(command: str) -> list[tuple[str, str]]:
        """A call's parts (249), each as `(separator before it, text)`, the first's separator `""`:
        its pipeline stages and chained commands, split at an unquoted `|`, `&&`, `||`, `;` or
        newline, an escaped or quoted one no split. A comment, from an unquoted `#` at a part's start
        or after whitespace, ends at its newline (356): its text is no part, a line holding only a
        comment adds none, and the lines after it split as they would without it. A line holding only
        whitespace (414) is no part either: it ends one as the newline before it does. A heredoc

### Call 38

Command:
    uv run --group dev ruff format . && uv run --group dev ruff check .
Exit: 0
Output:
    424 files left unchanged
    All checks passed!

### Call 39

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_factory_loop.py tests/test_board.py tests/test_unrun.py tests/test_modules.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_setup_lifecycle.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  3%]
    ........................................................................ [  6%]
    ........................................................................ [  9%]
    ........................................................................ [ 13%]
    ........................................................................ [ 16%]
    ........................................................................ [ 19%]
    ........................................................................ [ 23%]
    ...........................................................
    Command did not complete within its 900s timeout and was moved to the background (ID: bw1sppw89). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-481-ansi-c-split-and-gate-jobs-p

### Call 40

Command:
    grep -rn "gate_weight" docs plugins/factory/*.md README.md AGENTS.md | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 41

Command:
    for i in $(seq 60); do grep -q "passed\|failed\|error" /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-481-ansi-c-split-and-gate-jobs-param/6ddf0287-92a1-4ac3-8205-fd19601cf1b4/tasks/bw1sppw89.output && break; sleep 5; done; tail -c 1500 /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-481-ansi-c-split-and-gate-jobs-param/6ddf0287-92a1-4ac3-8205-fd19601cf1b4/tasks/bw1sppw89.output
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  3%]
    ........................................................................ [  6%]
    ........................................................................ [  9%]
    ........................................................................ [ 13%]
    ........................................................................ [ 16%]
    ........................................................................ [ 19%]
    ........................................................................ [ 23%]
    ...........................................................

### Call 42

Command:
    ps -eo pid,etime,pcpu,command | grep -i "pytest\|python" | grep -v grep | head -20; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    20399    11:53:20  33.9 <home>/.cache/uv/environments-v2/sdlc-37e46f307de2b8e8/bin/python3 <path-to-clone>/scripts/sdlc.py board --port 5170
    36245       32:32   0.0 /bin/zsh -c source <home>/.claude/shell-snapshots/snapshot-zsh-tigovfqaoqyi.sh 2>/dev/null || true && \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_QUOTES NO_EQU
    36382       32:31   0.0 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python3 <path-to-clone>/plugins/factory/scripts/factory.py agent 481 --task build
    37365       32:30   0.0 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python3 <path-to-clone>/plugins/factory/scripts/factory.py command-run --root <path-to-clone>/.c
    37489       32:30   0.0 <home>/.local/share/uv/tools/ucode/bin/python3 <home>/.local/bin/ucode mcp web-search
    48646       20:16   0.0 <home>/.local/bin/uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py command-run --root <path-to-clone>/.claude/worktrees/481-ansi-c-s
    48649       20:16   0.0 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python3 <path-to-clone>/plugins/factory/scripts/factory.py command-run --root <path-to-clone>/.c
    48681       20:16   0.0 /bin/zsh -c source <home>/.claude/shell-snapshots/snapshot-zsh-oqevwebzxrda.sh 2>/dev/null || true && { \builtin shopt -u extglob failglob || \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL
    48685       20:16   0.0 uv run --group dev pytest -q -n 1 tests/test_machine.py tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_factory_loop.py tests
    48688       20:16   0.0 <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param/.venv/bin/python <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param/.venv/bin
    48701       20:16   0.3 <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    81758 01-08:14:19   0.0 /Applications/Dropbox.app/Contents/MacOS/Dropbox -type:crashpad-handler --no-upload-gzip --no-rate-limit --capture-python --no-identify-client-via-url --database=<home>/.dropbox/Crashpad --metrics-dir=0 --u
    81763 01-08:14:19   0.0 /Applications/Dropbox.app/Contents/MacOS/Dropbox -type:exit-monitor -method:collectupload -python-version:3.11.18 -process-type:main -session-token:<redacted> -target-handle:81558 -target-shutdown-event:4 -target-res
    61882 01-22:03:53   0.0 <home>/.local/share/uv/tools/ucode/bin/python3 <home>/.local/bin/ucode mcp web-search
    SDLC_CPUS=1

### Call 43

Command:
    kill 48688 48701 2>/dev/null; cd <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param && uv run --group dev python -c "import pytest_timeout" 2>&1 | tail -1
Exit: 0
Output:
    ModuleNotFoundError: No module named 'pytest_timeout'

### Call 44

Command:
    timeout 600 uv run --group dev pytest -v -p no:xdist tests/test_machine.py > /tmp/481/machine.log 2>&1; echo "rc=$?"; tail -5 /tmp/481/machine.log
Exit: 0
Output:
    rc=127
    (eval):1: command not found: timeout

### Call 45

Command:
    (uv run --group dev pytest -v -p no:xdist tests/test_machine.py > /tmp/481/machine.log 2>&1 &) ; for i in $(seq 60); do grep -qE "[0-9]+ (passed|failed)" /tmp/481/machine.log && break; sleep 3; done; tail -3 /tmp/481/machine.log
Exit: 0
Output:
    tests/test_machine.py::test_process_list_reads_ps PASSED                 [100%]

    ======================== 429 passed in 72.15s (0:01:12) ========================

### Call 46

Command:
    (uv run --group dev pytest -v -p no:xdist tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py > /tmp/481/rest.log 2>&1 &) ; for i in $(seq 90); do grep -qE "[0-9]+ (passed|failed)" /tmp/481/rest.log && break; sleep 3; done; tail -4 /tmp/481/rest.log
Exit: 0
Output:
    tests/test_gate_queue.py::test_a_dead_ticket_is_ignored_and_cleared PASSED [ 37%]
    tests/test_gate_queue.py::test_nothing_preempts_a_running_gate PASSED    [ 38%]
    tests/test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue PASSED [ 38%]
    tests/test_gate_queue.py::test_an_uncontested_gate_starts_as_before

### Call 47

Command:
    grep -n "def test_an_uncontested_gate_starts_as_before" -A30 tests/test_gate_queue.py; git diff tests/test_gate_queue.py | head -60
Exit: 0
Output:
    @@ -292,7 +292,7 @@ def test_a_waiting_gate_leaves_a_ticket_and_takes_it_away(tmp_path, monkeypatch)
         monkeypatch.setattr(factory, "memory_pressure", lambda: True)
         with (
             pytest.raises(factory.MemoryWaitExpired),
    -        factory.machine_slots(root, factory.machine_of(1, 1), NAME),
    +        factory.machine_slots(root, factory.machine_of(1), NAME),
         ):
             pass
         assert _tickets(root) == [], "a memory wait that expired left its ticket"
    @@ -301,7 +301,7 @@ def test_a_waiting_gate_leaves_a_ticket_and_takes_it_away(tmp_path, monkeypatch)
             raise RuntimeError("boom")

         monkeypatch.setattr(factory, "_short_of_memory", boom)
    -    with pytest.raises(RuntimeError), factory.machine_slots(root, factory.machine_of(1, 1), NAME):
    +    with pytest.raises(RuntimeError), factory.machine_slots(root, factory.machine_of(1), NAME):
             pass
         assert _tickets(root) == [], "an exception left its ticket"

    @@ -420,7 +420,7 @@ def test_a_dead_ticket_is_ignored_and_cleared(tmp_path) -> None:
         dead = common / factory.TICKET_NAME.format("1-deadbeef")

### Call 48

Command:
    git diff -U0 tests | grep -E "^-" | grep -E "machine_of\([^)]*, *[2-9]|, [2-9]\)|gate_jobs\": [2-9]|, (jobs|gate_jobs)" ; grep -n "def _take_ticket" -A3 plugins/factory/scripts/factory.py
Exit: 0
Output:
    -    assert mod.take_plan([_t("g", "gate", need)], "g", free, slots, jobs) is None, "no turn field"
    -        got = mod.slot_pick(kind, slots, set(range(slots)), slots, jobs, turn=False)
    -        assert got == mod.slot_pick("accept", slots, set(range(slots)), slots, jobs), kind
    -    assert mod.slot_pick("gate", 1, turns, slots, jobs, turn=False) == [min(turns)]
    -@pytest.mark.parametrize(("slots", "jobs"), [(4, 1), (8, 2), (10, 3)])
    -def test_gate_jobs_still_bounds_the_gates_at_once(tmp_path, monkeypatch, slots, jobs) -> None:
    -    machine = factory.machine_of(slots, jobs)
    -@pytest.mark.parametrize(("slots", "jobs"), [(1, 1), (4, 1), (10, 1), (10, 2), (16, 1)])
    -def test_agents_never_fill_the_room_a_check_needs(tmp_path, monkeypatch, slots, jobs) -> None:
    -    machine = factory.machine_of(slots, jobs)
    -    def place(fds, queue, mine, slots, gate_jobs, strict):
    -        return real(fds, queue, mine, slots, gate_jobs, False)
    -    machine = factory.machine_of(10, 3)
    -    assert mod.take_plan([ahead, _t("c", "accept", 7)], "c", every, 10, 1) == list(range(3, 10))
    -    assert mod.take_plan([ahead, _t("c", "accept", 8)], "c", every, 10, 1) is None
    -    assert mod.take_plan([held, _t("c", "accept", 8)], "c", every, 10, 1) == list(range(2, 10))
    6565:def _take_ticket(
    6566-    where: Path, change: str, level: str, dependents: int, kind: str = "gate", weight: int = 1,
    6567-    turn: bool = True,
    6568-) -> tuple[str, int]:  # fmt: skip

### Call 49

Command:
    grep -n "machine_of(2)" tests/*.py; sed -n 496,520p tests/test_gate_queue.py
Exit: 0
Output:
            factory._drop_ticket(where, token, fd)

        thread = threading.Thread(target=drop)
        try:
            assert factory._try_lock(taken)
            thread.start()
            with factory.machine_slots(root, factory.machine_of(2), NAME) as (slot, waited):
                assert (slot, waited) == (1, 0.0)
        finally:
            thread.join(timeout=30)
            os.close(taken)
        assert capsys.readouterr().err == ""
        assert _tickets(root) == []


    SLOT_LINE = f"{NAME}: waiting for a gate slot (1 of 1 in use)"
    MEMORY_LINE = f"{NAME}: waiting for memory (the machine reports memory pressure)"


    def test_a_gate_behind_the_head_waits_on_memory(tmp_path, capsys, monkeypatch) -> None:

### Call 50

Command:
    pkill -f "pytest -v -p no:xdist tests/test_hand_gate.py" ; uv run --group dev python - <<'PYEOF'
    from pathlib import Path
    p = Path("tests/test_gate_queue.py"); s = p.read_text(encoding="utf-8")
    pairs = [
    ('''    """R12: alone with a free slot, or with a slot to spare for every ticket ahead, a gate takes a
        slot with no wait and says nothing."""
        root = _repo(tmp_path)
        with factory.machine_slots(root, factory.machine_of(1), NAME) as (slot, waited):
            assert (slot, waited) == (0, 0.0)
        where = _common(root)
        token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
        try:
            with factory.machine_slots(root, factory.machine_of(2), NAME) as (slot, waited):
                assert slot in (0, 1) and waited == 0.0''',
    '''    """R12: alone with a free slot, or with a slot to spare for every ticket ahead (an agent's,
        which takes the top slot, leaving the turn, 481), a gate takes a slot with no wait and says
        nothing."""
        root = _repo(tmp_path)
        with factory.machine_slots(root, factory.machine_of(1), NAME) as (slot, waited):
            assert (slot, waited) == (0, 0.0)
        where = _common(root)
        token, fd = factory._take_ticket(where, "009-ahead", "land", 0, "agent")
        try:
            with factory.machine_slots(root, factory.machine_of(2), NAME) as (slot, waited):
                assert (slot, waited) == (0, 0.0)'''),
    ('''    """317, for R12: two slots, one held; a live ticket ahead, dropped just after the gate's own
        appears, as a gate ahead that has taken its slot drops its ticket a moment later. Within
        `SLOT_GRACE` the gate takes the free slot with no wait and says nothing; with no grace it would
        say it waits."""
        monkeypatch.setattr(factory, "SLOT_GRACE", 5.0)
        root = _repo(tmp_path)
        where = _common(root)
        taken = os.open(where / factory.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)''',
    '''    """317, for R12: two slots, the one past the turn held; a live ticket ahead, dropped just after
        the gate's own appears, as a gate ahead that has taken its slot drops its ticket a moment
        later. Within `SLOT_GRACE` the gate takes the free turn with no wait and says nothing; with no
        grace it would say it waits."""
        monkeypatch.setattr(factory, "SLOT_GRACE", 5.0)
        root = _repo(tmp_path)
        where = _common(root)
        taken = os.open(where / factory.SLOT_NAME.format(1), os.O_RDWR | os.O_CREAT, 0o644)'''),
    ('''        with factory.machine_slots(root, factory.machine_of(2), NAME) as (slot, waited):
                assert (slot, waited) == (1, 0.0)''', '''        with factory.machine_slots(root, factory.machine_of(2), NAME) as (slot, waited):
                assert (slot, waited) == (0, 0.0)'''),
    ]
    for old, new in pairs:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    PYEOF
    uv run --group dev pytest -q -p no:xdist tests/test_gate_queue.py -k "uncontested or grace_keeps" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 96 deselected in 0.26s

### Call 51

Command:
    (uv run --group dev pytest -v -p no:xdist tests/test_hand_gate.py tests/test_gate_queue.py tests/test_factory_gate.py tests/test_factory_park.py tests/test_factory_ui.py tests/test_factory_loop.py tests/test_board.py tests/test_unrun.py tests/test_modules.py tests/test_setup_lifecycle.py > /tmp/481/rest.log 2>&1 &) ; for i in $(seq 130); do grep -qE "[0-9]+ (passed|failed)" /tmp/481/rest.log && break; sleep 3; done; tail -4 /tmp/481/rest.log
Exit: 0
Output:
    tests/test_board.py::test_an_owed_deploy_stripes_as_needs_you[owed-deploy \xb7 your steps] PASSED [ 76%]
    tests/test_board.py::test_an_owed_deploy_stripes_as_needs_you[failed-deploy \xb7 failed] PASSED [ 77%]
    tests/test_board.py::test_an_owed_deploy_stripes_as_needs_you[pending-deploy \xb7 pending] PASSED [ 77%]
    tests/test_board.py::test_a_failed_deploy_card_names_the_owed_marker

### Call 52

Command:
    for i in $(seq 130); do grep -qE "[0-9]+ (passed|failed)" /tmp/481/rest.log && break; sleep 3; done; grep -E "FAILED|ERROR" /tmp/481/rest.log | head; tail -2 /tmp/481/rest.log
Exit: 0
Output:
    ================= 1409 passed, 68 skipped in 350.93s (0:05:50) =================

### Call 53

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check .
Exit: 0
Output:
    424 files already formatted
    All checks passed!

### Call 54

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_evidence_record.py -k "ansi_c_word_splits or line_break_inside or line_separator or ansi_c or round_trips"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 92 deselected in 1.65s

### Call 55

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "no_slot_function_takes_gate_jobs or one_gate_fits or one_turn_bounds or fixed_weight_still_waits or weight_copies or step_weights"
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed, 410 deselected in 8.44s

### Call 56

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 481
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/481-ansi-c-split-and-gate-jobs-param/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 6ddf0287-92a1-4ac3-8205-fd19601cf1b4
Task: mend
Replaced: 24cf7b17a6c0640a

### Call 1

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_gate_queue.py -k "uncontested or grace_keeps"
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 96 deselected in 37.81s

### Call 2

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_hand_gate.py -k "grace or machine_copies or reads_the_machine"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 88 deselected in 31.03s

