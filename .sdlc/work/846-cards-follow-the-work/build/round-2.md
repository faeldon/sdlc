I fixed the kept finding and the card-number nit. The full check passed with no code edited after it, so it stands as the round's gate; I didn't save the first run's pytest counts.

**The kept change (scripts/sdlc.py:13708).** When the register can't be read, `next_up()` now passes no standing at all instead of an empty one, so no seed draft is hidden.
- It tells an unread register by `nit_entries()`'s `can't be read:` problem with no nits returned, which is the path its failed `register_of(root).read()` takes.
- `seed_context()` then gets `None`, and `run_records.seed_drafts()` keeps every card, each holding all its ids with nothing gone.
- The board's `register()` already passed `found["standing"]` through, so the same `None` now reaches `seed_drafts`. `status --json`'s `drafts` and the factory's `_other_folders()` get every draft back, holding its ids.
- `test_a_seed_card_follows_the_registers_standing` now covers this case, the test the reviewer asked for. It makes `sdlc.register_of(...).read` raise `OSError` and checks that `next_up()["drafts"]` and `board.state()["seed_drafts"]` still list both drafts, holding all their ids, with nothing gone.

**The nit (scripts/board.html:1216).** The card's number now shows the ids the draft still holds. Once its lead has gone, it shows the ids that haven't gone (`ids` minus `gone`), and the lead only when none is left. `test_a_seed_card_names_each_seed_that_has_gone` now expects `2026-11-05-1, 2026-11-06-1` on a card whose lead has gone, and adds a card whose only id has gone, which shows its lead.

**Proof each test can fail**
- R12, the unread register: I replaced `if not unread:` with `if True:` in `next_up()`. `test_a_seed_card_follows_the_registers_standing` went red with `AssertionError: an unread register hides none` (`[]` listed). I restored the line and it went green.
- R12, the card's number: I reverted `held` to `d.holds || d.ids`. `test_a_seed_card_names_each_seed_that_has_gone` went red on its assertion, because the number read the gone lead `2026-11-02-1`. I restored it and it went green.

**Docs.** No doc restates the card's number. The REFERENCE line "when the register can't be read, every draft's card stays" is true again. The acceptance checks don't grep the changed `held` line, so they need no change.

Nothing is left in `notes.md`, and I raised no new decisions.

- UNTESTABLE: none

## Evidence

- **Before the fix:** the two named tests in `tests/test_board.py` failed on their assertions ("an unread register hides none"; the card's number was the gone lead).
- **With the fix:** they passed, 2 passed. With each fix broken in turn they failed again, 2 failed, and once restored they passed.
- **Seed-related tests by name:** `uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_factory_seed.py tests/test_next_up.py tests/test_status.py -k "seed or draft or next_up or standing or register"` gave 215 passed.
- **Lint:** `ruff check` and `ruff format --check` on `scripts/sdlc.py` and `tests/test_board.py` were clean.
- **Full check:** the first run of `factory.py check 846` passed; only the tail of its output was kept. It ended with `✔ Validation passed` and one warning, a missing plugin icon, which doesn't change the result. The second run exited 0 with "this code already passed an earlier check (2027-01-02T01:23:29Z) … nothing ran".
