DECISION: READY

**Why:** All 13 requirements are built. Each has a test, or a `checks.md` section, that the builder showed fails without it. The one round came back all `VERDICT: PASS`, and the gate is green. `decisions.md` holds no open lines, and `notes.md` doesn't exist.

**Open items**
- None. The five findings are all nits with disposition `minor`. They are the redundant `continue` in `cmd_upgrade`, the `STEP` constants check, one test assertion that only tests the fixture, one overlong line in REFERENCE.md and the PROCESS.md diagram wording.

**Decisions to confirm**
- None.

**What the person should see at the landing**
- SHOWN: `scripts/closing.py` is on `[review] sensitive`, and the panel ran in full and passed — the `_spec_trailer()` edit is the only code there.
- SHOWN: `status --json` has no artifact list, so R9's `--json` part has nothing to hide. The status test pins `analyze()`'s record instead, which is what the status line and every reader use.
- SHOWN: `OLD_NAMES` in `test_modules.py` still lists `factory_first_build` and `factory_upgraded_build`. These are names an earlier change retired, and the R7 grep covers `scripts` and `plugins` only.
- SHOWN: `.sdlc/setup.json` was re-recorded because `guide/process.md` changed. Drift reports nothing breaking.

**PERSON** (the builder named both)
- PERSON: Run one real factory Tier 2 build with `/sdlc-factory:build` and land it with `/sdlc-factory:land` (paid; the maintainer). Check three things: the run never stops on the plan, `status` and the board show no `plan~`, and the `Close` commit carries `Sdlc-Spec: … plan=0` or `plan=1`.
- PERSON: Run `sdlc.py run-cases` for the factory's build skill, if its cases touch the plan's wording (paid; the maintainer).

Neither step stands in for a test the repo could run. The rule, `status`, the board, the factory landing and the trailer all have offline tests.

**For the person at ship**
- Look first at `scripts/run_records.py` (`built_by()`, `plan_owed()`, the `owes_plan_by` key in `STAGE_LIFECYCLE`) and its two callers, `artifact_gaps()` and `vet`.
- Then look at `scripts/closing.py` (`_spec_trailer()`).
- No published interface is newly touched, other than the additive `plan=` key on `Sdlc-Spec`. The spec's *Contracts touched* names it, and the intent and spec approve it.

- IMPACT: minor — a factory-built Tier 2 no longer owes `plan.md`, and `Sdlc-Spec` gains an optional `plan=` key. A hand-built Tier 2 owes its plan exactly as before. Old trailers without the key read as unrecorded.
