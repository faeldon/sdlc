DECISION: READY

**Why:** All five round-1 reviewers returned PASS, and the gate (`./check.sh --round --remote`) is green. The intent's outcomes are built:
- `gate_kind()` and `pipeline_counts()` now read the `patch` and `build` kinds.
- Each check's line in `land-accept.md` carries its seconds, and an old line reads back as untimed, never 0.
- The `accepts` figure and the report lines are in place, and the docs are updated.

No spec departure, no open finding above a nit, and no folder `decisions.md` or `notes.md`. I could not see the diff, so this rests on the reviews and the gate record.

**Open items**
- None. The one docs nit (F1, wrapping a long line at `docs/REFERENCE.md:2965`) is in `findings.md` as `minor`.

**Decisions to confirm**
- None. The folder has no `decisions.md`.

**What the person should see at the landing**
- SHOWN: The Approach says `sdlc.py accept` writes the per-check seconds. The change puts that in `factory.py`'s `_accept_attempt()`, which writes `land-accept.md`. `accept` only prints the JSON. This is a wording mismatch with the Approach, not a defect (behaviour review).
- SHOWN: The code reviewer didn't confirm that a real `land-<n>.build.md` parses through `read_gate_attempts`. Against this repo's history, `retro --report` printed "none recorded" for slow builds, so that path has not yet run on real data. The tests passed.
- SHOWN: The behaviour check ran `retro --report` on this repo's history. Patch gates show a median of 418.2s over 25 attempts, 51% slower than the last window. 310 acceptance attempts count as untimed, which matches the "old attempt left out" requirement.
- SHOWN: The report says "Slow build" while the board says "slow gate" for the same step (UX review). It is a wording point only.

**For the person at ship**
- Start with `scripts/run_records.py` (`gate_kind()`, `pipeline_counts()`, `accept_check_times()`). Next is `scripts/retro.py` (`GATE_KINDS`, `_accepts()`, `_pipeline_speed_text()`). Then `scripts/factory.py`'s `_accept_attempt()`, which now writes `, <s>s` on each check line.
- No published interface is touched beyond the `land-accept.md` line format. The line gains an optional field that old readers handle, and the intent's Affected section names it. The `Sdlc-*` trailers are unchanged.

- IMPACT: minor — the retrospective newly reports patch-round gates, slow-build gates and acceptance-check times. Nothing a holder of the previous release already uses changes.

**Each undone item's disposition**
- None. `notes.md` doesn't exist, so there are no unticked items.
