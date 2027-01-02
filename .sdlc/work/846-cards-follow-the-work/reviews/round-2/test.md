I checked the kept change against the rework. It's done, and the test covers it.

VERDICT: PASS

- The kept change was made. `next_up()` now sets `unread` from `nit_entries()`'s "can't be read:" problem (`scripts/sdlc.py:13653`). It builds `standing` only when `unread` is false, and otherwise passes `None` to `seed_drafts()` (`:13712`). A `None` standing sets `gone = []`, so every card stays (`run_records.py:5221`).
- The board side was fixed too. `register()` returns `found["standing"]`, and `state()` pops it as `None` (`board.py:238`), so `seed_drafts(home, now, None)` keeps every card. When `next_up` raises, `register()` returns only a `problem` with no `standing` key, so the pop also gives `None`.
- Coverage is in `tests/test_board.py`, in the test around lines 9265–9300.
  - Requirement R12 is covered in two ways. With `register_of` patched to raise `OSError`, `next_up()["drafts"]` still lists both drafts with `gone == []`, and the board's `_drafts` shows both cards.
  - With `next_up` patched to raise, `state()` reports the register `problem` and both seed drafts stay.
  - Both cases fail without the fix: `standing == {}` would drop every card.
  - The same test covers the case where ids have left the register: a card with every id gone is dropped, and a card with one id gone names it.
- The card's gone lines are tested in `test_a_seed_card_names_each_seed_that_has_gone`, which checks the text `<id> left the register` and `<id> taken by <change>`.
- The gate record `build/round-2.gate.md` is `GATE: PASS`. It ran `./check.sh --round --remote` with `Scope: round`.
- I ran the board tests matching `seed_draft or register_that or unread`: 14 passed.

## Notes

- NIT: scripts/sdlc.py:13653: `unread` is inferred from the text prefix "can't be read:" in `nit_entries`' problems. If that wording changes, the unread guard goes quiet without a test failing. Only the `OSError` case in the test above pins it. A shared constant would tie the two together. {robustness S low}
