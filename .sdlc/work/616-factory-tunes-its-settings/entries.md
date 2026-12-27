# 616-factory-tunes-its-settings — entries

## [2026-12-27-16] [idea] tune lists autopilot's signal-kind and pushed/stacked risk weights

Left undone by 616-factory-tunes-its-settings, carried forward when it landed: `tune` lists `autopilot.risk_weights.<k>` for `RISK_WEIGHTS`' keys alone, as R2 says, but `autopilot_config()` also takes a weight for every landing signal kind (`RISK_OTHER` by default) and for the `pushed` and `stacked` factors (`RISK_FACTORS`). A host setting one of those sees no key for it in `tune`. Listing them would need R2 widened.
See .sdlc/work/616-factory-tunes-its-settings/notes.md in its commit.
Raised 2026-12-27.
