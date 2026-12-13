VERDICT: PASS

On the rebased build, per-command holds work end to end for a plain Bash call. With the trial switch unset the session takes the whole-session fallback; with it set it takes the per-command plan. A command run through the session's real wrapper held its slot (`held=1`, `cpus=1`), kept its exit code (3) and logged one line. A non-Bash script ran unheld. The audit left no note, and no wrapper or log file was left behind.

The model process was a stand-in, so this did not exercise a real `claude`.

## Notes

- **Known gaps, not raised again:** the five changes kept in round 2 (C1 to C5) are still in the code. They cover heredoc and `< file` calls running unheld, two settings-source gaps and missing source tests. They have been settled: `decisions.md` marks D12 and D13 "seen", and `findings.md` with `entries.md` carries them as seeds 2026-12-14-10 to 2026-12-14-13 (C4 is covered by C1's seed). All of these matter only with `SDLC_FACTORY_COMMAND_SLOTS=1`.
- **Before the person's trial run:** until seed 2026-12-14-10 is fixed, Verification 1 would be expected to fail on the first heredoc call, which writes the off-marker.
- **Rebase:** nothing I ran showed a clash with what `main` added.
- **checks.md (read, not run):** "The feature map lists command-run" should exit 0, because `docs/FEATURES.md` line 74 has the entry in the form the `grep` looks for.
- **Gate:** `build/round-2.gate.md` records PASS with `Scope: round`, for the build before this rebase. I did not run the gate or the whole suite.
- **Not run:** Verification 1 to 4 (the paid factory build and its comparisons) remain the person's.

## Evidence

$ uv run --group dev python $d/e2e.py "$PWD" $d
$ uv run --group dev pytest -q -n 1 tests/test_machine.py -k "command or slots or session or wrapper or prefix or audit or ui_review"
$ uv run --group dev pytest -q -n 1 tests/test_gate_queue.py::test_the_board_counts_a_commands_hold tests/test_modules.py tests/test_windows.py tests/test_feature_map.py
