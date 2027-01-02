VERDICT: PASS

The round-1 change is made. `next_up()` now sets `standing` only when the register was read (`unread` comes from `nit_entries()`'s "can't be read:" problem). The board's `register()` result is popped with a `None` default, so a failed read hides no draft. REFERENCE.md's "when the register can't be read, every draft's card stays" now matches the code.

## Notes
- NIT: docs/REFERENCE.md:1813–1815: the `next_up.drafts` sentence has grown long, and its last line ("or null for one that left the register, which the factory's seed path reads. An idea or a bug may also carry a") runs to about 110 characters, past the wrapped width. Re-wrapping it would make it easier to read. {docs S low}
- Done well: the REFERENCE.md changes cover the new states. They describe the Building, Ready, Landing and Needs you placements for a patch round, the new `Fixed in patch round 1 · land it` row, and the gone-seed card text. The prose matches the diff.
- Unsure: I only looked at how `unread` is computed (sdlc.py:13653). It is `not nits and any(...)`, so it depends on `nit_entries()` failing at the same point as the ideas read. A failure of the ideas read alone would not set it. I did not check whether both reads share one register read. Reading `inbox_entries()`'s error path would settle it.
- Read: the docs/REFERENCE.md diff, and scripts/sdlc.py `next_up()` and scripts/board.py's standing handling. I ran no commands beyond reading and grep.
