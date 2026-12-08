VERDICT: PASS

## Notes

The docs still hold after this diff. `AGENTS.md` names the three new modules among those loaded by path and bound to `sdlc.py`. Its two mentions of functions that moved (`upstream_tracker()` and `check_update()`) now name the module instead. `docs/CONTRIBUTING.md`'s Layout table has a row for each module.

The other function and constant names the docs still use (`cmd_update()`, `update_nudge()`, `upstream_send()`, `base_ci()`, `CI_CACHE`, `CI_EVERY`, `UPDATE_CACHE`, `UPSTREAM_INPUT`, `UPSTREAM_RECORD`) still exist, and none of those lines says they are in `sdlc.py`. `plugin_installs()`, `in_place()` and `setup_nudge()` stay in `sdlc.py`. My searches of `README.md` and `docs/REFERENCE.md` found nothing the move makes false.

- NIT: docs/CONTRIBUTING.md:257: `base_ci()` is named with no file; adding `scripts/ci_reading.py` would help someone writing a tracker find it {docs S low}

**Done well:** each new module's docstring states its rules, how it is bound and where the line with `sdlc.py` falls. The doc edits point to those docstrings rather than repeating them.

**Read:**
- The change's `intent.md`, `spec.md`, `plan.md` and `notes.md`.
- The diffs of `AGENTS.md` and `docs/CONTRIBUTING.md`, the added lines of `scripts/sdlc.py`, and the three new modules.
- `AGENTS.md` in full, and `docs/CONTRIBUTING.md`'s "When a change lands" section.
- `README.md`, `docs/REFERENCE.md` and the rest of `docs/CONTRIBUTING.md` by searching for the moved names and related terms, not line by line.
- `git status`, `git diff --stat` and those searches. I did not run the gate or any tests.
