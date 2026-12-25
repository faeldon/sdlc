VERDICT: PASS

I found no Critical or Required issues in the whole diff against `e0e6250c`. The landing gate record (`build/land-1.gate.md`) is green. I didn't run the gate or any test myself. I read the code against R1–R10 and the conflict resolution in `build/land-1.md`.

## Notes
- **Conflict resolution:** `build/land-1.md` reports both conflicts (`plugins/factory/README.md` and `tests/test_machine.py`) resolved by keeping both sides, and its grep found no markers left. I read the README's wording as joined correctly, and I found nothing else in the diff that depends on how the conflicts were resolved.
- **R1–R4, R10:** `remote_pays()` is pure and reads only `MACHINE_HISTORY` rows.
  - `_gate_step()` weighs only when `remote is not None and not leaks`.
  - It uses the same `at` key for both the pair and the figure, so the local figure matches the scope the command runs at.
  - Kept-here sets `fallback`, which becomes the `why`. `weighed` is written after `Reused:` and before `Remote:`.
- **R5, R6:**
  - `_held_run()` hands `seconds`, `scope`, `remote` and `overhead` to the history row through `done`, and `_use_end()` writes only the names in `HISTORY_FIELDS`. Overhead is written only for a decided run, a finite value, and a value no more than the run's seconds.
  - The trim now keys on scope as well, so round and full rows don't evict each other.
- **R7:** `check_seconds()` returns None when any job lacks gate steps or times. It is printed only after a verdict of 0 or 1, before the red report's lines.
- **R9:** `cmd_check()` weighs once and prints one stderr line. When the check is kept here, its history row has `scope: full`.
- NIT: `plugins/factory/scripts/factory.py:7204`: a local run that times out (`code` None, not "didn't run") still teaches its timeout length as `seconds`. It could skew the 90th percentile upward and push a step to the remote. Skipping the row on `code is None` would avoid that. {robustness S low}
- **Done well:** the readers (`measured_seconds`, `measured_overhead`, `remote_overhead`) are small and pure, and they ignore unusable rows by type checks.
