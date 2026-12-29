VERDICT: PASS

No doc is false after this diff. The rework only touched tests. The kept change is now done: `test_open_seed_writes_the_approved_intent` counts the `new` call it launches as `sdlc.py`'s child. The new test `test_the_seed_and_spike_boundary_tests_fail_unmarked` shows both tests failing with their mark removed. I didn't run it.

## Notes
- NIT: docs/CONTRIBUTING.md:134: the guard paragraph could say that an `sh -c` command naming either script is refused too {docs S low}. The code docstring on `_script_argv` already says this, so it is optional.
- Well done: the docs state the in-process boundary rule once, and the new tests pin the behaviour without adding any doc text.
- Read: AGENTS.md, `docs/CONTRIBUTING.md` (the in-process paragraph), `intent.md`, and the diffs of `tests/test_land.py`, `tests/test_factory_seed.py` and `tests/in_process.py` (by grep). I did not re-read README.md or `docs/REFERENCE.md`, since the diff touches nothing they cover.
- Not a CHANGE: the intent's Outcome says the guard refusal is what makes both tests fail unmarked. For the seed test, the failure now comes from its own count of the `new` call, not from the guard. The intent is a work artifact, not a doc the prompt lists, so I raise no CHANGE for it.
