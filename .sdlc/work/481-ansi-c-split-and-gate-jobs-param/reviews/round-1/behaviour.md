VERDICT: PASS

Both parts of the change behave as the intent describes. The `$'…'` and `\u2028` cases below were run by hand, and nothing in the touched modules fails.

## Notes
- **`$'…'` splitting.** `echo $'it\'s' && true` splits into `echo $'it\'s'` and `true`. `_still_open()` reads it as closed. An unclosed `echo $'it\'s` is still open.
- **U+2028 in a recorded call.** A call holding `$'a\u2028b'` and output holding `\u2028` is written and read back with the command and output each in one piece.
- **Slot functions.** No slot function or `machine` dict key takes `gate_jobs` any more. The remaining `gate_jobs` mentions are the retired-key tables (`plugins/factory/scripts/factory.py:301`, `scripts/sdlc.py:12555`) and the tests for them, which stay by design.
- **Tests.** The five suites for the touched modules pass. The gate record `build/round-1.gate.md` is green with `Scope: round`, and I didn't rerun the gate.
- **`checks.md`.** The change has none, so there is nothing to read or expect.
- **Not covered.** I didn't check that records written before this change read byte-for-byte the same, beyond the passing tests. The intent's open question (split on `\n` alone, or escape the other break characters) is settled in the code: it splits on `\n`, `\r\n` and `\r`.

## Evidence

```
$ cd plugins/factory/scripts && python3 -I - <<'EOF'
import importlib.util,sys
sys.path.insert(0,'.')
s=importlib.util.spec_from_file_location('ev','evidence.py');m=importlib.util.module_from_spec(s)
try:
    s.loader.exec_module(m)
except Exception as e: print("load",e)
c="echo $'it\\'s' && true"
print(m._split(c)); print(m._still_open(c)); print(m._still_open("echo $'it\\'s"))
print(m.command_parts(c))
t=m.evidence_run_text(1,"s","t",[{"command":"echo $'a\u2028b'","exit":0,"output":"x\u2028y\n","why":None}],None) if hasattr(m,'evidence_run_text') else None
print(repr(t)); print(m.read_evidence_record(t))
EOF
$ uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_machine.py tests/test_modules.py tests/test_gate_queue.py tests/test_hand_gate.py 2>&1 | tail -5
```
