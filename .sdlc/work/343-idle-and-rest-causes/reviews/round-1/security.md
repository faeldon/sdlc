I'm done reviewing. This change adds a measurement and nothing in it is exploitable.

VERDICT: PASS

## Notes

**Where untrusted data comes in.** The change reads records that sit on the change's own branch: `runs/costs.jsonl`, `build/round-<N>.gate.md` and `build/gate.md`. It also reads the `answer` events of dialogs naming the change, and the train log in the git common dir. It reads them only while close measures, and what comes out is only the numbers on the `Sdlc-Lead` trailer.

- **Spoofing and tampering:** a branch could edit its own `costs.jsonl` or gate records to change its idle or ready-wait figures. That only skews its own metrics. The same was already true of `ready_split()`'s `slot` and `checks`, and every untimed cause is capped at what's left, so the parts can't go past `idle` or `ready_wait`. Low.
- **Injection:** none.
  - The git reads go through `_branch_files()`, the existing `sdlc._git` argument list, with no shell. The `listing("build")` paths come from `git ls-tree` of the change's own folder and are only passed back to `git show <branch>:<folder>/<path>`.
  - `Seconds:` and `Waited:` are parsed by the existing `SECONDS_RE` / `WAITED_RE` into `float`. `_run_time()` parses the timestamps.
- **Information disclosure:** the trailer still holds only whole minutes, fixed field names and a fixed source word. The `idle_split=failed` coverage word is a fixed string. The exception's raw text goes only into close's `errors` list (`closing.py` `_lead_line`, R6), never into a trailer, which keeps the existing rule.
- **Denial of service:** the idle split has its own `try`, so a malformed record drops only the `idle_*` fields and close never refuses (R6). The `decide` scan in `idle_waits()` loops over every row for each answer row. That cost only grows with the change's own run count, which is small.
- **Elevation of privilege:** none.
  - There's no new subprocess, `shell=True`, import, file write, network call or dependency.
  - `factory_records.py` stays pure, reading only through the `show` and `listing` it's given.
  - `plugins/factory/` isn't touched.
  - In `closing.py` (a `[review] sensitive` path), only `_lead_line()`, `_ready_split()` and the new `_asked()` and `_idle_split()` change. No git write step, the lock or the push is touched.

**Medium, Low and Info findings:** none worth a fix.

**Done well:**
- The new split is wrapped in its own `try` and fails closed: no field is written at all, rather than a 0 in place of an unknown value.
- Timed causes are clipped to the window and capped, so a forged record can't push the figures outside `idle`.

**What I checked:**
- Read `intent.md`, `spec.md` and the diffs of `scripts/closing.py`, `scripts/factory_records.py` and `scripts/metrics.py`, and skimmed the `scripts/retro.py` diff. I didn't read the diffs of `docs/REFERENCE.md` or the four test files.
- Read `_branch_files()` and the `Seconds:` / `Waited:` parsing in `read_gate_attempts()`.
- Read the gate record `build/round-1.gate.md`. Attempt 1 failed with 1 failed, 5004 passed. The failure was a gpg signing error in an unrelated close test, not this change. Attempt 2 passed. There's no `decisions.md` in the folder.
- I ran no tests.
