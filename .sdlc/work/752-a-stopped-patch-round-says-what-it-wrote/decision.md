DECISION: READY

**Why:** All five reviewers passed round 1. The code reviewer found nothing Critical or Required, and the gate record shows `GATE: PASS`. The builder's report says each of the first four Outcome items has a test that failed on the old code. A stopped round now writes a snapshot, and the landing reads it for done, stopped and set-aside rounds. The cost parser, comment order and docstring changes are in place. The one gap is `factory.cost_rows()`, which still parses `costs.jsonl` itself. It is recorded in `notes.md` and as D2, a `finding` line that is not a blocking decision.

**Open items:**
- None. The F1 to F4 findings are all nits and none blocks. F1 is recorded. F2 to F4 are `minor` and were weighed below the filing bar.

**Decisions to confirm:**
- CONFIRM: D1: The build puts a comment with no id last among comments of the same creation time, not last overall. That follows the intent's order of creation time first, with the id only breaking ties, and it moves the order less than "last overall" would. It is a small ordering choice inside one function, and the person's yes at the landing is enough to confirm it. I did not settle it because it is a policy-like default and the build follows it.

**What the person should see at the landing:**
- SHOWN: `run_records.parse_costs()` serves the board's and the factory's totals, but `factory.cost_rows()` still parses `runs/costs.jsonl` itself. That leaves the Outcome's "parsed in one place" only partly met (D2 and the `notes.md` item). The reason is that folding it in would drop rows with no `session` and change what `purpose_of()` counts.
- SHOWN: A stopped round that was recorded before this change has no snapshot. A file it wrote is now refused by name at landing, and the person can stage it by hand. That is what the intent's Outcome and Downstream sections say.
- SHOWN: The builder also moved `register_github._posted()`, a third copy of the comment ordering, onto the shared `_comment_order()`. The intent did not name it.

**For the person at ship:** Start with `plugins/factory/scripts/landing.py` (`_patch_wrote()` and `_patch_strays()`) and `plugins/factory/scripts/patch_round.py` (`_record_patch_end()`). No published interface changed. The tracker's behaviour is unchanged, and only the `issue()` docstring was edited.

- IMPACT: patch — A stopped round's snapshot closes a way for an untracked private file to be committed at landing. The other parts are internal refactors and a docstring.

- UNDONE: `factory.cost_rows()` still reads `runs/costs.jsonl` itself, as text, keeping every dict row, one with no string `session` included, for `purpose_of()`. Folding it into `run_records.parse_costs()` would drop such rows and change what `purpose_of()` counts, so it is left for a change that settles whether a row with no session should count there. → seed: Fold `factory.cost_rows()` into `run_records.parse_costs()`, settling whether a cost row with no session counts in `purpose_of()`
