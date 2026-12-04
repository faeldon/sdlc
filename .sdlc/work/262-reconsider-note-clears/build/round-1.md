I built 262 in four slices, and all of it is left uncommitted. Once the approver's "Reconsider the approach" note is filed as a look and the person answers it, the change leaves Needs you. `status`, the board and `decide`'s `next` now agree.

**Slices**
1. **The note is filed and cleared.**
   - `reconsider_look()` is new in `factory.py`, with a pinned copy in `factory_records.py`. It turns the note into the look text `reconsider the approach — <the section's first sentence>`, or `reconsider the approach` alone when the section is empty.
   - `escalation_reasons()` and core's `reasons()` add that look after the other reasons. So `decisions` files it once per round, `ask` lists it as a look on `decision.md`, and a restart makes it history like any other look.
   - `reading()` now sets `reconsider` only while that look is unticked.
2. **The board card agrees.** `card_reading()` takes `reconsider` from `reading()` instead of reading the decision itself.
3. **Pins.** `RECONSIDER_LOOK` and `reconsider_look` are in `RECORD_NAMES`. The copy test checks the two functions match, and the `reasons()` pin includes a Reconsider section.
4. **Docs and nits.**
   - Docs: `docs/REFERENCE.md`, the factory README, `approver.md` (the section's first sentence is now the look's text), the decide skill's look paragraph, and the docstrings of `needs_of()` and `answered()`.
   - Nit 2026-11-22-23: `status` now reads `_park_deadline_at()` once, before its loop.
   - Nit 2026-11-20-58: a comment says why `_vouch()` uses its own `_try_lock` but `closing._unlock`.
   - Nit 2026-11-21-38: a comment says why `_hand_digests()`'s fallback on a failed `hash-object` is safe.

**Tests**
- `test_an_answered_reconsider_note_leaves_needs_you`: the note is filed as D1 and `ask` lists it. While D1 is open, the needs are `reconsider the approach` and `acknowledge D1`, and `decide_step()` names `/sdlc-factory:decide`. Once D1 is answered `seen`, the needs are empty, `answered()` is true and `ask` says `ship`.
- `test_a_reconsider_note_is_never_filed_from_an_archive`: after a restart, the archived note is no current reason, and the new decision's note is filed again as D2.
- `test_the_reconsider_look_is_the_sections_first_sentence` (4 cases): `factory.py` and the core copy give the same text.
- `test_board.py::test_an_answered_escalation_is_ready_to_ship`, extended: the card goes from not filed, to filed and open, to acknowledged and Ready.

The new tests failed first for the reason expected (`reconsider_look` didn't exist), and so did the extended board test (still under Needs you). Named runs: 178 passed (decisions, board, modules, the metrics pin) and 75 passed (park, vouch and hand-gate tests). A full `factory.py check 262` also passed (4467 passed, 30 skipped), but that run was piped and finished in the background, so it isn't cited below; the script's gate reruns it.

**What still holds:** an ESCALATE is still a landing signal. Autopilot's hold still reads the section directly, so answering the look never lets autopilot land the change.

`plan.md` was written before the code, and the build matches it. `notes.md` has nothing in it.

- DECISION: [default] Is the archive enough when a change is restarted with the person's words (the intent's open question)? Going ahead with yes: a restart archives `decision.md`, so its note is no current reason and its look line becomes history.
  - OPTION: the archive is enough — no new code; the next decision's note is filed fresh for its own round
  - OPTION: also tick the old look on restart — the ledger reads as answered, but it would write the person's mark for them
  - WHY: a look is only ever answered by the person, and history lines are already never asked
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_board.py::test_an_answered_escalation_is_ready_to_ship tests/test_modules.py tests/test_metrics.py::test_sdlcs_reasons_and_newest_round_are_the_factorys
$ uv run --group dev pytest -q tests/test_sdlc.py tests/test_hand_gate.py tests/test_records_ledger.py -k "park or vouch or digest or hand"
$ uv run --group dev ruff check scripts plugins/factory/scripts tests
