# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 418ffedf-6f1b-4e92-9fcd-f5a06351190b
Task: build

### Call 1

Command:
    ls .sdlc/work/473-unsplit-citation-says-why && cat .sdlc/work/473-unsplit-citation-says-why/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    sentence goes where each already says to cite a command exactly as it ran
    (`plugins/factory/agents/reviewer-behaviour.md`, `builder.md`, `resolver.md`, and
    `plugins/factory/prompts/mend.md` where it repeats the rule). Tests beside the existing parts tests.

    ## Constraints

    - The evidence check stays the one judge (`evidence_problems()`), its rules stated once in
      `evidence.py`'s docstring, which gets the new refusal.
    - No citation that is refused today passes, and none that passes is refused.
    - Nothing names the repo the report came from.

    ## Open questions

    - Should the substring match be loose (the citation's words anywhere in the call) or only at
      a command boundary the script can still see? This change takes a whole-word run anywhere, since
      it only changes a refusal's words.
    ?? .sdlc/work/473-unsplit-citation-says-why/
    789974b5 File 2026-12-19-30
    998d9f9e Close 467-fewer-files-per-test
    8e8f1855 Each test writes fewer files: an empty git template for every repo the suite makes, and a shared template repo only where it pays

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py && grep -n "def \|CITED_\|^[A-Z_]* = " plugins/factory/scripts/evidence.py | head -80
Exit: 0
Output:
    887:def _expected_run(
    921:def _flipped(exit: int, flip: bool) -> str | None:
    925:        return None if exit else f"{CITED_RED_RUN} 0, where `!` expects a non-zero exit"
    926:    return f"{CITED_RED_RUN} {exit}" if exit else None
    931:EVIDENCE_NO_SECTION = f"has no `{EVIDENCE}` section"
    932:EVIDENCE_CITES_NOTHING = f"`{EVIDENCE}` cites no command"
    933:EVIDENCE_NO_RECORD = "evidence record"
    934:CITED_NEVER_RAN = "the session never ran it"
    935:CITED_NO_EXIT = "its last run has no exit"
    936:CITED_PART_RUN = "it ran only as part of"
    937:CITED_RED_RUN = "its last run exited"
    938:CITED_REFUSED = "the harness refused every run of it before it started"
    940:CITED_HOOK_REFUSED = "a hook refused its last run before it started"
    942:CITED_COPIED = (
    951:# (2026-12-08-19). Only these: an unknown wording stays a run with no exit (`CITED_NO_EXIT`).
    952:REFUSED_BEFORE_RUN = (
    960:NOT_EXECUTED = "Claude Code never ran it: "
    963:def _refused(call: dict) -> bool:
    975:HOOK_REFUSED_RE = re.compile(r"^PreToolUse:(?:Bash|PowerShell) hook error: ")
    978:def _hook_refused(call: dict) -> bool:

### Call 3

Command:
    sed -n 1,155p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    one implementation there. The mend, its prompts and its causes stay in `factory.py`.
    """

    from __future__ import annotations

    import contextlib
    import hashlib
    import json
    import re
    import shlex
    from pathlib import Path

    # `factory.py`'s own names, bound by its loader to a live view of them: never read while loading.
    factory = None


    # What a builder report and a behaviour check end with: each command its claims rest on
    # (`$ <command>`), checked against the session's own record of it (`evidence_problems()`, 244),
    # never against the reply's own `exit:` lines: with no record the script can trust, the reply is a
    # stop naming the record (280).

### Call 4

Command:
    sed -n 595,1324p plugins/factory/scripts/evidence.py
Exit: 0
Output:
                elif line.startswith("<<<", i):
                    i += 2
                elif m := HEREDOC_RE.match(line, i):
                    ends.append(m.group(3))
                    i = m.end() - 1
                elif ch == "#" and (i == 0 or line[i - 1].isspace()):
                    break
                i += 1
        return bool(quote or ends or command.rstrip(" \t").endswith("\\"))


    def cited_commands(text: str) -> list[str] | None:
        """The commands a reply's `## Evidence` cites, in order, each once: every `$ <command>` line
        from the heading to the next `## ` heading outside a fence, or the reply's end, read on
        through the lines after it while it is still open (`_still_open()`: a `\\` at its end, a
        quote or a heredoc not yet closed, 263). None when the reply has no `## Evidence`."""
        lines = text.splitlines()
        stripped = [line.strip() for line in lines]
    ...
    </persisted-output>

### Call 5

Command:
    grep -n "CITED_\|def mend_causes" -r plugins/factory/scripts/*.py scripts/*.py | grep -v "^plugins/factory/scripts/evidence.py" ; sed -n 440,456p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11424:    (evidence.CITED_NO_EXIT, "no-exit"), (evidence.CITED_PART_RUN, "part-run"),
    plugins/factory/scripts/factory.py:11425:    (evidence.CITED_RED_RUN, "red-run"),
    plugins/factory/scripts/factory.py:11445:def mend_causes(role: str, problems: list[str]) -> list[str]:
    def _command_key(command: str) -> str:
        """A command as a citation matches it: runs of whitespace collapsed, and an echoed exit
        (`ECHO_EXIT_RE`) dropped, so a citation with or without it names the same call (R3, R8), and
        any credential redacted as the record redacts it, so a citation still names its call."""
        return " ".join(ECHO_EXIT_RE.sub("", _redacted(command)).split())


    def _undoubled(key: str) -> str:
        """Citation `key` with one level of doubled backslashes undone, each `\\\\` read as `\\`
        (402): the text Markdown's escaping makes of a command that held a `\\`. Read only when `key`
        as written matches no run, and never the other way."""
        return key.replace("\\\\", "\\")


    # The main checkout's root as `factory._placeholders()` writes it, where no worktree's place under
    # it follows: the one mark a citation may write for this change's own worktree too (300).
    # `factory.py`'s `CLONE_MARK`, pinned by `tests/test_modules.py`.

### Call 6

Command:
    sed -n 11405,11475p plugins/factory/scripts/factory.py; grep -rn "never-run\|part-run\|hook-refused" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/[0-9]" | grep -v "factory.py:114" | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py:9769:# `MEND_CAUSE_NAMES` order: `builder 2 never-run,no-exit`. Written by `agent` alone, just before
    plugins/factory/scripts/factory.py:9774:    "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
    plugins/factory/scripts/factory.py:9776:    "refused", "copied", "hook-refused", "change-lines", "unrun", "other",
    tests/test_factory_agent.py:2215:    if cause == "never-run":
    tests/test_factory_agent.py:2235:    if cause == "hook-refused":
    tests/test_factory_agent.py:2243:    if cause == "part-run":
    tests/test_factory_agent.py:2283:    by its own cause; a citation of a file read with Read is `read-cited`, never `never-run`."""
    tests/test_factory_agent.py:2299:    assert factory.mend_causes("builder", [exit_, never, exit_]) == ["never-run", "no-exit"]
    tests/test_factory_agent.py:2332:        "builder 1 no-record", "builder 1 reask never-run"
    tests/test_retro.py:3864:        "runs/mend-causes": "builder 1 never-run,no-exit\nbuilder 1 reask red-run\n"
    tests/test_retro.py:3869:    assert counts["causes"] == {"never-run": 1, "no-exit": 1, "read-cited": 1, "other": 1}
    tests/test_retro.py:4341:        "runs/mend-causes": "builder 1 red-run,never-run\nbehaviour land-1 read-cited\n",
    tests/test_retro.py:4349:        ("red-run", 2), ("read-cited", 1), ("never-run", 1), ("unknown", 2)
    tests/test_retro.py:4359:             "by_cause": {"never-run": 2, "red-run": 2, "unknown": 3},
    tests/test_retro.py:4375:        "(2 per change); by cause, a mend with two counted under each: never-run 2, red-run 2, "
    .sdlc/retros/2026-12-11.md:83:### Autonomy: Two figures point the same way: agents' default calls held two times in three, and the escape rate fell to 0.02. The stops that added nothing were the spurious evidence stops, 1.23 per factory cha
    .sdlc/retros/2026-12-11.md:87:- Evidence: What changed underneath: Claude Code went from a mix of 2.1.323–2.1.332 to 2.1.332 only (46 of 46 changes). The plugin went from 1.12.0 (n 51) to 1.13.0, 1.14.0 and 1.14.1 (42, 2 and 2 of 46). Model
    .sdlc/retros/2026-12-11.md:88:- Recommendation: Find out why the behaviour and builder replies' evidence is read as "never-run" (41 of 54 stops). The likely cause is replies citing commands that don't appear in the session's own stream; fix
    .sdlc/retros/2026-12-11.md:495:- Spurious stops: build 48, landing 6, in 29 of 44 changes (1.23 per change); by cause, a mend with two counted under each: never-run 41, part-run 11, no-exit 2, red-run 2, verdict-lines 2, read-cited 1, unkno
    scripts/factory_records.py:73:    "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",

### Call 7

Command:
    grep -n "exactly as\|as it ran\|unpiped\|own call" plugins/factory/agents/builder.md plugins/factory/agents/reviewer-behaviour.md plugins/factory/agents/resolver.md plugins/factory/prompts/mend.md; grep -n "def test.*part\|command_parts" tests/test_evidence.py | head -40
Exit: 0
Output:
    plugins/factory/agents/builder.md:84:run each command you'll cite as its own call: Windows PowerShell 5.1 has no `&&`, and a `;`
    plugins/factory/agents/builder.md:87:`$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    plugins/factory/agents/builder.md:292:you say passed), each on a `$ ` line, written exactly as you ran it, with no `exit:` line and no
    plugins/factory/agents/builder.md:294:keeps its output's tail beside your report, so run a cited command unpiped: a pipe's exit is its
    plugins/factory/agents/builder.md:295:last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with
    plugins/factory/agents/builder.md:296:`&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it
    plugins/factory/agents/builder.md:299:lines (a `python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file
    plugins/factory/agents/reviewer-behaviour.md:54:run each command you'll cite as its own call: Windows PowerShell 5.1 has no `&&`, and a `;`
    plugins/factory/agents/reviewer-behaviour.md:57:`$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    plugins/factory/agents/reviewer-behaviour.md:132:cite only a command you ran in a shell, written exactly as you ran it. A path in it may say
    plugins/factory/agents/reviewer-behaviour.md:137:one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    plugins/factory/agents/reviewer-behaviour.md:140:`python3 -c "…"`, a heredoc) as it ran, every line of it, or put the script in a file and cite
    plugins/factory/agents/resolver.md:27:run each command you'll cite as its own call: Windows PowerShell 5.1 has no `&&`, and a `;`
    plugins/factory/agents/resolver.md:30:`$?`, which PowerShell prints as `True` or `False`, never an exit. Cite each command exactly as it
    plugins/factory/agents/resolver.md:74:exactly as you ran it, with no `exit:` line and no copied output. The script reads each command's
    plugins/factory/agents/resolver.md:75:exit and output from your session itself, so run a cited command unpiped: a pipe's exit is its
    plugins/factory/agents/resolver.md:76:last stage's. Run each command you'll cite as its own call, or, under `Bash`, join them with
    plugins/factory/agents/resolver.md:77:`&&`, never `;` (a `;` chain's exit is its last command's alone), and cite each exactly as it
    plugins/factory/agents/resolver.md:78:ran. Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran, every line of
    plugins/factory/prompts/mend.md:10:The script can't accept your evidence: ${problems}. Run each command named again, unpiped, and reply again, the whole reply, ending with ## Evidence: each command your claims rest on as `$$ <command>`, exa

### Call 8

Command:
    sed -n 128,146p plugins/factory/agents/reviewer-behaviour.md; echo ----; sed -n 70,82p plugins/factory/agents/resolver.md; echo ---; cat plugins/factory/prompts/mend.md; echo ---; grep -n "^def test" tests/test_evidence.py | wc -l; grep -n "never_ran\|NEVER_RAN\|def _record\|def _write\|^def _\|^def [a-z_]*(" tests/test_evidence.py | head -40
Exit: 0
Output:
    Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and neve

    ## risk

    Your decision escalates a look with no risk the script reads: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, each `- ESCALATED: look:` line followed straight away by its risk, ind

    ## arbitrate

    The script couldn't read your answers: ${problems}. Reply again, the whole reply, answering each change exactly once as plain text with no emphasis, `- KEPT: <role>: C<n>: <why>` or `- DROPPED: <role>: C<n>: <the change> — <why>`.
    ---
           6
    22:def _issue(created: str, *labels: str, state: str = "OPEN") -> dict:
    26:def _by_window(rows: list[dict]) -> dict[str, dict]:
    30:def test_change_issues_are_not_counted():
    35:def test_an_issue_falls_in_the_window_its_tag_closes():
    46:def test_areas_lost_work_and_open_are_counted():
    59:def test_no_tags_is_one_unreleased_window():
    64:def test_render_prints_counts_only():
    72:def test_a_failing_gh_is_an_exit_and_stderr_never_a_count(monkeypatch, capsys):

### Call 9

Command:
    grep -ln "command_parts\|CITED_NEVER_RAN" tests/*.py; grep -n "command_parts\|CITED_NEVER_RAN" tests/*.py | head -30
Exit: 0
Output:
    tests/test_evidence_record.py:1397:    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    tests/test_evidence_record.py:1404:        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], ran
    tests/test_evidence_record.py:1414:        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], dir
    tests/test_evidence_record.py:1417:    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "it moved away"
    tests/test_evidence_record.py:1423:        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], moving
    tests/test_evidence_record.py:1428:    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "only `&&`"
    tests/test_evidence_record.py:1512:             "READ_NOT_RUN", "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN",
    tests/test_evidence_record.py:1672:        for other in (factory.evidence.CITED_NEVER_RAN, factory.evidence.CITED_NO_EXIT):
    tests/test_evidence_record.py:1760:        for other in (factory.evidence.CITED_NEVER_RAN, factory.evidence.CITED_NO_EXIT,
    tests/test_evidence_record.py:1783:    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    tests/test_evidence_record.py:1786:    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    tests/test_evidence_record.py:1791:    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    tests/test_evidence_record.py:1840:        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (output, found)
    tests/test_evidence_record.py:1862:    assert factory.evidence.CITED_NEVER_RAN not in found[0], found
    tests/test_evidence_record.py:1900:        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (role, found)
    tests/test_evidence_record.py:1903:    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    tests/test_evidence_record.py:1906:    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    tests/test_evidence_record.py:1962:        assert factory.evidence.CITED_NEVER_RAN not in problem, problem
    tests/test_evidence_record.py:1972:    never = factory.evidence.CITED_NEVER_RAN
    tests/test_evidence_record.py:2040:        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (into, found)

### Call 10

Command:
    sed -n 1,40p tests/test_evidence_record.py; echo ...; sed -n 855,935p tests/test_evidence_record.py; echo ...; sed -n 1500,1525p tests/test_evidence_record.py; echo ...; sed -n 1770,1795p tests/test_evidence_record.py
Exit: 0
Output:
        judged against that run; a citation matching nothing either way never ran; the fallback goes
        one way only."""
        doubled = FIND.replace("\\", "\\\\")
        assert doubled != FIND
        assert _hooked(tmp_path, doubled) == []
        assert _hooked(tmp_path, f"! {RM}", doubled, role="behaviour") == []
        found = _hooked(tmp_path, doubled.replace("ls", "cat"))
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
        # One level only: `\\\\` cited for a run of `\` doesn't match it.
        found = _hooked(tmp_path, FIND.replace("\\", "\\\\\\\\"))
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
        rel = "build/round-1.md"
        # One way only: a run of `\\` is never matched by a citation of `\`.
        ran = [_call("printf 'a\\\\b'", 0)]
        found = _judged(tmp_path, rel, "Done.\n\n## Evidence\n\n$ printf 'a\\b'\n", ran)
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
        # A citation that matches as written is judged as written, its red run red.
        both = [_call("printf 'a\\\\b'", 1), _call("printf 'a\\b'", 0)]
        found = _judged(tmp_path, rel, "Done.\n\n## Evidence\n\n$ printf 'a\\\\b'\n", both)
        assert len(found) == 1 and "its last run exited 1" in found[0], found

### Call 11

Command:
    grep -n "^def _parted\|^def _call\|^def _judged" -A14 tests/test_evidence_record.py | head -60
Exit: 0
Output:
    679-        record.unlink()
    680-    for k, calls in enumerate(runs, 1):
    681-        factory.evidence.write_evidence_record(root, folder, path, f"s-{k}", "build", calls)
    682-    return factory.evidence.evidence_problems(root, folder, path, role)
    --
    1047:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    1048-    rel = "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md"
    1049-    return _judged(tmp_path, rel, f"Done.\n\n## Evidence\n\n$ {cited}\n", calls, role=role)
    1050-
    1051-
    1052-def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    1053-    """249: a citation that is one stage of a pipeline or one command of a chain in a call the
    1054-    session ran counts as run, for a behaviour check whatever the call's exit; one in no call is
    1055-    still never run, and a part of a call with no exit still has none."""
    1056-    calls = [
    1057-        _call('grep -n "own\\|code" autopilot.py | head -30', 0),
    1058-        _call("ruff check a.py && ruff format --check a.py && git status --short", 1),
    1059-        _call("cat gate.md | head -12; ls build", 0),
    1060-        _call("uv run pytest -q t.py | tail -3", None, why="it ran in the background"),
    1061-    ]

### Call 12

Command:
    sed -n 1052,1100p tests/test_evidence_record.py; grep -n "Run each command you'll cite as its own call\|def test.*prompt" tests/test_evidence_record.py | head
Exit: 0
Output:
        other part the call's exit doesn't tell names the `&&` way (259)."""
        hidden = "uv run pytest -q t.py"
        piped = _call(f"{hidden} 2>&1 | tail -4", 0, "1 failed")
        found = _parted(tmp_path, hidden, [piped])
        assert found == [
            f"build/round-1.md: `{hidden}`: it ran only as part of `{hidden} 2>&1 | tail -4`, whose "
            "exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"
        ], found
        for role in ("builder", "resolver"):
            assert _parted(tmp_path, "tail -4", [piped], role) == [], role
        chain = _call("ruff check a.py && ruff format --check a.py && git status --short", 0)
        for cited in ("ruff check a.py", "ruff format --check a.py", "git status --short"):
            assert _parted(tmp_path, cited, [chain]) == [], cited
        red_chain = {**chain, "exit": 1}
        assert "doesn't tell" in _parted(tmp_path, "ruff check a.py", [red_chain])[0]
        after = _call("cd wt; ./check.sh", 2)
        assert _parted(tmp_path, "./check.sh", [after]) == [
            "build/round-1.md: `./check.sh`: its last run exited 2"
    829:def test_the_evidence_prompts_ask_for_citations() -> None:
    1910:def test_the_evidence_prompts_ask_for_a_response_of_its_own() -> None:

### Call 13

Command:
    sed -n 1910,1935p tests/test_evidence_record.py; grep -n "^PLUGIN\|^AGENTS\|^PROMPTS\|^ROOT" tests/test_evidence_record.py
Exit: 0
Output:
    # ---------------------------------------------------------------- 337: a copied reply

    DIFF = "git diff"
    READ = f"cd <path-to-clone>/.sdlc/work/{NAME} && cat intent.md; ls spec.md"


    def _replied(
        tmp_path, cited: list[str], runs: list[tuple[str, str, list[dict]]], replaced: list[str] | None
    ) -> list[str]:
        """`evidence_problems()` on a behaviour check citing `cited`, its record holding one run per
        `(session, task, calls)` in `runs`, the last one's `Replaced:` the digest of `replaced`'s
        citations (none when None)."""
        root = tmp_path / "repo"
        if not root.exists():
            root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        path = folder / "reviews" / "round-1" / "behaviour.md"
    825:AGENTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "agents"

### Call 14

Command:
    tail -5 tests/test_evidence_record.py; wc -l tests/test_evidence_record.py
Exit: 0
Output:
        assert code == 0 and out["evidence"]["problem"] is None, out
        target = folder / "build" / "round-1.md"
        assert HOSTED in (folder / "build" / "round-1.evidence.md").read_text(encoding="utf-8")
        base_redacts(root, HOST_PATTERN)
        assert factory.evidence.evidence_problems(root, folder, target, "builder") == []
        2220 tests/test_evidence_record.py

### Call 15

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ---------------------------------------------------------------- 473: a call kept whole says why

    PYTEST = "uv run pytest -q t.py"
    # Each shape `command_parts()` keeps whole, with the reason its refusal names.
    UNSPLIT = (
        (f"n=$({PYTEST} | tail -1); echo $n", "UNSPLIT_SUBSTITUTION"),
        (f"echo `{PYTEST}`; ls", "UNSPLIT_SUBSTITUTION"),
        (f"(cd wt && {PYTEST}); ls", "UNSPLIT_SUBSHELL"),
        (f"{PYTEST} & sleep 1; ls", "UNSPLIT_BACKGROUND"),
        (f"{PYTEST} |& tail -3", "UNSPLIT_PIPE_ERR"),
        (f"{PYTEST}; grep x <<< 'a b'", "UNSPLIT_HERESTRING"),
        (f"{PYTEST}; cat <<EOF\nnever closed", "UNSPLIT_HEREDOC"),
        (f"{PYTEST}; echo 'open", "UNSPLIT_QUOTE"),
        (f"{PYTEST}; ; ls", "UNSPLIT_EMPTY"),
    )


    @pytest.mark.portable
    def test_a_call_kept_whole_names_why() -> None:
        """473: `_split()` gives the reason `command_parts()` kept a call whole, one per shape, and
        none for a call it split or a lone command; `command_parts()` returns what it always did."""
        ev = factory.evidence
        for whole, reason in UNSPLIT:
            assert ev._split(whole) == ([("", whole.strip())], getattr(ev, reason)), whole
            assert ev.command_parts(whole) == [("", whole.strip())], whole
        for split in (f"{PYTEST} 2>&1 | tail -5; ls", PYTEST, "a && b || c"):
            parts, reason = ev._split(split)
            assert reason is None and parts == ev.command_parts(split), split


    def test_a_citation_inside_a_call_kept_whole_says_so(tmp_path) -> None:
        """473: a citation no call ran whole or as a part, but that is a whole-word run inside a call
        kept whole, is refused as never run on its own, naming the call, the reason it stayed whole
        and to run the command on its own, for the builder and the behaviour check alike."""
        ev = factory.evidence
        for whole, reason in UNSPLIT:
            for role in ("builder", "behaviour"):
                found = _parted(tmp_path, PYTEST, [_call(whole, 0)], role)
                assert len(found) == 1, (whole, role, found)
                shown = " ".join(whole.split())
                assert ev.CITED_NEVER_RAN in found[0] and ev.CITED_UNSPLIT in found[0], found
                assert f"`{shown}`" in found[0] and getattr(ev, reason) in found[0], found
                assert found[0].endswith("run it on its own and cite that run"), found
        negated = _parted(tmp_path, f"! {PYTEST}", [_call(UNSPLIT[0][0], 0)])
        assert len(negated) == 1 and ev.UNSPLIT_SUBSTITUTION in negated[0], negated


    def test_other_citations_read_as_before(tmp_path) -> None:
        """473: a plain chain still passes; a citation in no call, or only a piece of a word in a call
        kept whole, is refused in the old words; a copied reply keeps its own refusal."""
        ev = factory.evidence
        chain = _call(f"{PYTEST} 2>&1 | tail -5; ls", 0)
        assert _parted(tmp_path, PYTEST, [chain], "behaviour") == []
        kept = _call(UNSPLIT[0][0], 0)
        assert _parted(tmp_path, "cat other.md", [kept], "behaviour") == [
            "reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; "
            + ev.READ_NOT_RUN
        ]
        for piece in ("run pytest -q t", "pytest -q t.py | tail -1); echo"):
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
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py")
    t = p.read_text()
    t = t.replace('("run pytest -q t", "pytest -q t.py | tail -1); echo")', '("run pytest -q t", "q t.py")')
    t = t.replace("    kept whole, is refused in the old words; a copied reply keeps its own refusal.\"\"\"", "    kept whole, is refused in the old words.\"\"\"")
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "kept_whole or read_as_before or never_inside" 2>&1 | tail -15
Exit: 75
Output:
    473-unsplit-citation-says-why: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 17

Command:
    grep -n '"q t.py"\|copied reply keeps' tests/test_evidence_record.py
Exit: 0
Output:
    2272:    kept whole, is refused in the old words; a copied reply keeps its own refusal."""

### Call 18

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "kept_whole or read_as_before or never_inside"
Exit: 1
Output:
            said = "never inside a substitution, a subshell or a background job"
            for path in (*(AGENTS / n for n in ("builder.md", "reviewer-behaviour.md", "resolver.md")),
                         AGENTS.parent / "prompts" / "mend.md"):  # fmt: skip
    >           assert said in " ".join(path.read_text(encoding="utf-8").split()), path.name
    E           AssertionError: builder.md
    E           assert 'never inside a substitution, a subshell or a background job' in "--- name: builder description: Plans and implements one change in its own worktree, from its approved spec (or a Tier...he report above, with the hook's me
    E            +  where "--- name: builder description: Plans and implements one change in its own worktree, from its approved spec (or a Tier...he report above, with the hook's message; cited plainly it is a stop. A report without this secti
    E            +    where <built-in method join of str object at 0x1032b5e20> = ' '.join
    E            +    and   ['---', 'name:', 'builder', 'description:', 'Plans', 'and', ...] = <built-in method split of str object at 0xc32070000>()
    E            +      where <built-in method split of str object at 0xc32070000> = "---\nname: builder\ndescription: Plans and implements one change in its own worktree, from its approved spec (or a Ti...report above, with\nthe hook's message
    E            +        where "---\nname: builder\ndescription: Plans and implements one change in its own worktree, from its approved spec (or a Ti...report above, with\nthe hook's message; cited plainly it is a stop. A report without this s
    E            +          where read_text = PosixPath('<path-to-clone>/.claude/worktrees/473-unsplit-citation-says-why/plugins/factory/agents/builder.md').read_text

    tests/test_evidence_record.py:2296: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_call_kept_whole_names_why - Attr...
    FAILED tests/test_evidence_record.py::test_a_citation_inside_a_call_kept_whole_says_so
    FAILED tests/test_evidence_record.py::test_other_citations_read_as_before - A...
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_say_never_inside_a_substitution
    4 failed, 88 deselected in 35.46s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    t = p.read_text()
    start = t.index("def command_parts(command: str) -> list[tuple[str, str]]:")
    end = t.index("def _pipefail(")
    body = t[start:end]
    old_head = body[: body.index('    whole = [("", command.strip())]')]
    rest = body[len(old_head):]
    new_head = '''# Why `command_parts()` kept a call whole (473), each said once, named in `CITED_UNSPLIT`'s refusal.
    UNSPLIT_SUBSTITUTION = "it holds a `$(…)` or backtick substitution"
    UNSPLIT_SUBSHELL = "it holds a `( … )` subshell"
    UNSPLIT_HERESTRING = "it holds a `<<<` here-string"
    UNSPLIT_HEREDOC = "it holds a heredoc the script can't read"
    UNSPLIT_BACKGROUND = "it holds a `&` that runs in the background"
    UNSPLIT_PIPE_ERR = "it holds a `|&`"
    UNSPLIT_QUOTE = "it leaves a quote open"
    UNSPLIT_EMPTY = "it holds an empty command between its separators"


    ''' + old_head.replace(
        "    a `|&`, or an empty part but a last one after `;` or a newline.\"\"\"\n",
        "    a `|&`, or an empty part but a last one after `;` or a newline. `_split()` says which.\"\"\"\n"
        "    return _split(command)[0]\n\n\n"
        "def _split(command: str) -> tuple[list[tuple[str, str]], str | None]:\n"
        "    \"\"\"`command_parts()`'s parts of `command`, and, when it kept the call whole, the reason\n"
        "    (an `UNSPLIT_*` wording, 473); None when it split the call, or found one command alone.\"\"\"\n",
    )
    assert "_split(command)[0]" in new_head
    reps = [
        ('        elif ch == "`" or (ch == "$" and ahead == "("):\n            return whole',
         '        elif ch == "`" or (ch == "$" and ahead == "("):\n            return whole, UNSPLIT_SUBSTITUTION'),
        ('        elif ch in "()" or command.startswith("<<<", i):\n            return whole',
         '        elif ch in "()":\n            return whole, UNSPLIT_SUBSHELL\n        elif command.startswith("<<<", i):\n            return whole, UNSPLIT_HERESTRING'),
        ('in ";&|<>"):\n                return whole', 'in ";&|<>"):\n                return whole, UNSPLIT_HEREDOC'),
        ('            if pending and opener != len(parts):\n                return whole',
         '            if pending and opener != len(parts):\n                return whole, UNSPLIT_HEREDOC'),
        ('            if end is None:\n                return whole', '            if end is None:\n                return whole, UNSPLIT_HEREDOC'),
        ('            if ahead == "&":\n                return whole', '            if ahead == "&":\n                return whole, UNSPLIT_PIPE_ERR'),
        ('in "<>")):\n                return whole', 'in "<>")):\n                return whole, UNSPLIT_BACKGROUND'),
        ('    if quote or pending:\n        return whole', '    if quote:\n        return whole, UNSPLIT_QUOTE\n    if pending:\n        return whole, UNSPLIT_HEREDOC'),
        ('    if not parts or any(not text for _, text in parts):\n        return whole\n    return parts',
         '    if not parts or any(not text for _, text in parts):\n        return whole, UNSPLIT_EMPTY\n    return parts, None'),
    ]
    for a, b in reps:
        assert rest.count(a) == 1, a
        rest = rest.replace(a, b)
    assert "return whole\n" not in rest, rest
    t = t[:start] + new_head + rest + t[end:]
    p.write_text(t)
    EOF
    grep -n "return whole\|return parts" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    750:            return whole, UNSPLIT_SUBSTITUTION
    756:            return whole, UNSPLIT_SUBSHELL
    758:            return whole, UNSPLIT_HERESTRING
    763:                return whole, UNSPLIT_HEREDOC
    765:                return whole, UNSPLIT_HEREDOC
    773:                return whole, UNSPLIT_HEREDOC
    795:                return whole, UNSPLIT_PIPE_ERR
    803:                return whole, UNSPLIT_BACKGROUND
    811:        return whole, UNSPLIT_QUOTE
    813:        return whole, UNSPLIT_HEREDOC
    818:        return whole, UNSPLIT_EMPTY
    819:    return parts, None
    935:        return whole[0], None, whole[1]

### Call 20

Command:
    sed -n 461,472p plugins/factory/scripts/evidence.py; grep -n "line-length" pyproject.toml
Exit: 0
Output:
    def _cloned(key: str, name: str | None) -> list[str]:
        """The keys citation `key` names a run by (300): itself, and, when it writes a bare
        `<path-to-clone>` (`BARE_CLONE_RE`), the same with each written as change `name`'s own
        worktree, `<path-to-clone>/.claude/worktrees/<name>`. One way only: a citation that spells
        out a worktree names only that worktree's runs, and another change's worktree is never its."""
        if not name or not BARE_CLONE_RE.search(key):
            return [key]
        return [key, BARE_CLONE_RE.sub(f"<path-to-clone>/.claude/worktrees/{name}", key)]


    # A citation's leading `cd <dir> && ` (305), and every `cd`, `pushd` or `popd` a call runs, at its
    # start or after a separator or an opening subshell.
    28:line-length = 100

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    t = p.read_text()
    def rep(a, b):
        global t
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    rep("# Why `command_parts()` kept a call whole (473), each said once, named in `CITED_UNSPLIT`'s refusal.\n",
        "# Why `command_parts()` kept a call whole (473), each said once, named by `CITED_UNSPLIT`'s refusal.\n".replace("each said once, ", ""))
    rep('''# A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.''',
    '''# A never-ran citation inside a call `command_parts()` kept whole (473, `_unsplit_run()`): said
    # after `CITED_NEVER_RAN`'s words, so its mend's cause stays `never-run`, with the reason.
    CITED_UNSPLIT = "which the script can't split into its commands"
    # A never-ran citation of a copied reply (337 R7, `_copied()`), said in words of its own.''')
    rep('''def _copied(text: str,''', '''# A citation's whole-word edges inside a call's text (473): its start or end, whitespace, or a
    # character that ends a word in the shell (a separator, a parenthesis, a backtick, a quote).
    WORD_EDGE = r"\\s;&|()`'\\"<>"


    def _unsplit_run(calls: list[dict], key: str, name: str) -> tuple[dict, str] | None:
        """The latest of `calls` that `command_parts()` kept whole (`_split()`) and whose text holds
        citation `key`, a `! ` citation's bare command, as a whole-word run (`WORD_EDGE`), any bare
        `<path-to-clone>` read as `_cloned()` reads it (473): `(call, reason)`. None when no call
        does. Read only for a citation no call ran, to say why: it never makes one pass."""
        bare = key.removeprefix(NEGATED).strip() if key.startswith(NEGATED) else key
        found = [
            re.compile(rf"(?<![^{WORD_EDGE}]){re.escape(k)}(?![^{WORD_EDGE}])")
            for k in _cloned(bare, name)
            if k
        ]
        for call in reversed(calls):
            reason = _split(ECHO_EXIT_RE.sub("", call["command"]))[1]
            if reason and any(f.search(_command_key(call["command"])) for f in found):
                return call, reason
        return None


    def _copied(text: str,''')
    rep('''        elif call is None:
                first = key.removeprefix(NEGATED).split()[:1]''',
    '''        elif call is None and (inside := _unsplit_run(calls, key, folder.name)):
                whole = " ".join(inside[0]["command"].split())
                problems.append(f"{where}: `{shown}`: {CITED_NEVER_RAN} on its own: it ran inside "
                                f"`{whole}`, {CITED_UNSPLIT} ({inside[1]}): run it on its own and "
                                "cite that run")  # fmt: skip
            elif call is None:
                first = key.removeprefix(NEGATED).split()[:1]''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "kept_whole or read_as_before"
Exit: 75
Output:
    473-unsplit-citation-says-why: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 22

Command:
    grep -c "CITED_UNSPLIT" plugins/factory/scripts/evidence.py
Exit: 75
Output:
    473-unsplit-citation-says-why: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 23

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "kept_whole or read_as_before or never_inside"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 88 deselected in 6.19s

### Call 24

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_evidence_record.py tests/test_prompts.py tests/test_modules.py
Exit: 1
Output:
                path.parent.mkdir(exist_ok=True)
                path.write_text(told, encoding="utf-8", newline="\n")
    >       assert told == path.read_text(encoding="utf-8")
    E       AssertionError: assert 'Change folde... a gate slot.' == 'Change folde... a gate slot.'
    E
    E         Skipping 518 identical leading characters in diff, use -v to show
    E         - n, unpiped, and reply again, the whole reply, ending with ## Evidence: each command your claims rest on as `$ <command>`, exactly as you ran it.
    E         + n, unpiped and never inside a substitution, a subshell or a background job, and reply again, the whole reply, ending with ## Evidence: each command your claims rest on as `$ <command>`, exactly as you ran it.
    E
    E           A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.

    tests/test_prompts.py:594: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-mend-evidence]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-reask-evidence]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-behaviour]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-builder]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch-mend-builder]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[reask-builder]
    6 failed, 361 passed in 73.09s (0:01:13)

### Call 25

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_prompts.py -k test_every_prompt_matches_its_recorded_copy
Exit: 75
Output:
    473-unsplit-citation-says-why: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 26

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_prompts.py -k test_every_prompt_matches_its_recorded_copy
Exit: 75
Output:
    473-unsplit-citation-says-why: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 27

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k test_every_prompt_matches_its_recorded_copy
Exit: 75
Output:
    473-unsplit-citation-says-why: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 28

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k test_every_prompt_matches_its_recorded_copy
Exit: 75
Output:
    473-unsplit-citation-says-why: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 29

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k test_every_prompt_matches_its_recorded_copy
Exit: 0
Output:
    ........................................................................ [ 88%]
    .........                                                                [100%]
    81 passed, 21 deselected in 0.36s

### Call 30

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     M tests/prompts/land-reask-evidence.txt
     M tests/prompts/mend-behaviour.txt
     M tests/prompts/mend-builder.txt
     M tests/prompts/patch-mend-builder.txt
     M tests/prompts/reask-builder.txt
     M tests/test_evidence_record.py
    ?? .sdlc/work/473-unsplit-citation-says-why/
     plugins/factory/agents/builder.md            | 10 ++--
     plugins/factory/agents/resolver.md           | 10 ++--
     plugins/factory/agents/reviewer-behaviour.md |  8 ++-
     plugins/factory/prompts/mend.md              |  2 +-
     plugins/factory/scripts/evidence.py          | 85 +++++++++++++++++++++++-----
     tests/prompts/land-mend-evidence.txt         |  2 +-
     tests/prompts/land-reask-evidence.txt        |  2 +-
     tests/prompts/mend-behaviour.txt             |  2 +-
     tests/prompts/mend-builder.txt               |  2 +-
     tests/prompts/patch-mend-builder.txt         |  2 +-
     tests/prompts/reask-builder.txt              |  2 +-
     tests/test_evidence_record.py                | 76 +++++++++++++++++++++++++
     12 files changed, 172 insertions(+), 31 deletions(-)

### Call 31

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_evidence_record.py tests/test_prompts.py tests/test_modules.py
Exit: 75
Output:
    473-unsplit-citation-says-why: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 32

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_evidence_record.py tests/test_prompts.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 58%]
    ........................................................................ [ 78%]
    ........................................................................ [ 98%]
    .......                                                                  [100%]
    367 passed in 46.06s

### Call 33

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_evidence_record.py:2278:83
         |
    2277 |     assert _parted(tmp_path, "cat other.md", [kept], "behaviour") == [
         -         "reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; "
         -         + ev.READ_NOT_RUN
    2278 +         "reviews/round-1/behaviour.md: `cat other.md`: the session never ran it; " + ev.READ_NOT_RUN
    2279 |     ]
         |

    1 file would be reformatted, 1 file already formatted

### Call 34

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev pytest -q tests/test_evidence_record.py -k "kept_whole or read_as_before or never_inside"
Exit: 0
Output:
    All checks passed!
    2 files already formatted
    ....                                                                     [100%]
    4 passed, 88 deselected in 60.20s (0:01:00)

### Call 35

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 473
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/473-unsplit-citation-says-why/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

