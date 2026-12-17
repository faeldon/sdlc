VERDICT: PASS

## Notes

- **End to end:** I ran `evidence.session_calls()` on the committed fixture and on the real Windows capture.
  - On the fixture, the green call reads exit 0, the red call exit 1 and the room refusal exit 75. The background call has no exit and isn't refused.
  - The call pwsh couldn't parse has no exit, `_refused()` is true, and its `why` is `Claude Code never ran it:` followed by the harness's own words.
  - `unrun_reply()` over the fixture gives `1 of 5 commands refused for room`, so the never-run call is left out of the started calls.
- **The real capture:** its first four calls read the same as the fixture's, and its `permission_denied` / `non_execution_kind` id is picked up as never executed. It has no `tool_use` line for that call, so the whole judgement of a never-run call is exercised through the fixture and the tests' streams. `unrun_reply()` gives None on the capture because its stderr words aren't the factory's room line, which D2 already records as seen.
- **Tests:** the change's PowerShell, marked-call and hook-refusal tests passed (13), including the citation read back through a record for both `Bash` and `PowerShell`. So did the new `unrun_reply` test, `tests/test_nothing_local.py` and `tests/test_modules.py` (158).
- **The suite:** I didn't run it. `build/land-1.gate.md` records `./check.sh` green on build `7d5489b4`, the rebased commit.
- **checks.md:** the change has none, so there is no acceptance check to read.

## Evidence

```
$ uv run --group dev python -B -c "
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
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "powershell or marked or marked_refusal or never_run or hook_s_marked"
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_unrun.py::test_unrun_reply_reads_a_captured_powershell_stream tests/test_nothing_local.py tests/test_modules.py
```
