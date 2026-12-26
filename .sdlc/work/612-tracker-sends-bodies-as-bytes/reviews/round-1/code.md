VERDICT: PASS

## Notes
- The change meets each Outcome line. `_gh()` now sends `stdin.encode("utf-8")` as bytes and names no `encoding`, so Windows can't turn `\n` into `\r\n` on the way in. It returns a `CompletedProcess` with the same `args` and `returncode` and `str` output. `_text` decodes as UTF-8 and turns `\r\n` and a lone `\r` into `\n`, as text mode did. Callers and the `timeout` behaviour are unchanged.
- The test is covered by the module-level `portable` mark. It feeds a body holding both `\n` and `\r\n` to a stand-in `gh` through a real pipe. It checks the exact bytes received, the decoded output on both streams, `returncode` and `args`. I ran it and it passes. Under Windows' newline translation, today's code would fail it, because the received bytes would differ. On macOS it can't show that failure.
- The gate record (`build/round-1.gate.md`) is green.
- NIT: tests/test_windows.py:~250: the test reads `out.args[2:]`, which fits only because the stand-in is swapped in as `[python, fake, ...]`. That makes it a little fragile. {tests S low}
- I did not run the full gate or any `checks.md`.
