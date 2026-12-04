
- **Resolved:** a fresh session or `ship`, or both? Both, in order: one reask per role per round
  (`reask`), then `hand` (ship by hand) as the only way left.
- **Resolved:** how many fresh sessions, and does the landing share the count? One per role per
  round, and a landing round has its own allowance, apart from every build round's, as mends
  already do (`land_mended()`). This is a cost trade-off that I set by default: the person can ask
  for a shared count, or for none at landing (the landing would then go straight to `hand`).
- **Resolved:** does the build rerun ask, or a new step? The rerun asks, through the existing build
  WAIT: `start` reports `reask` and its question and preview name it, the same way an expired park
  is cleared after the yes. No new skill or WAIT. At landing, the land skill's *Resuming* asks in a
  dialog, since the train loop stops there.
- **Resolved from the code:** do 261 and 263 conflict? Both have already landed (`factory.py`
  cites `261 R3`/`R4` in `cli_agent()`/`cli_start()` and `263` in the evidence parser), so there is
  no ordering to settle.
- **Resolved from the code:** the mixed case, where some roles have a mend left and others have
  spent theirs, gives `rerun` today, the same dead end. The spec makes it `mend` (R2), which
  autopilot's existing mend branch also takes.
- **Left for the person:** two lines in the policy doc, AGENTS.md. One says each role gets one
  person-approved reask per round beside its mend; the other adds "or reasks an agent" to what
  autopilot never does. Neither loosens anything.
- **Not taken in:** no nit. Entry 2026-12-04-42 is a `[bug]` the intent's `fixes:` already closes,
  so there is no `Nits taken in:` line. Bug 2026-12-04-40, named in the Problem, is cited as
  history and not fixed here.
