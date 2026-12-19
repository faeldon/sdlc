I've built the fix, and the 2026-12-19 deadlock now reproduces in a test that fails without the fix and passes with it. The work is uncommitted, on the change's branch.

**What I found first:** only half of the Approach was needed. A check running inside an agent's session already skips the cores check entirely (`held > 0`, since 366), so it never counts its own command's cores. That makes the intent's open question (how the check finds its own command's hold) moot. The whole deadlock was in `take_plan()`'s slot plan. Using the incident's numbers (pool 10, `gate_jobs` 1):
- 471's fit gate (6 slots, no turn, waiting on `cpu`) took slots 1–6 and then turn 0, even under `strict`.
- That left 470's nested check, which needs 6 slots including turn 0, with only slots 7 and 8.
- Removing only the kept turn, as the Approach worded it, would still leave the check 3 slots, so it would still wait. The gate has to claim nothing at all, which is what the Outcome says ("as a ticket ahead that couldn't start claims nothing").

**Slices built** (see `plan.md`):
1. **`take_plan()` change.** Under `strict`, a ticket ahead waiting on `cpu` now claims nothing: neither its slots nor the 370 D1 turn. Without `strict` nothing changes. Made in `factory.py` and in the pinned copy in `scripts/factory_records.py`, with one sentence added to `plugins/factory/README.md`, which states the 370 D1 turn.
2. **The deadlock, rebuilt.** A test through `machine_slots()` with real tickets and holds: one agent command declaring 5.8 cores, a fit gate thread ahead waiting on `cpu`, and the nested check behind it.
3. **A pin** that the nested check never counts its own session's hold or waits on cores. This was already true.

**Tests added** (`tests/test_machine.py`):
- `test_a_nested_check_passes_a_gate_waiting_on_cores` runs on both copies. It shows the nested check takes the turn and its slots, a non-nested step behind the same gate still waits (370 D1), and a gate waiting on slots or memory still claims what fits. It failed on both copies before the fix (`None == [0..5]`).
- `test_the_nested_check_deadlock_of_2026_12_19_clears`: the check is admitted at once at slot 0, and the gate starts only after the command's hold ends. With the fix temporarily reverted it failed exactly as the incident did (`SlotWaitExpired: no 6 gate slots came free`); that red run is the negated command in Evidence.
- `test_a_nested_check_never_waits_on_cores` passed with no code change, because the behaviour was already there; it only pins it.

**Runs:** the three named tests pass; `test_machine.py`, `test_modules.py` and `test_hand_gate.py` together gave 706 passed; the docs, nothing-local and feature-map tests gave 57 passed; ruff check and format are clean on the touched files.

**`plan.md`:** written before the code, then updated to add the README line and to say the rule covers any ticket waiting on cores. **`notes.md`:** nothing left.

- FINDING: The second half of the intent's Approach (leave the check's own command out of `_cpu_busy()` and `_waiting_cores()`) was already true since 366: `machine_slots()` skips the cores check for any `held > 0` step. The deadlock was only `take_plan()` letting a gate that waits on cores claim slots under `strict`, so the open question needs no answer and no code. A test now pins it.
- DECISION: [default: spec] Under `strict`, a ticket ahead waiting on cores claims nothing at all (its slots and the turn), not only the kept turn the Approach named. Going ahead with that unless told otherwise.
  - OPTION: claims nothing — clears the 2026-12-19 case; the gate couldn't start before the check anyway, and it starts once the command ends
  - OPTION: skip the kept turn only — the Approach's wording; with the gate still claiming 6 of the 9 free slots, the check is left 3 and the deadlock stays
  - WHY: the Outcome's "as a ticket ahead that couldn't start claims nothing", and only this option makes the rebuilt case pass
- DECISION: [default: scope] The skip applies to any ticket ahead waiting on cores, not only a fit gate. In practice the only other one is an agent command admitted by fit. Going ahead unless told otherwise.
  - OPTION: any ticket waiting on `cpu` — one rule, and the same reason holds for an agent command, which can't start before cores free up
  - OPTION: fit gates only — the Outcome's literal wording; a nested check could still wait behind an agent command that waits on cores
  - WHY: what can't start shouldn't hold back the check its session is waiting on, whatever kind of step it is

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_machine.py::test_a_nested_check_passes_a_gate_waiting_on_cores
$ uv run --group dev pytest -q tests/test_machine.py::test_the_nested_check_deadlock_of_2026_12_19_clears tests/test_machine.py::test_a_nested_check_never_waits_on_cores
$ ! uv run --group dev pytest -q tests/test_machine.py::test_the_nested_check_deadlock_of_2026_12_19_clears
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_machine.py tests/test_modules.py tests/test_hand_gate.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_machine.py
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_docs.py tests/test_nothing_local.py tests/test_feature_map.py
```
