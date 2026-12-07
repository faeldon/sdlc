
**Resolved from the code**
- **Can a cause be added to `runs/mended` in a form its readers "still read"?** Not without changing all five readers (`factory.py` `mended()`/`reasked()`, `landing.py` `land_mended()`/`land_reasked()`, `factory_records.autonomy_counts()`), and an older core would undercount. Hence the separate `runs/mend-causes`, which leaves `runs/mended` as it is.
- **Where does the script know a stop's cause?** In the problems `loop_state()`/`land_verdict()` name, filtered by the mended reply's path, as `evidence_mend()` already does (`factory.py` ~6975, `run_state.py` 211–265, `landing.py` 3640–3686).
- **Are reasks counted as spurious stops today?** No. `autonomy_counts()` matches only `\S+ \d+` and `\S+ land-\d+`. The spec keeps it that way and records reasks' causes anyway.
- **Which tests pin the brief's `cat`?** `tests/test_factory_depth.py:295` asserts the old wording and is reversed (R9). `test_the_behaviour_brief_cites_only_what_ran_in_a_shell` and `test_skills.py`'s gate-record assertions still hold.
- **Nits:** none. Both seeds are `[idea]`s, so there is no `Nits taken in:` line.

**Left for the person**
- **The cause set.** The intent lists eight causes. The spec names thirteen: it separates `no-record` from `no-evidence`, `read-cited` from `never-run` (so the brief fix shows in the figures), `part-run` from `red-run`, and gives the approver's `uncarried-default` and `no-reason` their own names instead of `other`. Taking the intent's eight would mean a larger `other` and no way to see whether R9 worked.
- **A mend with more than one cause counts under each.** The alternative is a single primary cause, which needs a ranking someone chooses. The by-cause clause would then add up to the stop count but hide the second cause.
- **2026-11-22-42 also asks for questions split by stage and reason.** The intent's Outcome covers only the stops. If this change lands with the seed on its `idea:` line, does that retire the seed, or should the question split be filed as a seed of its own first?
