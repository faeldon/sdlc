VERDICT: PASS

- FINDING: `tests/test_static_gate.py::test_the_set_passes_within_its_budget` failed once when I ran it beside `test_round_gate.py` under `-n 2` on a busy machine. It passed on its own, in 2.59 s for the whole file. A wall-clock budget under 5 s can go red from load alone, so it may flake on a shared machine or CI. Nothing needs changing now. If it flakes later, loosen the budget or measure the set's own time.

## Notes

`checks.md` doesn't exist for this change, so there are no acceptance checks to read.

- **Spec path.** The change has no spec, and its intent is Tier 1. I ran the closest path, the `--static` step `check.sh` runs first.
- **Not run.** I didn't run `check.sh --remote` with a planted red: that needs the remote, and it would write a gate record. I read the script instead (see Evidence).

## Evidence

- **Gate record.** `build/land-1.gate.md` is PASS: `./check.sh --remote` on `land_remote`, exit 0. I didn't rerun the gate.
- **`pytest -q -p no:cacheprovider --static`, as `check.sh` runs it.** It printed `8 passed, 724 deselected in 1.80s` and exited 0. That is under the 5 s budget, and the 8 matches the number of ids in `static_gate.STATIC`.
- **`--static --rest`.** It printed `ERROR: --static picks its own tests: never with --round, --rest or --failed` and ran no tests. That matches the intent's constraint that `--static` is refused beside the other selectors.
- **`test_static_gate.py` alone.** All 9 tests passed in 2.59 s. These cover collecting exactly the set, the planted-fixture test refused with exit 4, and the usage errors.
- **`check.sh` diff.**
  - Ruff and the format check now run first, before the static step. Under `--remote`, `local_tests` still runs them.
  - The static step runs before the remote branch and before the full pytest.
  - Under `--remote`, a red static step prints a line saying the remote wasn't started and exits 75, with no `Remote:` line, so the factory falls back to the local command, which hits the same static red in about 2 s.
  - The `--rest` and `--failed`-with-ids early exits come before the static step, so they run only what they ran before.
