All rework made. Nits remain.

VERDICT: PASS

## Notes
- NIT: plugins/factory/scripts/factory.py:9173: `_shown_setup()` re-reads and re-parses `shown`, which `_shown_refusals()` has already parsed. One shared reader would do. {refactor S low}
- NIT: plugins/factory/scripts/factory.py:8625: `ENTRY_TITLE_RE` sits between functions, away from the other module-level regexes. {style S low}
- Done well: `main()` now leaves `root` alone for a list `id`, and a new test runs `seed` through the CLI as a subprocess. Both docs edits (README line 835 and REFERENCE line 656) are in.
- Not run: no tests. I read the diff only. The gate's record covers the suite.
