# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ec903f35-310d-4b57-b4c6-4872024a1014
Task: build

### Call 1

Command:
    ls .sdlc/work/263-multiline-evidence && cat .sdlc/work/263-multiline-evidence/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      match and `_part_run()`'s by their place in the record, instead of preferring the whole call.
    - In `_part_exit()`, read a pipeline under `set -o pipefail` as telling for each stage; without it,
      keep refusing, and word the refusal to name the pipe and the two ways to cite it.
    - One sentence in `reviewer-behaviour.md`'s, `builder.md`'s and `resolver.md`'s `## Evidence`
      instructions.
    - Build on 259's wording in the refusal (`depends_on: [259]`).

    ## Constraints

    - Evidence is judged only against the session's own record (244); this changes how a citation is
      read, never what passes.
    - A fence still ends the section only outside a fence, as today.

    ## Open questions

    - Is `set -o pipefail` worth reading at all, or is "run it unpiped" the one way to cite a check?
    ?? .sdlc/work/263-multiline-evidence/
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands

### Call 2

Command:
    grep -n "def cited_commands\|def evidence_problems\|def _part_run\|def _part_exit\|def command_parts\|def session_calls\|def _norm\|pipefail" plugins/factory/scripts/factory.py; ls .sdlc/work/263-multiline-evidence/runs
Exit: 0
Output:
    2245:def cited_commands(text: str) -> list[str] | None:
    2271:def command_parts(command: str) -> list[tuple[str, str]]:
    2327:def _part_exit(parts: list[tuple[str, str]], i: int, exit: int) -> int | None:
    2346:def _part_run(calls: list[dict], key: str) -> tuple[dict, int | None] | None:
    2396:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    5942:def session_calls(stdout: str) -> list[dict] | None:
    builder.sessions

### Call 3

Command:
    sed -n 2200,2480p plugins/factory/scripts/factory.py
Exit: 0
Output:
        and `_placeholders()`, each credential redacted (`redacted_calls()`), vouched for before it is
        written. Raises OSError when it can't: no
        record for that reply, or one already there the script didn't write, which it never vouches
        for by adding to it."""
        path = evidence_record(folder, target)
        if path is None:
            raise OSError(f"{target.relative_to(folder).as_posix()} has no evidence record")
        before = path.read_text(encoding="utf-8") if path.is_file() else ""
        if before and not vouched(root, folder, path):
            raise OSError(f"{path.relative_to(folder).as_posix()} isn't a record the script wrote")
        if not before:
            name = target.relative_to(folder).as_posix()
            before = f"# Evidence: {name}\n\n{EVIDENCE_NOTE}\n\n"
        k = sum(1 for line in before.splitlines() if line.startswith("## Run ")) + 1
        told = evidence_run_text(k, session, task, redacted_calls(calls))
        run = _placeholders(_own_folder(told, folder.name), root)
        text = before + run
        _vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

### Call 4

Command:
    grep -n "RUNS_THE_CHANGE\b" plugins/factory/scripts/factory.py | head; grep -n "^def \|^    def " tests/test_evidence_record.py | head -100; wc -l tests/test_evidence_record.py
Exit: 0
Output:
    429:def factory_records_of(folder: Path) -> list[Path]:
    441:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    445:def _judged(tmp_path, rel: str, reply: str, *runs: list[dict], role: str = "builder"):
    462:def test_read_evidence_has_one_caller() -> None:
    482:def test_a_typed_exit_never_passes(tmp_path, capsys, monkeypatch) -> None:
    495:def test_a_command_never_run_is_named(tmp_path) -> None:
    527:def test_a_behaviour_check_s_red_is_not_a_stop(tmp_path) -> None:
    545:def test_a_citation_matches_whole_commands_and_the_last_run_wins(tmp_path) -> None:
    550:    def judged(cited: str, *runs: list[dict]) -> list[str]:
    578:def test_without_a_record_the_old_rules_apply(tmp_path) -> None:
    605:def test_the_evidence_prompts_ask_for_citations() -> None:
    630:def test_a_call_splits_into_its_parts() -> None:
    650:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    655:def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    681:def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    716:def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:
    733:def test_a_negated_citation_expects_a_non_zero_exit(tmp_path) -> None:
    765:def test_a_negated_citation_of_a_part(tmp_path) -> None:
    784:def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
         796 tests/test_evidence_record.py

### Call 5

Command:
    sed -n 1,30p tests/test_evidence_record.py; sed -n 429,796p tests/test_evidence_record.py
Exit: 0
Output:
        negated = _call(f"cd wt && {cited}", 0)
        assert _parted(tmp_path, cited, [negated]) == []
        assert "doesn't tell" in _parted(tmp_path, cited, [{**negated, "exit": 1}])[0]
        assert _parted(tmp_path, cited, [_call(ABSENT, 0)], "behaviour") == []


    @pytest.mark.portable
    def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
        """257 R12: a round's answered record is one the ledger vouches for, so the landing names one
        the script didn't write, and not one it did."""
        assert "build/round-*.answered.md" in factory.RECORD_GLOBS
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 2)
        report = folder / "build" / "round-2.md"
        assert factory.record_answer(root, folder, report, "D1", None)
        assert factory.landing.forged_records(root, folder) == []
        record = folder / "build" / "round-2.answered.md"
        record.write_text(record.read_text(encoding="utf-8").replace("D1", "D9"), encoding="utf-8")
        assert factory.landing.forged_records(root, folder) == ["build/round-2.answered.md"]

### Call 6

Command:
    grep -rn "_part_run\|_part_exit\|_expected_run\|cited_commands\|doesn't tell" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/2[0-5]" | grep -v "^./.sdlc/work/26[0-2]"; grep -n "Evidence\|unpiped" plugins/factory/agents/{builder,resolver,reviewer-behaviour}.md
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py
    plugins/factory/agents/reviewer-behaviour.md:95:run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`,
    plugins/factory/agents/reviewer-behaviour.md:97:one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    plugins/factory/agents/resolver.md:57:**End it with `## Evidence`:** every command a claim above rests on, each on a `$ ` line, written
    plugins/factory/agents/resolver.md:59:exit and output from your session itself, so run a cited command unpiped: a pipe's exit is its
    plugins/factory/agents/resolver.md:64:## Evidence
    plugins/factory/agents/builder.md:221:**End it with `## Evidence`:** every command a claim above rests on (the tests you ran, anything
    plugins/factory/agents/builder.md:224:keeps its output's tail beside your report, so run a cited command unpiped: a pipe's exit is its
    plugins/factory/agents/builder.md:229:## Evidence

### Call 7

Command:
    grep -rn "_part_run\|_part_exit\|_expected_run\|cited_commands\|doesn't tell" plugins scripts tests docs | grep -v "^plugins/factory/scripts/factory.py:2[234]"; sed -n 90,102p plugins/factory/agents/reviewer-behaviour.md; sed -n 55,70p plugins/factory/agents/resolver.md; sed -n 219,245p plugins/factory/agents/builder.md
Exit: 0
Output:
    keeps its output's tail beside your report, so run a cited command unpiped: a pipe's exit is its
    last stage's. Run each command you'll cite as its own call, or join them with `&&`, never `;`
    (a `;` chain's exit is its last command's alone), and cite each exactly as it ran.

    ```
    ## Evidence

    $ uv run pytest -q tests/test_drafts.py
    $ uv run ruff check src/drafts.py
    ```

    Claim no result this section doesn't cite: "the suite passes" with no `$` line for it is a claim,
    not a result. The script checks each cited command against your session's last run of it, and
    stops the run on one you never ran, one whose last run has no exit (run in the background, or
    refused) and one whose last run failed; so cite what your claims rest on, and say a failure you
    meant to see (a test red before its fix) in the report above. A check whose success is a non-zero
    exit, as a check that something is gone, you run and cite negated,
    `! git grep -n "<old name>" -- docs`: it passes when nothing matches and fails while a match
    remains. A command a hook refused never ran, so it is no `$ ` line: say so in the report above,
    with the hook's message. A report without this section stops the run too.

### Call 8

Command:
    cat >> tests/test_evidence_record.py <<'PYEOF'


    # ---------------------------------------------------------------- 263: what actually ran

    PROBE = 'python3 -I -c "\nimport json\nprint(json.dumps({1: 2}))\nprint(\'done\')\n"'


    def test_a_multi_line_citation_reads_as_it_ran(tmp_path) -> None:
        """263: a citation whose quote or heredoc is still open at a line's end reads on until it
        closes, and matches the record as run; one the record doesn't hold still never ran; the
        citation after it is read on its own."""
        heredoc = "cat <<'EOF' > a.txt\none $x\n## not a heading\nEOF"
        single = "sh -c '\necho \"one\"\necho two\n'"
        calls = [_call(PROBE, 0), _call(heredoc, 0), _call(single, 0), _call("git status", 0)]
        indented = PROBE.replace("\n", "\n  ")
        for cited in (PROBE, indented, heredoc, single, "cat <<-EOF\n\tx\n\tEOF"):
            reply = f"Done.\n\n## Evidence\n\n$ {cited}\n$ git status\n"
            found = _judged(tmp_path, "build/round-1.md", reply,
                            [*calls, _call("cat <<-EOF\n\tx\n\tEOF", 0)])  # fmt: skip
            assert found == [], (cited, found)
        assert factory.cited_commands(f"## Evidence\n\n$ {PROBE}\n$ git status\n") == [
            PROBE, "git status"
        ]  # fmt: skip
        other = PROBE.replace("done", "gone")
        found = _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {other}\n", calls)
        assert len(found) == 1 and "the session never ran it" in found[0], found
        found = _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {PROBE}\n", [])
        assert len(found) == 1 and "the session never ran it" in found[0], found
        assert factory.cited_commands('## Evidence\n\n$ echo "a\\"\nb"\n$ ls\n') == [
            'echo "a\\"\nb"', "ls"
        ], "an escaped quote leaves it open"
        assert factory.cited_commands("## Evidence\n\n$ echo it\\'s\n$ ls\n") == ["echo it\\'s", "ls"]
    PYEOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k multi_line
Exit: 1
Output:
            indented = PROBE.replace("\n", "\n  ")
            for cited in (PROBE, indented, heredoc, single, "cat <<-EOF\n\tx\n\tEOF"):
                reply = f"Done.\n\n## Evidence\n\n$ {cited}\n$ git status\n"
                found = _judged(tmp_path, "build/round-1.md", reply,
                                [*calls, _call("cat <<-EOF\n\tx\n\tEOF", 0)])  # fmt: skip
    >           assert found == [], (cited, found)
    E           AssertionError: ('python3 -I -c "
    E             import json
    E             print(json.dumps({1: 2}))
    E             print(\'done\')
    E             "', ['build/round-1.md: `python3 -I -c "`: the session never ran it; it ran `python3 -I -c " import json print(json.dumps({1: 2})) print(\'done\') "`'])
    E           assert ['build/round...\'done\') "`'] == []
    E
    E             Left contains one more item: 'build/round-1.md: `python3 -I -c "`: the session never ran it; it ran `python3 -I -c " import json print(json.dumps({1: 2})) print(\'done\') "`'
    E             Use -v to get more diff

    tests/test_evidence_record.py:816: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_multi_line_citation_reads_as_it_ran
    1 failed, 28 deselected in 2.19s

### Call 9

Command:
    python3 - <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''def cited_commands(text: str) -> list[str] | None:
        """The commands a reply's `## Evidence` cites, in order, each once: every `$ <command>` line
        from the heading to the next `## ` heading outside a fence, or the reply's end, a line ending
        in `\\\\` continued onto the next. None when the reply has no `## Evidence`."""
    '''
    assert old in s
    new = '''HEREDOC_RE = re.compile(r"<<(-?)\\s*(['\\"]?)([A-Za-z_][\\w.-]*)\\2")


    def _still_open(command: str) -> bool:
        """Whether `command`, read so far, goes on past its last line, as the shell would read it
        (263): a `\\\\` ending it, a `'` or `"` quote not yet closed, by the quote rules
        `command_parts()` applies, or an unquoted `<<WORD` heredoc whose body no line `WORD` has
        ended yet (any indentation of that line allowed, since a reply may indent its citation)."""
        quote, ends = "", []
        for line in command.split("\\n"):
            if ends:
                if line.strip() == ends[0]:
                    ends.pop(0)
                continue
            i, n = 0, len(line)
            while i < n:
                ch = line[i]
                if quote == "'":
                    quote = "" if ch == "'" else quote
                elif ch == "\\\\":
                    i += 1
                elif quote == '"':
                    quote = "" if ch == '"' else quote
                elif ch in "'\\"":
                    quote = ch
                elif line.startswith("<<", i) and not line.startswith("<<<", i):
                    if m := HEREDOC_RE.match(line, i):
                        ends.append(m.group(3))
                        i = m.end() - 1
                elif ch == "#" and (i == 0 or line[i - 1].isspace()):
                    break
                i += 1
        return bool(quote or ends or command.rstrip(" \\t").endswith("\\\\"))


    def cited_commands(text: str) -> list[str] | None:
        """The commands a reply's `## Evidence` cites, in order, each once: every `$ <command>` line
        from the heading to the next `## ` heading outside a fence, or the reply's end, read on
        through the lines after it while it is still open (`_still_open()`: a `\\\\` at its end, a
        quote or a heredoc not yet closed, 263). None when the reply has no `## Evidence`."""
    '''
    s = s.replace(old, new)
    old2 = '''        if going_on:
                cited[-1] += "\\n" + line
                going_on = s.endswith("\\\\")
                continue'''
    assert old2 in s
    s = s.replace(old2, '''        if going_on:
                cited[-1] += "\\n" + line
                going_on = _still_open(cited[-1])
                continue''')
    old3 = '''            cited.append(s[2:])
                going_on = s.endswith("\\\\")'''
    assert old3 in s
    s = s.replace(old3, '''            cited.append(s[2:])
                going_on = _still_open(cited[-1])''')
    p.write_text(s)
    PYEOF
    grep -n "^import re\|^import" plugins/factory/scripts/factory.py | head; sed -n '/^HEREDOC_RE/,/^def cited_commands/p' plugins/factory/scripts/factory.py
Exit: 0
Output:
                ch = line[i]
                if quote == "'":
                    quote = "" if ch == "'" else quote
                elif ch == "\\":
                    i += 1
                elif quote == '"':
                    quote = "" if ch == '"' else quote
                elif ch in "'\"":
                    quote = ch
                elif line.startswith("<<", i) and not line.startswith("<<<", i):
                    if m := HEREDOC_RE.match(line, i):
                        ends.append(m.group(3))
                        i = m.end() - 1
                elif ch == "#" and (i == 0 or line[i - 1].isspace()):
                    break
                i += 1
        return bool(quote or ends or command.rstrip(" \t").endswith("\\"))


    def cited_commands(text: str) -> list[str] | None:

### Call 10

Command:
    python3 - <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''            elif line.startswith("<<", i) and not line.startswith("<<<", i):
                    if m := HEREDOC_RE.match(line, i):
                        ends.append(m.group(3))
                        i = m.end() - 1'''
    new = '''            elif line.startswith("<<<", i):
                    i += 2
                elif m := HEREDOC_RE.match(line, i):
                    ends.append(m.group(3))
                    i = m.end() - 1'''
    assert old in s
    p.write_text(s.replace(old, new))
    PYEOF
    sed -i '' 's|    assert factory.cited_commands("## Evidence\\n\\n$ echo it\\\\'"'"'s\\n$ ls\\n") == \["echo it\\\\'"'"'s", "ls"\]|&\n    assert factory.cited_commands("## Evidence\\n\\n$ cat <<< \\"x\\"\\n$ ls\\n") == ['"'"'cat <<< "x"'"'"', "ls"]|' tests/test_evidence_record.py
    tail -3 tests/test_evidence_record.py
    uv run --group dev pytest -q tests/test_evidence_record.py -k multi_line
Exit: 0
Output:
        ], "an escaped quote leaves it open"
        assert factory.cited_commands("## Evidence\n\n$ echo it\\'s\n$ ls\n") == ["echo it\\'s", "ls"]
        assert factory.cited_commands("## Evidence\n\n$ cat <<< \"x\"\n$ ls\n") == ['cat <<< "x"', "ls"]
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 28 deselected in 12.73s
    [This command modified 2 files you've previously read: tests/test_evidence_record.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 11

Command:
    cat >> tests/test_evidence_record.py <<'PYEOF'


    def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
        """263: a citation is judged by its latest run, whole or as a part whose exit the call tells:
        a later green `fix && X` clears an earlier red `X`, a later red `X` fails an earlier green
        chain, and a later part whose exit doesn't tell never outranks a whole run."""
        check = "npm run check"
        red, green = _call(check, 2, "1 failed"), _call(check, 0)
        fixed = _call(f"sed -i '' s/a/b/ t.js && {check}", 0)
        assert _parted(tmp_path, check, [red, fixed]) == []
        assert _parted(tmp_path, check, [red], [fixed]) == [], "across the record's runs too"
        assert _parted(tmp_path, check, [fixed, red]) == [
            f"build/round-1.md: `{check}`: its last run exited 2"
        ]
        assert _parted(tmp_path, check, [green, _call(f"{check} | tail -3", 0)]) == []
        assert _parted(tmp_path, check, [red, _call(f"{check} | tail -3", 0)]) == [
            f"build/round-1.md: `{check}`: its last run exited 2"
        ], "an untelling part never clears a red whole run"
        masked = _call(f"cd wt; {check} || true", 0)
        assert _parted(tmp_path, check, [red, masked])[0].endswith("its last run exited 2")
    PYEOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k latest_run
Exit: 1
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-1605/test_the_latest_run_wins_whole0')

        def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
            """263: a citation is judged by its latest run, whole or as a part whose exit the call tells:
            a later green `fix && X` clears an earlier red `X`, a later red `X` fails an earlier green
            chain, and a later part whose exit doesn't tell never outranks a whole run."""
            check = "npm run check"
            red, green = _call(check, 2, "1 failed"), _call(check, 0)
            fixed = _call(f"sed -i '' s/a/b/ t.js && {check}", 0)
    >       assert _parted(tmp_path, check, [red, fixed]) == []
    E       AssertionError: assert ['build/round...run exited 2'] == []
    E
    E         Left contains one more item: 'build/round-1.md: `npm run check`: its last run exited 2'
    E         Use -v to get more diff

    tests/test_evidence_record.py:839: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_latest_run_wins_whole_or_part
    1 failed, 29 deselected in 0.31s

### Call 12

Command:
    python3 - <<'PYEOF'
    from pathlib import Path
    t = Path("tests/test_evidence_record.py")
    s = t.read_text()
    old = '''    assert _parted(tmp_path, check, [red], [fixed]) == [], "across the record's runs too"'''
    new = '''    reply = f"Done.\\n\\n## Evidence\\n\\n$ {check}\\n"
        assert _judged(tmp_path, "build/round-1.md", reply, [red], [fixed]) == [], "across runs too"'''
    assert old in s
    t.write_text(s.replace(old, new))

    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = s[s.index("def _part_run("):s.index("NEGATED = ")]
    new = '''def _part_run(calls: list[dict], key: str) -> tuple[dict, int | None, bool] | None:
        """The last call one of whose parts (`command_parts()`, an echoed exit dropped first) has
        `key`, with or without a `2>&1` that only merges its output, and whose exit tells that part's
        (`_part_exit()`), else the last such call at all (263): `(call, known, piped)`, `known` the
        part's own exit as the call tells it, None when it doesn't or the call has none, `piped` when
        the part is a pipeline's earlier stage. None when no call has such a part."""
        untelling = None
        for call in reversed(calls):
            parts = command_parts(ECHO_EXIT_RE.sub("", call["command"]))
            if len(parts) < 2:
                continue
            for i in reversed(range(len(parts))):
                words = _command_key(parts[i][1]).split()
                if key in (" ".join(words), " ".join(w for w in words if w != "2>&1")):
                    known = None if call["exit"] is None else _part_exit(parts, i, call["exit"])
                    piped = i + 1 < len(parts) and parts[i + 1][0] == "|"
                    if known is not None:
                        return call, known, piped
                    untelling = untelling or (call, None, piped)
        return untelling


    '''
    s = s.replace(old, new)
    old = s[s.index("def _expected_run("):s.index("def _flipped(")]
    new = '''def _expected_run(
        calls: list[dict], key: str
    ) -> tuple[dict | None, tuple[dict, int | None, bool] | None, bool]:
        """The record's latest run of citation `key` (255, 263): `(call, part, flip)`, `call` the last
        call run whole as `key` and `part` None, or `call` None and `part` the last call with `key` as
        a part, as `_part_run()` gives it, whichever ran later; a part whose exit the call doesn't
        tell never outranks a whole run, and is found only when no whole run is. A citation led by
        `NEGATED` expects the command after it to exit non-zero, so it matches a run of that command
        too, `flip` True when the run found is one."""
        bare = key.removeprefix(NEGATED).strip() if key.startswith(NEGATED) else None
        keys = {key: False, **({bare: True} if bare else {})}
        order = {id(call): i for i, call in enumerate(calls)}
        whole = None
        for call in reversed(calls):
            flip = keys.get(_command_key(call["command"]))
            if flip is not None:
                whole = (call, flip)
                break
        found = [(run, keys[k]) for k in keys if (run := _part_run(calls, k)) is not None]
        telling = [(run, flip) for run, flip in found if run[1] is not None]
        if telling:
            part, flip = max(telling, key=lambda x: order[id(x[0][0])])
            if whole is None or order[id(part[0])] > order[id(whole[0])]:
                return None, part, flip
        if whole is not None:
            return whole[0], None, whole[1]
        if not found:
            return None, None, False
        part, flip = max(found, key=lambda x: order[id(x[0][0])])
        return None, part, flip


    '''
    s = s.replace(old, new)
    old = '''            call, known = part
    '''
    assert old in s
    s = s.replace(old, '''            call, known, piped = part
    ''')
    p.write_text(s)
    PYEOF
    uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..............................                                           [100%]
    30 passed in 13.28s

### Call 13

Command:
    cat >> tests/test_evidence_record.py <<'PYEOF'


    def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
        """263: a cited command run piped into another is refused, the pipeline's exit being its last
        stage's, and the refusal names the pipe and both ways to cite it; after an unconditional
        `set -o pipefail` in the same call, every stage's exit is told by the pipeline's."""
        pytest_ = "uv run --group dev pytest -q tests/test_a.py"
        piped = f"{pytest_} 2>&1 | tail -3"
        assert _parted(tmp_path, pytest_, [_call(piped, 0, "1 failed")]) == [
            f"build/round-1.md: `{pytest_}`: it ran only as part of `{piped}`, whose exit is its "
            "pipe's last stage's: run it unpiped, or after `set -o pipefail`"
        ]
        for pipefail in ("set -o pipefail; ", "set -euo pipefail\n", "cd wt; set -o pipefail && "):
            run = _call(f"{pipefail}{piped}", 0)
            assert _parted(tmp_path, pytest_, [run]) == [], pipefail
            assert _parted(tmp_path, pytest_, [{**run, "exit": 1}]) == [
                f"build/round-1.md: `{pytest_}`: its last run exited 1"
            ], pipefail
        for unsure in ("a || set -o pipefail; ", "cd wt && set -o pipefail; ", "set +o pipefail; ",
                       "set -o pipefail | cat; ", "echo set -o pipefail; "):  # fmt: skip
            found = _parted(tmp_path, pytest_, [_call(f"{unsure}{piped}", 0)])
            assert "run it unpiped, or after `set -o pipefail`" in found[0], unsure
        found = _parted(tmp_path, pytest_, [_call(f"{pytest_} && make", 1)])
        assert found[0].endswith("run it on its own, or join it with `&&`"), "no pipe, 259's words"
    PYEOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k piped_part
Exit: 1
Output:
        def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
            """263: a cited command run piped into another is refused, the pipeline's exit being its last
            stage's, and the refusal names the pipe and both ways to cite it; after an unconditional
            `set -o pipefail` in the same call, every stage's exit is told by the pipeline's."""
            pytest_ = "uv run --group dev pytest -q tests/test_a.py"
            piped = f"{pytest_} 2>&1 | tail -3"
    >       assert _parted(tmp_path, pytest_, [_call(piped, 0, "1 failed")]) == [
                f"build/round-1.md: `{pytest_}`: it ran only as part of `{piped}`, whose exit is its "
                "pipe's last stage's: run it unpiped, or after `set -o pipefail`"
            ]
    E       assert ['build/round...it with `&&`'] == ['build/round...-o pipefail`']
    E
    E         At index 0 diff: "build/round-1.md: `uv run --group dev pytest -q tests/test_a.py`: it ran only as part of `uv run --group dev pytest -q tests/test_a.py 2>&1 | tail -3`, whose exit doesn't tell for it: run it on its own, or join i
    E         Use -v to get more diff

    tests/test_evidence_record.py:859: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_piped_part_says_how_to_cite_it
    1 failed, 30 deselected in 0.39s

### Call 14

Command:
    python3 - <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = s[s.index("def _part_exit("):s.index("def _part_run(")]
    new = '''def _pipefail(parts: list[tuple[str, str]], before: int) -> bool:
        """Whether `set -o pipefail` (`-euo pipefail` and the like) is on for part `before` of a
        call (263): set by a part ahead of it that runs whatever came before (every separator up to
        it `;`, or none) and isn't piped itself, and not turned off (`+o pipefail`) since."""
        on = False
        for j in range(before):
            if any(sep not in ("", ";") for sep, _ in parts[1 : j + 1]):
                break
            words = parts[j][1].split()
            if words[:1] != ["set"] or (j + 1 < len(parts) and parts[j + 1][0] == "|"):
                continue
            for flag, word in zip(words, words[1:]):
                if word == "pipefail" and flag[:1] in "-+" and flag.endswith("o"):
                    on = flag[0] == "-"
        return on


    def _part_exit(parts: list[tuple[str, str]], i: int, exit: int) -> int | None:
        """Part `i`'s own exit, when a call of `parts` that exited `exit` tells it (249): the last
        stage of the last command, that command after a `;` or first, has the call's exit; the last
        stage of any command in the `&&` run after the last `;` or `||` exited 0 when the call did.
        Under `set -o pipefail` (`_pipefail()`, 263), every stage of a pipeline is read as its last.
        None for any other part: a pipeline's earlier stage, or a command whose exit was masked."""
        seps = [sep for sep, _ in parts]
        first = i
        while first and seps[first] == "|":
            first -= 1
        if i + 1 < len(parts) and seps[i + 1] == "|":
            if not _pipefail(parts, first):
                return None
            while i + 1 < len(parts) and seps[i + 1] == "|":
                i += 1
        after = [sep for sep in seps[i + 1 :] if sep != "|"]
        if not after and seps[first] in ("", ";"):
            return exit
        if exit == 0 and seps[first] in ("", ";", "&&") and all(sep == "&&" for sep in after):
            return 0
        return None


    '''
    s = s.replace(old, new)
    old = '''            elif known is None:
                    problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
                                    "exit doesn't tell for it: run it on its own, or join it with "
                                    "`&&`")  # fmt: skip'''
    assert old in s
    new = '''            elif known is None and piped:
                    problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
                                    "exit is its pipe's last stage's: run it unpiped, or after "
                                    "`set -o pipefail`")  # fmt: skip
                elif known is None:
                    problems.append(f"{where}: `{shown}`: it ran only as part of `{whole}`, whose "
                                    "exit doesn't tell for it: run it on its own, or join it with "
                                    "`&&`")  # fmt: skip'''
    s = s.replace(old, new)
    p.write_text(s)
    PYEOF
    uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 1
Output:
                "pipe's last stage's: run it unpiped, or after `set -o pipefail`"
            ]
            for pipefail in ("set -o pipefail; ", "set -euo pipefail\n", "cd wt; set -o pipefail && "):
                run = _call(f"{pipefail}{piped}", 0)
                assert _parted(tmp_path, pytest_, [run]) == [], pipefail
    >           assert _parted(tmp_path, pytest_, [{**run, "exit": 1}]) == [
                    f"build/round-1.md: `{pytest_}`: its last run exited 1"
                ], pipefail
    E           AssertionError: cd wt; set -o pipefail &&
    E           assert ['build/round...-o pipefail`'] == ['build/round...run exited 1']
    E
    E             At index 0 diff: "build/round-1.md: `uv run --group dev pytest -q tests/test_a.py`: it ran only as part of `cd wt; set -o pipefail && uv run --group dev pytest -q tests/test_a.py 2>&1 | tail -3`, whose exit is its pipe's last
    E             Use -v to get more diff

    tests/test_evidence_record.py:866: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s
    FAILED tests/test_evidence_record.py::test_a_negated_citation_of_a_part - ass...
    FAILED tests/test_evidence_record.py::test_a_piped_part_says_how_to_cite_it
    3 failed, 28 passed in 7.35s

### Call 15

Command:
    python3 - <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    seps = [sep for sep, _ in parts]
        first = i
        while first and seps[first] == "|":
            first -= 1
        if i + 1 < len(parts) and seps[i + 1] == "|":
            if not _pipefail(parts, first):
                return None
            while i + 1 < len(parts) and seps[i + 1] == "|":
                i += 1
    '''
    new = '''    seps = [sep for sep, _ in parts]
        first = i
        while first and seps[first] == "|":
            first -= 1
        if _piped(parts, i):
            return None
        while i + 1 < len(parts) and seps[i + 1] == "|":
            i += 1
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''def _part_exit('''
    new = '''def _piped(parts: list[tuple[str, str]], i: int) -> bool:
        """Whether part `i` is a pipeline's earlier stage, piped into the next, with no
        `set -o pipefail` on for it (`_pipefail()`), so the call's exit never tells its own (263)."""
        if i + 1 >= len(parts) or parts[i + 1][0] != "|":
            return False
        while i and parts[i][0] == "|":
            i -= 1
        return not _pipefail(parts, i)


    def _part_exit('''
    s = s.replace(old, new, 1)
    old = '''                piped = i + 1 < len(parts) and parts[i + 1][0] == "|"
    '''
    assert old in s
    s = s.replace(old, '''                piped = _piped(parts, i)
    ''')
    s = s.replace('''    part, flip = max(found, key=lambda x: order[id(x[0][0])])
        return None, part, flip''', '''    part, flip = max(found, key=lambda x: order[id(x[0][0])])
        return None, part, flip''')
    s = s.replace('''    (`_part_exit()`), else the last such call at all (263): `(call, known, piped)`, `known` the
        part's own exit as the call tells it, None when it doesn't or the call has none, `piped` when
        the part is a pipeline's earlier stage. None when no call has such a part."""''', '''    (`_part_exit()`), else the last such call at all (263): `(call, known, piped)`, `known` the
        part's own exit as the call tells it, None when it doesn't or the call has none, `piped` when
        the part is a pipeline's earlier stage with no pipefail (`_piped()`). None when no call has
        such a part."""''')
    p.write_text(s)

    t = Path("tests/test_evidence_record.py")
    s = t.read_text()
    old = '''    A failing
        pytest behind `| tail` is refused, never passed, and the refusal names the `&&` way (259)."""
        hidden = "uv run pytest -q t.py"
        piped = _call(f"{hidden} 2>&1 | tail -4", 0, "1 failed")
        found = _parted(tmp_path, hidden, [piped])
        assert found == [
            f"build/round-1.md: `{hidden}`: it ran only as part of `{hidden} 2>&1 | tail -4`, whose "
            "exit doesn't tell for it: run it on its own, or join it with `&&`"
        ], found'''
    new = '''    A failing
        pytest behind `| tail` is refused, never passed, and the refusal names the pipe (263); any
        other part the call's exit doesn't tell names the `&&` way (259)."""
        hidden = "uv run pytest -q t.py"
        piped = _call(f"{hidden} 2>&1 | tail -4", 0, "1 failed")
        found = _parted(tmp_path, hidden, [piped])
        assert found == [
            f"build/round-1.md: `{hidden}`: it ran only as part of `{hidden} 2>&1 | tail -4`, whose "
            "exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"
        ], found'''
    assert old in s
    s = s.replace(old, new)
    old = '''    piped = _call(f"{ABSENT} | head -3", 0)
        assert "doesn't tell" in _parted(tmp_path, cited, [piped])[0]'''
    assert old in s
    s = s.replace(old, '''    piped = _call(f"{ABSENT} | head -3", 0)
        assert "run it unpiped" in _parted(tmp_path, cited, [piped])[0]''')
    old = '''    for pipefail in ("set -o pipefail; ", "set -euo pipefail\\n", "cd wt; set -o pipefail && "):
            run = _call(f"{pipefail}{piped}", 0)
            assert _parted(tmp_path, pytest_, [run]) == [], pipefail
            assert _parted(tmp_path, pytest_, [{**run, "exit": 1}]) == [
                f"build/round-1.md: `{pytest_}`: its last run exited 1"
            ], pipefail'''
    assert old in s
    s = s.replace(old, '''    for pipefail in ("set -o pipefail; ", "set -euo pipefail\\n", "cd wt; set -o pipefail && "):
            run = _call(f"{pipefail}{piped}", 0)
            assert _parted(tmp_path, pytest_, [run]) == [], pipefail
            red = _parted(tmp_path, pytest_, [{**run, "exit": 1}])
            assert len(red) == 1 and "unpiped" not in red[0], (pipefail, red)
        assert _parted(tmp_path, pytest_, [_call(f"set -o pipefail; {piped}", 1)]) == [
            f"build/round-1.md: `{pytest_}`: its last run exited 1"
        ]''')
    t.write_text(s)
    PYEOF
    uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 1
Output:
                "pipe's last stage's: run it unpiped, or after `set -o pipefail`"
            ]
            for pipefail in ("set -o pipefail; ", "set -euo pipefail\n", "cd wt; set -o pipefail && "):
                run = _call(f"{pipefail}{piped}", 0)
                assert _parted(tmp_path, pytest_, [run]) == [], pipefail
    >           assert _parted(tmp_path, pytest_, [{**run, "exit": 1}]) == [
                    f"build/round-1.md: `{pytest_}`: its last run exited 1"
                ], pipefail
    E           AssertionError: cd wt; set -o pipefail &&
    E           assert ['build/round...it with `&&`'] == ['build/round...run exited 1']
    E
    E             At index 0 diff: "build/round-1.md: `uv run --group dev pytest -q tests/test_a.py`: it ran only as part of `cd wt; set -o pipefail && uv run --group dev pytest -q tests/test_a.py 2>&1 | tail -3`, whose exit doesn't tell for it
    E             Use -v to get more diff

    tests/test_evidence_record.py:866: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s
    FAILED tests/test_evidence_record.py::test_a_negated_citation_of_a_part - ass...
    FAILED tests/test_evidence_record.py::test_a_piped_part_says_how_to_cite_it
    3 failed, 28 passed in 5.57s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................                                          [100%]
    31 passed in 5.13s

### Call 17

Command:
    grep -rln "command_parts\|cited_commands\|_part_exit\|pipefail" scripts plugins tests docs | sort
Exit: 0
Output:
    plugins/factory/README.md
    plugins/factory/scripts/factory.py
    tests/test_evidence_record.py

### Call 18

Command:
    grep -n "command_parts\|cited_commands\|_part_exit\|pipefail\|doesn't tell\|unpiped" plugins/factory/README.md
Exit: 0
Output:
    322:  ran (`command_parts()`, quotes respected), but for the builder and the resolver only where that

### Call 19

Command:
    sed -n 310,332p plugins/factory/README.md
Exit: 0
Output:
      session ran from its own stream (`session_calls()`) into the reply's evidence record
      (`build/round-<N>.evidence.md` and its kin), each call's command, its real exit and its output's
      last 20 lines, each credential shape it holds (a token, a key, an `Authorization:<redacted>
      `NAME=value` whose name says secret) written as `<redacted>`, vouched for in the records ledger. The script checks each citation against the
      record's last run of that exact command, whitespace aside: one never run, one whose last run
      has no exit (run in the background, or refused), and, for the builder and the resolver, one
      that failed, is a stop that names the command, and its mend names each. A behaviour check's
      failing command is its finding, never a stop. A citation no call ran whole counts as run when
      it is one stage of a `|` pipeline or one command of a `;`, `&&` or `||` chain in a call that
      ran (`command_parts()`, quotes respected), but for the builder and the resolver only where that
      call's exit is the part's own: the last stage of the last command, or of any command in a
      trailing `&&` run when the call exited 0, so `pytest … | tail` never passes a failed pytest.
      A citation led by `! ` expects the command after it to exit non-zero, run bare or negated, so a
      check that something is gone (`! git grep -n "<old name>" -- docs`) passes when nothing matches
      and fails while a match remains; one never run still fails.
      A reply with no record the script can trust (one
      filed before this rule, or whose record couldn't be written) is judged by the old rules: each
      command with its `exit:`, but a read that shows its output (`is_read()`). A verdict or decision that
      follows prose is read where it stands (`opening()`). A reply without its evidence, or holding
      answers the script can't read (verdict or decision lines that disagree, none of them first, or

### Call 20

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
Exit: 1
Output:
        def test_the_evidence_prompts_ask_for_citations() -> None:
            """R12: the builder, the resolver and the behaviour check cite each command as they ran it,
            with no `exit:` line and no copied output, told the script reads both from the session and
            to run a cited command unpiped; none asks for an echoed exit. The builder and the resolver
            run each cited command as its own call, or join them with `&&`, never `;` (259)."""
            for name in ("builder.md", "resolver.md", "reviewer-behaviour.md"):
                text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
                assert 'echo "exit: $?"' not in text and "exit: <n>" not in text, name
                assert "\nexit: 0" not in (AGENTS / name).read_text(encoding="utf-8"), name
                for said in ("exactly as you ran it", "no `exit:` line and no copied output",
                             "from your session itself", "unpiped",
                             "every line of it", "put the script in a file"):  # 263  # fmt: skip
    >               assert said in text, (name, said)
    E               AssertionError: ('builder.md', 'every line of it')
    E               assert 'every line of it' in "--- name: builder description: Plans and implements one change in its own worktree, from its approved spec (or a Tier...is no `$ ` line: say so in the report above, with the hook's message. A re

    tests/test_evidence_record.py:617: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
    1 failed in 0.09s

### Call 21

Command:
    python3 - <<'PYEOF'
    from pathlib import Path
    A = Path("plugins/factory/agents")
    edits = {
     "builder.md": ('''(a `;` chain's exit is its last command's alone), and cite each exactly as it ran.

    ```
    ## Evidence

    $ uv run pytest -q tests/test_drafts.py
    $ uv run ruff check src/drafts.py''', '''(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a
    command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    script in a file and cite that file's run.

    ```
    ## Evidence

    $ uv run pytest -q tests/test_drafts.py
    $ uv run ruff check src/drafts.py'''),
     "resolver.md": ('''(a `;` chain's exit is its last command's alone), and cite each exactly as it ran.
    ''', '''(a `;` chain's exit is its last command's alone), and cite each exactly as it ran. Cite a
    command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the
    script in a file and cite that file's run.
    '''),
     "reviewer-behaviour.md": ('''one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    its last stage's). A cited''', '''one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    its last stage's). Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
    every line of it, or put the script in a file and cite that file's run. A cited'''),
    }
    for name, (old, new) in edits.items():
        p = A / name
        s = p.read_text()
        assert s.count(old) == 1, name
        p.write_text(s.replace(old, new))
    PYEOF
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.03s

### Call 22

Command:
    grep -ln "reviewer-behaviour.md\|\"builder.md\"\|resolver.md\|factory/README" tests/*.py
Exit: 0
Output:
    tests/test_autopilot.py
    tests/test_defaults.py
    tests/test_evidence_record.py
    tests/test_factory_depth.py
    tests/test_factory_loop.py
    tests/test_feature_map.py
    tests/test_skills.py

### Call 23

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py
Exit: 1
Output:
        --> plugins/factory/scripts/factory.py:2375:27
         |
    2373 |         if words[:1] != ["set"] or (j + 1 < len(parts) and parts[j + 1][0] == "|"):
    2374 |             continue
    2375 |         for flag, word in zip(words, words[1:]):
         |                           ^^^^^^^^^^^^^^^^^^^^^
    2376 |             if word == "pipefail" and flag[:1] in "-+" and flag.endswith("o"):
    2377 |                 on = flag[0] == "-"
         |
    help: Add explicit value for parameter `strict=`
         |
    2374 |             continue
         -         for flag, word in zip(words, words[1:]):
    2375 +         for flag, word in zip(words, words[1:], strict=False):
    2376 |             if word == "pipefail" and flag[:1] in "-+" and flag.endswith("o"):
         |
    note: This is an unsafe fix and may change runtime behavior

    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 24

Command:
    sed -i '' 's/for flag, word in zip(words, words\[1:\]):/for flag, word in zip(words, words[1:], strict=False):/' plugins/factory/scripts/factory.py && uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_evidence_record.py && git diff --stat
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 1 file left unchanged
     plugins/factory/README.md                    |   6 +-
     plugins/factory/agents/builder.md            |   4 +-
     plugins/factory/agents/resolver.md           |   4 +-
     plugins/factory/agents/reviewer-behaviour.md |   3 +-
     plugins/factory/scripts/factory.py           | 129 ++++++++++++++++++++++-----
     tests/test_evidence_record.py                |  91 ++++++++++++++++++-
     6 files changed, 208 insertions(+), 29 deletions(-)
    [This command modified 2 files you've previously read: tests/test_evidence_record.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 25

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py && uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................                                          [100%]
    31 passed in 34.66s

### Call 26

Command:
    python3 - <<'PYEOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    resolver only where that call's exit tells the part's (`_part_exit()`). A citation led by `! `'''
    new = '''    resolver only where that call's exit tells the part's (`_part_exit()`); the latest of a whole
        run and a telling part run is the one judged (263). A citation led by `! `'''
    assert old in s
    p.write_text(s.replace(old, new))
    PYEOF
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 263
Exit: 0
Output:
    263-multiline-evidence: waiting for a gate slot (1 of 1 in use)
    Command did not complete within its 600s timeout and was moved to the background (ID: biae31uge). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-263-multiline-evidence/ec903f35-

### Call 27

Command:
    for i in $(seq 55); do grep -qE "passed|failed|error|exit" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-263-multiline-evidence/ec903f35-310d-4b57-b4c6-4872024a1014/tasks/biae31uge.output && break; sleep 10; done; tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-263-multiline-evidence/ec903f35-310d-4b57-b4c6-4872024a1014/tasks/biae31uge.output
Exit: 0
Output:
    263-multiline-evidence: waiting for a gate slot (1 of 1 in use)

### Call 28

Command:
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_defaults.py tests/test_feature_map.py tests/test_factory_depth.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 55%]
    ........................................................................ [ 65%]
    ........................................................................ [ 74%]
    ........................................................................ [ 83%]
    ........................................................................ [ 92%]
    .......................................................                  [100%]
    775 passed in 35.92s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................                                          [100%]
    31 passed in 15.10s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

