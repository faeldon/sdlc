VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:~399: the added sentence leaves "With no history, too" on a line over the wrapped width. Rewrap the paragraph. {docs S low}
- Done well: the README states the exception in plain words and gives the reason. The `take_plan()` docstring cites 476 and keeps the 370 D1 note. The `factory_records.py` copy's docstring matches the behaviour and the code change.
- I read AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I grepped them for the nested-check and turn wording and found no claim the diff makes false. I also read the factory README's gate-admission paragraph (lines 385-400), the full diff of the four changed files, and `intent.md`.
- Unsure: I didn't check whether the change implements Outcome 2, which says a nested check's fit leaves out its own session's hold. The diff touches only `take_plan()`'s `strict` branch. The README at line 390 already says a nested check doesn't wait on cores, so the docs hold either way. The code reviewers can settle it.
