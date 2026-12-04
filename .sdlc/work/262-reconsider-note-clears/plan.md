# Plan

> How 262 is built, written after reading the code it touches.

## Files to change

- `plugins/factory/scripts/factory.py`: a new `reconsider_look(text)` (beside
  `reconsider_section()`), the look text for a decision's `## Reconsider the approach` section:
  `reconsider the approach — <the section's first sentence>`, or `reconsider the approach` alone
  for an empty section; None without one. `escalation_reasons()` appends it as one more
  `{"kind": "look"}` reason, after the `- ESCALATED:` lines. Everything that reads looks follows
  from that one reader: `cmd_decisions` files it once for the newest round, `look_current()` and
  `read_ledger()` keep it current, `ask` lists it (its `question` the text, so decide's target is
  what comes before ` — `), and a restart makes it history as any other look.
- `scripts/factory_records.py`: the same `reconsider_look()` as a pinned copy, `reasons(lines)`
  appending it as `escalation_reasons()` does, and `reading()`'s `reconsider` true only while the
  section's look is not acknowledged (ticked). `card_reading()` takes `reconsider` from
  `reading()` rather than its own read, so the card and `status` agree.
- `scripts/sdlc.py`: `needs_of()` already shows `reconsider the approach` from `rec["reconsider"]`,
  so it changes only in its docstring and `answered()`'s; the look's `acknowledge D<n>` comes with
  the other looks, which is what names `/sdlc-factory:decide` (`decide_step()`).
- Docs: `docs/REFERENCE.md` (the needs list and the board's Needs you), the approver's prompt
  (`plugins/factory/agents/approver.md`: the section is filed as a look), the decide skill's
  look paragraph, the factory README's decide line.
- Nits taken in, all `scripts/sdlc.py`: `_park_deadline_at()` read once before `status`'s loop
  (2026-11-22-23); a comment on why `_vouch()` pairs its own `_try_lock` with `closing._unlock`
  (2026-11-20-58); a comment that `_hand_digests()`'s fallback on a failed `hash-object` is safe
  (2026-11-21-38).

Reused: `reconsider_section()` (both copies), `escalation_reasons()`/`reasons()`, `look_current()`,
the `filed`/`seen` sets in `reading()`.

## Work order

1. **The reconsider look, filed and cleared.** Test first in `tests/test_factory_decisions.py`: a
   decision with only a Reconsider section is filed by `decisions` as one look line; `needs_of()`
   over `factory_records.reading()` shows `reconsider the approach` and `acknowledge D1` (and
   `decide_step()` names decide) while it is open, nothing once it is ticked `seen`; `ask` says
   `ship`. Then `reconsider_look()` in both scripts, `escalation_reasons()`, `reasons()`,
   `reading()`.
2. **The card agrees.** Update `tests/test_board.py::test_an_answered_escalation_is_ready_to_ship`
   (its reconsider case: filed, then acknowledged → Ready); `card_reading()` reads `reconsider`
   from `reading()`.
3. **Pins.** `tests/test_modules.py`: `reconsider_look` joins the pinned copies, and the existing
   `reasons()` pin in `tests/test_metrics.py` gains a Reconsider section.
4. **Docs and nits.**

## Tests

- Outcome "filed as a look … asked with seen / checked something": the decisions test above
  (`ask` lists it as a `look` item replying to `decision.md`).
- Outcome "shows only while that look is open": the same test, open then ticked, via `needs_of()`
  and `answered()`; the board test for the card.
- Outcome "a rebuild still archives": the existing restart tests, plus the new test asserting the
  archived decision files no current look.
- Pins: `test_modules.py`, `test_metrics.py`.

## Rollback

`git revert` undoes it all. A ledger already holding a reconsider look line keeps it after a
revert; it is then a look no current reason names, so it is history and asked by nothing.
