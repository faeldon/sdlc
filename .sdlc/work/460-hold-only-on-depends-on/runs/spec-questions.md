Resolved from the code:
- **Does autopilot need a bound on how many open changes may share a function before it holds one?** No. This change doesn't touch autopilot's behaviour: `autopilot.py` never calls `start` or `waits_on()`, and its only waits are `depends_on:` and `After:` seeds (`deps_met()`). The planner already keeps same-code seeds out of one wave (`agents/autopilot-planner.md`). The intent's Affected line naming `autopilot.py` "where it reads `hold`" should be dropped. That `got["hold"]` is a failed or stopped step, not an overlap.
- **Does a same-code overlap that really conflicts already make its train ask?** Yes. The resolver's `runs/land-resolved` gives the `resolved` landing signal until a landing review passes it (`resolution_signals()` in `landing.py`), so that train never approves itself.

Left for you:
- **Should a same-code overlap also be a `land-check` signal?** This would cover two changes that merge cleanly but give one function different meanings.
  - Yes: such a train always asks you. It is a new signal kind in `SIGNAL_KINDS`, so it counts against autopilot's change-risk budget, and it is its own change.
  - No (this spec): the tip gate and the landing's review catch it, and the supervisor raises the clash in words.

Nits: none offered, none taken. The one open nit, 2026-12-19-14 (`dur()` has no unit above hours), is on a path this design doesn't edit, so the Requirements have no `Nits taken in:` line.
