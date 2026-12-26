VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The intent is Tier 1 and names no end-to-end command. The closest path is the change's own test, which I ran.
- Nothing was left unrun.

## Evidence
- **Gate record:** `build/round-1.gate.md` says `GATE: PASS` for attempt 1. It ran `./check.sh --round --remote` with `Scope: round` and exited 0. I didn't rerun the gate.
- **The diff:** it changes only `scripts/trackers/github.py` and `tests/test_windows.py`.
  - `_gh()` now passes `input=stdin.encode("utf-8")`, or `None` when there is no stdin, with no `encoding=`. That matches the Outcome's first bullet.
  - It decodes `stdout` and `stderr` as UTF-8 and translates `\r\n` and a lone `\r` to `\n`, as text mode does. It returns a `CompletedProcess` with the same `args` and `returncode`, and `str` output. That matches the second bullet.
  - Every caller of `_gh()` is untouched.
- **The test:** `test_the_github_tracker_sends_a_body_byte_for_byte` in `tests/test_windows.py`.
  - It points `_gh()` at a fake `gh` run through `sys.executable`, so no shebang is needed on Windows.
  - It sends a body holding `\r\n`, `\n` and non-ASCII text, then compares the stdin bytes the fake received with the body's UTF-8 bytes. It also checks that the returned fields are `str` with translated newlines, and that `returncode` and `args` are unchanged.
  - I ran this test alone with `uv run --group dev pytest tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte -q`. It passed in 0.06s.
- **Not checked:** the "fails on today's code under Windows" claim, because this is macOS. The test asserts the exact bytes received, so it would catch a `\r\r\n` doubling.
