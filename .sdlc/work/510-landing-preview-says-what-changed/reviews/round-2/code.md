VERDICT: PASS

Both test findings and the docs finding from round 1 are done. Two nits from round 1 are still true.

## Notes

Round 1's three kept changes:
- **R4 `−` side and multiples:** `test_land_check_names_a_line_gone_and_one_changed` asserts the exact `0 added, 1 gone` and `1 added, 1 gone` lines. `test_two_copies_of_an_item_count_as_two` covers an item shown twice and then once, and once and then thrice.
- **Entry missing `lines`:** `test_a_broken_shown_record_is_a_warning_never_a_refusal` now writes records that parse and have the right top-level keys. One has an entry with no `lines`, and one has an entry that is a list. Each must give `read_shown` → `None` plus a warning, with `changed` null. `read_shown`'s `entry()` check enforces this.
- **AGENTS.md:** a pointer to `land-check --asking` and `write_shown()` follows the factory-state sentences. The `land-check` "read-only reading" line now says "read-only but under `--asking`".

The `SINGLE_LINE_RE` drift test from my nit-hand-off also exists: `test_every_single_line_land_blocks_writes_is_an_item_of_its_own`.

- NIT: plugins/factory/skills/land/SKILL.md:190: The "Ask its `question` literally…" sentence was joined onto the previous paragraph and now runs far past the line width. Re-wrap it {style S low}
- NIT: plugins/factory/scripts/landing.py:840: `land_shown()` is now unused by `cmd_land_check()`, which joins the blocks itself. Calling `land_shown(batch)` there, or sharing the join, would match the "shown is `land_shown(batch)`" claim in R5 literally {refactor S low}

Done well:
- The record check in `read_shown` is thorough.
- `shown_changes` counts multiples with `Counter` and keeps order.
- The tests assert exact lines.

I ran no tests. The round gate record (`build/round-2.gate.md`) is `GATE: PASS`.
