# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d517d415-6b45-42aa-81bc-d6b3785727ab
Task: land-review

### Call 1

Command:
    git diff --stat 2b33df4886c40c9572dbac70ae393b775850f581...HEAD; git log --oneline 2b33df4886c40c9572dbac70ae393b775850f581..HEAD; ls .sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker -R; echo $SDLC_CPUS
Exit: 0
Output:
     .../runs/step.md                                   |   6 +
     plugins/factory/scripts/evidence.py                |  56 +-
     tests/fixtures/stream-powershell-calls.jsonl       |  34 +-
     tests/test_evidence_record.py                      | 121 +++-
     tests/test_modules.py                              |   3 +-
     tests/test_unrun.py                                |  13 +
     38 files changed, 2316 insertions(+), 39 deletions(-)
    7d5489b4 The PowerShell stream fixture is a real capture, and a harness refusal is read by its marker
    ls: -R: No such file or directory
    .sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker:
    build
    decision-1.md
    decision.md
    decisions.md
    findings.md
    intent.md
    plan.md
    reviews
    runs
    1

### Call 2

Command:
    git diff 2b33df4886c40c9572dbac70ae393b775850f581...HEAD -- plugins tests; W=.sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker; ls $W/build $W; ls $W/checks.md
Exit: 1
Output:
    +    green = _stream((PYTEST, "58 passed", False))
    +    found, _ = _streamed(tmp_path, reply, green, _marked(False, True, tool=tool))
    +    assert found == [], found
    +
    +
     def _streamed(tmp_path, reply: str, *streams: str, role: str = "builder") -> tuple[list, Path]:
         """`evidence_problems()` on `reply` as `role`'s, its record written from each stream in turn
         through `session_calls()`, one `## Run` each; and the record's path."""
    diff --git a/tests/test_modules.py b/tests/test_modules.py
    index a907e427..c0b3a236 100644
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@ -229,7 +229,8 @@ EVIDENCE_NAMES = {
         "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",
         "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
         "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",
    -    "CITED_REFUSED", "CITED_COPIED", "REFUSED_BEFORE_RUN", "_refused", "_refused_why",
    +    "CITED_REFUSED", "CITED_COPIED", "REFUSED_BEFORE_RUN", "NOT_EXECUTED", "_refused",
    +    "_refused_why", "_not_executed",
         "_ran

### Call 3

Command:
    git diff 2b33df4886c40c9572dbac70ae393b775850f581...HEAD -- plugins/factory/scripts/evidence.py tests/test_unrun.py; cat tests/fixtures/stream-powershell-calls.jsonl; ls .sdlc/work/424-*/build
Exit: 0
Output:
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_sub", "type": "tool_result", "content": "src\\drafts.py", "is_error": false}]}, "parent_tool_use_id": "toolu_agent", "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_agent", "type": "tool_result", "content": [{"type": "text", "text": "Drafts are stored in src/drafts.py."}], "is_error": false}]}, "parent_tool_use_id": null, "
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_8", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_bash", "name": "Bash", "input": {"command": "git status --short", "descriptio
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_bash", "type": "tool_result", "content": " M src/drafts.py", "is_error": false}]}, "parent_tool_use_id": null, "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a9d1e8c
    {"type": "result", "subtype": "success", "is_error": false, "result": "Done.", "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a9d1e8c40"}
    {"type": "system", "subtype": "init", "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a9d1e8c40", "tools": ["Bash", "Read", "Grep", "Glob", "Edit", "Write", "PowerShell", "Agent"]}
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_9", "type": "message", "role": "assistant", "content": [{"type": "text", "text": "The background task finished and printed done."}], "stop_reason": "end_turn"}, "paren
    {"type": "result", "subtype": "success", "is_error": false, "result": "The background task finished and printed done.", "session_id": "7d1c2b9e-0a4f-4e8b-b6c3-5f2a9d1e8c40"}
    land-1.gate.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    round-2.restart.md

### Call 4

Command:
    uv run --group dev python -B -c "
    import importlib.util, sys
    s = importlib.util.spec_from_file_location('factory', 'plugins/factory/scripts/factory.py')
    f = importlib.util.module_from_spec(s); sys.modules['factory'] = f; s.loader.exec_module(f)
    e = f.evidence
    for p in ('tests/fixtures/stream-powershell-calls.jsonl', '<path-to-clone>/.sdlc/reports/captures/windows-powershell-2.1.317.jsonl'):
        t = open(p, encoding='utf-8').read()
        calls = e.session_calls(t)
        print(p.rsplit('/',1)[-1], 'lines', len(t.splitlines()), 'not_executed', sorted(e._not_executed([__import__('json').loads(l) for l in t.splitlines() if l.strip()])))
        for c in calls or []:
            print('  exit', c['exit'], 'refused', e._refused(c), '| why', repr(c['why']), '| cmd', c['command'][:70])
        print('  unrun:', f.unrun_reply(calls, 'UNRUN: tests'))
    "
Exit: 0
Output:
    stream-powershell-calls.jsonl lines 22 not_executed ['toolu_ps5']
      exit 0 refused False | why None | cmd python -c "print('ok')"
      exit 1 refused False | why None | cmd python -c "import sys; sys.exit(1)"
      exit 75 refused False | why None | cmd python -c "import sys; sys.stderr.write('the machine slots stayed shor
      exit None refused False | why 'it ran in the background' | cmd Start-Sleep 3; Write-Output done
      exit None refused True | why 'Claude Code never ran it: Command contains malformed syntax that cannot be parsed: pwsh exited with code 1: The command line is too long.' | cmd uv run --group dev pytest -q tests/test_drafts.py tests/test_st
      exit 0 refused False | why None | cmd git status --short
      unrun: 1 of 5 commands refused for room
    windows-powershell-2.1.317.jsonl lines 10 not_executed ['toolu_01LBc5Fw6KLkpJEDqYVJhwhK']
      exit 0 refused False | why None | cmd python -c "print('ok')"
      exit 1 refused False | why None | cmd python -c "import sys; sys.exit(1)"
      exit 75 refused False | why None | cmd python -c "import sys; sys.stderr.write('the machine slots stayed shor
      exit None refused False | why 'it ran in the background' | cmd Start-Sleep 3; Write-Output done
      unrun: None

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "powershell or marked or marked_refusal or never_run or hook_s_marked"
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 73 deselected in 1.68s

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_unrun.py::test_unrun_reply_reads_a_captured_powershell_stream tests/test_nothing_local.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 45%]
    ........................................................................ [ 91%]
    ..............                                                           [100%]
    158 passed in 20.68s

