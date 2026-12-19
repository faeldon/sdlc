# 471 — Plan

> How the change is built, written after reading the code: the files it touches, the order of
> its slices, the tests that prove each outcome, and what `git revert` wouldn't undo.

## Files to change

- `plugins/factory/scripts/factory.py`: `raised_findings()` skips a finding whose text, its
  non-alphanumerics dropped and lower-cased, is `none` or empty (a small helper,
  `no_finding()`). `cmd_decisions()` and `verdicts` read findings only through it, so neither
  needs a change: `verdicts` lists the ledger's finding lines, and none is filed.
- `scripts/factory_records.py`: `reading()` gains `refs`, each `- ESCALATED: D<n>:` id the
  current `decision.md` names (read with `REASON_RE` on lines `unwrapped()`, as `reasons()` reads
  them; `reasons()` itself, pinned to `factory.py`'s `escalation_reasons()`, is untouched), each
  `{"id", "ticked"}`: ticked when the ledger has that id ticked by an answer (`→ decided:` or
  autopilot's), never a line the approver settled or one superseded, and never an id the ledger
  lacks. Its loop over the ledger already sees every line, so it records the ticked ids there.
  The ids come from a new `ledger_refs()` beside `reasons()`. `card_reading()` passes `refs` on
  to the board's card, as it does `reasons`.
- `scripts/sdlc.py`: `needs_of()`'s "read the escalation" fallback (`not reasons and not
  ledger_lines`) no longer fires when `refs` is non-empty and every ref is ticked (inline in
  `needs_of()`; any other open line, look, gate reason or Reconsider still gives its own need);
  docstrings of `needs_of()` and `answered()` say so. `column()` and `status`
  already follow `needs_of()` through `answered()`.
- `plugins/factory/agents/approver.md`: one sentence in *How to decide*: a ledger line already
  ticked is answered and no reason to escalate, unless the build doesn't follow it.

## Work order

1. **No finding filed for `none`.** Test in `tests/test_factory_decisions.py`: `none`, `None.`,
   `- none` and an empty finding file nothing in `decisions`, a real one beside them is filed,
   and `verdicts`' `findings` lists only the real one. Then the code in `raised_findings()`.
2. **An escalation on answered lines reads as ready.** Tests: `tests/test_sdlc.py`'s
   `test_needs_of_an_escalation_by_its_reasons` gains cases (refs all ticked → `[]`, one open →
   read the escalation, a missing id → read the escalation); `tests/test_board.py` gets a card
   and `status` test: an ESCALATE whose only reason is `- ESCALATED: D1:` on a ticked finding is
   Ready on the board and under `■ Ready` in `status`; on an open finding, Needs you. Then
   `reading()`'s `refs` and `needs_of()`.
3. **The approver's prompt.** One sentence; a check in `checks.md` pins it (only a revert could
   remove it).

## Tests

- Outcome 1 (no finding for `none`/empty): `test_a_none_finding_files_nothing` (decisions) and
  its `verdicts` assertion.
- Outcome 2 (answered escalation reads ready): the new `needs_of` cases in `tests/test_sdlc.py`,
  and `test_an_escalation_on_answered_lines_is_ready` in `tests/test_board.py` (board and
  `status`).
- Outcome 3 (approver prompt): `checks.md`'s section.
- Outcome 4's pinned copies: `tests/test_modules.py` as it stands; nothing new is copied.

## Rollback

Nothing outside the repo: `git revert` undoes it. A ledger written before keeps its old `none.`
finding lines as they are.
