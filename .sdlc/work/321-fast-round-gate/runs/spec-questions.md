
Resolved:
- **Who computes the changed paths?** The factory passes them, as `SDLC_CHANGED` (newline-joined,
  from `_changed_paths()`) and `SDLC_FORK` (the merge base). There is then one definition of what a
  change touches, the same one the landing matches against (`_changed_paths()`'s docstring, 246).
  The fallback cases (a newline in a path, an oversize list, no fork) run the full check.
- **Which tests are always run, and where does the map live?** The map is the repo's own,
  `.sdlc/round-tests.py`, beside its other `.sdlc/*.py` tools. The plugin stays out of a host's
  test layout. `ALWAYS` holds the intent's four (`test_skills`, `test_nothing_local`,
  `test_defaults`, `test_modules`) plus `test_windows` and `test_suite_shape`, which also scan
  every script or test as text.
- **Does the hand gate run the fast check?** No, it runs the full one. Its green record clears the
  approver's `gate` reasons (`needs_of()`, `cmd_gate()`'s docstring in `scripts/sdlc.py`), and for
  a change built by hand it is the full proof short of ship's own gate.

Left for the person:
- **How fine the map is.** The design maps changed top-level names, closed over callers, because a
  map of whole files would select nearly the full suite on any `sdlc.py` or `factory.py` round.
  - Name level: likely reaches the 60-second target on typical rounds, but it is more code (about
    one `ast` pass and a fixed point), and it relies on the landing tip and the miss count to catch
    what it misses (dynamic dispatch, a test that reaches a function only through a CLI word).
  - Whole files only: simpler and safer, but it rarely beats the full check here.
- **Whether the miss figure, an upper bound, is good enough.** It counts gate ejections of changes
  whose rounds used the round check, so a fault that came from meeting another change in the train
  counts too. Telling the two apart would mean a second full run of the change alone at each
  ejection, which costs a gate per miss.
- **Whether `test_windows` and `test_suite_shape` belong in the always-run set.** They cost a few
  seconds and catch rule breaks that the name map wouldn't select. Leaving them out saves that time
  and moves those failures to the landing tip.
