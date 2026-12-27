VERDICT: PASS

The kept docs change is done. `docs/CONTRIBUTING.md:108-110` now says `conftest.py` stands in `live_sessions()` (sweep's `claude agents --json`) with no sessions listed. It also says a test marked `real_sessions` runs the real reader.

## Notes
- NIT: plugins/factory/scripts/factory.py:12164: `change_session` returns `"none"` as a string or a dict, which forces callers to compare against a magic string (`session == "none"` in `disagreement`). It works, but it is easy to get wrong later. {refactor S low}
- Done well: the rework is one paragraph in the doc, and it matches the convention the code uses.
- I ran no tests or commands beyond reading the diff and the code.
