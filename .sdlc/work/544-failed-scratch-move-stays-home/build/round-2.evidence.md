# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ac7ac242-555d-4387-858b-401a65704017
Task: rework

### Call 1

Command:
    cd .sdlc/work/544-failed-scratch-move-stays-home; cat reviews/round-1/verified.md decisions.md; ls -R . ; cd ../../..; sed -n 815,935p plugins/factory/scripts/evidence.py; sed -n 1355,1600p plugins/factory/scripts/evidence.py; grep -n "cited_commands(" -r plugins scripts tests | cut -c1-170
Exit: 0
Output:
        if before and not factory.vouched(root, folder, path):
            raise OSError(f"{path.relative_to(folder).as_posix()} isn't a record the script wrote")
        if not before:
            name = target.relative_to(folder).as_posix()
            before = f"# Evidence: {name}\n\n{EVIDENCE_NOTE}\n\n"
        k = sum(1 for line in _lines(before) if line.startswith("## Run ")) + 1
        shapes = factory.evidence_redact(root)
        told = evidence_run_text(k, session, task, redacted_calls(calls, shapes), replaced)
        run = factory._placeholders(factory._own_folder(told, folder.name), root)
        text = before + run
    plugins/factory/scripts/evidence.py:5:cited as `$ <command>`, exactly as it ran it (`cited_commands()`). The agent never copies an exit
    plugins/factory/scripts/evidence.py:861:def cited_commands(text: str) -> list[str] | None:
    plugins/factory/scripts/evidence.py:1446:    cited = cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))
    plugins/factory/scripts/factory.py:9873:        cited = evidence.cited_commands(target.read_text(encoding="utf-8"))
    tests/test_evidence_record.py:1215:    assert factory.evidence.cited_commands(f"## Evidence\n\n$ {PROBE}\n$ git status\n") == [
    tests/test_evidence_record.py:1223:    assert factory.evidence.cited_commands('## Evidence\n\n$ echo "a\\"\nb"\n$ ls\n') == [
    tests/test_evidence_record.py:1227:    assert factory.evidence.cited_commands("## Evidence\n\n$ echo it\\'s\n$ ls\n") == [
    tests/test_evidence_record.py:1231:    assert factory.evidence.cited_commands('## Evidence\n\n$ cat <<< "x"\n$ ls\n') == [
    tests/test_evidence_record.py:2167:    cited = factory.evidence.cited_commands(reply.read_text(encoding="utf-8"))
    tests/test_evidence_record.py:2461:    assert ev.cited_commands(reply) == [call, "ls"]

### Call 2

Command:
    W=$(ls -d ../542-*); echo $W; F=$(ls -d $W/.sdlc/work/542-*); ls $F/reviews/land-1 $F/build; cat $F/reviews/land-1/behaviour.md; grep -n "e2e.py" $F/build/land-1.behaviour.evidence.md | cut -c1-200
Exit: 0
Output:
    spec = importlib.util.spec_from_file_location("gh_tracker", wt / "scripts/trackers/github.py")
    m = importlib.util.module_from_spec(spec); sys.modules[spec.name] = m; spec.loader.exec_module(m)
    os.environ["PATH"] = f"{S}/bin:/opt/homebrew/bin:" + os.environ["PATH"]
    for url in ["git@github-work:o/r.git", "ssh://git@github.com-work/o/r.git", "git@gitlab-work:o/r.git", "git@no-such-alias:o/r.git", "git@github.com:o/r.git"]:
        subprocess.run(["git", "-C", str(S / "repo"), "remote", "set-url", "origin", url], check=True)
        t = m.Tracker.__new__(m.Tracker); t.home = S / "repo"; t._ssh_hosts = {}
        (S / "ssh.log").write_text("")
        print(url, "| remote_of:", t._remote_of("o/r"), "| unavailable:", t.unavailable(), "| ssh calls:", (S / "ssh.log").read_text().split("\n")[:-1])
    EOF
    uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"
    $ uv run --group dev pytest tests/test_pull_review.py -q -k "ssh or partial_clone or remote_on_github or asked_once or reads_as_an_option or remote_is_known"
    ```
    75:    S=$(mktemp -d) && mkdir "$S/bin" && printf 'Host github-work github.com-work\n  HostName github.com\nHost gitlab-work\n  HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*"
    87:    uv run --quiet --no-project python -I "$S/e2e.py" "$S" "$PWD"
    215:    uv run --quiet --no-project python -I "$S/e2e.py" "$S" "$PWD"
    222:    S=/tmp/sdlc542-behaviour-land1-retry; mkdir "$S" "$S/bin" && printf 'Host github-work github.com-work\n  HostName github.com\nHost gitlab-work\n  HostName gitlab.com\n' > "$S/ssh_config" && pr
    234:    uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"
    308:    uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"
    315:    S=/tmp/sdlc542-behaviour-land1-third; mkdir "$S" "$S/bin" && printf 'Host github-work github.com-work\n  HostName github.com\nHost gitlab-work\n  HostName gitlab.com\n' > "$S/ssh_config" && pr
    327:    uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"

### Call 3

Command:
    grep -n "^def _expected_run" -A34 plugins/factory/scripts/evidence.py; grep -n "^def _ran_in" -A20 plugins/factory/scripts/evidence.py; grep -n "^def _copied" -A14 plugins/factory/scripts/evidence.py; sed -n 9860,9880p plugins/factory/scripts/factory.py; grep -n "Multi-line citations" -A3 plugins/factory/scripts/evidence.py; sed -n 494,520p plugins/factory/scripts/evidence.py; grep -n "heredoc_and_the_line_after" -B2 -A32 tests/test_evidence_record.py; sed -n 1205,1240p tests/test_evidence_record.py; sed -n 1938,1986p tests/test_evidence_record.py; cat .sdlc/work/544-failed-scratch-move-stays-home/build/round-1.gate.md | head -20; cat .sdlc/work/544-failed-scratch-move-stays-home/reviews/round-1/{docs,behaviour}.md
Exit: 0
Output:
    The change does what the intent's Approach describes. I replayed 540's committed behaviour evidence record and the `## Evidence` of its review reply through `evidence_problems()`. With `_scratch()` turned off, the judge reports one problem.

    ## Notes

    - **Checks:** the change folder has no `checks.md` or `decisions.md`, so there was no acceptance check to read. This is Tier 1, so the end-to-end path is the Approach and Outcome.
    - **Gate:** `build/round-1.gate.md` records a PASS for `./check.sh --round` (round scope). I didn't run the gate or the whole suite again.
    - **Named tests:** the two new tests, the existing failed-move-away test and the renamed marks test passed (4 passed).
    - **Outcome's test:** with `_scratch()` turned off, the new accept test fails at its first case, `<tmp>/tmp.a1/host`. The harness for that run and for the replay lives in my scratch directory and changes nothing in the worktree. The replay
    - **Refusals:** the new test pins both a success with no reset line under `<tmp>`, and a failed move into another worktree or the main checkout.
    - **Not covered:** only the system temp folder is written as `<tmp>` (`_placeholders()` uses `tempfile.gettempdir()`). From reading the code, a scratch directory elsewhere, such as under `/private/tmp` on macOS, would still be read as leavi
    - **Machine slots:** my first three shell calls exited 75 without running. Later calls ran.

    ## Evidence

    ```
    $ uv run --group dev pytest -q -n 1 tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_evidence_record.py::test_a_scratch_move_that_may_have_carried_still_leaves tests/test_evidence_re
    $ uv run --group dev python <tmp>/tmp.U7N2TWayK9/replay2.py "$PWD/tests"
    $ uv run --group dev python <tmp>/tmp.U7N2TWayK9/without.py "$PWD/tests"
    ```

### Call 4

Command:
    cat > /tmp/t544.py <<'EOF'
    p="tests/test_evidence_record.py"
    s=open(p,encoding="utf-8").read()
    a="def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:\n"
    assert s.count(a)==1
    new='''# 542's landing behaviour check, its script and paths shortened: a chain that writes a script with
    # a heredoc, then runs it on the line after `EOF`, all one call.
    E2E = (
        'S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<\\'EOF\\'\\n'
        "import sys\\nfor url in sys.argv:\\n    print(url)\\nEOF"
    )
    E2E_RUN = 'uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"'


    def test_a_citation_going_on_after_its_heredoc_names_its_call(tmp_path) -> None:
        """544 R1: 542's shape. A citation whose lines go on after its heredoc's `EOF` names the one
        call that ran all of it, with that call's exit, up to the next `$ ` line, fence or `## `
        heading, led by a `cd` home or not; one no call ran as cited is still refused."""
        whole = f"{E2E}\\n{E2E_RUN}"
        ran = [_call(whole, 0, "a url"), _call("git status", 0)]

        def of(evidence: str, calls: list[dict], role: str = "builder") -> list[str]:
            rel = "reviews/round-1/behaviour.md" if role == "behaviour" else "build/round-1.md"
            return _judged(tmp_path, rel, f"Done.\\n\\n## Evidence\\n\\n{evidence}", calls, role=role)

        for evidence in (
            f"```\\n$ {whole}\\n$ git status\\n```\\n\\nThat is all of it.\\n",
            f"```\\n$ git status\\n$ {whole}\\n```\\n\\nThat is all of it.\\n",
            f"$ {whole}\\n\\n## More\\n\\nWords.\\n",
            f"$ cd <path-to-clone> && {whole}\\n",
        ):
            assert of(evidence, ran) == [], evidence
            assert of(evidence, ran, "behaviour") == [], evidence
        # Its exit is the call's, for the builder; a refused or unfinished run says so.
        assert "its last run exited 3" in of(f"$ {whole}\\n", [_call(whole, 3)])[0]
        found = of(f"$ {whole}\\n", [_call(whole, None, why="it ran in the background")], "behaviour")
        assert len(found) == 1 and factory.evidence.CITED_NO_EXIT in found[0], found
        refused = _call(whole, None, why=f"{factory.evidence.REFUSED_BEFORE_RUN[0]} x")
        found = of(f"$ {whole}\\n", [refused], "behaviour")
        assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
        # No call ran it as cited: the line after differs, is missing, or ran in a call of its own.
        for calls in (
            [_call(f"{E2E}\\n{E2E_RUN} --other", 0)],
            [_call(f"{E2E}\\n{E2E_RUN}\\ngit status", 0)],
            [_call(E2E_RUN, 0)],
            [],
        ):
            for role in ("builder", "behaviour"):
                found = of(f"$ {whole}\\n", calls, role)
                assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (calls, found)


    def test_output_pasted_under_a_heredoc_citation_breaks_nothing(tmp_path) -> None:
        """544 R1: lines after a cited heredoc that no call ran are pasted output, as ever: the
        citation is read through its `EOF`, a quote they leave open takes no citation after it, and
        one cited twice with other output is refused once."""
        ran = [_call(E2E, 0), _call("git status", 0)]
        pasted = "it didn't fail\\n"
        reply = f"Done.\\n\\n## Evidence\\n\\n```\\n$ {E2E}\\n{pasted}$ git status\\n```\\n"
        assert _judged(tmp_path, "build/round-1.md", reply, ran) == []
        assert factory.evidence.cited_commands(reply) == [E2E, "git status"]
        found = _judged(tmp_path, "build/round-1.md", reply, ran[:1])
        assert len(found) == 1 and "`git status`" in found[0], found
        twice = f"Done.\\n\\n## Evidence\\n\\n$ {E2E}\\n{pasted}$ {E2E}\\n"
        assert len(_judged(tmp_path, "build/round-1.md", twice, [_call("ls", 0)])) == 1


    '''
    s=s.replace(a,new+a)
    b="def test_a_reply_is_copied_only_when_its_session_ran_none_of_it(tmp_path) -> None:\n"
    assert s.count(b)==1
    s=s.replace(b,'''def test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing(tmp_path) -> None:
        """544 R1, 337 R8: a session that ran a citation going on after its heredoc ran it itself, so
        a reply with the same citations as the one it replaced isn't copied."""
        cited = [f"{E2E}\\n{E2E_RUN}", DIFF]
        replaced = [E2E, DIFF]
        found = _replied(tmp_path, cited, [("s-2", "reask", [_call(cited[0], 0)])], replaced)
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found


    '''+b)
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 /tmp/t544.py; rm /tmp/t544.py; grep -n "REFUSED_BEFORE_RUN =" -A4 plugins/factory/scripts/evidence.py
    uv run --group dev pytest -q tests/test_evidence_record.py -k "heredoc" 2>&1 | grep -E "^E  |passed|failed|slots" | cut -c1-260
Exit: 0
Output:
    E           AssertionError: ```
    E             $ S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<'EOF'
    E             import sys
    E             for url in sys.argv:
    E                 print(url)
    E             EOF
    E             uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"
    E             $ git status
    E             ```
    E
    E             That is all of it.
    E
    E           assert ['build/round..."$S" "$PWD"`'] == []
    E
    E             Left contains one more item: 'build/round-1.md: `S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<\'EOF\' import sys for url ...EOF\' import sys for url in sys.argv: print(url) EOF uv run --quiet --no-pro
    E             Use -v to get more diff
    E       AssertionError: ['reviews/round-1/behaviour.md: `S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<\'EOF\' import...one of what it cites, and the reply repeats the one it replaced: run each command in this sessi
    E       assert (2 == 1)
    E        +  where 2 = len(['reviews/round-1/behaviour.md: `S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<\'EOF\' import...one of what it cites, and the reply repeats the one it replaced: run each command in this ses
    2 failed, 3 passed, 120 deselected in 2.16s

### Call 5

Command:
    cat > /tmp/ed544.py <<'EOF'
    def sub(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a)
            s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    sub("plugins/factory/scripts/evidence.py",
    ('''def cited_commands(text: str) -> list[str] | None:
        """The commands a reply's `## Evidence` cites, in order, each once: every `$ <command>` line
        from the heading to the next `## ` heading outside a fence, or the reply's end, read on
        through the lines after it while it is still open (`_still_open()`: a `\\\\` at its end, a
        quote or a heredoc not yet closed, 263). None when the reply has no `## Evidence`."""
    ''','''def cited_commands(text: str) -> list[str] | None:
        """The commands a reply's `## Evidence` cites, in order, each once: every `$ <command>` line
        from the heading to the next `## ` heading outside a fence, or the reply's end, read on
        through the lines after it while it is still open (`_still_open()`: a `\\\\` at its end, a
        quote or a heredoc not yet closed, 263). One that holds a heredoc ends here at its closing
        line: whether the lines after it are more of the command or its pasted output only the
        session's calls tell, so `_judged()` reads those too (`_cited()`, 544 R1). None when the reply
        has no `## Evidence`."""
        cited = _cited(text)
        return None if cited is None else list(dict.fromkeys(command for command, _ in cited))


    def _cited(text: str) -> list[tuple[str, str]] | None:
        """`cited_commands()`'s citations, each as `(command, longer)`, a pair once: `longer` is a
        command that holds a heredoc with the lines after its closing one, up to the next `$ ` line,
        fence line or `## ` heading outside a fence (544 R1), and `command` itself for any other."""
    '''),
    ('''    cited: list[str] = []
        fence, going_on = None, False
    ''','''    cited: list[str] = []
        after: list[str] = []
        fence, going_on, trailing = None, False, False
    '''),
    ('''            fence = None if fence and s.startswith(fence) else (fence or s[:3])
    ''','''            fence = None if fence and s.startswith(fence) else (fence or s[:3])
                trailing = False
    '''),
    ('''            cited.append(s[2:])
                going_on = _still_open(cited[-1])
        return list(dict.fromkeys(c for c in cited if c.strip()))
    ''','''            cited.append(s[2:])
                after.append("")
                going_on, trailing = _still_open(cited[-1]), True
            elif trailing and s and HEREDOC_RE.search(cited[-1]):
                after[-1] += "\\n" + line
        return list(dict.fromkeys((c, c + a) for c, a in zip(cited, after, strict=True) if c.strip()))
    '''),
    ('''def _copied(text: str, calls: list[dict], cited: list[str], own: str, name: str) -> bool:
        """Whether a reply citing `cited`, its record's''','''def _copied(
        text: str, calls: list[dict], cited: list[str], longer: list[str], own: str, name: str
    ) -> bool:
        """Whether a reply citing `cited`, each read on past its heredoc in `longer` (`_cited()`, 544
        R1), its record's'''),
    ('''(`citations_digest()`), and no call of a run of that run's session ran any of them.
    ''','''(`citations_digest()`), and no call of a run of that run's session ran any of either.
    '''),
    ('''own, name) for c in cited)
    ''','''own, name) for c in [*cited, *longer])
    '''),
    ('''    cited = cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))
    ''','''    cited = _cited(factory._placeholders(factory._own_folder(text, folder.name), root))
    '''),
    ('''    cited = [_redacted(command, shapes) for command in cited]
    ''','''    cited = [(_redacted(command, shapes), _redacted(longer, shapes)) for command, longer in cited]
    '''),
    ('''    copied = _copied(record_text, calls, cited, own, folder.name)
    ''','''    commands, longers = [c for c, _ in cited], [longer for _, longer in cited]
        copied = _copied(record_text, calls, commands, longers, own, folder.name)
    '''),
    ('''    for command in cited:
            written = _command_key(command)
            key, rest, call, part, flip, why = found(written)
            unrun = call is None and part is None
    ''','''    seen: set[str] = set()
        for command, longer in cited:
            written = _command_key(command)
            key, rest, call, part, flip, why = found(written)
            if longer != command:
                # The lines after a heredoc are more of the command when a call ran them so, or, with
                # the command alone never run, was refused so; else they are pasted output (544 R1).
                more = found(_command_key(longer))
                if more[2:4] != (None, None) or (more[5] and (call, part, why) == (None, None, None)):
                    command, written = longer, _command_key(longer)
                    key, rest, call, part, flip, why = more
            if written in seen:
                continue
            seen.add(written)
            unrun = call is None and part is None
    '''),
    ('''whose line ends in `\\\\\\\\`, reads on through the lines after it, as the shell would.
    ''','''whose line ends in `\\\\\\\\`, reads on through the lines after it, as the shell would.

    Lines after a heredoc (544 R1). A citation that holds a heredoc may go on after its closing line,
    as 542's `cat > "$S/e2e.py" <<'EOF' … EOF` then `uv run … "$S/e2e.py"`, one call, did. The lines
    after it, up to the next `$ ` line, fence or `## ` heading (`_cited()`), are more of the command
    when the session ran it with all of them, and the citation is judged by that run. Else they are
    pasted output, and it is judged through its heredoc's closing line alone, so one no call ran
    either way is still never run. A copied reply's digest is of the citations read through that line.
    '''))
    sub("plugins/factory/README.md",
    ('''(a chain's parts,
      `set -o pipefail`,''','''(a chain's parts,
      the lines after a cited heredoc, `set -o pipefail`,'''))
    sub("tests/test_modules.py",('''    "cited_commands",
    ''','''    "cited_commands", "_cited",
    '''))
    EOF
    python3 /tmp/ed544.py; rm /tmp/ed544.py; grep -n "Multi-line cit" -A14 plugins/factory/scripts/evidence.py; grep -n "^def cited_commands" -A55 plugins/factory/scripts/evidence.py; sed -n 722,732p plugins/factory/README.md
    uv run --group dev ruff check . ; uv run --group dev ruff format --check . ; uv run --group dev pytest -q tests/test_evidence_record.py -k "heredoc" 2>&1 | tail -30 | cut -c1-260
Exit: 0
Output:
    _______ test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing ________

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-5130/test_a_session_that_ran_a_here0')

        def test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing(tmp_path) -> None:
            """544 R1, 337 R8: a session that ran a citation going on after its heredoc ran it itself, so
            a reply with the same citations as the one it replaced isn't copied."""
            cited = [f"{E2E}\n{E2E_RUN}", DIFF]
            replaced = [E2E, DIFF]
            found = _replied(tmp_path, cited, [("s-2", "reask", [_call(cited[0], 0)])], replaced)
    >       assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    E       AssertionError: ['reviews/round-1/behaviour.md: `S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<\'EOF\' import...one of what it cites, and the reply repeats the one it replaced: run each command in this sessi
    E       assert (2 == 1)
    E        +  where 2 = len(['reviews/round-1/behaviour.md: `S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<\'EOF\' import...one of what it cites, and the reply repeats the one it replaced: run each command in this ses

    tests/test_evidence_record.py:2054: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_citation_going_on_after_its_heredoc_names_its_call
    FAILED tests/test_evidence_record.py::test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing
    2 failed, 3 passed, 120 deselected in 1.36s

### Call 6

Command:
    cat > /tmp/ed544.py <<'EOF'
    def sub(p,*prs):
        s=open(p,encoding="utf-8").read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a)
            s=s.replace(a,b)
        open(p,"w",encoding="utf-8",newline="\n").write(s)
    sub("plugins/factory/scripts/evidence.py",
    (r'''    quote or a heredoc not yet closed, 263). None when the reply has no `## Evidence`."""
        lines = _lines(text)
    ''',r'''    quote or a heredoc not yet closed, 263). One that holds a heredoc ends here at its closing
        line: whether the lines after it are more of the command or its pasted output only the
        session's calls tell, so `_judged()` reads those too (`_cited()`, 544 R1). None when the reply
        has no `## Evidence`."""
        cited = _cited(text)
        return None if cited is None else list(dict.fromkeys(command for command, _ in cited))


    def _cited(text: str) -> list[tuple[str, str]] | None:
        """`cited_commands()`'s citations, each as `(command, longer)`, a pair once: `longer` is a
        command that holds a heredoc with the lines after its closing one, up to the next `$ ` line,
        fence line or `## ` heading outside a fence (544 R1), and `command` itself for any other."""
        lines = _lines(text)
    '''),
    (r'''    cited: list[str] = []
        fence, going_on = None, False
    ''',r'''    cited: list[str] = []
        after: list[str] = []
        fence, going_on, trailing = None, False, False
    '''),
    (r'''            fence = None if fence and s.startswith(fence) else (fence or s[:3])
    ''',r'''            fence = None if fence and s.startswith(fence) else (fence or s[:3])
                trailing = False
    '''),
    (r'''            cited.append(s[2:])
                going_on = _still_open(cited[-1])
        return list(dict.fromkeys(c for c in cited if c.strip()))
    ''',r'''            cited.append(s[2:])
                after.append("")
                going_on, trailing = _still_open(cited[-1]), True
            elif trailing and s and HEREDOC_RE.search(cited[-1]):
                after[-1] += "\n" + line
        return list(dict.fromkeys((c, c + a) for c, a in zip(cited, after, strict=True) if c.strip()))
    '''),
    (r'''def _copied(text: str, calls: list[dict], cited: list[str], own: str, name: str) -> bool:
        """Whether a reply citing `cited`, its record's `text` and its started `calls`, is copied
        (337 R7, R8): the record's latest run names, by `Replaced:`, the digest of these very
        citations (`citations_digest()`), and no call of a run of that run's session ran any of them.
    ''',r'''def _copied(
        text: str, calls: list[dict], cited: list[tuple[str, str]], own: str, name: str
    ) -> bool:
        """Whether a reply citing `cited` (`_cited()`'s pairs), its record's `text` and its started
        `calls`, is copied (337 R7, R8): the record's latest run names, by `Replaced:`, the digest of
        these very citations (`citations_digest()`, of each `command`), and no call of a run of that
        run's session ran any of them, read either way (544 R1).
    '''),
    (r'''["replaced"] != citations_digest(cited):
    ''',r'''["replaced"] != citations_digest([c for c, _ in cited]):
    '''),
    (r'''own, name) for c in cited)
    ''',r'''own, name) for pair in cited for c in pair)
    '''),
    (r'''    cited = cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))
    ''',r'''    cited = _cited(factory._placeholders(factory._own_folder(text, folder.name), root))
    '''),
    (r'''    cited = [_redacted(command, shapes) for command in cited]
    ''',r'''    cited = [(_redacted(command, shapes), _redacted(longer, shapes)) for command, longer in cited]
    '''),
    (r'''    for command in cited:
            written = _command_key(command)
            key, rest, call, part, flip, why = found(written)
            unrun = call is None and part is None
    ''',r'''    seen: set[str] = set()
        for command, longer in cited:
            written = _command_key(command)
            key, rest, call, part, flip, why = found(written)
            if longer != command:
                # The lines after a heredoc are more of the command when a call ran them so, or, with
                # the command alone never run, was refused so; else they are pasted output (544 R1).
                more = found(_command_key(longer))
                if more[2:4] != (None, None) or (more[5] and (call, part, why) == (None, None, None)):
                    command, written = longer, _command_key(longer)
                    key, rest, call, part, flip, why = more
            if command in seen:
                continue
            seen.add(command)
            unrun = call is None and part is None
    '''),
    (r'''whose line ends in `\\`, reads on through the lines after it, as the shell would.
    ''',r'''whose line ends in `\\`, reads on through the lines after it, as the shell would.

    Lines after a heredoc (544 R1). A citation that holds a heredoc may go on after its closing line,
    as 542's `cat > "$S/e2e.py" <<'EOF' … EOF` then `uv run … "$S/e2e.py"`, one call, did. The lines
    after it, up to the next `$ ` line, fence or `## ` heading (`_cited()`), are more of the command
    when the session ran it with all of them, and the citation is judged by that run. Else they are
    pasted output, and it is judged through its heredoc's closing line alone, so one no call ran
    either way is still never run. A copied reply's digest is of the citations read through that line.
    '''))
    sub("plugins/factory/README.md",
    ('''(a chain's parts,
      `set -o pipefail`,''','''(a chain's parts,
      the lines after a cited heredoc, `set -o pipefail`,'''))
    sub("tests/test_modules.py",('''    "cited_commands",
    ''','''    "cited_commands", "_cited",
    '''))
    EOF
    python3 /tmp/ed544.py && rm /tmp/ed544.py
    uv run --group dev ruff format . ; uv run --group dev ruff check . ; git diff --stat; uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py 2>&1 | grep -E "^E  |passed|failed|slots"| cut -c1-260
Exit: 0
Output:
    466 files left unchanged
    All checks passed!
     plugins/factory/README.md           |   6 +-
     plugins/factory/scripts/evidence.py | 104 ++++++++++++++++++++++++++-------
     tests/test_evidence_record.py       | 112 ++++++++++++++++++++++++++++++++++++
     tests/test_modules.py               |  10 ++--
     4 files changed, 205 insertions(+), 27 deletions(-)
    311 passed in 59.63s
    [This command modified 1 file you've previously read: plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 7

Command:
    cat > /tmp/replay542.py <<'EOF'
    """542's landing reply and record, copied to a scratch folder, judged by this tree's evidence.py."""
    import pathlib, sys
    sys.path.insert(0, "tests")
    from factory_helpers import factory
    e = factory.evidence
    w = next(pathlib.Path("..").resolve().glob("542-*"))
    f = w / ".sdlc/work" / w.name
    factory.vouched = lambda *a: True
    r = f / "reviews/land-1/behaviour.md"
    for role in ("behaviour", "builder"):
        print(role, e.evidence_problems(w, f, r, role))
    EOF
    uv run --group dev python /tmp/replay542.py
Exit: 0
Output:
    behaviour []
    builder []

### Call 8

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k heredoc 2>&1 | grep -E "^E  .*Error|^FAILED|passed|failed|slots" | cut -c1-200
Exit: 0
Output:
    E           AssertionError: ```
    E       AssertionError: ['reviews/round-1/behaviour.md: `S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<\'EOF\' import...o-project python -I -B "$S/e2e.py" "$S" "$PWD"`', 'revi
    FAILED tests/test_evidence_record.py::test_a_citation_going_on_after_its_heredoc_names_its_call
    FAILED tests/test_evidence_record.py::test_a_session_that_ran_a_heredoc_citation_whole_copied_nothing
    2 failed, 3 passed, 120 deselected in 1.65s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k heredoc 2>&1 | grep -E "^E  .*Error|^E .*assert|^FAILED|passed|failed|slots" | cut -c1-200
Exit: 0
Output:
    E       assert ['build/round...nt(url) EOF`'] == []
    FAILED tests/test_evidence_record.py::test_output_pasted_under_a_heredoc_citation_breaks_nothing
    1 failed, 4 passed, 120 deselected in 2.12s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k heredoc 2>&1 | grep -E "^E  .*Error|^E .*assert|^FAILED|passed|failed|slots" | cut -c1-240
Exit: 0
Output:
    E       AssertionError: ["reviews/round-1/behaviour.md's `## Evidence` cites no command (`$ <command>`)"]
    E       assert (1 == 1 and 'the harness refused every run of it before it started' in "reviews/round-1/behaviour.md's `## Evidence` cites no command (`$ <command>`)")
    E        +  and   'the harness refused every run of it before it started' = <module 'factory_evidence' from '<path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home/plugins/factory/scripts/evidence.py'>.
    E        +    where <module 'factory_evidence' from '<path-to-clone>/.claude/worktrees/544-failed-scratch-move-stays-home/plugins/factory/scripts/evidence.py'> = factory.evidence
    FAILED tests/test_evidence_record.py::test_a_citation_going_on_after_its_heredoc_names_its_call
    1 failed, 4 passed, 120 deselected in 11.57s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k heredoc 2>&1 | grep -E "^E  .*Error|^E .*assert|^FAILED|passed|failed|slots|^>" | cut -c1-240
Exit: 0
Output:
    >               assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (calls, found)
    E               AssertionError: ([{'command': 'S=/opt/e2e; mkdir "$S" && git init -q "$S/repo" && cat > "$S/e2e.py" <<\'EOF\'
    E               assert (0 == 1)
    FAILED tests/test_evidence_record.py::test_a_citation_going_on_after_its_heredoc_names_its_call
    1 failed, 4 passed, 120 deselected in 2.09s

### Call 12

Command:
    git diff plugins/factory/scripts/evidence.py | sed -n '/_judged/,$p' | grep '^[+-]'; git grep -n -i "copied reply" -- plugins/factory/README.md docs README.md AGENTS.md
Exit: 0
Output:
    +    return not any(_ran_in(own_calls, _command_key(c), own, name) for pair in cited for c in pair)
    -    cited = cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))
    +    cited = _cited(factory._placeholders(factory._own_folder(text, folder.name), root))
    -    cited = [_redacted(command, shapes) for command in cited]
    +    cited = [(_redacted(command, shapes), _redacted(longer, shapes)) for command, longer in cited]
    -    for command in cited:
    +    seen: set[str] = set()
    +    for command, longer in cited:
    +        if longer != command:
    +            # The lines after a heredoc are more of the command when a call ran them so, or, with
    +            # the command alone never run, was refused so; else they are pasted output (544 R1).
    +            more = found(_command_key(longer))
    +            if more[2:4] != (None, None) or (more[5] and (call, part, why) == (None, None, None)):
    +                command, written = longer, _command_key(longer)
    +                key, rest, call, part, flip, why = more
    +        if command in seen:
    +            continue
    +        seen.add(command)
    docs/REFERENCE.md:2394:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    plugins/factory/README.md:729:  directory, a copied reply, a record never written) are `scripts/evidence.py`'s docstring.

### Call 13

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 69%]
    ........................................................................ [ 92%]
    .......................                                                  [100%]
    311 passed in 56.03s

### Call 14

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    466 files already formatted

### Call 15

Command:
    uv run --group dev python /tmp/replay542.py
Exit: 0
Output:
    behaviour []
    builder []

### Call 16

Command:
    git grep -n "the lines after a cited heredoc\|Multi-line citations\|cited_commands()" -- plugins/factory docs README.md AGENTS.md; git status --short
Exit: 0
Output:
    plugins/factory/README.md:727:  the lines after a cited heredoc, `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
    plugins/factory/scripts/evidence.py:5:cited as `$ <command>`, exactly as it ran it (`cited_commands()`). The agent never copies an exit
    plugins/factory/scripts/evidence.py:166:Multi-line citations (263). A citation whose quote or heredoc is still open at a line's end, or
    plugins/factory/scripts/evidence.py:881:    """`cited_commands()`'s citations, each as `(command, longer)`, a pair once: `longer` is a
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
     M tests/test_modules.py
    ?? .sdlc/work/544-failed-scratch-move-stays-home/

### Call 17

Command:
    python3 - <<'EOF'
    p="plugins/factory/README.md"
    s=open(p,encoding="utf-8").read()
    i=s.index("  command is its finding instead. The rules the check applies"); j=s.index("  A shell call is a `Bash` one",i)
    import textwrap
    s=s[:i]+textwrap.fill(" ".join(s[i:j].split()),100,initial_indent="  ",subsequent_indent="  ",break_long_words=False,break_on_hyphens=False)+"\n"+s[j:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    rm -f /tmp/replay542.py; git diff plugins/factory/README.md
Exit: 0
Output:
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 82e00cea..cb7e4816 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -723,10 +723,10 @@ spec.
       and its kin), credentials redacted and vouched for in the records ledger, and the script checks
       each citation against that record (`evidence_problems()`), never the reply's own lines. A
       citation the check refuses is a stop, and its mend names each one; a behaviour check's failing
    -  command is its finding instead. The rules the check applies (a chain's parts,
    -  `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
    -  after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never
    -  written) are `scripts/evidence.py`'s docstring.
    +  command is its finding instead. The rules the check applies (a chain's parts, the lines after a
    +  cited heredoc, `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a
    +  `cd` home after a trip elsewhere, a failed call's move inside the checkout or into a scratch
    +  directory, a copied reply, a record never written) are `scripts/evidence.py`'s docstring.
       A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
       that tool instead: each agent that runs commands lists both, the check reads both alike, and
       close counts each by its own name (`Bash:git:push`, `PowerShell:git:push`). A verdict or

## Run 2

Session: ac7ac242-555d-4387-858b-401a65704017
Task: mend
Replaced: 63c75b491b6125cd

### Call 1

Command:
    git grep -n "the lines after a cited heredoc\|Multi-line citations\|cited_commands()" -- plugins/factory docs README.md AGENTS.md
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 2

Command:
    git grep -n "the lines after a cited heredoc\|Multi-line citations\|cited_commands()" -- plugins/factory docs README.md AGENTS.md
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 3

Command:
    git grep -n "the lines after a cited heredoc\|Multi-line citations\|cited_commands()" -- plugins/factory docs README.md AGENTS.md
Exit: 75
Output:
    544-failed-scratch-move-stays-home: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 4

Command:
    git grep -n "the lines after a cited heredoc\|Multi-line citations\|cited_commands()" -- plugins/factory docs README.md AGENTS.md
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:5:cited as `$ <command>`, exactly as it ran it (`cited_commands()`). The agent never copies an exit
    plugins/factory/scripts/evidence.py:166:Multi-line citations (263). A citation whose quote or heredoc is still open at a line's end, or
    plugins/factory/scripts/evidence.py:881:    """`cited_commands()`'s citations, each as `(command, longer)`, a pair once: `longer` is a

