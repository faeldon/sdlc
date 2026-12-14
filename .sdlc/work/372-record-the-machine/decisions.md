# Decisions

- [x] R1 (person, direction): add the CPU model to 372's class hash
- [x] R2 (person, direction): add the OS name to 372's class hash too
- [x] D1 (builder round 1, blocking): The directions R1 and R2 (CPU model and OS name in the class hash) contradict spec R2 (the hash is of cores, memory and arch alone), R3 and the Boundaries ("never … CPU model"). Which holds? Recommend follow R2 over R1: keep the spec's class. → decided: follow R2 over R1
  - OPTION: follow R2 over R1 (spec R2, R3 and Boundaries over directions R1, R2) — matches the intent's constraint against any model string; a hash of a few well-known facts can be guessed back, so a model in it would in effect be published in every public `Close` commit; two same-size machines of different speed share a class
  - OPTION: follow directions R1 and R2 over spec R2 — classes tell apart same-size machines of different speed and OS; needs you to amend spec R2, R3, the Boundaries and the intent's constraint; the line still writes neither fact, but the class can be guessed back to them
  - OPTION: add only the OS name (direction R2), not the CPU model — an OS word identifies no more than arch does; still contradicts spec R2's exact hash input, so it also needs your amendment
  - WHY: the intent's constraints and the spec both rule out a model string, and the spec says to settle the class's facts before landing, since changing them later splits every class
- [x] D2 (builder round 1, default): Put `Sdlc-Machine` last among the lines measuring writes, so close's own `Sdlc-Base`, fixes and origin lines still follow it on the `Close` commit. Going ahead with that unless told otherwise. → settled by the approver: the spec's Design puts the line in `finish()` after `_use_lines()`, and its Boundaries forbid changing existing lines' order. `plan.md` (work order, step 5) records that close's `Sdlc-Base`, fixes and origin lines still follow it, and `parse_trailers()` reads lines by key, so no reader depends on the position.
  - OPTION: last of measuring's lines — no existing line moves; the spec's Design places it in `finish()`; it isn't the commit's literal last line
  - OPTION: the commit's literal last line — matches R6's wording; moves it past `Sdlc-Base`, fixes and origin, which changes how close assembles its trailers
  - WHY: the spec's Boundaries forbid changing any existing trailer's order, and its Design puts the line in `finish()`
- [x] D3 (builder round 1, default): Put `machine_facts()` in `scripts/closing.py` rather than `sdlc.py`, as spec R5 names it. Going ahead with that unless told otherwise. → settled by the approver: `_machine_line()` in `scripts/closing.py` is the only caller of `machine_facts()`, and the repo's module rule (AGENTS.md, *Modules loaded by path*, enforced by `tests/test_modules.py`) puts such a function there. `plan.md` explains the move from R5's `sdlc.py`.
  - OPTION: `closing.py` — passes `tests/test_modules.py`'s rule that a function only close calls lives there; tests stub `sdlc.closing.machine_facts`
  - OPTION: `sdlc.py`, as R5 says — matches the spec's name; fails that module test unless something else in `sdlc.py` calls it
  - WHY: the repo's module boundary is enforced by its tests, and R5's other terms (never raises, no subprocess, `portable`) hold either way
