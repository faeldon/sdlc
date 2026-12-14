VERDICT: PASS

## Notes

**End-to-end path.** I ran the rebased build as separate processes on a stand-in pool of 10 slots with `gate_jobs = 1`, using stand-in history, CPU and memory readings:
- Two gates admitted by fit started a second apart with no wait, on slots `[1,2]` and `[3,4]`.
- With no history, the second gate waited for the turn and started after the first finished.
- With a fit gate held, a fixed-weight gate took the free turn and started at once.
- With a landing's fit gate waiting for cores, a fixed gate that arrived later did not start ahead of it, which is D1 as decided.

**`checks.md`, "A fit gate takes no turn: the docs say so".** I did not run it. I expect it to pass: each phrase it requires is in the diff's README, `docs/REFERENCE.md`, `factory.py` and `factory_records.py` text, the old wording is gone, and it writes nothing. `build/land-accept.md` records it passing on this build.

**Rebase.** I searched the callers of `slot_pick()`, `take_plan()` and `_take_ticket()`. The hand gate in `sdlc.py` still keeps the `turn` default, as R9 asks.

**Suite.** For the suite's result I rely on `build/land-1.gate.md`: PASS, `./check.sh`.

**Already recorded, not raised again.** The README's "never starts ahead of it" sentence is too broad under `gate_jobs = 2`. It is F12, carried as seed 2026-12-14-22.

**Not run.** The spec's two real-run steps (two measured factory builds, and a hand gate beside a fit gate) are left to the person.

## Evidence

$ cd <path-to-clone> && uv run --group dev python /tmp/b370-land1/e2e.py "$PWD"

$ cd <path-to-clone> && uv run --group dev pytest -q -n 1 tests/test_machine.py -k "only_a_gate_admitted or with_the_turn_held_still or waiting_on_cores_keeps_the_turn or fixed_gate_never_starts_ahead or run_at_once or fixed_weight_still or falls_back_needs or keeps_its_turn or no_room_gives_up or show_as_fit"
