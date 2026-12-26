VERDICT: PASS

No `checks.md` exists for this change, so there is nothing to read or run there.

## Notes
- The intent is Tier 1 and names no end-to-end command. The closest path is the new test, `test_the_github_tracker_sends_a_body_byte_for_byte`. It sends a body through `_gh()` to a fake `gh`, so I ran it.
- The gate record `build/round-1.gate.md` is `GATE: PASS`, with `Scope: round`. I did not run the gate again.
- `TimeoutExpired` is caught in `github.py` at lines 288, 308 and 336. I did not open those handlers, so I can't say whether any of them read the exception's `stdout` or `stderr`. In bytes mode those fields hold bytes where text mode gave `str`. I couldn't confirm a regression there, so I raise no CHANGE.
- I did not run the test under Windows. Its stdin translation is what the test targets, and the new test is not marked `@portable` in the diff I read.

## Evidence
I read the diff of `scripts/trackers/github.py` and `tests/test_windows.py`.

- **Input:** `_gh()` now passes `input=stdin.encode("utf-8")`, or `None` when there is no stdin, and sets no `encoding=`. That matches the Outcome's R1.
- **Output:** it decodes `stdout` and `stderr` as UTF-8 and turns `\r\n` and a lone `\r` into `\n`, as text mode does. It returns a `CompletedProcess` with the same `args` and `returncode`.
- **Test:** the test swaps `gh` for a Python stand-in that echoes its stdin bytes back as hex. The body holds `\r\n`, `\n` and non-ASCII text.
  - It asserts the received bytes equal the body's UTF-8 bytes.
  - It asserts `stdout` and `stderr` are `str` with newlines translated.
  - It asserts `returncode` is 3 and `args` is intact.

I ran `uv run --group dev pytest tests/test_windows.py -q -k "gh or tracker or bytes"` and got `8 passed, 369 deselected`. That selection includes the new test, though I did not confirm that by name.
