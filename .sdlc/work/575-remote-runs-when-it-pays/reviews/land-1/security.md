I've finished reading the landing diff. The rebase changed only the README and `tests/test_machine.py`, and the security-relevant code is the same as in round 1.

VERDICT: PASS

## Notes

I found nothing Critical or High in the landing diff (`e0e6250c…HEAD`). The rebase's conflict fixes in `build/land-1.md` only touched `plugins/factory/README.md` wording and the end of `tests/test_machine.py`. The security-relevant code in `factory.py`, `machine_pool.py` and `tests/remote_gate.py` is the same as the round 1 code I passed.

**Trust boundaries (STRIDE)**
- **Where the remote key comes from.** `remote` is still read through `_base_command()` from the base branch's config, so a change can't switch on its own remote. The new rule can only turn a remote run into a local one (`remote = None`), never the other way round. So no change can use it to dodge a local gate. The local path it takes is the same one used with no remote key: `kind: gate`, the same admission, the same PASS rule (`code == 0 and not changed`), and the same check that the change hasn't moved.
- **The `SDLC-REMOTE-CHECK:` line (tampering and spoofing).** It is only read from a remote run's output (`row.get("remote")`). `remote_overhead()` rejects every bad value:
  - a value that won't parse, through `ValueError`;
  - `nan`, `inf` or `-inf`, through `_history_figure()`'s finite bound and the `over <= seconds` check;
  - a value below 0 or above the run's seconds, through the same two checks.
  - It ignores a 75 and a timeout (`code is None`).
  - A forged value only changes where a later gate runs, and it never becomes a verdict.
- **The history file (`MACHINE_HISTORY`).** It sits in the git common dir and is written by the same user. Only fields in `HISTORY_FIELDS` are copied from `done` onto a row, so other keys of `done` like `ran` never get in. `scope` takes only fixed values, so adding it to the trim key keeps the file bounded by `HISTORY_BYTES` and the cap of rows per key. A builder could hand-edit this file, but it is already same-user state, and editing it changes only where the gate runs.
- **Injection.** The `Weighed:` line, the `why` text and `cmd_check`'s stderr line are built only from constants, fixed key names and formatted floats. No host text goes into them.
- **Nothing new is run or added.** Weighing only reads the history file. There is no new subprocess, `gh` or git call, no new dependency and no secret. In `_held_run()`, `changed` is now computed inside the held block, but it reads the same `before`/`after` hashes as before.
- **Defaults when there's no data.** With too few rows, `remote_pays()` returns `None` and nothing changes from today. A tie goes to the remote, since the comparison is strictly less-than.

**Medium/Low**
- The round 1 robustness note is still open. In `check_seconds()`, `job.get` and `s.get` run outside the `try`, and so does `end - start`. A job or step that isn't a dict, or two timestamps where only one has a timezone, would raise after the verdict has been read, and the run would then read as red. This can't be exploited: GitHub returns uniform JSON with `Z` timestamps.
- NIT: tests/remote_gate.py:331: move the subtraction (and a non-dict step) inside the `try`/guard so a malformed `jobs` entry gives None rather than an exception after the verdict {robustness S med}

**Done well**
- The overhead is measured on the factory's own clock, and only the check's time comes from the remote. So a remote can't report its overhead directly, and anything it lies about only moves the gate back here.
- The rule is skipped for leaked landings, `--build` and `land_rest`, as R10 requires.

**What I checked and ran**
- I read `intent.md`, `spec.md` R1–R12, `build/land-1.md`, the head of `build/land-1.gate.md` (green, `land_remote`, 555.3 s) and my own round 1 review. There is no `decisions.md`.
- I read the code diff of `factory.py`, `machine_pool.py`, `tests/remote_gate.py` and `.sdlc/config.toml`, and all of `_held_run()`.
- I ran no tests and not the gate. The gate's record covers the suite.
