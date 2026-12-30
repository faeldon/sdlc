VERDICT: PASS

No doc now says something false, and I found nothing a reader would need that the docs leave out.

- **`AGENTS.md`:** The diff moves the release and record landing code out of `closing.py` into `land_release.py` and `land_record.py`. Each statement about those modules now matches the code: the module list, the "apart so `[review] sensitive` can name them" sentence, and the `land_release._release_pr()` pointer in the Releasing paragraph. The push bullet is updated too, and the push functions it names (`_push_record`, `_propose_release`) are still defined in the two new modules.
- **`docs/CONTRIBUTING.md`:** It gains table rows for both new modules, and each row carries the `[review] sensitive` note that `closing.py`'s row has.
- **`README.md` and `docs/REFERENCE.md`:** Neither names the moved functions or `closing.py`, so neither needed an edit.

## Notes
- NIT: docs/CONTRIBUTING.md:570: the `closing.py` row says "close, the push and the main lock". It could say the release and record landings now live in the two rows below it. {docs S low}
- Done well: the new rows and the AGENTS.md edit keep the repo's wording and its pointer convention (`sdlc.closing.<name>`). `.sdlc/config.toml` lists both new modules as sensitive, so the docs and the config agree.
- I read AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I checked the diff of the doc and config files, and grepped the docs for names the diff moved. I read no other `CLAUDE.md` or `AGENTS.md` above the changed paths, and I didn't open `intent.md`.
