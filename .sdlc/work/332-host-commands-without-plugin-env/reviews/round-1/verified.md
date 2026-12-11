- KEPT: test: C1: tests/test_hand_gate.py: no test fails if either gate works out `Python:` from `os.environ` instead of the environment the check is given
- KEPT: test: C2: tests/test_hand_gate.py: R9's `python3` fallback in `python_found()` has no test in either copy

## Notes

- **C1:** the code is correct today: `factory.py` passes `child_env()` and `sdlc.py` passes `host_env()` to `python_found()`. The gap is in the test. `test_the_record_names_the_python_the_check_finds` puts `fakebin` first on the whole `PATH`, so `os.environ` and the stripped environment find the same file. The line-for-line record test only compares the two gates with each other. The R8 end-to-end test goes through `accept`, which records no `Python:` line.
  - This matters because under `uv run --script`, reading `os.environ` would name the plugin's own `python`, which is the case R9's "environment given to the check" rules out.
- **C2:** the only direct tests of `python_found()` use an empty folder and an empty environment, and the record test supplies a `python`. Nothing reaches the `python3` branch. The copy pin only checks that the two functions match, so removing the fallback from both would pass it.
- **What I ran:** the two named tests below, in the foreground, and both passed. `git status` afterwards showed the same files as the change's diff.
  - `PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_the_record_names_the_python_the_check_finds tests/test_hand_gate.py::test_a_path_with_no_python_says_so`
- **Not run:** I didn't mutate the code to show either gap, since I write nothing. Both rest on reading the tests and the code.
- **Gate:** `build/round-1.gate.md` is a PASS with `Scope: round`. I didn't run the gate.
