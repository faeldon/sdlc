VERDICT: PASS

## Notes

- **End-to-end path:** there is no `spec.md`, so I ran the intent's "Seen with" command, `TMPDIR=/tmp` with 544's test. Both of its cases passed (`own-temp` and `linux-temp`).
- **Outcome tests:** the three new tests in `tests/test_factory_gate.py`, the existing whole-path test and 544's test passed without `TMPDIR` set (6 passed).
- **Direct marking probe:** this ran with a real `/tmp` temp folder that resolves to `/private/tmp`.
  - `/tmp/tmp.a1/host` and `<tmp>/tmp.a1/host` read `<tmp>/tmp.a1/host`, the same after a second marking.
  - `/private/tmp/tmp.a1` reads `<tmp>/tmp.a1`.
  - A redirect's `>/tmp/f` is still marked.
- **checks.md:** the change folder has none, so there is no acceptance check to assess.
- **Gate:** the record in `build/land-1.gate.md` is a PASS. I didn't run the gate or the whole suite again.
- **Not run:**
  - CI's Linux job can only be confirmed after a push.
  - I didn't run the new tests against the old code, so I haven't checked that they fail without the change.
  - My first listing and diff call exited 75 because the machine's slots stayed short. It ran on the retry.
- **F1:** the nit in `findings.md` is already disposed of as `minor`, so I haven't raised it again.

## Evidence

```
$ TMPDIR=/tmp uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py::test_a_path_right_after_a_mark_is_not_marked_again tests/test_factory_gate.py::test_a_temp_folder_with_two_spellings_is_marked_once tests/test_factory_gate.py::test_a_redirect_s_path_is_still_marked tests/test_factory_gate.py::test_a_path_is_marked_only_as_a_whole_path tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
$ TMPDIR=/tmp python3 -B -c "
import importlib.util, tempfile
from pathlib import Path
s = importlib.util.spec_from_file_location('rr', 'scripts/run_records.py')
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
print(tempfile.gettempdir(), Path('/tmp').resolve())
root = Path.cwd()
for t in ['/tmp/tmp.a1/host', '<tmp>/tmp.a1/host', '/private/tmp/tmp.a1', 'echo x >/tmp/f']:
    once = m.placeholders(t, root, root)
    print(repr(t), '->', repr(once), '->', repr(m.placeholders(once, root, root)))
"
```
