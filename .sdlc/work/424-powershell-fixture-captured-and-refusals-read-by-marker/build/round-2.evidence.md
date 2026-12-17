# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a5bbb680-77a4-4f29-8146-0b8aa87b5af5
Task: build

### Call 1

Command:
    cd .sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker && ls -R && cat decision-1.md && cat intent.md spec.md plan.md && cat decisions.md notes.md 2>/dev/null
Exit: 1
Output:
    ## Work order

    1. Fixture rebuilt; the existing PowerShell tests updated to its real shapes (red where they
       now see the refused call as a run with no exit).
    2. The marker read in `session_calls()` and `_refused()`; the refused-call tests go green.
    3. `unrun_reply()` over the fixture; `test_modules` name; docstrings.

    ## Tests

    - Fixture read: commands, exits, the bare `Exit code 1`, the exit 75 with stderr, the background
      call's `why`, the refused call's `why` and `_refused()` true.
    - Judged: the refused call cited is `CITED_REFUSED`, naming its words, never `CITED_NO_EXIT`.
    - Each marker alone, and the two phrases still refused; a `why` with no marker not.
    - A hook's marked refusal reads as 402 reads it (`test_a_hook_s_marked_refusal_reads_as_before`).
    - `unrun_reply()`: `1 of 5` with `UNRUN:`, the refused call not among the started.

    ## Rollback

    `git revert` undoes it all: nothing written outside the repo.

### Call 2

Command:
    cd .sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker && cat decisions.md; cat findings.md; cat build/round-2.restart.md; cat build/round-1.md; ls ../; git -C . status --short; git log --oneline -3
Exit: 0
Output:
    - UNTESTABLE: none

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_unrun.py tests/test_modules.py tests/test_nothing_local.py tests/test_metrics.py
    $ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_unrun.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_re
    ```
    424-powershell-fixture-captured-and-refusals-read-by-marker
    inbox.md
     M ../../../plugins/factory/scripts/evidence.py
     M ../../../tests/fixtures/stream-powershell-calls.jsonl
     M ../../../tests/test_evidence_record.py
     M ../../../tests/test_modules.py
     M ../../../tests/test_unrun.py
    ?? ./
    6f0a2d24 Close 423-stopping-nits-carried-powershell-writes-counted-nits-read-once
    1e57ace6 A nit that predicts a stop is carried, PowerShell's file writes are counted, and open-seed reads the nits once
    2b2b7a08 Close 420-scratch-repos-never-gc-and-git-failures-say-why

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/424-powershell-fixture-captured-and-refusals-read-by-marker && grep -n "_marked\|def test_a_call_the_stream_marks\|def test_a_hook_s_marked\|def test_a_marked_refusal" tests/test_evidence_record.py
Exit: 0
Output:
    1546:def _marked(
    1575:def test_a_call_the_stream_marks_as_never_run_is_refused(denied_event, meta) -> None:
    1579:    [call] = factory.evidence.session_calls(_marked(denied_event, meta))
    1582:    [plain] = factory.evidence.session_calls(_marked(False, False))
    1584:    marked = factory.evidence.session_calls(_marked(denied_event, meta, words=DENIED))
    1589:def test_a_hook_s_marked_refusal_reads_as_before() -> None:
    1593:    [call] = factory.evidence.session_calls(_marked(False, True, words=words, hook=True))
    1596:    [call] = factory.evidence.session_calls(_marked(False, True, hook=True))
    1600:def test_a_marked_refusal_is_cited_as_refused_through_the_record(tmp_path) -> None:
    1604:    found, _ = _streamed(tmp_path, reply, _marked(True, True))
    1608:    found, _ = _streamed(tmp_path, reply, green, _marked(False, True))

### Call 4

Command:
    git diff plugins/factory/scripts/evidence.py | head -150
Exit: 0
Output:
    +    with `subtype: "permission_denied"` names by its `tool_use_id`, and each `tool_result_meta`
    +    entry with a `non_execution_kind` names by its `id`, as Claude Code 2.1.317 writes both. A
    +    hook's refusal (`refused_by: "hook"`) is left out: it is a run (402, `_hook_refused()`)."""
    +    ids: set[str] = set()
    +    for event in events:
    +        denied = event.get("type") == "system" and event.get("subtype") == "permission_denied"
    +        if denied and isinstance(event.get("tool_use_id"), str):
    +            ids.add(event["tool_use_id"])
    +        meta = event.get("tool_result_meta") if event.get("type") == "user" else None
    +        for entry in meta if isinstance(meta, list) else []:
    +            if not isinstance(entry, dict) or entry.get("refused_by") == "hook":
    +                continue
    +            if entry.get("non_execution_kind") and isinstance(entry.get("id"), str):
    +                ids.add(entry["id"])
    +    return ids
    +
    +
     def _read_result(call: dict, block: dict) -> None:
         """Fill `call`'s exit, why and output from its `tool_result` block, as `session_calls()`
         says."""

### Call 5

Command:
    python3 - <<'EOF'
    p='tests/test_evidence_record.py'
    s=open(p).read()
    s=s.replace('''def _marked(
        denied_event: bool, meta: bool, words: str = "pwsh exited with code 1", hook: bool = False
    ) -> str:
        """A one-call `PowerShell` stream in the captured shape (`stream-powershell-calls.jsonl`),
        its error result marked as never executed by a `permission_denied` event, a
        `non_execution_kind` on its `tool_result_meta`, both or neither; `hook`, the meta says a
        hook refused it, as `stream-hook-refusal.jsonl`'s does."""
        use = {"type": "tool_use", "id": "toolu_x", "name": "PowerShell",''','''def _marked(
        denied_event: bool,
        meta: bool,
        words: str = "pwsh exited with code 1",
        hook: bool = False,
        tool: str = "PowerShell",
    ) -> str:
        """A one-call `tool` stream (`PowerShell` unless named) in the captured shape
        (`stream-powershell-calls.jsonl`), its error result marked as never executed by a
        `permission_denied` event, a `non_execution_kind` on its `tool_result_meta`, both or neither;
        `hook`, the meta says a hook refused it, as `stream-hook-refusal.jsonl`'s does."""
        use = {"type": "tool_use", "id": "toolu_x", "name": tool,''')
    s=s.replace('''        lines.append({"type": "system", "subtype": "permission_denied", "tool_name": "PowerShell",''','''        lines.append({"type": "system", "subtype": "permission_denied", "tool_name": tool,''')
    s=s.replace('''@pytest.mark.portable
    @pytest.mark.parametrize("denied_event, meta", [(True, False), (False, True), (True, True)])
    def test_a_call_the_stream_marks_as_never_run_is_refused(denied_event, meta) -> None:
        """424: a call the stream marks as not executed, by a `permission_denied` event for its id or
        a `non_execution_kind` on its result's meta, is refused before it ran whatever its words,
        which stay in its `why`; the same error with no marker is a run with no exit, as before."""
        [call] = factory.evidence.session_calls(_marked(denied_event, meta))
        assert call["exit"] is None and factory.evidence._refused(call), call
        assert call["why"] == f"{factory.evidence.NOT_EXECUTED}pwsh exited with code 1"
        [plain] = factory.evidence.session_calls(_marked(False, False))
        assert plain["why"] == "pwsh exited with code 1" and not factory.evidence._refused(plain)
        marked = factory.evidence.session_calls(_marked(denied_event, meta, words=DENIED))
        assert factory.evidence._refused(marked[0]) and DENIED in marked[0]["why"]''','''@pytest.mark.portable
    @pytest.mark.parametrize("tool", ["PowerShell", "Bash"])
    @pytest.mark.parametrize("denied_event, meta", [(True, False), (False, True), (True, True)])
    def test_a_call_the_stream_marks_as_never_run_is_refused(denied_event, meta, tool) -> None:
        """424: a call the stream marks as not executed, by a `permission_denied` event for its id or
        a `non_execution_kind` on its result's meta, is refused before it ran whatever its words,
        which stay in its `why`; the same error with no marker is a run with no exit, as before. A
        marked `Bash` call reads the same as a marked `PowerShell` one (D1, both tools)."""
        [call] = factory.evidence.session_calls(_marked(denied_event, meta, tool=tool))
        assert call["exit"] is None and factory.evidence._refused(call), call
        assert call["why"] == f"{factory.evidence.NOT_EXECUTED}pwsh exited with code 1"
        [plain] = factory.evidence.session_calls(_marked(False, False, tool=tool))
        assert plain["why"] == "pwsh exited with code 1" and not factory.evidence._refused(plain)
        marked = factory.evidence.session_calls(_marked(denied_event, meta, words=DENIED, tool=tool))
        assert factory.evidence._refused(marked[0]) and DENIED in marked[0]["why"]''')
    s=s.replace('''def test_a_marked_refusal_is_cited_as_refused_through_the_record(tmp_path) -> None:
        """424: written to the record and read back, the marked call is still no run: cited alone it
        is `CITED_REFUSED` naming its words, and an earlier green run decides."""
        reply = f"Built.\\n\\n## Evidence\\n\\n$ {PYTEST}\\n"
        found, _ = _streamed(tmp_path, reply, _marked(True, True))
        assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
        assert "pwsh exited with code 1" in found[0] and "no exit" not in found[0], found
        green = _stream((PYTEST, "58 passed", False))
        found, _ = _streamed(tmp_path, reply, green, _marked(False, True))''','''@pytest.mark.parametrize("tool", ["PowerShell", "Bash"])
    def test_a_marked_refusal_is_cited_as_refused_through_the_record(tmp_path, tool) -> None:
        """424: written to the record and read back, the marked call is still no run: cited alone it
        is `CITED_REFUSED` naming its words, and an earlier green run decides, for a `Bash` call as
        for a `PowerShell` one (D1)."""
        reply = f"Built.\\n\\n## Evidence\\n\\n$ {PYTEST}\\n"
        found, _ = _streamed(tmp_path, reply, _marked(True, True, tool=tool))
        assert len(found) == 1 and factory.evidence.CITED_REFUSED in found[0], found
        assert "pwsh exited with code 1" in found[0] and "no exit" not in found[0], found
        green = _stream((PYTEST, "58 passed", False))
        found, _ = _streamed(tmp_path, reply, green, _marked(False, True, tool=tool))''')
    open(p,'w',newline="\n").write(s)
    EOF
    git diff --stat tests/test_evidence_record.py; grep -n 'tool=tool' tests/test_evidence_record.py | wc -l
Exit: 0
Output:
     tests/test_evidence_record.py | 121 ++++++++++++++++++++++++++++++++++++------
     1 file changed, 105 insertions(+), 16 deletions(-)
           5

### Call 6

Command:
    sed -n 1225,1245p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        by_id: dict[str, dict] = {}
        for event in events:
            if event.get("parent_tool_use_id") or event.get("type") not in ("assistant", "user"):
                continue
            message = event.get("message")
            content = message.get("content") if isinstance(message, dict) else None
            for block in content if isinstance(content, list) else []:
                if not isinstance(block, dict):
                    continue
                if event["type"] == "assistant" and block.get("type") == "tool_use":
                    given = block.get("input") if isinstance(block.get("input"), dict) else {}
                    shell = block.get("name") in SHELL_TOOLS
                    if not shell or not isinstance(given.get("command"), str):
                        continue
                    background = given.get("run_in_background") is True
                    why = "it ran in the background" if background else "no result came"
                    call = {"command": given["command"], "exit": None, "why": why, "output": ""}
                    calls.append(call)
                    by_id[str(block.get("id"))] = call
                elif event["type"] == "user" and block.get("type") == "tool_result":

### Call 7

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/evidence.py'
    s=open(p).read()
    s=s.replace('and not _hook_refused(call) and call.get("tool") != "Bash":','and not _hook_refused(call) and use_id not in TMP_BASH:')
    s=s.replace('''                by_id[str(block.get("id"))] = call
    ''','''                by_id[str(block.get("id"))] = call
                    if block.get("name") == "Bash":
                        TMP_BASH.add(str(block.get("id")))
    ''',1)
    s=s.replace('def _not_executed(','TMP_BASH: set = set()\n\n\ndef _not_executed(',1)
    open(p,'w',newline="\n").write(s)
    EOF
    git diff plugins/factory/scripts/evidence.py | grep TMP
Exit: 0
Output:
    +                    TMP_BASH.add(str(block.get("id")))
    +                    if use_id in unrun and not _hook_refused(call) and use_id not in TMP_BASH:
    +TMP_BASH: set = set()

### Call 8

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py -k "marks_as_never_run or marked_refusal_is_cited" 2>&1 | tail -15
Exit: 0
Output:
    E       assert (1 == 1 and 'the harness refused every run of it before it started' in 'build/round-1.md: `uv run --group dev pytest -q tests/test_a.py`: its last run has no exit (pwsh exited with code 1)')
    E        +  where 1 = len(['build/round-1.md: `uv run --group dev pytest -q tests/test_a.py`: its last run has no exit (pwsh exited with code 1)'])
    E        +  and   'the harness refused every run of it before it started' = <module 'factory_evidence' from '<path-to-clone>/.claude/worktrees/424-powershell-fixture-captured-and-refusals-read-by-marker/plugins/facto
    E        +    where <module 'factory_evidence' from '<path-to-clone>/.claude/worktrees/424-powershell-fixture-captured-and-refusals-read-by-marker/plugins/factory/scripts/evidence.py'> = factory.evidence

    tests/test_evidence_record.py:1613: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[True-False-Bash]
    FAILED tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[False-True-PowerShell]
    FAILED tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[False-True-Bash]
    FAILED tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[True-True-PowerShell]
    FAILED tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[True-True-Bash]
    FAILED tests/test_evidence_record.py::test_a_marked_refusal_is_cited_as_refused_through_the_record[PowerShell]
    FAILED tests/test_evidence_record.py::test_a_marked_refusal_is_cited_as_refused_through_the_record[Bash]
    7 failed, 1 passed, 78 deselected in 1.20s

### Call 9

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/evidence.py'
    s=open(p).read()
    s=s.replace(' and use_id not in TMP_BASH:',':')
    s=s.replace('''                if block.get("name") == "Bash":
                        TMP_BASH.add(str(block.get("id")))
    ''','')
    s=s.replace('TMP_BASH: set = set()\n\n\n','')
    open(p,'w',newline="\n").write(s)
    EOF
    git diff plugins/factory/scripts/evidence.py | grep -c TMP
Exit: 0
Output:
    0

### Call 10

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_unrun.py tests/test_modules.py tests/test_nothing_local.py tests/test_metrics.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 84%]
    ........................................................................ [ 98%]
    .......                                                                  [100%]
    511 passed in 47.04s

### Call 11

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 75
Output:
    424-powershell-fixture-captured-and-refusals-read-by-marker: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 12

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 13

Command:
    python3 - <<'EOF'
    p='.sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker/plan.md'
    s=open(p).read()
    s=s.replace('''- Each marker alone, and the two phrases still refused; a `why` with no marker not.''','''- Each marker alone, and the two phrases still refused; a `why` with no marker not; for a `Bash`
      call as for a `PowerShell` one, and through the record too (round 2, F1).''')
    s=s.replace('''## Work order''','''The marker is read for both shells: D1 (the person, after round 1) confirmed that the intent's
    "No change to how a `Bash` call … is read" means an unmarked `Bash` call, so a marked `Bash` call
    is refused too. Round 2 pins that with `Bash` cases of the marked-refusal tests and changes no code.

    ## Work order''')
    open(p,'w',newline="\n").write(s)
    EOF
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M tests/fixtures/stream-powershell-calls.jsonl
     M tests/test_evidence_record.py
     M tests/test_modules.py
     M tests/test_unrun.py
    ?? .sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker/

