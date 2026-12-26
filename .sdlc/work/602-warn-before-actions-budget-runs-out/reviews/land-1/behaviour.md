VERDICT: PASS

## Notes

- **`## The budget warning is documented` (checks.md):** I expect it to pass. I read it and did not run it. `SDLC-REMOTE-WARN:` is in all three docs. CONTRIBUTING.md holds `admin:org` and `budget --fresh`, and the factory README holds `REMOTE_WARNING`. I ran the same greps by hand, outside the accept flow, and all of them matched.
- **Not run:** a real billing read and a real remote gate. The spec leaves these to the person under Verification, so I used a fake `gh` instead.
- **Gate record:** I read `build/round-1.gate.md`, which says PASS (round attempts, with the remote used on attempt 2). I did not rerun the gate or the full suite.

## Evidence

- **Tests:** I ran `tests/test_remote_gate.py`, `test_factory_gate.py`, `test_factory_spike.py` and `test_modules.py` together, using `SDLC_CPUS` workers. All 608 passed. I also ran `-k "remote_warning or forecast or billing or billed or budget or spike_names"` over `tests`, and all 74 passed.
- **End-to-end path:**
  - **Setup:** I made a scratch git repo with `gate.mirror` set. A fake `gh` on `PATH` returned an organization-scoped Actions budget of 30 with `prevent_further_usage` on. Its usage report showed Actions gross of 10, 10 and 1, and net of 6, 6 and 1.
  - **`remote_gate.py budget --fresh`:** it printed `left: $17.00`, `rate a day: $10.00`, `runs out: 2026-12-28`, `resets: 2027-01-01` and `warn: yes`. It then printed the fixed-words `SDLC-REMOTE-WARN:` line, "runs out in about 1.7 days, on 2026-12-28 … raising it by $37 would carry it there". It exited 0.
  - **Privacy:** the output named no owner or mirror.
  - **Calls and cache:** the fake `gh` logged exactly two calls, both GETs with `--hostname github.com`, for the budgets and for the usage report for `year=2026&month=12`. A second plain `budget` gave identical figures and no new call, so the one-a-day cache works.
  - **Usage text:** the usage text on a bad argument names `budget [--fresh]`.
- **First attempt:** my first fixture used the product name `actions_linux`. The reader rightly ignored it and printed "No budget figures …", naming `gh auth refresh -s admin:org`. That was a flaw in my fixture, not in the change. With the product named `actions` it worked as above.
- **Working tree:** the only modified files are the change folder's own run records, which the factory writes.
