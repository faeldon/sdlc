VERDICT: CHANGES

- CHANGE: [context] AGENTS.md:~226 (the factory paragraph, "it runs `sdlc.py`'s own `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing"): the seed path now also runs `sdlc.py`'s own `new` and `sync`, through `seed` and `open-seed`. The paragraph says only `fresh`, `upgrade`, the landing and autopilot do. `plugins/factory/README.md` was updated to say so, but this sentence was not. Add "and the seed path (`config`, `status --json`, `new`, `sync`)" to that list.
- CHANGE: [context] docs/FEATURES.md:95 (`/sdlc-factory:build`): it says build "adds a change to the supervisor" and still describes only a change number. The diff makes build take a register id as well. It then drafts the intent privately, runs the spec-writer for a Tier 2, and asks one question. Add a clause saying it also accepts a seed id and opens the change only after the yes. `tests/test_feature_map.py` only checks names, so it won't catch this.

## Notes
- NIT: plugins/factory/README.md:~797: the sentence about `sdlc.py` now runs far past the wrap width after the edit. docs {docs S low}
- NIT: README.md:180–194: the first-change table still describes the factory path as "/sdlc-factory:build" after intent. It could mention starting from a seed id. docs {docs S low}
- Done well: AGENTS.md's "Seven" count is correct, and both places that said "six" were updated. The factory README documents the `.sdlc/reports/seeds/<id>/` layout and what `open-seed` moves. `docs/PROCESS.md` lists the new `seed` and `open-seed` calls.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (by grep for the build and seed mentions only), docs/FEATURES.md, docs/PROCESS.md, the factory README diff, and intent.md. I did not read the full SKILL.md or factory.py diffs. The unchanged REFERENCE.md and CONTRIBUTING.md may mention build starting points, but my grep found nothing false.
