VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1668: it says `accept_stops` is the attempts a person ran, and that the train loop's and autopilot's aren't counted. That holds only for records written with the new `By:` lines. A loop's attempt recorded before this change has no `By:` line, so `landing_accepts()` still counts it, and a retrospective reading older landings still overcounts. Add after the `By: autopilot` clause (line 1672): "a loop's attempt recorded before its `By:` line existed can't be told from a person's, and is counted".

## Notes

- NIT: docs/REFERENCE.md:1672: the edited line runs well past the wrap width of the lines around it; rewrap it, along with the edit above {docs S low}

Done well: the `accept_stops` passage now names all three unasked kinds with their literal `By:` lines, and says where a person's counted run comes from (Step 3, or behind a train's `accept` stop). This matches `_accept_by()` and `landing_accepts()` in the diff.

The new refusal on a rerun after a refused commit makes no doc line I found false. `plugins/factory/skills/land/SKILL.md` already says to run `accept` when a commit's `before` names it.

Read: `intent.md`, `plan.md` (Tier 1, so there is no spec, and there is no `decisions.md`), `git status` and `git diff`. I searched `AGENTS.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`, `docs/RETRO-SCORECARD.md`, `plugins/factory/README.md` and the factory skills for the accept record, accept stops and reruns after a refused commit, and read the matching passages. The search of the named docs also covered `README.md` and `docs/CONTRIBUTING.md`, which had no matches for the accept terms. I did not read those docs end to end.
