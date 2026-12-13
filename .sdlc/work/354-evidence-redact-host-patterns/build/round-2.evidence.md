# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4b722711-5f7f-4317-bfaa-16d82081fbd0
Task: rework

### Call 1

Command:
    grep -n "recorded = read_evidence_record(record_text)" -B2 -A16 plugins/factory/scripts/evidence.py; grep -n "with the UI review\|The reply itself is the agent" -A2 plugins/factory/README.md
Exit: 0
Output:
    911:    recorded = read_evidence_record(record_text)
    912-    calls = [call for call in recorded if not _refused(call)]
    913-    refusals = [call for call in recorded if _refused(call)]
    914-    cited = cited_commands(factory._placeholders(text, root))
    915-    if cited is None:
    916-        return [f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
    917-                "`$ <command>`"]  # fmt: skip
    918-    # The host's own shapes, as the record was written with them (354): a citation of the command
    919-    # as it ran still names its call.
    920-    shapes = factory.evidence_redact(root)
    921-    cited = [_redacted(command, shapes) for command in cited]
    922-    printed = {_command_key(line) for call in recorded for line in call["output"].splitlines()}
    923-    last = {_command_key(call["command"]): call for call in calls}
    924-    own = _own_checkout(root)
    925-    problems, citing, cited_home = [], 0, {own, BARE_CLONE}
    926-    copied = _copied(record_text, calls, cited, own, folder.name)
    927-    for command in cited:
    824:The reply itself is the agent's text, not a record: a pattern in it can be edited out by hand. `serve`, `shoot` and
    825-`paths` must all be set for a UI review; the screenshot command is yours, so any tool that writes a
    826-PNG to `{out}` will do, and Playwright's CLI is one (`npx playwright install chromium` once, or

### Call 2

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    def test_a_record_from_before_the_pattern_still_matches(tmp_path, capsys, monkeypatch) -> None:
        """354, round 1: a record written before the base branch set `[evidence] redact` holds the
        command raw; the judge redacts the record's calls as it redacts the citation, so the reply
        that passed then still passes once the pattern is set."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        reply = f"Built.\n\n## Evidence\n\n$ {HOSTED}\n"
        _session(monkeypatch, reply, _stream((HOSTED, "a.txt:3: Widget-42", False)))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and out["evidence"]["problem"] is None, out
        target = folder / "build" / "round-1.md"
        assert HOSTED in (folder / "build" / "round-1.evidence.md").read_text(encoding="utf-8")
        base_redacts(root, HOST_PATTERN)
        assert factory.evidence.evidence_problems(root, folder, target, "builder") == []
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k before_the_pattern 2>&1 | tail -4
Exit: 0
Output:
    tests/test_evidence_record.py:1790: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_record_from_before_the_pattern_still_matches
    1 failed, 64 deselected in 1.27s

### Call 3

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/evidence.py'
    s=open(p).read()
    old='''    record_text = record.read_text(encoding="utf-8")
        recorded = read_evidence_record(record_text)
        calls = [call for call in recorded if not _refused(call)]
        refusals = [call for call in recorded if _refused(call)]
        cited = cited_commands(factory._placeholders(text, root))
        if cited is None:
            return [f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                    "`$ <command>`"]  # fmt: skip
        # The host's own shapes, as the record was written with them (354): a citation of the command
        # as it ran still names its call.
        shapes = factory.evidence_redact(root)
        cited = [_redacted(command, shapes) for command in cited]
    '''
    new='''    record_text = record.read_text(encoding="utf-8")
        # The host's own shapes (354), on the record's calls and on each citation alike: a citation of
        # the command as it ran still names its call, and a record written before a pattern was set,
        # which holds the command raw, still matches the citation it matched then.
        shapes = factory.evidence_redact(root)
        recorded = redacted_calls(read_evidence_record(record_text), shapes)
        calls = [call for call in recorded if not _refused(call)]
        refusals = [call for call in recorded if _refused(call)]
        cited = cited_commands(factory._placeholders(text, root))
        if cited is None:
            return [f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                    "`$ <command>`"]  # fmt: skip
        cited = [_redacted(command, shapes) for command in cited]
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''as the record redacts it: one never run,'''
    new='''as the record redacts it, the record's own calls redacted the same way, so one written before a
    pattern was set still matches: one never run,'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    p='plugins/factory/README.md'
    s=open(p).read()
    old="edited out by hand. `serve`, `shoot` and\n`paths` must all be set"
    assert old in s
    s=s.replace(old,"edited out by hand.\n\n`serve`, `shoot` and `paths` must all be set",1)
    open(p,'w').write(s)
    EOF
    sed -n 18,32p plugins/factory/scripts/evidence.py; sed -n 815,830p plugins/factory/README.md
Exit: 0
Output:
    aside, an echoed exit
    (`; echo "exit: $?"`) dropped and a credential, and a host's `[evidence] redact` match, redacted
    as the record redacts it, the record's own calls redacted the same way, so one written before a
    pattern was set still matches: one never run,
    read from the base branch's copy of the file, never a change's own, so a change can't widen what
    its agents may do unasked, give its own park a longer deadline, turn its own records' redaction
    off, pick its own agents' models, or choose the command a UI review starts, and a setting
    committed on the base branch reaches every open change at once, its worktree made before it or not.
    `[evidence] redact` is for a host whose `[commands] check` refuses a pattern in its tracked text: a
    builder that greps for that pattern would otherwise leave it in its evidence record, which the
    change commits and no one may edit, and the landing's gate would go red on it. A citation of the
    command as it ran still matches its redacted run. A pattern that isn't a regular expression, or
    that matches the empty string, is a warning naming it in `config` and `start`, and is left out.
    The reply itself is the agent's text, not a record: a pattern in it can be edited out by hand.

    `serve`, `shoot` and `paths` must all be set for a UI review; the screenshot command is yours, so any tool that writes a
    PNG to `{out}` will do, and Playwright's CLI is one (`npx playwright install chromium` once, or
    `uvx --from playwright playwright …` without Node). A page that fills in after it loads needs the
    command to wait for it (Playwright's `--wait-for-selector '<css>'`), or the shot shows it empty. A
    page that shows only what its data holds needs data holding each state a change could add. Name it

### Call 4

Command:
    sed -n 826,830p plugins/factory/README.md; uv run --group dev python /tmp/354pick.py . | diff /tmp/354-base.txt - && echo same
Exit: 0
Output:
    `serve`, `shoot` and `paths` must all be set for a UI review; the screenshot command is yours, so
    any tool that writes a PNG to `{out}` will do, and Playwright's CLI is one (`npx playwright
    install chromium` once, or
    `uvx --from playwright playwright …` without Node). A page that fills in after it loads needs the
    command to wait for it (Playwright's `--wait-for-selector '<css>'`), or the shot shows it empty. A
    same

### Call 5

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_evidence.py tests/test_factory_docs.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 29%]
    ........................................................................ [ 58%]
    ........................................................................ [ 88%]
    .............................                                            [100%]
    245 passed in 104.20s (0:01:44)

### Call 6

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    405 files already formatted

