VERDICT: PASS

## Notes
- NIT: AGENTS.md:~560: the autopilot paragraph lists what autopilot holds (`hold_causes()`: guards, own paths, `CONTRACT`/`RELAX` lines) but not a carried landing fix. The factory README says it, so this is optional. {docs S low}
- Done well: `plugins/factory/README.md` covers the new behaviour in two places. The landing paragraph says a train's eject or stop now carries the fix. It also says a refusal is retried once the cause is fixed, and a rerun with no change reads as an ejection. The runs-file table has an entry for `runs/land-fix-carried`.
- Done well: the `land_batch` docstring in `autopilot.py` matches the new hold.
- I found no false claims in AGENTS.md, README.md, CONTRIBUTING.md or REFERENCE.md. A grep for `put_back`, `land-fix` and eject text turned up nothing stale. The AGENTS.md eject sentence ("ejected back to its pre-train commit") is still true.
- Read: `git diff --stat`, the README and `autopilot.py` diffs, `intent.md`, and the AGENTS.md text. I did not read `landing.py`'s diff, so I haven't checked that the README's wording matches it line by line.
