# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 989b0cb4-63ce-4c77-b22d-6842e8d54a78
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/424-powershell-fixture-captured-and-refusals-read-by-marker; D=.sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker; ls -R $D; cat $D/intent.md $D/spec.md $D/checks.md $D/decisions.md; git log --oneline -8; git status --short; cat $D/build/round-1.gate.md | head -60; echo $SDLC_CPUS
Exit: 0
Output:
        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        About these checks:

          ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plu

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
        Validating plugin manifest: <path-to-clone>/.claude/worktrees/424-powershell-fixture-captured-and-refusals-read-by-marker/plugins/factory/.claude-plugin/plugin.json

        Provides:

          ❯ skills: sdlc-factory:autopilot
    1

### Call 2

Command:
    git diff; cat tests/fixtures/stream-powershell-calls.jsonl; ls -la $(git worktree list | head -1 | awk '{print $1}')/.sdlc/reports/captures/
Exit: 0
Output:
    -starting its `why` (`REFUSED_BEFORE_RUN`, `_refused()`), is no run: every judgement reads the
    -calls that started, so an earlier run decides. A citation whose every run was refused is still a
    -problem (`CITED_REFUSED`), naming the latest refusal and saying to run it again in a response of
    +classifier's denial or its no-verdict for a call sent beside others, known by those words
    +starting its `why` (`REFUSED_BEFORE_RUN`, `_refused()`), or a call the stream itself marks as
    +never executed (424: a `permission_denied` event for its id, or a `non_execution_kind` on its
    +result's `tool_result_meta`, as a `PowerShell` command pwsh couldn't parse is; never a hook's
    +refusal, below, which the stream marks too), whose `why` `session_calls()` starts with
    +`NOT_EXECUTED` before the result's own words, is no run: every judgement reads the calls that
    +started, so an earlier run decides. A citation whose every run was refused is still a problem
    +(`CITED_REFUSED`), naming the latest refusal and saying to run it again in a response of
     its own. A run that started and gave no exit (no result, a timeout) still counts. Which calls are
     left out is decided as the record is read; the record itself is never rewritten.

    @@ -922,12 +926,19 @@ REFUSED_BEFORE_RUN = (
         "Permission for this action was denied by the Claude Code auto mode classifier",
         "The server-side auto mode classifier gave no verdict",
     )
    ...
    </persisted-output>

### Call 3

Command:
    uv run --quiet --group dev python -B -c '
    import json, subprocess, types
    p = "<path-to-clone>/.sdlc/reports/captures/windows-powershell-2.1.317.jsonl"
    lines = open(p, encoding="utf-8").read().splitlines()
    use = {"type":"assistant","parent_tool_use_id":None,"message":{"content":[{"type":"tool_use","id":"toolu_01LBc5Fw6KLkpJEDqYVJhwhK","name":"PowerShell","input":{"command":"refused-cmd"}}]}}
    lines.insert(8, json.dumps(use))
    s = "\n".join(lines)
    rel = "plugins/factory/scripts/evidence.py"
    for label, src in (("base", subprocess.check_output(["git","show","HEAD:"+rel], text=True)), ("change", open(rel).read())):
        m = types.ModuleType("ev"); m.__file__ = rel
        exec(compile(src, rel, "exec"), m.__dict__)
        print("==", label)
        for c in m.session_calls(s):
            print(" ", repr(c["command"][:50]), "exit", c["exit"], "why", repr(c["why"]), "refused", m._refused(c))
    '
Exit: 75
Output:
    424-powershell-fixture-captured-and-refusals-read-by-marker: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 4

Command:
    uv run --quiet --group dev python -B -c '
    import json, subprocess, types
    p = "<path-to-clone>/.sdlc/reports/captures/windows-powershell-2.1.317.jsonl"
    lines = open(p, encoding="utf-8").read().splitlines()
    use = {"type":"assistant","parent_tool_use_id":None,"message":{"content":[{"type":"tool_use","id":"toolu_01LBc5Fw6KLkpJEDqYVJhwhK","name":"PowerShell","input":{"command":"refused-cmd"}}]}}
    lines.insert(8, json.dumps(use))
    s = "\n".join(lines)
    rel = "plugins/factory/scripts/evidence.py"
    for label, src in (("base", subprocess.check_output(["git","show","HEAD:"+rel], text=True)), ("change", open(rel).read())):
        m = types.ModuleType("ev"); m.__file__ = rel
        exec(compile(src, rel, "exec"), m.__dict__)
        print("==", label)
        for c in m.session_calls(s):
            print(" ", repr(c["command"][:50]), "exit", c["exit"], "why", repr(c["why"]), "refused", m._refused(c))
    '
Exit: 0
Output:
    == base
      'python -c "print(\'ok\')"' exit 0 why None refused False
      'python -c "import sys; sys.exit(1)"' exit 1 why None refused False
      'python -c "import sys; sys.stderr.write(\'the machi' exit 75 why None refused False
      'Start-Sleep 3; Write-Output done' exit None why 'it ran in the background' refused False
      'refused-cmd' exit None why 'Command contains malformed syntax that cannot be parsed: pwsh exited with code 1: The command line is too long.' refused False
    == change
      'python -c "print(\'ok\')"' exit 0 why None refused False
      'python -c "import sys; sys.exit(1)"' exit 1 why None refused False
      'python -c "import sys; sys.stderr.write(\'the machi' exit 75 why None refused False
      'Start-Sleep 3; Write-Output done' exit None why 'it ran in the background' refused False
      'refused-cmd' exit None why 'Claude Code never ran it: Command contains malformed syntax that cannot be parsed: pwsh exited with code 1: The command line is too long.' refused True

### Call 5

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused tests/test_evidence_record.py::test_a_hook_s_marked_refusal_reads_as_before tests/test_evidence_record.py::test_a_marked_refusal_is_cited_as_refused_through_the_record tests/test_unrun.py::test_unrun_reply_reads_a_captured_powershell_stream
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed in 0.68s

