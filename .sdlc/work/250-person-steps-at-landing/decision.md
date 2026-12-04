DECISION: READY

**Why:** All four reviewers returned PASS in round 1, and the gate record `build/round-1.gate.md` reads `GATE: PASS`. The code reviewer found R1–R12 covered by code and named tests, including the `approve-person` golden. The `UNTESTABLE` path is untouched. A `- PERSON:` line adds a landing signal, so the landing's WAIT never approves itself over it, and autopilot holds that change. `RUN_STEPS` and `checks` are unchanged, so no agent or train loop runs a step. Security rated the model-written step text Low, the same exposure as `checks.md` commands.

**Open items:**
- none. The four reviewer NITs are optional and not blocking: tests (upgrade-round case; a direct assertion that a person's step never adds the `untestable` part), docs (AGENTS.md hold-list clause; "builder's words; read before running" in the land skill).

**Decisions to confirm:**
- None. There is no `decisions.md` and no open default.

**For the person at ship:**
- Look first at `plugins/factory/scripts/landing.py`: `land_signals()`, `land_shown()`, `land_question()` and `land_batch()`. It is a sensitive file, and the question clause is the one new piece of landing wording.
- Then look at `plugins/factory/scripts/run_state.py`, where `loop_state()` adds `person` and `early_stop()` is unchanged, and at `plugins/factory/agents/builder.md`.
- No published interface needed prior approval beyond what the intent's Contracts name.
- The spec's end-to-end check, a paid `/sdlc-factory:land` run on a scratch host, was not run. Only the tests that drive `land-check` and the question were.

- IMPACT: minor — the builder can newly name a person's step, and the landing shows it, without the run ending in an escalation.

There is no `notes.md`, so there are no undone items.
