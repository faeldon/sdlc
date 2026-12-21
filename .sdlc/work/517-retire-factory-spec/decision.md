DECISION: READY

**Why:** All six reviewers passed in round 1 with no CHANGE lines. R1–R19 each have code plus a test or a `checks.md` section. The builder broke R7–R15 and R18 on purpose and saw the named test go red each time. It reports the full gate and the three acceptance checks green. The one person-only step, settling `impact: major` at ship, stands in for no test the repo could run.

**Open items:** None. The three findings (F1–F3) are nits that reviewers marked minor and filed below the factory's bar.

**Decisions to confirm**
- SETTLED: D1: The spec settles it. R13 requires moving a changed requirement to work, and R12 stops only a moved requirement whose change isn't marked. Reading the mark on the Verification line satisfies both. The build's tests cover it (`test_move_takes_a_changed_requirements_words`, `test_a_rewrite_the_spec_cannot_place_stops`'s moved case). Code and security review raised nothing against it.

**What the person should see at the landing**
- SHOWN: `autopilot.py` is on `[review] sensitive`, so this change gets the deep review. The change only adds a refusal there (`AUTOPILOT_REWRITES`, and `rewrite` among `build_step()`'s held steps). Autopilot gains no way to change or drop a requirement.
- SHOWN: The spec rejects a `.sdlc/deprecations.toml` entry for the retired skill, though `intent.md` mentions one. The spec's reason is that the file holds only shims. Docs finding F2 raised this, and it is minor. The release note is the pointer for a host that still reaches for the skill.
- SHOWN: The builder changed tests the spec didn't list. `--for spec` tests in `test_factory_loop.py` and `test_factory_decisions.py` were removed or narrowed. In `test_surface.py`, `write-spec` now reads as `runs outside a change's sessions`. `fable_refusals()` lost its `purpose` parameter, and `cmd_seed_start()` lost an unreachable refusal.

**PERSON**
- PERSON: Settle `impact: major` at ship, since a skill is removed (spec, Verification). The person does this.
- PERSON: Optionally, in a host with the factory installed, check that the session's skill list no longer offers `/sdlc-factory:spec`. On a build whose builder raises a contradiction, check that answering `change R<n> to: …` leaves `spec.md` showing the new words marked `(changed by D<n>)`.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py`: `rewrite_spec()`, `cmd_rewrite()` and the `decided` refusal.
- Then look at `plugins/factory/scripts/run_state.py`: `_rewrites()` and `_amends()`.
- Then look at `plugins/factory/scripts/autopilot.py` and the removed `plugins/factory/skills/spec/`.
- The only published interface touched is the removal of the `/sdlc-factory:spec` skill. The spec's Verification and Boundaries name it as the person's `impact: major` call at ship.

- IMPACT: major — a skill, `/sdlc-factory:spec`, and `factory.py start --for spec` are removed, so a host that ran them must use `/sdlc-factory:build` instead.

`notes.md` holds no unticked items, so there are no UNDONE lines. The prompt names no irreversible paths, so there are no RECOVER lines.
