
Resolved:
- **Reload a stale `sdlc.py` in place, or refuse?** Reload, as a pair: a fresh `sdlc.py` and the
  `board.py` its own `_load_board()` binds. Any failure keeps the old pair and says "restart the
  board" (R1, R2). Reloading `closing.py` and the others is harmless: they are fresh copies bound
  to the fresh module, the board calls none of them, and the old ones are untouched.
- **Where the ship marker lives and how a dead ship's marker clears.** In the git common dir, one
  file per change (`sdlc-ship.<NNN-slug>.json`), written only on `--shipping` so the factory's
  calls to the same commands write none. `sdlc.py ship` removes it, and any other marker stops
  counting after `SHIP_STALE` (3 hours, the same span as the factory's agent timeout) or once the
  change is shipped or dropped (R3–R6).
- **Ship's `gate`/`accept` step.** Ship runs `commands.check` directly, not `sdlc.py gate`, so
  `gate` starts at `preflight --shipping`. A fix answer reruns `preflight --shipping` so the card
  leaves `asking` (R10).
- **The ship marker's column.** Landing, beside a factory landing in flight. Needs you only at
  `asking` (R7, R8).

Left for you:
- **Keep the autopilot band here, or split it into its own change?** This spec keeps it, as
  part C, built last and separable. Keeping it means one larger change and one review of
  `board.html` covering all three parts. Splitting it means parts A and B land sooner and
  smaller, part C becomes a new intent, and its spec re-reads autopilot's state shape then. Say
  "split" and I'll cut R11–R18 out.
- **Two policy edits (R19), which need your yes:** `SHIP_MARKER` as a third write with no WAIT
  beside the two caches, and autopilot's state, run lock and report folder added to what core
  reads of the factory.
- **Two durations:** `SHIP_STALE` of 3 hours (longer means a dead ship looks alive for longer;
  shorter risks a slow host gate dropping a live ship back under Needs you), and showing an ended
  autopilot run's band for 24 hours.
