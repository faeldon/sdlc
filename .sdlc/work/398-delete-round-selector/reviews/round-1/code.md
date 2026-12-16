VERDICT: PASS

## Notes

- Every outcome in `intent.md` is met in the diff:
  - **Deleted files:** the four files are gone.
  - **`round-check.sh`:** it now holds a stand-in header, `set -euo pipefail`, the `cd` and `exec ./check.sh`. It is still mode 100755 in the index and on disk.
  - **`.sdlc/config.toml`:** the `round_check` line and its comment are gone, and so are the two `sensitive` entries. The `[review]` comment is reworded, and `check.sh` is still listed.
  - **`tests/test_windows.py`:** the two script entries are removed.
  - **`.sdlc/SDLC.md`:** the gate paragraph now says a build round runs `./check.sh` in full.
  - **`notes.md`:** it has the before and after figures and the unticked item to delete `round-check.sh` later.
- `test_the_gate_itself_is_reviewed_in_depth` replaces the one `check.sh` pin that was lost. It reads this repo's own `config.toml` and calls `sdlc.risk_paths()`. It can fail: it goes red if `check.sh` leaves the list.
- The remaining mentions of `round-tests` and `round-corpus` are in `tests/test_evidence_record.py` and two fixtures under `tests/fixtures/`. The constraints leave those as they are.
- Each of the five `checks.md` sections covers something only a revert could break, and each reads correctly. I did not run any of them.
- The gate record `build/round-1.gate.md` says PASS: exit 0, 443.8 s, so the whole suite runs through the stand-in.
- The builder's D1 is open and is not this change's. `test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` fails inside a builder session because it reads the ambient `BASH_*_TIMEOUT_MS` variables. `notes.md` lists it as a later item, and it did not stop this round's gate.
- I ran no tests or commands beyond reading files and the diff.
