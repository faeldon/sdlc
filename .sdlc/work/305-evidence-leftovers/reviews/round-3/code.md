VERDICT: PASS

## Notes

- **Kept change is done.** `_through_links()` now keeps a matched path's trailing `/`, both in `plugins/factory/scripts/factory.py` and in its copy in `scripts/factory_records.py`. A linked `ls …/*.py` is now recorded the same way as the direct path.
- **Round 2 nit is resolved.** This was the same dropped trailing `/`, so I'm not raising it again.
- **Done well:** the test compares the linked form with the direct form for a glob, a trailing slash and a bare root, and checks both copies. It would fail without the fix.
- **Gate:** the round 3 record is `GATE: PASS` (`./check.sh`, exit 0).
- **Tests I ran:** `tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked` and `::test_the_placeholders_are_the_factorys`. Both passed.
