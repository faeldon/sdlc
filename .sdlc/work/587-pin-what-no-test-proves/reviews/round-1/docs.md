VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1293: "writes nothing twice" overstates things, because decisions.md D2 says a stopped write is sent again while GitHub's listing lags. The wording could say "once GitHub's listing has caught up", or it could stay as is, since the docstring now says it. {docs S low}
- The `register_github.py` module docstring was updated in the same diff. It now says a `done` call is skipped and a `sending` one is sent again unless `plan()`'s fresh read shows it landed. That matches the removal of the `landed` parameter from `once()`.
- No doc names `once()` or its old three-argument signature. Nothing in AGENTS.md, README.md or CONTRIBUTING.md is made false by the diff.
- I read the diff, `intent.md`, `decisions.md`, REFERENCE.md's register section and a grep of the docs for `sending`. I did not read the test diffs closely, since they change no docs.
