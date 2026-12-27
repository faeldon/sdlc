VERDICT: PASS

The change meets the intent. Nothing in it needs rework.

## Notes
- **Seen test:** `unseen_cases()` now counts a result as seen only when `block_items()` puts it under the `Skills' cases` head. I checked that head against `land_blocks()` (`landing.py:916`) and `SINGLE_LINE_RE`. The existing test at `tests/test_land.py:8741` shows `("Skills' cases", "failed: one")`, so the real shape is covered.
- **Missing record:** a missing record, a missing entry and an empty `lines` list each leave every result unseen. This is the "missing record leaves more out" constraint.
- **New test:** `test_a_cases_result_is_seen_only_under_its_own_head` fails on the old code. Under the old code the `Shown at landing:` note made the result count as seen, so the first assertion would have failed. It covers four cases: the words under another head, the words under `Skills' cases`, no record and an empty record. It builds the record from `land_blocks()`'s own shapes, not a free-text reply, so the real-replies rule doesn't apply.
- **Decision D1:** the docs name `cmd_seed_spec()` and `cmd_autopilot_agent()` under `agent`, each through `_claude()`. There is no `seed-spec` command, and the intent left out autopilot. That is the right call, and it is an open default in `decisions.md` for the person to see.
- **Gate:** the record reads PASS (`./check.sh --round --remote`). I did not run it again.
- **AGENTS.md:** most of its diff is rewrapping of the same paragraph.
- **Nit:** `AGENTS.md:333`: the diff reflows the whole paragraph for one clause, which makes the diff harder to read. {style S low}
- **Not run:** I ran no commands or tests myself.
