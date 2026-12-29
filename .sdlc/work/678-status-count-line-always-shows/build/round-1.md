Both parts of 678 are built and left uncommitted. The affected test files pass, but I didn't run the full gate; the round's gate will run it.

**Slice 1: `■ Next up` now shows whenever a seed is in progress.** In `cmd_status`, `nxt["in_progress"]` is added to the test that decides whether the section prints. With no open entry, nothing prints, as before.
- New test `test_status_counts_a_seed_in_progress_with_nothing_else_to_put_forward` (`tests/test_next_up.py`). With a register that has a heading and no entries, status prints no `Next up`. With one idea held by open change 009, it prints `■ Next up: 0` and `Not started: 0 · In progress: 1`.
- Before the fix, this test failed on the `■ Next up: 0 … In progress: 1` assertion.

**Slice 2: the id-less fallbacks are removed.** The fallbacks were dead. Both register backends (`register_file.read` and `register_github.read`) only return text. `inbox_entries()` parses that text with `parse_entries()`, which only makes an entry from an `ENTRY_RE` heading, so every entry has an id. Nits come from `nit_entries()`, which reads the same entries, and a train's edits change the register's text, which is parsed the same way. The other callers pass ids they already hold: the seed rows built in `next_up()` and the ids `groom` was asked about.
- In `seed_command()`, `r["id"] or r["title"]` is now `r["id"]` in both places, and `all(r["id"] and ENTRY_ID_RE.match(...))` drops the `r["id"] and` part.
- In `_next_themes()`, the id-less guard was actually `r["id"] and` in the `entries` filter (not the `or r["title"]` form the intent quotes), and it is removed. `rank`'s `if i["id"]` stays, because a ranked `nits` line really has no id.
- I rewrote 675's `test_every_open_entry_is_not_started_or_in_progress` without the injected id-less entry or the monkeypatch. It now adds a free cost-S nit (`2026-10-13-1`), so `items` has a `nits` line with no id, and the test asserts that no group lists that line as a row.

**Breaking the code to show the tests catch it** (each restored with Edit, and the test green again):
- Slice 1, showing the section: the test failing before the fix (above) is that check.
- Slice 1, the empty case: changing the new clause to `or True` made the test fail on `assert "Next up" not in …`.
- Slice 2, the `rule != "nits"` filter: dropping it made the rewritten 675 test fail on the `_free_and_held(found) == {…}` assertion, because an extra key `'[drafts] 1 open, cost S'` appeared.

**Docs:** no doc says when `■ Next up` is left out, so nothing needed changing.

**`notes.md`** has one open follow-up: other id-less guards that are just as dead but outside the Approach. They are `_standings()`'s `if not e["id"]`, `next_up()`'s `waits` quoting a title, `cmd_status`'s `w["id"]` fallback under `--all`, and the test helper `_free_and_held()`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff adds one clause to a print condition and removes dead fallbacks, with tests that pin both; no command, flag or JSON key changes

## Evidence

`uv run --group dev pytest -q tests/test_next_up.py::test_status_counts_a_seed_in_progress_with_nothing_else_to_put_forward` failed on its assertion before the fix and passed after it. With the clause changed to `or True` it failed again (line 1432, `assert "Next up" not in`).

`uv run --group dev pytest -q tests/test_next_up.py::test_every_open_entry_is_not_started_or_in_progress`: passed after the rewrite. With the `rule != "nits"` filter dropped it failed on its `AssertionError`, with the extra `'[drafts] 1 open, cost S'` key.

`uv run --group dev pytest -q tests/test_next_up.py tests/test_factory_seed.py tests/test_board.py tests/test_groom.py tests/test_autopilot.py tests/test_bugs.py tests/test_inbox.py`: 1223 passed, 87 skipped.

The final rerun of the two new or changed tests plus `test_next_up_is_empty_without_registers`: 3 passed.

`uv run --group dev ruff check` and `ruff format --check` on `scripts/sdlc.py` and `tests/test_next_up.py`: clean.

`git grep -n 'Next up'` and `git grep -n 'Not started'` across `docs`, `README.md` and `skills`: no sentence says when the section is left out.
