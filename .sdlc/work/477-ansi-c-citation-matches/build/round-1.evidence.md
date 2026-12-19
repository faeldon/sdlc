# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b92d3343-288d-4a99-856b-e825ec04aa89
Task: build

### Call 1

Command:
    ls .sdlc/work/477-ansi-c-citation-matches && cat .sdlc/work/477-ansi-c-citation-matches/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - A command with no `$'…'` and no non-ASCII space has exactly today's key.
    - Pure, no subprocess: the decode is done in Python, never by asking a shell.

    ## Open questions

    - Does the evidence record (`build/*.evidence.md`) store calls as the session ran them, so the
      decode must run on both sides at compare time, or is there a stored key that would also change?

    ## Approach

    Replace `_command_key()`'s `split()` with a small quote-aware tokenizer: <redacted> the command, keep
    quoted spans whole (decoding a `$'…'` span by bash's ANSI-C rules into its value, re-quoted in one
    canonical form), and collapse only ASCII whitespace outside quotes. Use the same key on both
    sides, the citation and each recorded call and each `command_parts()` part. Show a refusal's
    calls with non-ASCII spaces escaped. Test the escape on either side, each quote kind, an unclosed
    quote (keys as today's text), and a near miss.
    ?? .sdlc/work/477-ansi-c-citation-matches/
    4339791b File 2026-12-19-36
    ed293950 Close 473-unsplit-citation-says-why
    90403783 A citation inside a call the evidence check can't split says so, and what to run instead

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py tests/test_evidence.py && grep -n "_command_key\|def \|split()" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    1069:    """The latest of `calls` that `command_parts()` kept whole (`_split()`) and whose text holds
    1081:        if reason and any(f.search(_command_key(call["command"])) for f in found):
    1086:def _copied(text: str, calls: list[dict], cited: list[str], own: str, name: str) -> bool:
    1097:    return not any(_ran_in(own_calls, _command_key(c), own, name) for c in cited)
    1100:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    1141:    printed = {_command_key(line) for call in recorded for line in call["output"].splitlines()}
    1142:    last = {_command_key(call["command"]): call for call in calls}
    1147:    def lookup(key: str) -> tuple:
    1162:        written = _command_key(command)
    1170:        if unrun and why is None and _command_key(f"$ {command}") in printed:
    1173:        shown = " ".join(command.split())
    1180:            whole = " ".join(call["command"].split())
    1204:            whole = " ".join(inside[0]["command"].split())
    1209:            first = key.removeprefix(NEGATED).split()[:1]
    1211:                     if k.removeprefix(NEGATED).split()[:1] == first]  # fmt: skip
    1230:def write_evidence_record(
    1276:def _result_text(content: object) -> str:
    1289:def session_calls(stdout: str) -> list[dict] | None:
    1343:def _not_executed(events: list[dict]) -> set[str]:
    1362:def _read_result(call: dict, block: dict) -> None:

### Call 3

Command:
    sed -n 1,140p plugins/factory/scripts/evidence.py && sed -n 430,470p plugins/factory/scripts/evidence.py && sed -n 1100,1230p plugins/factory/scripts/evidence.py && cat tests/test_evidence.py
Exit: 0
Output:
        assert [(r["window"], r["reported"]) for r in rows] == [("unreleased", 1)]


    def test_render_prints_counts_only():
        text = evidence.render(evidence.count([_issue("2026-10-05T00:00:00Z", "bug")], TAGS))
        assert text.splitlines()[2] == (
            "  v1.1.0       reported=1 open=1 setup=0 new=0 close=0 lost-work=0"
        )
        assert len(text.splitlines()) == 4


    def test_a_failing_gh_is_an_exit_and_stderr_never_a_count(monkeypatch, capsys):
        def refuse(_root):
            raise evidence.subprocess.CalledProcessError(1, "gh", stderr="gh: not logged in\n")

        monkeypatch.setattr(evidence, "bug_issues", refuse)
        assert evidence.main() == 1
        out = capsys.readouterr()
        assert out.out == ""
        assert out.err == "evidence: gh: not logged in\n"

### Call 4

Command:
    grep -ln "_command_key\|CITED_UNSPLIT\|citations_digest" tests/ plugins/factory/tests 2>/dev/null -r; ls plugins/factory/; grep -rn "_command_key" --include=*.py . | grep -v "^./plugins/factory/scripts/evidence.py" | head
Exit: 0
Output:
    tests/test_evidence_record.py
    tests/test_factory_agent.py
    tests/test_modules.py
    agents
    MACHINE.md
    NOTICE
    prompts
    README.md
    scripts
    skills
    plugins/factory/scripts/evidence.py:441:    sha256 over its distinct `_command_key()`s, sorted and newline-joined, so order, repeats and
    plugins/factory/scripts/evidence.py:443:    keys = sorted({_command_key(command) for command in cited})
    plugins/factory/scripts/evidence.py:447:def _command_key(command: str) -> str:
    plugins/factory/scripts/evidence.py:901:            words = _command_key(parts[i][1]).split()
    plugins/factory/scripts/evidence.py:931:        flip = keys.get(_command_key(call["command"]))
    plugins/factory/scripts/evidence.py:1081:        if reason and any(f.search(_command_key(call["command"])) for f in found):
    plugins/factory/scripts/evidence.py:1097:    return not any(_ran_in(own_calls, _command_key(c), own, name) for c in cited)
    plugins/factory/scripts/evidence.py:1141:    printed = {_command_key(line) for call in recorded for line in call["output"].splitlines()}
    plugins/factory/scripts/evidence.py:1142:    last = {_command_key(call["command"]): call for call in calls}
    plugins/factory/scripts/evidence.py:1162:        written = _command_key(command)

### Call 5

Command:
    sed -n 140,237p plugins/factory/scripts/evidence.py && sed -n 600,1100p plugins/factory/scripts/evidence.py
Exit: 0
Output:
            if reason and any(f.search(_command_key(call["command"])) for f in found):
                return call, reason
        return None


    def _copied(text: str, calls: list[dict], cited: list[str], own: str, name: str) -> bool:
        """Whether a reply citing `cited`, its record's `text` and its started `calls`, is copied
        (337 R7, R8): the record's latest run names, by `Replaced:`, the digest of these very
        citations (`citations_digest()`), and no call of a run of that run's session ran any of them.
        A record with no such line, from before 337 included, is never copied."""
        runs = record_runs(text)
        if not cited or not runs or runs[-1]["replaced"] != citations_digest(cited):
            return False
        session = runs[-1]["session"]
        sessions = {run["run"] for run in runs if run["session"] == session}
        own_calls = [call for call in calls if call["run"] in sessions]
        return not any(_ran_in(own_calls, _command_key(c), own, name) for c in cited)


    def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:

### Call 6

Command:
    sed -n 468,600p plugins/factory/scripts/evidence.py && grep -n "def \|^import\|^from\|_command_key\|ev\.\|evidence\." tests/test_evidence_record.py | head -80
Exit: 0
Output:
    317:    marked += factory.evidence.evidence_run_text(2, "s-2", "reask", [], replaced="0123456789abcdef")
    319:    read = factory.evidence.read_evidence_record
    321:    assert factory.evidence.record_runs(marked) == [
    325:    digest = factory.evidence.citations_digest
    346:def test_no_secret_reaches_the_record() -> None:
    370:    text = factory.evidence.evidence_run_text(
    371:        1, "s", "build", factory.evidence.redacted_calls(calls)
    375:    assert PRIVATE not in text and factory.evidence.REDACTED in text
    377:    [call] = factory.evidence.read_evidence_record(text)
    378:    assert factory.evidence._command_key(command) == factory.evidence._command_key(call["command"])
    383:    [kept] = factory.evidence.redacted_calls(refused)
    386:    text = factory.evidence.evidence_run_text(1, "s", "build", [kept])
    387:    assert s["bearer"] not in text and s["github"] not in text and factory.evidence.REDACTED in text
    388:    assert factory.evidence.redacted_calls(calls)[0]["why"] is None, "no why stays none"
    392:def test_redaction_keeps_a_count_of_tokens() -> None:
    397:        assert factory.evidence._redacted(line) == line, line
    412:        got = factory.evidence._redacted(line)
    413:        assert value not in got and factory.evidence.REDACTED in got, (line, got)
    416:def test_the_record_holds_no_refused_line(tmp_path, capsys, monkeypatch) -> None:
    429:    text = (folder / "build" / "round-1.evidence.md").read_text(encoding="utf-8")

### Call 7

Command:
    sed -n 356,422p plugins/factory/scripts/evidence.py; grep -n "CITED_UNSPLIT\|def _judge\|def _problems\|def _judged\|def _check" tests/test_evidence_record.py | head; grep -n "^def \|^    def " tests/test_evidence_record.py | sed -n 20,200p | head -80
Exit: 0
Output:
    1744:def test_a_hook_refused_call_cited_negated_passes(tmp_path) -> None:
    1751:def test_a_hook_refused_call_cited_plainly_says_a_hook_refused_it(tmp_path) -> None:
    1765:def test_a_hook_refused_part_never_passes(tmp_path) -> None:
    1774:def test_a_doubled_backslash_citation_is_judged_against_its_run(tmp_path) -> None:
    1805:def _tree_runs(tmp_path, cited: str, *runs: list[dict]) -> list[str]:
    1820:def test_a_cd_home_after_a_trip_elsewhere(tmp_path) -> None:
    1870:def test_a_cd_home_matches_a_whole_call_that_moves_later(tmp_path) -> None:
    1892:def test_a_cd_home_still_refuses_a_part_after_a_move_or_a_call_made_away(tmp_path) -> None:
    1910:def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:
    1925:def _replied(
    1949:def test_a_copied_reply_is_named_copied(tmp_path) -> None:
    1967:def test_a_reply_is_copied_only_when_its_session_ran_none_of_it(tmp_path) -> None:
    1976:    def today(runs: list, replaced: list[str] | None) -> None:
    2005:def test_a_copied_reply_keeps_every_problem(tmp_path) -> None:
    2028:def test_a_failed_call_s_move_inside_the_checkout_moves_nothing(tmp_path) -> None:
    2058:def test_a_failed_call_s_move_away_still_leaves(tmp_path) -> None:
    2088:def test_327_s_behaviour_check_reads_as_run(tmp_path) -> None:
    2124:def base_redacts(root: Path, *patterns: str) -> None:
    2137:def test_a_host_pattern_is_redacted_from_the_record(tmp_path, capsys, monkeypatch) -> None:
    2162:def test_a_reply_is_filed_redacted_as_its_record(tmp_path, capsys, monkeypatch) -> None:

### Call 8

Command:
    sed -n 652,800p tests/test_evidence_record.py; sed -n 2230,2300p tests/test_evidence_record.py; wc -l tests/test_evidence_record.py
Exit: 0
Output:
        assert _parted(tmp_path, "cat other.md", [kept], "behaviour") == [
            f"reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; {ev.READ_NOT_RUN}"
        ]
        for piece in ("run pytest -q t", "q t.py"):
            found = _parted(tmp_path, piece, [kept])
            assert len(found) == 1 and ev.CITED_UNSPLIT not in found[0], (piece, found)
            assert ev.CITED_NEVER_RAN in found[0], (piece, found)
        found = _parted(tmp_path, "ls", [_call(f"{PYTEST} 2>&1 | tail -5", 0)])
        assert found == ["build/round-1.md: `ls`: the session never ran it"], found


    def test_the_evidence_prompts_say_never_inside_a_substitution() -> None:
        """473: the builder's, the behaviour check's and the resolver's prompts and the evidence mend
        each say to run a command they will cite never inside a substitution, subshell or background
        job."""
        said = "never inside a substitution, a subshell or a background job"
        for path in (*(AGENTS / n for n in ("builder.md", "reviewer-behaviour.md", "resolver.md")),
                     AGENTS.parent / "prompts" / "mend.md"):  # fmt: skip
            assert said in " ".join(path.read_text(encoding="utf-8").split()), path.name
        2297 tests/test_evidence_record.py

### Call 9

Command:
    sed -n 1047,1052p tests/test_evidence_record.py; sed -n 2215,2230p tests/test_evidence_record.py
Exit: 0
Output:
        return _judged(tmp_path, rel, f"Done.\n\n## Evidence\n\n$ {cited}\n", calls, role=role)


    def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and out["evidence"]["problem"] is None, out
        target = folder / "build" / "round-1.md"
        assert HOSTED in (folder / "build" / "round-1.evidence.md").read_text(encoding="utf-8")
        base_redacts(root, HOST_PATTERN)
        assert factory.evidence.evidence_problems(root, folder, target, "builder") == []


    # ---------------------------------------------------------------- 473: a call kept whole says why

    PYTEST = "uv run pytest -q t.py"
    # Each shape `command_parts()` keeps whole, with the reason its refusal names.
    UNSPLIT = (
        (f"n=$({PYTEST} | tail -1); echo $n", "UNSPLIT_SUBSTITUTION"),
        (f"echo `{PYTEST}`; ls", "UNSPLIT_SUBSTITUTION"),
        (f"(cd wt && {PYTEST}); ls", "UNSPLIT_SUBSHELL"),

### Call 10

Command:
    cat >> tests/test_evidence_record.py <<'PYEOF'


    # ---------------------------------------------------------------- 477: an ANSI-C escape's citation

    NBSP = "\u00a0"


    @pytest.mark.portable
    def test_an_ansi_c_word_keys_by_its_value() -> None:
        """477: a `$'…'` word keys by what bash makes of it, so each escape and the character it
        stands for key alike, either way round; a near miss never does; an open `$'` and a command
        with no `$'` and no non-ASCII space key as they always did."""
        key = factory.evidence._command_key
        same = [
            ("\\u00a0", NBSP), ("\\u00A0", NBSP), ("\\U000000a0", NBSP), ("\\xc2\\xa0", NBSP),
            ("\\302\\240", NBSP), ("\\x41", "A"), ("\\101", "A"), ("\\t", "\t"), ("\\n", "\n"),
            ("\\'", "\\x27"), ("\\\\", "\\x5c"), ("\\U0001F600", "\U0001f600"), ("\\cA", "\x01"),
            ("\\e", "\\E"), ("\\q", "\\\\q"), ("\\x", "\\\\x"), ("a  b", "a b"), ("\\t", " "),
        ]  # fmt: skip
        for escaped, plain in same:
            cited, ran = f"printf '%s' $'{escaped}' x", f"printf '%s' $'{plain}' x"
            assert key(cited) == key(ran), (escaped, plain, key(cited), key(ran))
            assert key(ran) == key(cited)
        differ = [("\\u00a0", "\\u00a1"), ("\\u00a0", " "), ("\\\\", "\\x5c\\x5c"), ("\\x41", "B")]
        for one, other in differ:
            assert key(f"echo $'{one}'") != key(f"echo $'{other}'"), (one, other)
        assert key(f"echo $'{NBSP}'") == "echo $'\\u00a0'", "a non-ASCII space keys as its escape"
        for today in ("echo $'abc", "ls   -la  'a  b'", 'grep "x  y" f', "echo it's", "a\\ b"):
            assert key(today) == " ".join(today.split()), today
        assert key('echo $\'a b\'; echo "exit: $?"') == "echo $'a b'"


    @pytest.mark.portable
    def test_a_quoted_non_ascii_space_is_part_of_its_word() -> None:
        """477: a non-breaking space inside `'…'`, `"…"` or `$'…'` is part of its word, never a break,
        so it no longer keys as a plain space; one outside quotes breaks words, as `split()` did, and
        runs of ASCII whitespace still collapse, inside quotes too."""
        key = factory.evidence._command_key
        for quoted in (f"'a{NBSP}b'", f'"a{NBSP}b"'):
            assert key(f"grep  {quoted}  f") == f"grep {quoted} f", quoted
            assert key(f"grep {quoted} f") != key(f"grep {quoted.replace(NBSP, ' ')} f"), quoted
        assert key(f"grep $'a{NBSP}b' f") != key("grep $'a b' f")
        assert key(f"echo a{NBSP}b 'c{NBSP}d'") == f"echo a b 'c{NBSP}d'"
        assert key(f"echo 'a{NBSP}b   c'") == f"echo 'a{NBSP}b c'"
        words = factory.evidence._command_words(f"ls && grep 'a{NBSP}b' f")
        assert words == ["ls", "&&", "grep", f"'a{NBSP}b'", "f"], words


    def test_a_citation_with_an_ansi_c_escape_matches_its_call(tmp_path) -> None:
        """477 (#474): a citation of `$'\\u00a0'` matches the call the session recorded with the
        character itself, whole or as a part, and the reverse; a near miss is still refused as never
        run, its refusal showing the call's non-ASCII space as its escape."""
        ev = factory.evidence
        escaped = "printf '%s\\n' $'\\u00a0' | od -c"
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
        found = _parted(tmp_path, "grep -c 'a b' f", [_call(f"n=$({quoted})", 0)])
        assert len(found) == 1 and f"`n=$(grep -c 'a\\u00a0b' f)`" in found[0], found
        shown = _parted(tmp_path, f"grep -c 'x{NBSP}y' f", [_call("ls", 0)])
        assert shown == [f"build/round-1.md: `grep -c 'x\\u00a0y' f`: {ev.CITED_NEVER_RAN}"], shown
    PYEOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "ansi_c or non_ascii_space" 2>&1 | tail -15
Exit: 0
Output:
            ev = factory.evidence
            escaped = "printf '%s\\n' $'\\u00a0' | od -c"
            decoded = f"printf '%s\\n' $'{NBSP}' | od -c"
    >       assert _parted(tmp_path, escaped, [_call(decoded, 0)], "behaviour") == []
    E       assert ["reviews/rou...' ' | od -c`"] == []
    E
    E         Left contains one more item: "reviews/round-1/behaviour.md: `printf '%s\\n' $'\\u00a0' | od -c`: the session never ran it; it ran `printf '%s\\n' $' ' | od -c`"
    E         Use -v to get more diff

    tests/test_evidence_record.py:2353: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_an_ansi_c_word_keys_by_its_value
    FAILED tests/test_evidence_record.py::test_a_quoted_non_ascii_space_is_part_of_its_word
    FAILED tests/test_evidence_record.py::test_a_citation_with_an_ansi_c_escape_matches_its_call
    3 failed, 92 deselected in 1.16s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "ansi_c or non_ascii_space" 2>&1 | tail -15
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 92 deselected in 3.46s

### Call 12

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py tests/test_factory_agent.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 48%]
    ........................................................................ [ 64%]
    ........................................................................ [ 81%]
    ........................................................................ [ 97%]
    ............                                                             [100%]
    444 passed in 22.06s

### Call 13

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 1
Output:
    E501 Line too long (106 > 100)
       --> plugins/factory/scripts/evidence.py:531:101
        |
    529 | }  # fmt: skip
    530 | # The rest, each a letter and its digits: octal (one to three), `\xHH`, `\uHHHH`, `\UHHHHHHHH`.
    531 | ANSI_C_NUMBER_RE = re.compile(r"([0-7]{1,3})|x([0-9A-Fa-f]{1,2})|u([0-9A-Fa-f]{1,4})|U([0-9A-Fa-f]{1,8})")
        |                                                                                                     ^^^^^^

    Found 1 error.

### Call 14

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_evidence_record.py:2327:16
         |
    2326 |         assert key(today) == " ".join(today.split()), today
         -     assert key('echo $\'a b\'; echo "exit: $?"') == "echo $'a b'"
    2327 +     assert key("echo $'a b'; echo \"exit: $?\"") == "echo $'a b'"
    2328 |
         |

    1 file would be reformatted, 1 file already formatted

### Call 15

Command:
    uv run --group dev ruff format tests/test_evidence_record.py
Exit: 0
Output:
    1 file reformatted
    [This command modified 1 file you've previously read: tests/test_evidence_record.py. Call Read before editing.]

### Call 16

Command:
    git diff --stat && uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
     plugins/factory/scripts/evidence.py | 155 ++++++++++++++++++++++++++++++++++--
     tests/test_evidence_record.py       |  75 +++++++++++++++++
     2 files changed, 223 insertions(+), 7 deletions(-)
    All checks passed!
    2 files already formatted

### Call 17

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py tests/test_factory_agent.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 48%]
    ........................................................................ [ 64%]
    ........................................................................ [ 81%]
    ........................................................................ [ 97%]
    ............                                                             [100%]
    444 passed in 21.75s

