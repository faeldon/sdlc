DECISION: ESCALATE

**Why**
All round 3 reviews pass, the round gate is green, no Critical or High finding is open, and the reviewers found no requirement without code or a test. Four open defaults (D1 to D4) set how the machine is shared, or what a published config key means and when it goes, and nothing records your answer to them, so only you can decide them.

**Open items**
None. No CHANGE is unresolved after round 3; only nits remain.

**Decisions to confirm**
- ESCALATED: D1: the gate's ¾ weight is a resource and cost policy that also changes the `SDLC_CPUS` a host's check is told; the spec marks it "Ask first" and `runs/spec-questions.md` leaves it to you.
- ESCALATED: D2: holding an agent's slot for its whole session is a throughput and cost policy the spec marks "Ask first"; on 10 cores only 4 agents run at once, so a landing's five reviewers no longer all start together.
- ESCALATED: D3: this fixes what the published `gate_jobs` key means and departs from the intent's word "alias", which the spec says needs your yes.
- ESCALATED: D4: the version that removes a config key hosts set (`remove_in = "2.0.0"`) is release policy for a published interface.
- SETTLED: D5: R6 requires that an agent's own check is never deadlocked behind the sessions that started it, and `take_plan()`'s `strict` mode does that; `test_a_check_inside_an_agent_starts_past_a_gate_that_cannot` covers it.
- SETTLED: D6: `plan.md` ("As built") records that the selector picks the new `tests/test_machine.py` by a name collision, so 39 is the measured count, and `build/round-3.md` reports the full gate passing.
- SETTLED: D7: R5 requires that light steps never starve a heavy one (`test_a_heavy_step_is_not_starved_by_light_ones`), which partial claims keep and a whole-fit-only count would break; `plan.md` describes what was built.
- SETTLED: D8: R2's `gate_jobs` bound and the Design's "a gate or `accept` ticket may lock any slot" are both met by the turn slot, which fixed round 1's kept C1; rounds 2 and 3 found no fault in the turn rule itself beyond the memory read, now fixed.
- SETTLED: D9: R5 says no step waits behind one that couldn't start, and a gate with no turn free can't start; `test_a_heavy_step_is_not_starved_by_light_ones` covers an agent and an accept starting behind it.

**For the person at ship**
- **Look first:** `slot_pick()`, `take_plan()` and `machine_slots()` in `plugins/factory/scripts/factory.py`, then the hand gate's `_hand_slot()` in `scripts/sdlc.py`, then `cmd_precheck()` in `plugins/factory/scripts/landing.py` (a sensitive path).
- **`SDLC_CPUS` value:** under the default a gate is told about ¾ of the cores and an agent 1, where each was told all of them. The approved spec names this in *Contracts touched*, and the release notes should say it.
- **Gate queue ticket:** it gains `kind` and `weight`, additive, and the lock file names are unchanged (spec, *Contracts touched*).
- **`[machine] slots` and the queue's readers:** the new key, and the kind shown in `status` and on the board, are built as R1 and R15 describe.
- **Not seen running:** no screenshot shows the board's queue strip with anything waiting, no real agent session was started, and `checks.md` was not run in round 3. The landing reruns it.
- **Your landing step:** run three builds and a landing in parallel, check that the load average stays near the core count, and check that `status` and the board list agents and gates with their kinds.

- IMPACT: minor — a host can newly set one machine budget (`[machine] slots`); `gate_jobs` still works, so nobody has to change anything, though checks and agents are told a smaller share.

**Undone items**
- UNDONE: `tests/test_modules.py`'s comment above `SHARED_CHILDREN` still says the check, the build and `claude` take "the share of `gate_jobs`"; it is now a step's share of `[machine] slots`. A comment only: the test it describes is unchanged and passes. → seed: Update the stale `gate_jobs` share comment in tests/test_modules.py
- UNDONE: Agent sessions hold their slot for the whole session, so the default agents' room is small (4 on a 10-core machine): a landing round's five reviewers no longer all start at once there. Worth measuring after a few runs whether sessions mostly waiting on the model leave the pool idle (the spec's open question). → seed: Measure whether agents' whole-session slots leave the machine pool idle
- UNDONE: pre-existing: [context] plugins/factory/README.md:759: `mode = "auto"` sits under the `[light]` header in the config block, so a host that copies the block gets `light.mode`, an unknown key, and the mode it set is ignored. Move `mode` above `[light]`. → bug: low: plugins/factory/README.md: Factory README's config block puts `mode` (and the commented `gate_jobs`) under `[light]`, so a copied block's setting is ignored
