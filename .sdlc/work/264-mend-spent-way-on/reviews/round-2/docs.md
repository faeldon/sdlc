Line 5750 shows the reask row's purpose is `rerun`, which is already in the list.

VERDICT: PASS

## Notes
- Both kept changes are in `docs/REFERENCE.md`. The `status` Needs-you stop texts now list `afresh` and `hand`, and the `mending` description covers `mend` or `reask`.
- The round 1 nit at `docs/REFERENCE.md:1501` is resolved. A reask cost row is written with purpose `rerun` (`factory.py:5750`), and that value is already in the list and in the factory README's `purpose:` line at 514.
- NIT: docs/REFERENCE.md:698-702: the reworked paragraph has a few lines past the usual wrap width, e.g. "wait for it`, and stays off Needs you…". {docs S low}
- I read `AGENTS.md` and the `docs/REFERENCE.md` diff. I grepped `sdlc.py` for `reask`/`MENDING_WAYS`, grepped `factory.py` for the cost row's purpose (checked at lines 5686–5824), and checked the factory README's `purpose:` line at 514.
