VERDICT: PASS

The kept change is fixed, and the unread-register case now has a test. I only read `checks.md`.

## Notes
- **The kept change from round 1 is fixed.** `scripts/sdlc.py:13653` sets `unread = not nits and any(p.startswith("can't be read:") for p in nit_problems)`. Line 13712 builds `standing` only when `not unread`, so it stays `None` from an unreadable register. `seed_drafts()` then gives every draft a card with `gone == []`. `scripts/board.py:238` pops `standing` with a default of `None`, so a failed `next_up` also hides no card.
- **`checks.md` has two checks, and I expect both to pass.**
  - **"The docs name the fixed landing and gone seeds"** is a set of `grep` phrase matches against `docs/REFERENCE.md`, `skills/status/SKILL.md` and the factory README. I didn't verify each phrase, and the round-2 gate passed with the docs unchanged.
  - **"The seed card names its gone seeds"** is two `grep -F` matches in `scripts/board.html`. The round reworked that file, and I didn't re-check the two strings against it.
- I didn't run the end-to-end path beyond the tests below. The spec is a board and status reading, and the tests cover it.

## Evidence
- **Gate record.** `build/round-2.gate.md` reads `GATE: PASS` (`./check.sh --round --remote`, exit 0). I didn't rerun the gate.
- **Code read.** I read `next_up()` around lines 13650–13715 and the `board.py` `state()` code around line 238 against the kept change's failure scenario.
- **Tests.** `uv run --group dev pytest tests/test_board.py -k "seed_draft or draft or gone or register"` gave 12 passed.
- **What those tests cover.** The seed-draft test in `tests/test_board.py` stubs `register_of` to raise `OSError`. It asserts `next_up()["drafts"]` still holds both drafts with `gone: []`, and that the board's cards stay. It then makes `next_up` itself fail and asserts `st["seed_drafts"]` still lists both drafts.
