VERDICT: PASS

Every Outcome bullet has a test that covers it. I'm raising one nit.

- **Bytes in:** `test_the_github_tracker_sends_a_body_byte_for_byte` sends a body with `\r\n`, a bare `\n` and non-ASCII text through the real `_gh()`. It goes through a real pipe to a fake `gh`, a Python script run by `sys.executable`, so it runs on Windows. The fake echoes its stdin back as hex, and the test asserts the hex equals `body.encode("utf-8")`. On Windows, the old text-mode stdin would write `\r\r\n` for the filer's `\r\n`, so the assertion would fail there.
- **Return unchanged:** the test also checks the following, so a regression in output handling or in the `CompletedProcess` fields would fail it:
  - `stdout` and `stderr` are `str`.
  - A `\r\n` and a lone `\r` become `\n`, as text mode would read them.
  - The `é` in stderr decodes as UTF-8.
  - `returncode` is 3.
  - `args` is preserved.
- **Marked `portable`:** the module has `pytestmark = pytest.mark.portable`, so CI's Windows job runs it.
- **Encoding invariant:** the bytes-mode call names no `encoding=` and does its own UTF-8 decoding. The full-suite check wasn't run by me, because the gate's record covers it (below).
- **Gate:** `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, Scope: round, exit 0).
- **Named test run:** I ran the one test in the foreground. It gave `1 passed`.

## Notes
- NIT: tests/test_windows.py:246: On macOS and Linux the test passes against the old code too, since a text-mode stdin doesn't translate newlines there. Only the Windows job can fail it, which is what the Outcome asks for. Dropping `.encode("utf-8")` from `input=` would not fail it on POSIX either. {tests S low}
- Well covered: the input bytes, the output decoding of CRLF and lone CR, the `str` types, and the exit code and `args` passthrough.
- `checks.md`: none exists for this change, and none is needed.
- Test command: `uv run --group dev pytest tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte -q` gave 1 passed.
