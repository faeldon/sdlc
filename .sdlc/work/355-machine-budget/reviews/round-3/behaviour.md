VERDICT: PASS

The round 3 rework fixes the kept change. A second gate that can't take a turn now waits on the slot without reading memory, and the end-to-end path behaves as the spec describes. I found nothing that needs another round.

**Scratch repo, `[machine] slots = 10`:**
- **One check:** it saw `SDLC_CPUS=7` and no `SDLC_MACHINE_HELD`.
- **Two overlapping checks:** the second printed `waiting for 7 gate slots (7 of 10 in use)` and its place in line. `status` listed it under `Gate queue` as `gate (7)`, and both checks exited 0.
- **Nested check:** a `check` with `SDLC_MACHINE_HELD=7` ran while another check held 7 slots.
- **The kept case (one gate held, memory short):** a second gate ended in `SlotWaitExpired` and never read memory. An accept and an agent, which could each take a free slot, ended in `MemoryWaitExpired`, as R10 says.

**Other checks:**
- **Named tests:** the three files passed (236 tests), including the new gate and hand-gate tests for the kept change. The hand gate's copy in `scripts/sdlc.py` has the same `slot_pick()` condition.
- **`factory.py config`:** it shows 10 slots and a gate weight of 7. It still warns that `gate_jobs` is deprecated, as expected while the base branch sets it.
- **`vet --strict`:** 0 problems.

## Notes

- **`checks.md`, *The docs name the machine budget*:** I didn't run it. I expect exit 0: round 3 did not change the factory README, `docs/REFERENCE.md` or `.sdlc/factory.toml`. Both docs named `[machine] slots`, and `factory.toml` had no `gate_jobs` line, when this was read last round.
- **Kept change:** it was made, so I don't raise it again.
- **Scratch script:** my first run of the memory step failed on my side, because the interpreter it picked had no `tomllib`. I pinned Python 3.12 in the script, and the cited run is the second one.
- **Not run:** I started no real agent session (a paid model call), and did not run the hand gate or the board end to end. The load check with parallel builds and a landing is the person's, as the spec says.
- **Suite:** the result for this round is the gate record `build/round-3.gate.md`, which passed with `Scope: round`.

## Evidence

$ sh <tmp>/tmp.QwAdJAZkh6/e2e.sh "$PWD"
$ uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
$ uv run --quiet --script plugins/factory/scripts/factory.py config
$ uv run --quiet --script scripts/sdlc.py vet --strict
