VERDICT: PASS

I found no Critical or Required problems. I did not run any tests. I relied on the gate record, `build/round-1.gate.md`, which is PASS (attempt 1 locally, attempt 2 on the remote). I read the diff for `train.py`, `landing.py` and `run_records.py` against R1–R16. Of the other 17 changed files, I only checked that the tests the spec names exist.

- **R1:** `read_ruling()` reads `ADD:` lines outside fences into `adds`, in order and without repeats. It reads them in the same shapes as the ruling line. A line naming anything else becomes `{"unread": text}`, and the ruling is still read.
- **R2, R5, R6, R7:** `addition_refusal()` applies them in the spec's order: the no-addition check, `_join_refusal()`, dependencies, the batch limit, then signals.
- **R3, R4:** `change_entry()` is the one per-change reading, used by both `cmd_land_check()` and the train. `probe=False` keeps host commands out of the train's reading.
- **R8:** `_take_adds()` runs only when the ruling is acted on or fallen back from. It never runs on a stop or an unvouched reply.
- **R9:** `_join()` adds on top with `by: auto` and `joined`, through the shared `_member_entry()`. `_gating()` holds a joined change above a red tip until that red is settled.
- **R10:** `_unjoin()` handles both refusal paths (the readiness check and the failed-with-no-commit retry). Each is guarded by "no landing commit".
- **R11:** `land_message()` writes `joined=mid-train` right after `by=`, and `_relanded_by_person()` returns None for a joined member.
- **R12:** `_write_checked()` writes the `ADD:` lines, the loop prints one line per addition, and the exit JSON carries `joined` and `next`.
- **R13:** `train_members()` gives a joined member `joined: true`, and `train_next()` skips an entry that doesn't read.
- **R14:** both moves are in `MEMBER_LIFECYCLE`.
- **R16:** `land_question()` and `land_short()` take `joins`, passed from `cfg["land"]["auto"]`.
- **Tests:** every test the spec names exists, in the files it names.

## Notes
- NIT: plugins/factory/scripts/train.py:`_join_refusal`: `name in state.get("ready_at_begin") or []` only works because `in` binds tighter than `or`. A `state.get("ready_at_begin") or []` bound to a name first, then `name in that`, would be clearer {style S low}
- NIT: plugins/factory/scripts/train.py:`_reading` exit: the reading's key is `next_landing` and the exit JSON's is `next`. The spec names both `next`, so one name would be less confusing {style S low}
- Done well: the shared `_member_entry()` and `change_entry()` stop a joined change's entry and "clear" from drifting from `train --begin`'s and `land-check`'s. `_unjoin()` also clears the joined entry on its way out.
- I read no acceptance check from `checks.md`, and I did not read the docs changes, which belong to the docs reviewer.
