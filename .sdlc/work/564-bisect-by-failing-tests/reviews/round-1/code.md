VERDICT: PASS

I found no Critical or Required findings. I did not run the whole suite and did not run `checks.md`. I read the gate record `build/round-1.gate.md` (green, `Scope: round`) and ran only the named tests below.

**Requirements walked**
- **R1:** the `bisect_check` key is added to `CONFIG_KEYS` with a null default (`sdlc.py`), with a test in `test_config_resolution.py`.
- **R2:** `bisect_for()` reads the command through `_base_command(tree, base, "bisect_check")`, so only the base branch's config counts.
- **R3:**
  - `_train_gate()` names `bisect` in the step, and `_gate_step()` runs the command in `check`'s place, in the `elif` after `land_rest_for()`.
  - The attempt records `Scope: bisect` and a relative `Bisects:` line.
  - The absolute path exists only in the child's environment.
  - If the tip's worktree or record is gone, `bisect_for()` returns None, so `check` runs.
- **R4:** the tip is excluded (`name == live[-1]`) and a leak scan still makes the gate red first. Reuse is tried before `bisect_for()`, whose gate-step guard is `found is None or scope != "full"`.
- **R5:** `child_env()` strips `BISECT_ENV` along with `ROUND_ENV`.
- **R6:** `SCOPE_RE` reads `bisect`, `read_gate_file()` reads `Bisects:`, and `_read_gates()` copies it into the gate entry.
- **R7:** `_named_gate()` drops a bisect verdict at the tip's prefix, or when its `bisects` doesn't match `_red_said(_tip_red())`. It also accepts `green == m` only when `covers()` holds.
- **R8:** the ejection reason adds "by bisect_check" when the red verdict's scope is `bisect`.
- **R9:** `covers()` is used in:
  - `_land_gate_state()`'s train cover;
  - `gate_kind()`;
  - `train_record()`'s `TIP GATE:` line.

  `_land_gate_state()`'s non-train path also filters out bisect attempts.
- **R10:** retro's `_gated()` leaves bisect attempts out of `check`'s median.
- **R11–R13:** `tests/failed_gate.py` names ids only when pytest's summary has `N failed`, no error, and exactly `N` distinct `FAILED` ids. Otherwise it exits 1 and `check.sh --failed` runs the whole check. `conftest.py` reads the record with the same reader and counts exit 5 as a pass under `--failed` alone. `--failed` with `--round` or `--rest` is a usage error.
- **R14–R15:** the docs and config diffs are present; I did not run the `checks.md` sections that cover them.
- **Tests:** each requirement has tests in `test_train.py`, `test_land.py`, `test_round_gate.py`, `test_retro.py`, `test_factory_gate.py` and `test_failed_gate.py`.

**Tests run:** 65 passed, selected with `-k "bisect or failed"` over `test_train.py`, `test_land.py`, `test_round_gate.py`, `test_retro.py`, `test_failed_gate.py`, `test_factory_gate.py` and `test_config_resolution.py`. I ran them with `SDLC_CPUS=2`.

## Notes
- Done well: one predicate, `covers()`, is shared by every reader that takes a train's PASS as a cover. A bisect pass is bound to the specific red it was told (`Bisects:`), so it can't settle a different red after an ejection. `check.sh --failed` falls back to the whole check whenever the record can't be read exactly.
- NIT: `scripts/run_records.py` (around lines 1895 and 1998): `round_gate()` and the file-notes verdict read a land gate file's last attempt, which can now be a bisect. They are display only, so it is harmless. If you want them to match the `train.covers()` rule, skip bisect-scope attempts there too. {robustness S low}
- NIT: `plugins/factory/scripts/train.py` (`_train_gate()`): `bisecting()` runs `bisect_for()` once for the step, and `_gate_step()` runs it again. This is a small duplicate of work, with the same result both times. {refactor S low}
