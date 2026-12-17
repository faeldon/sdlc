# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6d70227b-8e40-4998-9872-9f64bd899632
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/424-powershell-fixture-captured-and-refusals-read-by-marker; ls -R .sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker; git log --oneline | head; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    6f0a2d24 Close 423-stopping-nits-carried-powershell-writes-counted-nits-read-once
    1e57ace6 A nit that predicts a stop is carried, PowerShell's file writes are counted, and open-seed reads the nits once
    2b2b7a08 Close 420-scratch-repos-never-gc-and-git-failures-say-why
    6ec289c2 Scratch repos never run git's background gc, and a failing git call in a test says why
    8f592bd3 Update 2026-12-10-13
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading
    889628c1 A missing serves: line, the tracker's refusal and a command written message-first each read one way
    73f081ee Close 416-train-tests-build-each-setup-once
     M plugins/factory/scripts/evidence.py
     M tests/fixtures/stream-powershell-calls.jsonl
     M tests/test_evidence_record.py
     M tests/test_modules.py
     M tests/test_unrun.py
    ?? .sdlc/work/424-powershell-fixture-captured-and-refusals-read-by-marker/
    1

### Call 2

Command:
    git diff; cat .sdlc/work/424-*/build/round-2.gate.md .sdlc/work/424-*/build/round-2.md .sdlc/work/424-*/build/round-2.restart.md .sdlc/work/424-*/decision-1.md; ls .sdlc/work/424-*/checks.md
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
    index 5ddabc82..ecf630d8 100644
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
    git diff -- plugins tests/test_evidence_record.py tests/test_unrun.py | head -420; cat .sdlc/work/424-*/build/round-2.gate.md; ls .sdlc/work/424-*/checks.md
Exit: 1
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/424-powershell-fixture-captured-and-refusals-read-by-marker/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it ru

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    (eval):1: no matches found: .sdlc/work/424-*/checks.md

### Call 4

Command:
    uv run --quiet --group dev pytest -v -p no:cacheprovider tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused tests/test_evidence_record.py::test_a_hook_s_marked_refusal_reads_as_before tests/test_evidence_record.py::test_a_marked_refusal_is_cited_as_refused_through_the_record tests/test_unrun.py::test_unrun_reply_reads_a_captured_powershell_stream
Exit: 0
Output:
    platform darwin -- Python 3.12.10, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/424-powershell-fixture-captured-and-refusals-read-by-marker/.venv/bin/python
    rootdir: <path-to-clone>/.claude/worktrees/424-powershell-fixture-captured-and-refusals-read-by-marker
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 12 items

    tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash PASSED [  8%]
    tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run PASSED [ 16%]
    tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[True-False-PowerShell] PASSED [ 25%]
    tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[True-False-Bash] PASSED [ 33%]
    tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[False-True-PowerShell] PASSED [ 41%]
    tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[False-True-Bash] PASSED [ 50%]
    tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[True-True-PowerShell] PASSED [ 58%]
    tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused[True-True-Bash] PASSED [ 66%]
    tests/test_evidence_record.py::test_a_hook_s_marked_refusal_reads_as_before PASSED [ 75%]
    tests/test_evidence_record.py::test_a_marked_refusal_is_cited_as_refused_through_the_record[PowerShell] PASSED [ 83%]
    tests/test_evidence_record.py::test_a_marked_refusal_is_cited_as_refused_through_the_record[Bash] PASSED [ 91%]
    tests/test_unrun.py::test_unrun_reply_reads_a_captured_powershell_stream PASSED [100%]

    ============================== 12 passed in 0.87s ==============================

