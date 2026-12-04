DECISION: READY

**Why:** All six requirements have code and a test that would fail without it. Every round-1 reviewer, including security and behaviour, returned PASS, and the gate record is green. The fix is minimal: `_sdlc(..., pinned=True)` sets `SDLC_OWN_SCRIPT=factory` for the landing's `ship` and `preflight` calls. Close's handoff and `sdlc.py` are untouched. It also closes a gap the security reviewer noted: a change could no longer answer its own landing's `preflight` and `ship`.

**Open items**
- No CHANGE items are open.
- Docs and code-style nits (docs, code and security reviewers): `plugins/factory/README.md` ~line 101 has a joined line that runs past the wrap width. Re-wrap it.
- Docs nit (security reviewer): `docs/CONTRIBUTING.md:68` could say that pinning also stops a change from easing its own landing's signals.

**Decisions to confirm**
- None. There is no `decisions.md` and no open default.

**For the person at ship**
- Look first at `plugins/factory/scripts/landing.py`: the three `pinned=True` calls (`_preflight()` and both `ship` calls in `cmd_land`) and the unpinned `close` call in `cmd_land_close`.
- Then look at `factory.py`: `OWN_SCRIPT_ENV`, `UNSET_FOR_SDLC` and `_sdlc`.
- `landing.py` is `[review] sensitive`, so this lands behind your gate, never `by=auto`. It also edits the running plugin's own code, so autopilot holds it.
- No published interface is touched that you haven't approved.
- The spec's own check is to watch the next real factory landing of a change that edits `ship` or `preflight`. It should reach `state: committed` with no hand ship.

- IMPACT: patch — factory landings of changes that alter `ship` or `preflight` now succeed instead of stopping for a hand ship. Nothing a release holder has to do changes.

**Undone items:** `notes.md` doesn't exist, so there is nothing to dispose of.
