VERDICT: CHANGES

- CHANGE: plugins/factory/README.md:306: the README still says a gate weighs three quarters of the pool, divided by `gate_jobs` when set, "(one gate at a time by default)". This change makes that false, because two gates admitted by fit now run at once under the default (R3, R11).
- DECISION: [blocking] A gate on its fixed weight can now start ahead of a fit gate that is earlier in line and waiting for cores, including a landing's gate. Should it? Recommend no.
  - OPTION: keep a free turn from tickets behind a fit gate that is waiting on cores — queue order holds as it did before. It needs `take_plan()` and its pinned copy to read the ticket's `cause`, and the fixed gate waits as it does today.
  - OPTION: accept it — no code change, and accepts and agents can already pass such a gate. But fixed or hand gates can then take the machine one after another while a landing's gate waits, until `SLOT_WAIT` expires and stops the train.
  - WHY: the intent says queue order holds and the landing's gate keeps its place at the head. The spec's R7 covers only a fit gate behind other tickets, not this direction.

In the run behind the decision, an agent held one slot, the load was 9 of 10, a fit landing gate was waiting for cores, and a gate with no history arrived after it.
- **Base code:** the later gate waited, and started only after the landing gate's short wait expired.
- **Built code:** it started at once on slots `[0, 3..8]`, and the landing gate expired behind it.

The load was a stand-in held at 9, so the landing gate expires in both runs. The difference is whether the later gate gets to start while the landing gate is still waiting.

## Notes
- **The end-to-end path works.** I ran it as separate processes on a pool of 10 with `gate_jobs = 1`, with stand-in history, CPU and memory readings.
  - Two fit gates started one second apart with no wait, on slots `[1,2]` and `[3,4]`, both `admitted=fit`.
  - With no history, the second gate waited until the first finished.
- **The named tests pass** (R3, R4, R5, R6, R10 and the hand gate's turn test). For the whole suite's result I rely on the gate record `build/round-1.gate.md`: PASS, with `Scope: round`.
- **`checks.md`, "A fit gate takes no turn: the docs say so":** not run. I expect it to pass: after whitespace is collapsed, each phrase it requires is in the README, `docs/REFERENCE.md`, `factory.py` and `factory_records.py`, and the old phrases it forbids are gone. It doesn't look for "one gate at a time by default", so it passes despite the CHANGE above.
- **Not run:** the spec's two real-run steps (two measured factory builds, and a hand gate beside a fit gate). The spec leaves both to the person.
- **Scratch scripts:** they are in `/tmp/b370.ROFBSl`, with a `git archive` copy of `HEAD`'s `plugins` and `scripts` in `base/` as the base code. The build's changes are uncommitted in the worktree, so `HEAD` is the code without them.

## Evidence

$ uv run --group dev python /tmp/b370.ROFBSl/e2e.py "$PWD"

$ uv run --group dev python /tmp/b370.ROFBSl/over.py /tmp/b370.ROFBSl/base

$ uv run --group dev python /tmp/b370.ROFBSl/over.py "$PWD"

$ uv run --group dev pytest -q -n 1 tests/test_machine.py::test_two_gates_admitted_by_fit_run_at_once tests/test_machine.py::test_a_gate_on_its_fixed_weight_still_waits_for_a_turn tests/test_machine.py::test_a_fit_gate_that_falls_back_needs_a_turn_again tests/test_machine.py::test_a_check_inside_an_agent_keeps_its_turn tests/test_machine.py::test_two_fit_gates_show_as_fit_on_the_machine_line tests/test_hand_gate.py::test_the_hand_gate_waits_its_turn
