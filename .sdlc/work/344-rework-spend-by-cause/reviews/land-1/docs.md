VERDICT: PASS

## Notes

- No nits. None of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` says anything this diff makes false.
- **The rebase resolution is sound.** The merged *Retrospectives* `cost` paragraph in `docs/REFERENCE.md` keeps both the plugin-version split and `waste.rework_causes`. It has no leftover conflict markers, and it matches `scripts/factory_records.py` and `scripts/retro.py` on:
  - the sharing rules and missing reasons
  - `n` and coverage
  - rounding
  - the order in the *Cost* section (tier table, version table, waste share, `Rework by cause:`)
  - the new *Coverage* line
- **No further doc addition is needed.** The new field and the new report line are described in `docs/REFERENCE.md` and the module docstring. The `AGENTS.md` statements that `factory_records.py` is pure and copies `factory.py`'s parsing still hold.
- **What I read:** `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `build/land-1.md`, and `git diff df058679...HEAD` without `.sdlc/work` and `tests` (I didn't review the test changes). I read the four named docs through the project context for `AGENTS.md`, searches of the other three, and the relevant sections of `docs/REFERENCE.md`. I also checked `git status` and grepped `scripts/retro.py` for the coverage helpers. I didn't run the gate or any tests.
