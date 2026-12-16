I'm reviewing change 398's tests. The shell's machine slots stayed short for about 300 s on each of two tries, so I couldn't run the one named test or my greps. I read the diff, the gate record and `notes.md` instead.

VERDICT: PASS

## Notes

- Coverage: the Outcome's only suite-level requirement is that `check.sh` stays on `[review] sensitive`. `tests/test_factory_depth.py::test_the_gate_itself_is_reviewed_in_depth` covers it. It reads the repo's own `config.toml` and asserts `sdlc.risk_paths(["check.sh"], sensitive) == ["check.sh"]`. If `check.sh` came off the list, `risk_paths` would return `[]` and the test would fail, so it can fail. `ROOT` and `sdlc` are both imported from `factory_helpers` at the top of that file. I did not run it.
- Gate: `build/round-1.gate.md` shows `Verdict: PASS`, `Exit: 0`, `Command: ./round-check.sh`, 443.8 s. That command now just `exec`s `./check.sh`, so it ran the whole suite. The `tests/test_windows.py` edit removes the only two entries that opened the deleted scripts.
- `checks.md` has five sections:
  - Each can fail only if its change is reverted.
  - Each leaves the tree unchanged, because none of them writes.
  - None greps a multi-word phrase as a single line. The `SDLC.md` check squeezes whitespace first, so a rewrap won't break it.
  - By reading the files, I expect all five to pass. `round-check.sh` is `exec ./check.sh` and its header says "stand-in". It carries none of `SDLC_CHANGED`, `ruff` or `pytest`. `config.toml` has no round-check wording and keeps `"check.sh",`. The `SDLC.md` sentence is the exact phrase the check looks for.
  - I did not run any of them.
- I couldn't re-grep the repo for leftover references to the deleted files. The builder's own `factory.py check` run (6,292 passed) is the evidence that nothing is left.
- NIT: tests/test_machine.py: `test_a_sessions_bash_timeouts_make_room_for_the_wait` reads the ambient `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`, so its `host0` and `host2` cases fail inside a builder session. It should `monkeypatch.delenv` both first. `notes.md` already records this. {tests S med}
- PREEXISTING: tests/test_machine.py: the same test. It is not touched by this change.
