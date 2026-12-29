# Notes

> Left over from building 678: follow-ups outside its Approach.

## Follow-ups

- [x] Other guards for an id-less register entry, outside `seed_command()` and `_next_themes()`, → seed: 2026-12-30-9
  are as dead as the two this change removed, since `parse_entries()` makes an entry only from an
  `ENTRY_RE` heading: `_standings()`'s `if not e["id"]: continue`, `next_up()`'s `waits`
  (`ids[t] or f'"{t}"'`, 675 R3's quoted title), `cmd_status`'s `w['id'] if w["id"] else
  w['title']` for a waiting row under `--all`, and `tests/test_next_up.py`'s `_free_and_held()` keying by title.
  `rank`'s `if i["id"]` in `_next_themes()` is not one of them: a ranked `nits` line has no id.
