DECISION: READY

**Why:** All seven requirements, R1 to R7, have code and a test or `checks.md` check that would fail without them. Round 1 is all `VERDICT: PASS`, and the gate record is green. The build follows the spec, and D1 is a way of running one check, not a change to scope or policy.

**Open items:** None. The docs reviewer left two re-wrap nits, in `docs/REFERENCE.md:1281` and `plugins/factory/README.md:348-355`. They are cosmetic.

**Decisions to confirm:**
- SETTLED: D1: The spec's own Verification section already says `release --check` is run from the main checkout after landing, because it reads the main checkout's registry. An acceptance check must pass from the change's checkout, so calling `deprecations()` and `shims_due()` over this checkout's file is the same verdict. The test reviewer read it and found it sound (`reviews/round-1/test.md`, R5), and the gate is green.

**What the person should see at the landing:**
- SHOWN: `test_factory_keys_match_the_factorys` drops its old version clause, "keeps one the factory dropped only once its `until` has passed". That clause could never hold, because release refuses to cut the version that would make it true while the shim is still there. The spec's *Contracts touched* names this as a test-rule change and asks the reviewer to see it.
- SHOWN: `.sdlc/DIRECTION.md:108` still says "with `gate_jobs = 1`". The spec forbids editing that file.
- SHOWN: Between this landing and the release, `plugin.json` stays at `1.15.0`. Drift on this repo would call a set `gate_jobs` "deprecated", but this repo sets none.

**PERSON:**
- PERSON: After the release, on a host whose base branch sets `gate_jobs`, run `/sdlc:setup` and check that it shows the factory key as `breaking` and proposes removing the line. The person does this by hand once.

**For the person at ship:**
- Look first at `plugins/factory/scripts/factory.py`: `_removed_warnings()`, `REMOVED_KEYS` and `_machine()`. Then `scripts/sdlc.py`: `_machine_at()` and the `FACTORY_KEYS` comment.
- Then look at `parking.drop_gate_park()` and its call in `_gate_step()`, and at the `.sdlc/deprecations.toml` shim removal.
- The deprecation contract was approved in spec *Contracts touched*, and the shim is removed in the release past its `remove_in`. `FACTORY_KEYS["gate_jobs"]` is unchanged, so drift still reports the key as `breaking`.

- IMPACT: major — A host that sets `gate_jobs` has it ignored from this release. It must remove the line and use `[machine] slots`, and setup's drift reports the key as `breaking`.

- UNDONE: Once bug 2026-12-19-31 has landed, take the `gate_jobs` parameter out of `step_weight()`, `gate_turns()`, `slot_range()`, `slot_pick()`, `take_plan()` and `_use_text()` (and `factory_records.py`'s copies, and the `machine` dict's fixed key), with the pure tests that still pass a turn count (`test_gate_jobs_still_bounds_the_gates_at_once`, `test_gate_jobs_gates_fit_and_one_more_waits`, `HAND_TWO` in `tests/test_hand_gate.py`). It is always 1 now (spec, *Alternatives rejected*). → seed: Drop the fixed `gate_jobs` turn-count parameter from the factory's slot functions, after bug 31
