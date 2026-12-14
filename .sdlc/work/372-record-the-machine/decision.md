DECISION: READY

**Why**
All five round 3 reviews pass, the one change kept in round 2 is made, the round gate is green (the full suite still runs at landing), and there is no `notes.md`, so nothing is carried as undone. Your two directions (CPU model and OS name in the class hash) are **not** in the build. You answered that conflict yourself in D1, "follow R2 over R1" (the spec's requirement over both directions), so I don't count it as a departure.

**Open items**
None. No CHANGE is unresolved.

**Decisions to confirm**
No blocking decision is unticked; D1 is answered.
- SETTLED: D2: the spec's Design puts the line in `finish()` after `_use_lines()`, and its Boundaries forbid changing existing lines' order. `plan.md` (work order, step 5) records that close's `Sdlc-Base`, fixes and origin lines still follow it, and `parse_trailers()` reads lines by key, so no reader depends on the position.
- SETTLED: D3: `_machine_line()` in `scripts/closing.py` is the only caller of `machine_facts()`, and the repo's module rule (AGENTS.md, *Modules loaded by path*, enforced by `tests/test_modules.py`) puts such a function there. `plan.md` explains the move from R5's `sdlc.py`.

**For the person at ship**
- **Check the D1 answer says what you meant.** The class hashes cores, memory (rounded to a power of two) and architecture only. Your directions and the spec's requirements are both numbered R1 and R2, which makes "follow R2 over R1" easy to misread. If you wanted the CPU model or OS name in the hash, say so before landing, because changing it later splits every class.
- **Look first at the sensitive path,** `scripts/closing.py`: `machine_facts()`, `_physical_memory()`, `_machine_line()` and `_last_lines()`.
- **New published line:** `Sdlc-Machine: cores= mem_gb= arch= class=` on `Close` commits, which makes this machine's size public in this repo's history. You approved it in the intent's Outcome and the spec's *Contracts touched* and R1–R7.
- **New retrospective fields:** `classes`, `unknown`, `by_class`, `core_seconds`, `cpu_per_run` and `gates.mix`, approved in spec R9–R13.
- **One minor nit left open (security, round 2):** on Windows without `_wmi`, `platform.machine()` can start `cmd /c ver`, contrary to R5's "no subprocess".

- IMPACT: minor — a host's retrospective can newly split durations by machine class and show per-core figures, and each `Close` commit carries a new `Sdlc-Machine` line that nobody has to act on.
