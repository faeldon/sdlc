DECISION: ESCALATE

**Why:** The build does what the intent describes for the build loop: all three round-1 reviews pass, the gate record is green, and the behaviour check saw both new ladder tests fail on `main`'s code. The one thing left is D1, whether this change should also cover the landing. That is a question of scope, so only you can decide it.

**Open items**
- No `CHANGE` is unresolved. The code reviewer's three nits are in `findings.md`: F1 is recorded, F2 and F3 are marked minor.

**Decisions to confirm**
- ESCALATED: D1: this decides the change's scope. The intent's Outcome speaks of any reviewer reply with no `VERDICT:` line, while its Problem and Approach describe only the build loop. The build left `landing.land_verdict()` stopping on such a reply, and adding it would touch `landing.py`.

**For the person at ship**
- Look first at `run_state.loop_state()`, where a reply now joins `mendable`, and at `unanswered()`, `verdict_unread()` and `verdict_told()` in `plugins/factory/scripts/factory.py`.
- F1 is worth a look: `WAYS_WHY["mend"]`, shown in the board's drawer, still says the reply lacked its evidence or held answers that disagree. That is wrong for a reply with no answer line.
- Three existing tests that expected `rerun` for these replies now expect `mend`, as `plan.md` explains. `test_a_stop_names_its_way` now uses a different example for `rerun`.

- IMPACT: patch — a factory run now mends a reply with no verdict or decision line instead of stopping on it, and nobody has to do anything differently.

- UNDONE: The landing (`landing.land_verdict()`) still mends only verdict lines that disagree: a landing reply with no `VERDICT:` line at all stops the landing (pinned by `tests/test_land.py::test_a_landing_verdict_that_disagrees_is_mended`'s last lines). 301's intent names the build loop; giving the landing the same ladder is `factory.verdict_unread()` in `land_verdict()` and `verdict_told()` in `land-mend`/`land-reask`, and that test's last lines. → seed: Mend a landing reply that holds no VERDICT line
