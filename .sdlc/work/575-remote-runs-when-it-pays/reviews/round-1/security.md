VERDICT: PASS

## Notes

I found nothing Critical or High. The change only decides where the host's own gate runs, and every path still runs that gate in full and records its verdict.

**Trust boundaries checked (STRIDE)**
- **The remote command's output (`SDLC-REMOTE-CHECK:`).** This is the one new value entering from outside. Someone who spoofs or tampers with it (a host's remote, or test output echoed on a red run) can only move the overhead figure. The value is parsed with `float()`. `nan`, `inf`, negative values and anything over the run's own seconds all fail `_history_figure()` or the `<= seconds` bound. The value is never vouched and never becomes a verdict. A forged value at worst sends a gate to local, where `check` runs in full on a gate's share. That is a placement and cost effect, not a gate bypass. The spec accepts this risk on purpose ("only moves where the host's own gate runs").
- **Echoed test output on a red run.** `report_red()` prints the log's failure lines as `<job>\t<step>\t<timestamp> <line>`. A test printing the marker therefore doesn't land at column 0, which is what `REMOTE_CHECK_RE`'s `^` anchor needs. Even if it did, the median over 20 rows would need most rows forged.
- **`MACHINE_HISTORY` in the git common dir.** It is written by the same user. The reader `_history_rows()` already skips bad lines and treats an unreadable file as empty. The trim key now includes `scope`, but `scope` only takes fixed values (`round`, `full`, `bisect`, `land_rest`), so the file stays bounded by `HISTORY_BYTES` and the per-key row cap. There is no new way to grow it.
- **Elevation and verdict integrity.**
  - When a step is kept here, `remote = None`, so it takes the existing local branch: `kind: gate` and `step: gate` on a gate's share, the same admission, `_unvouched_refusal()` re-checked after the run, and the same PASS rule (`code == 0 and not changed`).
  - Leaked landings (`not leaks`), `--build` (where `at` is `full`, which isn't one of `REMOTE_PAIRS`' keys) and `land_rest` are never weighed. R10 holds.
- **Injection.** The `Weighed:` line, the `why` text and `cmd_check`'s stderr line are built from constants and formatted floats only, with no host text. The record's tail still goes through `_placeholders()`.
  - The new `checks.md` blocks are fixed greps, with `$SDLC_BASE` quoted.
- **No new subprocess, `gh` call, git call, dependency or secret.** The weighing reads the history file and nothing else. `tests/remote_gate.py` reads the `jobs` JSON it already polls and adds no new `gh` call.
- **Nothing public names the mirror.** The new line is a bare number.

**Medium/Low**
- `tests/remote_gate.py` `check_seconds()`: `end - start` sits outside the `try`. It would raise `TypeError` if one timestamp parsed with a timezone and the other without, and `s.get(...)` would fail on a step that isn't a dict. Either would raise after the verdict has been read. That could turn a decided run into a crash exit, which is non-75 and so reads as red. GitHub's timestamps are uniform `Z` times, so this is unlikely. It is a robustness issue, not an exploit.
- NIT: tests/remote_gate.py:331: move the subtraction (and a non-dict step) inside the `try`/guard so a malformed `jobs` entry gives None rather than an exception after the verdict {robustness S med}

**Done well**
- The overhead is measured by the factory's own clock, minus the one number only the remote knows, so a host can't report its whole overhead directly.
- Borderline cases fall to the remote. The local figure is the 90th percentile, the overhead is the median, and the comparison is strictly less-than.
- No figures means no change from today's behaviour.

**Checked and ran**
- I read `intent.md`, `spec.md`, `checks.md` and the round-1 gate record, which is green (attempt 2 `round_remote`, 365.8 s).
- I read the full code diff of `factory.py`, `machine_pool.py` and `tests/remote_gate.py`.
- I read `_gate_step()` in full, plus `_history_rows()`, `_ran()`, `report_red()` and `summary()`.
- I ran no tests. The gate's record covers the suite.
