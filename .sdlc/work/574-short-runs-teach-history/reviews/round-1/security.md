VERDICT: PASS

## Notes

This change opens no new trust boundary and has no exploitable finding. Nothing here deletes, publishes, pushes or reaches the network.

**Trust boundaries the diff touches**
- **The new `ran` mark.** It comes from the parsed JSON that `sdlc.py accept` returns (`accept_ran(found)`). That JSON is the plugin's own output, read only through `.get()`. `_accept_attempt()` already uses the same dict as a dict on every path where `why` is None. On every other path it returns `{}` together with a `why`, and `done["ran"] = not why and …` stops at `why` before reading it. So no new input is parsed.
- **`MACHINE_HISTORY` in the git common dir.** The row shape is unchanged: `step`, `level`, `cores`, `at`, and `size` when given. The `wall > 0` guard rules out division by zero.
- **STRIDE.**
  - Tampering: the only change is that a shorter block can now write a row. Every value in it is measured or fixed; nothing comes from the host.
  - Denial of service: a host could keep writing rows for trivially quick checks to pull `accept`'s measure down. The worst result is that a heavier accept later gets admitted below its fixed weight while the pool's existing protections still apply: the load-average and CPU-pressure veto, the memory-pressure wait, and `fit_weight()`, which never goes above the fixed weight. That is a scheduling matter, not a breach. The checks are also the change's approved spec content, which the person already trusts to run as host commands.
  - Spoofing, repudiation, information disclosure, elevation of privilege: none apply. No identity, secret, permission or output path is involved.
- **Exception masking.** `ended` is set only after `yield` returns normally. A block that raised therefore passes `ran=False` and the 375 floor holds, which matches the intent's constraint. `_use_end()` still swallows its own failures, so measuring can't stop a step.

**Info (no fix needed)**
- `cores = cpu / wall` on a very short block can come out noisy. The cause is that `_children_usage()` counts the CPU time of `sdlc.py`/uv start-up against a wall of a few milliseconds. This affects how precise the fit is, not its safety: `fit_weight()` caps the result at the fixed weight. Correctness may want to judge whether the p90 behaves as the intent expects.

**What I checked**
- I read `intent.md` and the full diff of `machine_pool.py`, `factory.py` (`cmd_accept`, the new `accept_ran`, `_accept_attempt`), `landing.py` (`cmd_precheck`), `REFERENCE.md` and the factory README.
- I read how `sdlc.py accept` reports each check (`exit`, `timed_out`).
- I read the gate record `build/round-1.gate.md`: PASS, round scope, on both attempts.
- I did not run the gate.
