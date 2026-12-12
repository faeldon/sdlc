VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1693: the edited line was left unwrapped, much longer than its neighbours {docs S low}

The nit still holds, though the line has moved to 1691. It is 121 characters, while the lines around it are about 89–98. The builder reported rewrapping the paragraph, but this line was missed.

**Kept changes:** both were done.
- **Code:** the `_plugin_version()`, `_cost()` and `_cost_text()` docstrings, the report's heading and its column now say "at close". The test strings match.
- **Docs:** the `docs/REFERENCE.md` sentence uses the requested wording, and the "only partly ran on" promise is gone.

**Round 1 test nit:** also done. Tier 1 now has `1.10.0`, `mixed` and `unrecorded` together, and the tests check their order in both the JSON and the report table.

**Done well:** the rework changed only wording and test data, so what gets computed is the same as before. The new test data exercises the ordering rule that had no test.

**Checks:**
- I read the intent, the decisions, the round 2 build report, the round 2 gate record (PASS, `Scope: round`), my round 1 review and the diff.
- I searched the docs, skills and scripts for other descriptions of `per_version` and found none that disagree.
- I ran `uv run --group dev pytest -q -n 2 tests/test_retro.py -k "plugin_version or cost_per_change or prints_each_changes_cost"`: 3 passed.
