DECISION: READY

**Why**
All round 4 reviews pass, the round gate is green, no Critical or High finding is open, and the reviewers have found no requirement without code or a test. The only thing `decision-1.md` escalated was D1 to D4: you have now answered all four, and the one answer that needed a change (D4, "a later minor") is built as `remove_in = "1.16.0"` and pinned by a test.

**Open items**
None. No CHANGE is unresolved after round 4; only nits remain.

**Decisions to confirm**
None. No blocking decision or default is open: D1 to D4 are your answers, and D5 to D9 were settled by the earlier approver.

**For the person at ship**
- **Look first:**
  - `slot_pick()`, `take_plan()` and `machine_slots()` in `plugins/factory/scripts/factory.py`.
  - The hand gate's `_hand_slot()` in `scripts/sdlc.py`.
  - `cmd_precheck()` in `plugins/factory/scripts/landing.py`, a sensitive path.
- **Published interfaces you already approved:**
  - **`SDLC_CPUS` value:** by default a gate is now told about ¾ of the cores and an agent 1, where each was told all of them. The approved spec's *Contracts touched* names this, and you confirmed the ¾ weight (D1) and the whole-session hold (D2). The release notes should say it.
  - **`[machine] slots`:** the new key in `factory.toml` (spec R1 and *Contracts touched*).
  - **`gate_jobs`:** it still means the most gates at once (D3). It is deprecated and stops being read in 1.16.0 (D4).
  - **Gate queue:** tickets gain `kind` and `weight`, additive, with the lock file names unchanged (spec, *Contracts touched*). `status` and the board show the kind (R15).
- **Release order:** if another change releases 1.15.0 first, this one ships in 1.16.0, and the release refuses until the shim is removed or `remove_in` is moved.
- **Acceptance check:** `precheck` held it and did not run it, because `!` isn't on the read-only list (`build/land-accept.md`). The landing runs it. By search, both docs name `[machine] slots` and `.sdlc/factory.toml` has no `gate_jobs` line.
- **Not seen running:** no screenshot shows the board's queue strip with anything waiting, and no real agent session was started.
- **Your landing step:** run three builds and a landing in parallel. Check that the load average stays near the core count, and that `status` and the board list agents and gates with their kinds.

- IMPACT: minor — a host can newly set one machine budget (`[machine] slots`); `gate_jobs` still works, so nobody has to change anything in this release, though checks and agents are told a smaller share.

**Undone items**
- UNDONE: `tests/test_modules.py`'s comment above `SHARED_CHILDREN` still says the check, the build and `claude` take "the share of `gate_jobs`"; it is now a step's share of `[machine] slots`. A comment only: the test it describes is unchanged and passes. → seed: Update the stale `gate_jobs` share comment in tests/test_modules.py
- UNDONE: Agent sessions hold their slot for the whole session, so the default agents' room is small (4 on a 10-core machine): a landing round's five reviewers no longer all start at once there. Worth measuring after a few runs whether sessions mostly waiting on the model leave the pool idle (the spec's open question). → seed: Measure whether agents' whole-session slots leave the machine pool idle
- UNDONE: pre-existing: [context] plugins/factory/README.md:759: `mode = "auto"` sits under the `[light]` header in the config block, so a host that copies the block gets `light.mode`, an unknown key, and the mode it set is ignored. Move `mode` above `[light]`. → bug: low: plugins/factory/README.md: Factory README's config block puts `mode` (and the commented `gate_jobs`) under `[light]`, so a copied block's setting is ignored
