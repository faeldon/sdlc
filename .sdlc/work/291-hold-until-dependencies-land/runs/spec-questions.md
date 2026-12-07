Resolved from the code:
- Does `start` read `depends_on:` today? No. Neither `cmd_start()` nor `cmd_seed_start()` does.
  Only `ready()` (`_waits()`) and autopilot's `deps_met()` read it.
- What counts as "landed"? A `Close <name>` commit on the base branch's first-parent line, as
  autopilot reads it (`factory.closes()`). A shipped change still waiting on close still waits.
- Can the hold fit the dialog? Only by cutting one answer per form. R3 names which answer each form
  cuts and keeps it typed.
- Where does a held Tier 2 stop? At `stage: design`, after `write-spec`. `STARTS["build"]` already
  takes `(2, design)` with `spec` false, so the later build needs no new path.
- Why the board said "a draft": the seed's card comes from `.sdlc/reports/seeds/` (`seed_drafts()`).
  `open-seed` removes that folder, so a held change is an ordinary change card. What it lacked was a
  wait and a next step, which R12 and R13 add.

Left for the person:
- **Can a proposal be declined without building now?** As drafted, the hold is on `depends_on:` plus
  every proposal, and the only way past a proposal is `yes` (build now). Adding an answer that takes
  the hold without the proposals would need a fifth answer, or another one cut.
- **Should a held change whose wait is over move to Needs you?** Drafted as no: it stays Planned or
  Designing, with `→ /sdlc-factory:build NNN`. Yes would put a rule in `needs_of()`, so it would
  move columns and show on the `needs you:` line, which is louder but changes the one place needs
  are decided.
- **Should `hold` sync the issue?** Drafted as no: GitHub's blocked-by links follow at the next
  `sync`. Yes would make `hold` run `sdlc.py sync`, a network write after the yes that `open-seed`
  already makes for a seed, but not yet for a change.
