VERDICT: PASS

The tests cover every outcome in the intent, and they would fail without the change.

- **Risk keys come from one place.** `risk_defaults()` in `autopilot.py` now feeds both `autopilot_config()` and `tuning._settings()`. `_expected_keys()` in `test_tune_lists_every_key_once` reads `risk_defaults()` too. So that test fails if tune lists a signal kind or factor twice, or leaves one out.
- **Every signal kind and factor is listed.** `test_tune_lists_every_risk_weight_autopilot_reads` builds its expected set from `landing.SIGNAL_KINDS` and `RISK_FACTORS`, which the old `RISK_WEIGHTS`-only listing would fail. It also:
  - checks each name appears once;
  - checks no `RETIRED_RISK` key is listed;
  - checks each default equals what `autopilot_config()` resolves from an empty config.
- **Set values show up.** The same test sets `deploy = 4` and `stacked = 2.5`. It asserts `deploy` has value 4, the `RISK_OTHER` default and `set` true, and that `stacked` has value 2.5. This is the case the intent describes, a host setting a key that tune never showed.
- **Guards.** Every listed risk key has `guards_review` true.
- **Gate.** The round gate record (`build/round-1.gate.md`) shows attempts 1 and 2 passing. I ran `tests/test_factory_tune.py` by name and it passed: 19 passed.

## Notes
- NIT: tests/test_factory_tune.py:187: the last asserted dict repeats `risk_defaults()`'s own construction. That makes it partly circular, though the `autopilot_config()` comparison above it is independent. {tests S low}
- No `checks.md`, and none is needed.
