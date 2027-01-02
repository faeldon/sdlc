VERDICT: PASS

The kept change from round 1 is done. `next_up()` now sets `standing` to `None` when the register can't be read (`unread`, at `scripts/sdlc.py:13653` and `:13712`). The board's `register()` pops `standing` as `None` in that case, so every draft's card stays. `tests/test_board.py` covers both the unreadable register and a failed `next_up`. I ran the register, draft and seed subset of `tests/test_board.py`: 18 passed. I did not run the gate.

The `holds` nit is also fixed. `scripts/board.html` now shows a draft's ids that haven't gone, and falls back to the lead only when none are left.

## Notes
- NIT: scripts/sdlc.py:19061: `status`'s ready list reads `patch` only for a put-back change, but the board reads it for every factory change (`card_reading`). A `shipped` change with a recorded stop that `put_back()` calls false could show as Building or Ready on the board but Needs you in `status`. I'm not sure this can happen. A cell in `tests/land_fix_cells.py` would settle it. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:15175: with `drafts` given, a non-opened folder that `seed_draft()` keeps with empty `ids` is now passed over. Before, the lead's own folder with a different group refused. It's an edge case (an `entry.md` with no entries), and today's behaviour is arguably better. {robustness S low}
- Done well: the unread-register case is handled once, at the source, with `None` meaning "not read". It is no longer an empty dict that reads as "everything gone".
