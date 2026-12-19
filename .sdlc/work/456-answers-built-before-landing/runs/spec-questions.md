
Resolved from the code:
- **Is the new round a task of `/sdlc-factory:build NNN` or a skill of its own?** A mode of `/sdlc-factory:build NNN`. The build skill already owns the builder's question at `stage: test`: `start --for build` there gives `restart`, and the skill writes the person's `(person, restart)` words. A new skill would mean a second WAIT and a duplicate set of agent and gate rules.
- **How does a run from before the `- BUILT: D<n>` rule read?** Its loop-time answers read built, by the vouched directed record that `agent` writes (`record_directed()`, 273) when a builder was sent the answer. Answers given at `/sdlc-factory:decide` at `stage: test` read unbuilt, because `decided_after_decision()` means no builder was ever sent them. So no cut-off or marker is needed, and nothing reads as all-unbuilt (R2).
- **Does the round's gate replace the train's tip gate?** No, it stands beside it. `.sdlc/config.toml` says `round_check` is narrower and "the landing still runs `check`, so nothing lands less checked"; `SDLC.md` says the tip gate runs `./check.sh` in full.
- **What becomes of a change carrying a carried fix or a kept offer when this lands?** It is offered a patch round, and stays an `unbuilt` signal until a done patch names it. A train state holding an unmade fix stops and carries it (R21).

Left for the person:
- **The diff size that calls for a review in a patch round.** I made it a base-branch key, `.sdlc/factory.toml` `[patch] review_lines`, defaulting to 200 changed lines, with 0 meaning always. A smaller default reviews more patches and costs more sessions. A larger one leaves more patches to the `unreviewed` signal at the landing, where the person sees the paths. Fixing the number instead would save a key, but a host with a high-risk codebase couldn't lower it.
- **An ESCALATE in the patch case can no longer be restarted from the build skill.** "In the patch case" means its answers are in, only unbuilt answers remain, and there is no Reconsider section. Adding a `a new run instead` answer to the question would keep the restart, but it is a third yes form in the WAIT. I left it out to keep to the intent's scope.
- **Autopilot weighs an `unbuilt` signal (weight 3) rather than holding the change.** As written, a change with unbuilt answers could still land within autopilot's risk budget. Adding `unbuilt` to `hold_causes()` would mean autopilot never lands one. The intent says the risk budget weighs it, so I followed that.

Nits:
- **Taken: 2026-12-19-3 (`CLOSE_HIDDEN` lacks `Cc`).** Cost S, and the design edits `landing.py` (R25).
- **Taken: 2026-12-19-4 (the Fable round recorded as `newest_round() + 1`, looked up by `run_first()`).** Cost S, and the design edits `_start_out()` in `factory.py` (R26).
- **Left:** none.
