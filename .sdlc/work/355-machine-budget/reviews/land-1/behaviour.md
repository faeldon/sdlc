VERDICT: PASS

The rebased change does what the spec describes on the paths I ran, and nothing needs rework.

- **Scratch repo, pool of 8 slots:**
  - With two `check` runs at once, the second printed `waiting for 6 gate slots (6 of 8 in use)` and its place in line, then ran.
  - `status` listed it under `Gate queue` as `gate (6)`.
  - Each check was told `SDLC_CPUS=7`, which is the spec's share of 10 cores × 6 / 8.
  - A check run with `SDLC_MACHINE_HELD=1` ran, and the check command didn't see that variable.
- **Tests:** the three files the spec's Verification names (`test_gate_queue.py`, `test_hand_gate.py`, `test_machine.py`) passed, 236 tests.
- **Config:** `factory.py config` shows 10 slots, `gate_jobs` 1 and a gate weight of 7. It warns that `gate_jobs` is deprecated, which is expected while the base branch still sets it.
- **After the rebase:** the next release reads as 1.15.0 and no shim is due, so `gate-jobs` (`remove_in = "1.16.0"`) is still right. `vet --strict` reports 0 problems.

## Notes

- **`checks.md`, *The docs name the machine budget*:** I didn't run it, and I expect exit 0. The diff adds `[machine] slots` to both the factory README and `docs/REFERENCE.md`, and removes the `gate_jobs = 1` line from `.sdlc/factory.toml`.
- **Suite:** the result for this round is the gate record `build/land-1.gate.md`, which passed on the full `./check.sh`.
- **Scratch repo:** the `Setup` and `Problems` lines in its `status` output come from my minimal fixture, not from the change.
- **Not run:**
  - No real agent session, since it is a paid model call.
  - Neither the hand gate nor the board end to end; the tests cover them.
  - The load check with parallel builds and a landing, which the spec leaves to a person.

## Evidence

$ uv run --quiet --script plugins/factory/scripts/factory.py config
$ uv run --quiet --script scripts/sdlc.py unreleased
$ uv run --quiet --script scripts/sdlc.py vet --strict
$ uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
$ sh <tmp>/tmp.GrdVrY5LlV/e2e.sh "$PWD" <tmp>/tmp.GrdVrY5LlV/run2
