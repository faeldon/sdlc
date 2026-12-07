
Resolved:
- **The module's name.** `parking.py`, bound as `parking`. `park` would shadow the local `park` variables in `factory.py` and `run_state.py`, and `factory_records.py` has a `park()`.
- **Which names move.** The intent's list, plus `busy_of`, `busy_line` and `_gate_busy` (the busy answer and the park's writer), plus `_until`, `_pause` and `_waits`, which `test_the_line_between_script_and_module_holds` moves. `read_park`, `park_text` and `capped_park` move together, because the same rule moves `park_text`.
- **`cli_park` and `cli_ready`, which the intent lists as moving, stay in `factory.py`.** `@command` can't run in a module while it loads, and the retrospective's `surface` reads command names from `factory.py`'s text.
- **`PARK_MINUTES`, `PARKED` and the other constants stay in `factory.py`.** Moving them would quietly shrink `test_every_shared_name_is_the_factorys`. A new test guards that.
- **The helper's shape.** `child_env(jobs=None)` replaces both `share_env()` and `agent_env()`. Setup, serve and shoot get no `jobs`, so REFERENCE.md's `SDLC_CPUS` promise and their behaviour are unchanged.
- **Git calls, `sdlc.py` and the loops' own children stay outside the helper.** The new AST test lists them by kind and fails on any other call without `child_env()`.

Left for you:
- **Should `parking.py` join `[review] sensitive`, as `landing.py` and `autopilot.py` have?**
  - Yes: a change to parking gets the deep review, but it's a config change outside this intent.
  - No (the draft's choice): only a change to `landing.py`, `autopilot.py` or the other listed paths gets it.
- **Should the git calls later get `child_env()` too, so git hooks don't rely on `take_markers()` alone?** That would touch about forty call sites. If you want it, it's a seed of its own.
