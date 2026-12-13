VERDICT: PASS

## Notes

I found no Critical or High finding in this round's rework. It changes only how local work is scheduled: which slots a gate, an accept or an agent may lock, the wording of a wait, docs, and tests. It adds no new way in for untrusted input, no host command, no network call, no dependency and no new file it writes.

**Where untrusted data enters, rechecked on the reworked paths (STRIDE):**
- **Ticket files in the git common dir.** The new `gate_turns()`, `slot_range()` and `slot_pick()` act on a ticket's `kind` and `weight`. Both copies of `read_ticket()` (`factory.py:4838–4846`, `factory_records.py:1820–1830`) still refuse a `kind` outside `TICKET_KINDS`, a bool or non-int weight, and a weight below 1. So a forged ticket can't reach a code path that isn't planned for. At worst it delays the user's own steps until `SLOT_WAIT`, which was accepted last round.
- **`SDLC_MACHINE_HELD`.** `machine_slots()` now passes `held > 0` as `strict` to `_take_place()`. A value an agent forges can still change only how its own `check` waits. `child_env()` (`factory.py:5420`) and `UNSET_FOR_SDLC` (`factory.py:7868`) still strip the variable, and `held_weight()` still takes only digits greater than 0. Elevation of privilege is still ruled out.
- **`tests/conftest.py`.** The new autouse fixture only removes the variable from the test's environment, so the change tightens isolation.
- **The wait messages.** They are built from numbers and the change's own name and printed to stderr, so nothing new is injected.

**Last round's nit:** fixed. The added line in `plugins/factory/agents/reviewer-security.md` now ends "that gives you no leave to run it, which this file forbids you". That matches "never run the gate yourself", so I'm not raising it again.

**Low, carried from round 1 and still true:** `machine_slots()` still opens one file descriptor per slot (`for k in range(slots)`), and `_machine()` sets no upper bound on `slots`. A huge value on the base branch would fail with a plain `OSError`. Only the repo owner can set it, and nothing is exploitable. A cap in `_machine()` would make the failure readable.

**What is done well:**
- The gate's "turn" design enforces `gate_jobs` without any new lock name or state file.
- Both copies of the ticket and slot parsing are kept in step.

**What I checked and ran:**
- I read `reviews/round-1/security.md` and `build/round-2.gate.md`. The gate passed with `./round-check.sh`, scope round. I didn't run it myself.
- `git status --short`
- `git diff plugins/factory/agents/reviewer-security.md tests/conftest.py`
- `git diff --stat` on `factory.py` and `factory_records.py`
- I read these functions in `factory.py`: `gate_turns()`, `slot_range()`, `slot_pick()`, `take_plan()`, `_take_ticket()`, `machine_slots()` and `held_weight()`. I also read `read_ticket()` in `factory_records.py`.
- `grep -n MACHINE_HELD` across `plugins/factory/scripts/*.py` and `scripts/*.py`
