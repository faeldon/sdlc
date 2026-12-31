Both kept changes look done from the diff and the gate record, so I'm writing the review now.

VERDICT: PASS

I found no Critical or Required findings.

- **C1 (`landing.py:3867`):** Done. `round_owners()` has no floor now. A stopped round's edit is taken in only while it is still uncommitted, meaning it differs between `HEAD` (or `REBASE_HEAD`) and now. The amend plan reads the owners once, before any write (`_patch_plan()`). In the failure scenario, round 2's amend leaves `x.py` uncommitted, so the rerun reads round 3 as its owner again. An edit an earlier amend already committed is no longer taken in.
- **C6 (`patch_round.py:472`):** Done. `_unmade_named()` now gives `cmd_patch()` and `open_train_round()` `unmade_said` beside `unmade`, built from the same single reading. `patch-round.md` shows those lines, so a round's own edit that changed after it ended is never told to be removed. The side-file change makes the skills' cases owed, and the R4 requirement outranks the spec's "No skill changes" note.
- **Nit from round 1 (three `round_owners()` reads):** Fixed. `put_back_owners()` reads once and hands the reading to each reader.
- **Gate:** `build/round-2.gate.md` is PASS.

## Notes
- NIT: plugins/factory/scripts/landing.py:3988: `owners = owners or round_owners(...)` only works because the empty reading `{"owned": {}, …}` is a non-empty, truthy dict. `if owners is None` says what is meant and won't break if that shape ever changes. The same pattern is at :1323, :4005 and in `unmade_edits()`. {robustness S low}
- NIT: plugins/factory/scripts/landing.py:3883: the `round_owners()` docstring breaks a line at "between" and then wraps again, so it reads oddly. Rewrap that sentence. {style S low}
- Done well: the take-in rule is now stateless, read from the records and the uncommitted set. A rerun gets the same answer without any stored floor. The R4 test now covers the opening's words through `cmd_patch`.
- I ran no tests. I relied on the gate record and the builder's evidence.
