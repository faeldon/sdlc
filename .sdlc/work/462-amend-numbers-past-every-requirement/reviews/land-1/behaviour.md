VERDICT: PASS

The change does what the intent says. `amend_spec()` now numbers the added requirement one past the highest `R<n>` id on any line of `## Requirements`. That holds for `**R<n>**`, `R<n>:`, `R<n>)` and `- R<n> (…)` as well as `R<n>.`. The added line keeps the form `R<k>. <words> (added by D<n>)`. It still goes after the last item's block, and a spec of `R<n>.` items alone is amended as before.

## Notes
- The spec names no end-to-end path, since this is a Tier 1 change. The closest path its own tests exercise is `factory.amend_spec()`, so I ran the amend tests: all 18 pass, including the new `test_amend_numbers_past_every_requirement` cases. Those cases cover the bold, colon, parenthesised, all-shapes and highest-not-last shapes, plus the unchanged `R<n>.`-only output.
- The gate record `build/land-1.gate.md` reads PASS, so I did not run the full suite.
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The first run of my command was refused for memory (exit 75) and ran on the retry. My first pytest call ran from the wrong directory and collected no tests, so I reran it from the worktree root.

## Evidence

```
$ uv run --group dev pytest tests/test_factory_loop.py -k amend -q -n 1
```
