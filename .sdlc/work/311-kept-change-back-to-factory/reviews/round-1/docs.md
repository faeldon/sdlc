VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:197: the list of risk signals names "a fix made while landing" but not the new `kept` signal (changes the last landing review kept). The paragraph just above says such a landing "is never clear", so nothing is false, but adding it would keep the list complete. {docs S low}
- NIT: plugins/factory/README.md:187: `Fixed while landing (land-<n>): <the words>` is described only for a kept change's fix. `land-fix --commit` adds it for every landing fix that amends something, so the sentence belongs with the general `yes, with a change` fix text just above. {docs S low}
- NIT: plugins/factory/README.md:184: a kept change whose first landing approved itself (`by=auto`) still stops at `land --close` after its fix, and needs `/sdlc:close <NNN>` by hand. The paragraph could say so. This is the build's open D1, so the wording depends on how that is answered. {docs S low}

**Done well:** the factory README and the land skill both separate the two paths clearly: a first keep goes back to the builder, and a keep after a fix is shipped by hand. The skill sends the person to `/sdlc:ship` only where the script's reason says `ship it by hand`, which matches the wording in `land_verdict()` and `land_signals()`. The docstrings of `land_shown()`, `land_signals()`, `cmd_land_check()` and `cmd_land_fix()` were updated along with the code.

**Read:**
- **Change folder:** `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `notes.md` and the start of `build/round-1.gate.md` (PASS).
- **Diff:** `git status`, and `git diff -- plugins/`. I did not read the test diffs.
- **Docs:** `AGENTS.md` from the session context, and the relevant parts of `README.md`, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and `plugins/factory/README.md`, found by grep and then read around each match rather than end to end.

I found nothing in `AGENTS.md`, `README.md`, `docs/REFERENCE.md` or `docs/CONTRIBUTING.md` that this diff makes false.
