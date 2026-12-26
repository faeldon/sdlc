VERDICT: PASS

I read the diff against R1–R17 and found nothing that blocks it. I didn't run any tests myself. I relied on the gate record, which shows PASS for `./check.sh --round --remote`.

## Notes

- **Correctness.** Each requirement has code:
  - `forecast()`, `figures()`, `budget_of()`, `usage_of()` and `parse_billing()` cover R1–R3 and R8.
  - `Gate.log_billed()`, called in `poll()` before a 75 raises `Fallback`, covers R4.
  - `billing()` and `_cached()` cover R5.
  - `read_billing()` makes only GETs, so R6 holds.
  - `budget_warning()` catches everything except `Interrupted`, which covers R7.
  - `run()` prints the warning before the push, which covers R9.
  - `budget [--fresh]` covers R10.
- **Factory (R11–R13).** The factory keeps the warning without touching verdict logic. `_keep_remote_warning()` writes or clears the note and leaves it alone on a timeout. `_gate_step()` puts the text in the gate's JSON. `_remote_check()` prints it to stderr. `_held_run()` always returns a `warning` key, so those two readers can't hit a missing key.
- **Status (R14).** `read_remote_warning()` validates every field, so the `_run_time(...).timestamp()` call in `print_status()` can't get None. `status` stays read-only.
- **Spike (R16–R17).** `_spike_names()` is used at every listed reader, so a doctored `state.json` can no longer point `--end` at another branch.
- **Contract.** The warning is fixed words and figures only. Every new write passes `newline="\n"`, every `subprocess.run` names `encoding="utf-8"`, and `REMOTE_WARNING` is listed in the factory README and `tests/test_modules.py`.
- **Done well:** the forecast is a pure function with the figures separated out, and the "measuring never changes a gate" rule is applied the same way to the billed-minutes log, the billing cache and the forecast call.

- NIT: tests/remote_gate.py:1094: `log_billed()` calls `now()` twice, once for the row and once for the prune cutoff. Reusing one value would keep the two consistent {style S low}
- NIT: scripts/sdlc.py:5257: the `machine_use()` docstring reflow leaves a short, ragged line at "lock is opened read-only" {style S low}

The one thing I couldn't check is the first step of the spec's Verification. R8's reader fixtures should come from a real captured reply, and I can't tell from the diff whether they do. If they don't, the person's step 2 (`budget --fresh` on a clone with `admin:org`) is what settles it.
