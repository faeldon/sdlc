VERDICT: PASS

- FINDING: The kept capture has 10 lines and no `init` or `result` event, so the fixture's init listing both shells and its second init and result turn were written by hand, though the intent lists them among the capture's shapes and the test docstring calls the fixture a real capture. The exit 75 stderr is also rewritten (captured: `the machine slots stayed short, so the command did not run`; fixture: the factory's room line with a change name and `300s`), so the `unrun_reply()` test doesn't run over captured words.

## Notes

- **End-to-end path.** The Approach names no command, so I passed the real capture through `session_calls()` and `_refused()`, with only the refused call's missing `tool_use` line added in memory, once with `HEAD`'s `evidence.py` and once with the worktree's.
  - At `HEAD`, the refused call has pwsh's words as its `why` and `_refused()` is False (the misread).
  - With the change, its `why` is `Claude Code never ran it: Command contains malformed syntax … The command line is too long.` and `_refused()` is True.
  - The green (0), red (1), 75 and background calls read the same on both.
- **Named tests.** The six named tests passed (8 with parameters), including `CITED_REFUSED` through a written record, a hook's marked refusal read as before, and `unrun_reply()` over the fixture.
- **checks.md.** The change has none, so there is no acceptance check to predict.
- **Suite.** I didn't run it. `build/round-1.gate.md` records `./check.sh` green for this round.
- **Machine.** The first attempt at the capture comparison exited 75 (slots short for 301.6s). The one retry, the same command, ran and is the run cited.

## Evidence

```
$ uv run --quiet --group dev python -B -c '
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
$ uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused tests/test_evidence_record.py::test_a_hook_s_marked_refusal_reads_as_before tests/test_evidence_record.py::test_a_marked_refusal_is_cited_as_refused_through_the_record tests/test_unrun.py::test_unrun_reply_reads_a_captured_powershell_stream
```
