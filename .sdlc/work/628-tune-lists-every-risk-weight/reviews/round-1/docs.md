VERDICT: PASS

No doc is false after this diff, and the diff adds nothing a reader needs that isn't already said.

## Notes
- NIT: plugins/factory/README.md:1669: the added comment line "and `tune` lists every kind it weighs" is wording only. It sits in a sample config block, where a note on `tune` is arguably unneeded. {docs S low}
- Done well: the one-source `risk_defaults()` has a docstring that says why it exists. The README's one risk-weights line (1669) was updated to match. The `tuning.py` module docstring now describes the widened list.
- Read: the intent, the full diff, and `git grep` for `RISK_WEIGHTS` and `risk_weights` across the docs. AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md name neither `risk_defaults` nor the risk-weight keys, so none of them is touched. The only other README hit, `plugins/factory/README.md:1867`, names no keys, so it still holds. I ran no commands beyond reads and greps.
