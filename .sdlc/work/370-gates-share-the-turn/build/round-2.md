I've addressed both kept changes and the nit. The 15 touched tests I ran by name pass, along with the docs check, `ruff format --check` and `ruff check`. I didn't do a full suite run this round.

- **KEPT (code, correctness, `factory.py:5592`):** fixed. The flag is now `turn = not (kind == "gate" and cores is not None and held == 0)`, so only a gate governed by the cores check writes `turn: false`. The new test `test_only_a_gate_admitted_by_fit_skips_its_turn[accept|agent]` failed before the guard: both kinds wrote `turn: false`. It passes after.
- **KEPT (behaviour and docs, `README.md:306-307`, the same line from two reviewers):** fixed. The parenthesis now reads "(one gate on its fixed weight at a time by default)", rewrapped to the file's width. I also added this wording, and the absence of the old one, to R11's section in `checks.md`.
- **Nit (test, `factory.py:5641`):** added `test_a_fit_gate_with_the_turn_held_still_reads_memory`. The turn is held and an `accept` ahead claims slots 1–9. The fit gate behind it reads memory, waits on the slots and holds nothing. To confirm the test catches what it should, I removed `turn=turn` from that `slot_pick()` call: the test failed, and passed again once I put it back.

`plan.md` still describes what was built, and nothing new went into `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_machine.py -k "only_a_gate_admitted or with_the_turn_held_still or run_at_once or fixed_weight_still or falls_back_needs or keeps_its_turn or no_room_gives_up or show_as_fit or no_turn_free_never_reads or cores_fit or cores_dont_fit or told_its_fixed_share or hold_says_how"
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py
$ sh /tmp/sdlc-370/check-r11.sh

I built D1 as decided. A gate that was let in by measured fit and is waiting for cores now keeps a free gate turn back from the steps behind it in line. So a gate on its fixed weight, the landing's included, can no longer start ahead of it. The machine, queue and hand-gate test files pass (439 tests), as do ruff and the R11 docs check.

**What changed:** `take_plan()` and its copy in `factory_records.py` handle one more case. A gate ticket ahead with `turn: false` and `cause: cpu` first claims its own slots, then also takes the lowest free turn out of what later tickets can claim. It happens at the same point where it claims, so in a check inside an agent's session it applies only when its whole weight fits. That is the turn it would have claimed before this change, so the old order is back. If the fit gate is waiting for slots instead, it already claims every free slot, the turn included, so that case needed nothing new.

**Tests added:**
- `test_a_fit_gate_waiting_on_cores_keeps_the_turn_from_those_behind`, run on both modules:
  - A fixed gate behind a fit gate waiting for cores gets nothing.
  - With the ahead ticket's cause set to `slots` or none, the fixed gate starts.
  - An accept behind takes slots 3–9 but never the turn.
  - A gate that needs a turn, ahead in line, is unaffected.
- `test_a_fixed_gate_never_starts_ahead_of_a_fit_gate_waiting_on_cores`: this reproduces the reviewer's run. A landing's fit gate is waiting for cores, and a gate with no history behind it now waits and holds nothing.

Both failed before the fix, because the fixed gate started.

**Docs:**
- The `take_plan()` docstrings in both modules describe the new case.
- The factory README's measured-fit paragraph now says a fit gate waiting for cores keeps a free turn from the steps behind it.
- `plan.md` has a fifth work-order step for D1.

Nothing new went into `notes.md`. I didn't act on the docs reviewer's NIT about `docs/REFERENCE.md`, because the arbiter didn't keep it.

- BUILT: D1: `take_plan()` (both copies) keeps the lowest free turn from tickets behind a gate ticket with `turn: false` and `cause: cpu`
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py
$ sh /tmp/sdlc-370/check-r11.sh
