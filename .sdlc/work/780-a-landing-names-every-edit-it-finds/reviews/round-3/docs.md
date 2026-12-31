VERDICT: PASS

The rework changed `landing.py` and `tests/test_land_base.py`, which aren't docs. No doc went false because of it.

## Notes
- NIT: plugins/factory/README.md:~114 (the line starting "with close's two ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes"): the new `fixes_unknown` sentence leaves this line far past the usual wrap width, because it was added without rewrapping. {docs S low}
- Done well: the README paragraph on edits no patch round made says to remove the edit, after which the same yes lands the change, or to make it through a patch round. This matches the diff. The `patch-round.md`, `land/SKILL.md` and `pr.md` additions each say who reports `unmade` or `fixes_unknown`, and when.
- The README says an edit that "none of its done rounds made" is named and refused. That covers a deletion made after a round ended, which is the code fix the arbiter kept. No doc edit is needed for it.
- The `resolve` task's prompt file and fixtures are removed. The only remaining references are a "doesn't exist" test and this change's own work folder.
- I read AGENTS.md, the diffs of `plugins/factory/README.md` and `plugins/factory/skills/**`, and a grep for leftover `resolve.md` references. I did not re-read the code or tests.
