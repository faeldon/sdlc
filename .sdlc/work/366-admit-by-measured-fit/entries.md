# 366-admit-by-measured-fit — entries

## [2026-12-14-16] [idea] Let gates admitted by measured fit share or skip the gate turn

Left undone by 366-admit-by-measured-fit, carried forward when it landed: The gate turn (D2, decided "land as built and file the gate turn"). With the default `gate_jobs = 1`, two gates still can't run at once under measured fit, because every gate needs one of the first `gate_jobs` slots (`gate_turns()`, `slot_pick()`). A follow-up should let gates admitted by fit share or skip the turn, with `slot_range()`'s room for a nested check kept. The spec's Verification step 2 ("Gates sometimes run two at once") can't hold until it lands.
See .sdlc/work/366-admit-by-measured-fit/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-17] [idea] Keep barely-run blocks out of the machine history

Left undone by 366-admit-by-measured-fit, carried forward when it landed: A block that barely ran (a gate that never started its command, an instant failure) adds a near-zero cores row to the history, and several in a row pull that step's fit weight down to 1. Consider skipping rows under a minimum wall time (code review's nit).
See .sdlc/work/366-admit-by-measured-fit/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-18] [idea] Announce the fallback to fixed weight during a wait

Left undone by 366-admit-by-measured-fit, carried forward when it landed: A reading that fails mid-wait switches to the fixed weight without announcing the new slot count (UX review's nit 2).
See .sdlc/work/366-admit-by-measured-fit/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-19] [idea] Say the admission split counts slots

Left undone by 366-admit-by-measured-fit, carried forward when it landed: `by measured fit 1, by fixed weight 7` counts slots and could be read as counts of steps. `slots by measured fit …` would be clearer, but R13 fixes the words (UX review's nit 3).
See .sdlc/work/366-admit-by-measured-fit/notes.md in its commit.
Raised 2026-12-14.
