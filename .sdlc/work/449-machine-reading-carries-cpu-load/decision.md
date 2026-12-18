DECISION: ESCALATE

**Why:** The build is sound. Code, behaviour and docs all PASS, and the gate is green. D2 is still unticked, though. It is a blocking finding that says the intent's Approach contradicts 366 R5, and the build departs from the Approach to resolve it. Only the person can tick D2. D1's default is the one that departs, and the spec, the code and round 1 settle it.

**Open items**
- NIT (code reviewer): `scripts/sdlc.py:13692` prints `■ Machine · cpu …` with a stray ` · ` when only the `rules` note shows.
- NIT (code reviewer): `scripts/board.html:765` doesn't check `r.cores >= 1`. Core's reader already guarantees it, so this is harmless.
- NIT (docs reviewer): `docs/REFERENCE.md:1175-1181` has a run-on paragraph, and it omits the bare-header `■ Machine · cpu` form.

**Decisions to confirm**
- D2 (blocking finding, unticked): the Approach has `_read_memory()` read the CPU itself, but that breaks 366 R5 and nine tests in `tests/test_machine.py`. The build keeps admission's own reading instead.
- SETTLED: D1: The intent says the figure is "read at admission and thrown away". Its constraints leave admission unchanged. 366 R5 and its nine tests hold. `plan.md` records the change, and the round-1 code and behaviour reviews PASS it. The figure is the one the wait decided on, and a step admitted by fixed weight shows no `cpu`.

**Every other reason**
- ESCALATED: look: `plugins/factory/scripts/factory.py: _read_memory()/machine_slots()` — The writer keeps admission's own CPU reading instead of taking a new one in `_read_memory()` as the intent's Approach says. This is the departure D2 raises. A step admitted by fixed weight leaves no `cpu` figure, and the person should acknowledge that.

**For the person at ship**
- Look first at `machine_slots()` and `_read_memory(where, seen)` in `factory.py`. Then look at the `read_reading()` validation in `factory_records.py`.
- No published interface is touched beyond the extra keys in `status --json`'s `machine.reading`. Older readers ignore those keys.

- IMPACT: patch — `status` and the board's Machine strip now show the CPU load behind a `cores busy` wait. Nothing anyone holds has to change.

No unticked `- [ ]` items in `notes.md`, so there are no UNDONE lines. The `sdlc.py:13692` and `docs/REFERENCE.md` nits are not recorded in `notes.md`. Since they have no UNDONE lines, they will be carried as seeds.
