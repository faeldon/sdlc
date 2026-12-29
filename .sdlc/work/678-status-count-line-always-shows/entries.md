# 678-status-count-line-always-shows — entries

## [2026-12-30-9] [idea] Remove the remaining dead id-less register-entry guards in status and next_up

Left undone by 678-status-count-line-always-shows, carried forward when it landed: Other guards for an id-less register entry, outside `seed_command()` and `_next_themes()`, are as dead as the two this change removed, since `parse_entries()` makes an entry only from an `ENTRY_RE` heading: `_standings()`'s `if not e["id"]: continue`, `next_up()`'s `waits` (`ids[t] or f'"{t}"'`, 675 R3's quoted title), `cmd_status`'s `w['id'] if w["id"] else w['title']` for a waiting row under `--all`, and `tests/test_next_up.py`'s `_free_and_held()` keying by title. `rank`'s `if i["id"]` in `_next_themes()` is not one of them: a ranked `nits` line has no id.
See .sdlc/work/678-status-count-line-always-shows/notes.md in its commit.
Raised 2026-12-30.
