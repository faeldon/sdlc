
**Resolved:**
- **Is this repo the only one that can hit it?** Yes. `_own_script()` hands off only when
  `_own_repo(main_root(root))` is true. That requires the main checkout to hold
  `.claude-plugin/plugin.json` named `sdlc` and `scripts/sdlc.py` (`scripts/sdlc.py:6000`), and
  `tests/test_archive.py::test_a_host_never_runs_a_changes_own_script` pins it. Hosts can't hit
  this.
- **Run the change's own `landing.py`, or have `ship` tell the landing its arguments?** Neither.
  The landing's `ship` and `preflight` calls are pinned to the factory's own version with the
  existing `SDLC_OWN_SCRIPT` marker, so both halves come from one tree. This is the promise
  `sdlc_path()`'s docstring already makes. Both offered options are under Alternatives rejected,
  with reasons.

**Left for you:**
- **The trade-off.** With this design, a change that edits `ship` is landed by main's `ship`. Its
  new `ship` behaviour first applies to the landings after it, and its own landing doesn't
  exercise it; only a ship by hand does. If you want a change's own `ship` to run at its own
  landing, only the rejected "run the change's own `landing.py`" option does that, at the cost of
  running unlanded code where the factory commits.
- **Similar handoffs outside the landing.** `fresh`'s `base`/`resolve`, `cases`'s `run-cases` and
  `sync` still hand off to the change's own script, and the factory parses their JSON. They could
  disagree the same way. They're out of this intent's scope and taken in as nothing. Tell me if
  you want a seed filed for them.
