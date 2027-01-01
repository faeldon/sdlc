VERDICT: PASS

## Notes
- The diff adds `plugins/factory/scripts/round_edits.py`. It is listed in CONTRIBUTING.md's *Layout* table and in the factory README's *Mechanism*, and `[review] sensitive` in `.sdlc/config.toml` names it. All three say it is loaded and bound like `landing.py` and only reads.
- I grepped the four named docs and the factory README for `round_owners`, `_patch_strays`, `_patch_wrote`, `_round_diffs` and `_shared_paths`, the functions the diff removes or moves. None of them names any of the five, so no line went stale.
- The `AGENTS.md` architecture map still holds. It points to CONTRIBUTING's *Layout* and the factory README's *Mechanism* for the module list.
- NIT: plugins/factory/README.md:2415: the new sentence is long and breaks `[review] sensitive` across a line. It reads fine and would be easier to scan if it were split in two. {docs S low}
- Done well: the module has one row in each doc that lists modules, with no text repeated between them. The README points to the module's docstring for the rules.
- Read: AGENTS.md, CONTRIBUTING.md (Layout table), the README's *Mechanism* section, the diff of docs and config, and `intent.md`. I did not read REFERENCE.md in depth. The change touches only factory internals, and I grepped docs for the removed names and found none.
