- KEPT: behaviour: C1: tests/test_land.py:415: The Outcome claims both tests fail unmarked, but only the spike test does. I ran `test_open_seed_writes_the_approved_intent` with its `real_processes` mark removed, and it passed. Either extend the guard to whatever that test launches, or restate the Outcome and Approach to claim only the spike test. Add a test for whichever you pick.

## Notes
- I ran that one test in the foreground, with the mark removed by a throwaway pytest plugin in `/tmp`. It passed in 0.53s, so the Outcome's claim is false for this test as the code stands.
- I did not find what the test launches. It may use no `sh -c` child, or a launch the guard can't see. Reading what `cmd_open_seed` starts would settle which fix applies.
- I did not run the spike test or the new refusal test. I read the diff for the `sdlc.py`, `test_host_cases.py` and `test_factory_tune.py` changes and saw no defect there. Only C1 was put to me.
