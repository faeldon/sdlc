VERDICT: PASS

No doc says something false after this diff. The diff makes a record append refuse a symlink and removes two duplicate regex bindings.

- I grepped the four named docs and `plugins/factory/README.md` for `symlink`, `SINCE_RE` and `FENCE_RE`. None mentions them, so no doc line is stale.
- The new rule is in the `_record_write` docstring. A new reader doesn't need it in a context doc.
- The `SINCE_RE` comment in `factory.py` now points to the surviving binding.

## Notes
- NIT: plugins/factory/scripts/factory.py:2158: the comment says "`factory_records.py` copies the first and the last, pinned", but `SINCE_RE` was the first of those three and is no longer defined at that spot. The wording may now read as if `SINCE_RE` is among the copies. It is a small clarity point. {docs S low}
- Done well: the removed binding leaves a pointer comment, and the `_record_write` docstring says what is refused and why.
- I read the intent, the diff, and a grep of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README. I read `AGENTS.md` in full from the prompt context. I did not read `spec.md` or `plan.md`, because this is a Tier 1 change with only an `intent.md`.
