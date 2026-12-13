VERDICT: PASS

## Notes

I found no Critical or High finding. Round 3 changes only how local work is scheduled: when a step behind the head of the queue reads memory. It adds two tests. It adds no way in for untrusted data, no host command, no network call, no dependency and no file it writes.

**The kept change was made.**
- **`factory.py`:** at `plugins/factory/scripts/factory.py:5241`, `machine_slots()` now works out `mine = slot_pick(kind, need, set(free), slots, jobs)`. It reads memory only when `taken is not None or mine`, so a gate whose only turn is held now waits on the slot and never on memory.
- **Hand gate:** its copy at `scripts/sdlc.py:3942` does the same through `factory_records.slot_pick("gate", …)`, as the fix asked.
- **Tests:** `test_a_gate_with_no_turn_free_never_reads_memory` in `tests/test_machine.py` and `test_a_hand_gate_with_no_turn_free_never_reads_memory` in `tests/test_hand_gate.py` cover the case. The builder reports that both failed before the fix.

**Trust boundaries on the reworked paths (STRIDE):**
- **Ticket files in the git common dir.** `slot_pick()` is a pure function of the step's own `kind`, its weight and the set of free slots. Both copies of `read_ticket()` still refuse an unknown `kind` and a weight that isn't a positive int, as in round 2. A forged ticket can still only delay the user's own steps until `SLOT_WAIT`, which was accepted in round 1.
- **Memory reads.** `_short_of_memory()` is now called less often, never more, so nothing new is exposed and the risk of a step being denied service does not grow.
- **Wait messages.** They are unchanged: numbers and the change's own name, printed to stderr.

**Low, carried and still true:** `machine_slots()` opens one file descriptor per slot, and nothing caps `[machine] slots`. A huge value fails with a plain `OSError`. Only the repo owner can set it, so nothing here is exploitable. A cap in `_machine()` would make the failure readable.

**What I checked and ran:**
- I read `reviews/round-2/security.md`, `build/round-3.md` and `build/round-3.gate.md`. The gate passed with `./round-check.sh`, `Scope: round`, exit 0. I did not run it myself.
- `git status --short`
- `grep -n "slot_pick" plugins/factory/scripts/factory.py scripts/sdlc.py`
- `sed -n 5225,5260p plugins/factory/scripts/factory.py` and `sed -n 3925,3960p scripts/sdlc.py`
