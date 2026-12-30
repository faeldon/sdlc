DECISION: READY

**Why:** `_hand_slot()` now prints what it waits for before it checks whether its time is up, in the memory branch and in the slot branch. That is the order `machine_slots()` uses. All three reviewers passed round 1, and the gate record is `GATE: PASS`. The new test uses a limit of 0 and fails on the old code every time. The behaviour reviewer and the builder each saw it fail. The three existing tests pass with no limit raised.

**Open items:** none.

**Decisions to confirm:** none. There is no `decisions.md` for this change, so no blocking decision or default is open.

- SHOWN: The behaviour reviewer stashed the change by mistake while testing the old code, which broke its read-only rule. It restored the change from the stash entry by SHA and dropped the entry. Its report says `git diff HEAD --stat` showed the same two files and line counts afterwards. I didn't verify that myself, so check the diff matches (`scripts/sdlc.py` 8 lines, `tests/test_hand_gate.py` 26 lines).
- SHOWN: The docs reviewer found no doc describing the wait's order, but by grep, not a full read of the gate sections. The builder's grep for `SlotTimeout` and `MemoryTimeout` in the docs found no hits either.

**For the person at ship:** Start with `_hand_slot()` in `scripts/sdlc.py`. Check that each `raise` sits below its branch's printed lines and above its sleep, and that it still comes after the ticket's cause is noted. Then read `test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for` in `tests/test_hand_gate.py`. The change touches no published interface.

- IMPACT: none — a gate that gives up now says first what it waited for. The limits, refusals and lines are unchanged, and no host would notice.

`notes.md` doesn't exist for this change, so no undone item needs a disposition.
