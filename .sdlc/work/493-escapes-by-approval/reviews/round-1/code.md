VERDICT: PASS

I found nothing that needs rework. I didn't run any tests myself. I relied on the round gate record, `build/round-1.gate.md`, which says `GATE: PASS` for `./check.sh --round`.

## Notes
- Requirements walk-through:
  - Escapes by approval: `_approval()` and `APPROVALS` are in `retro.py`, and `bugs_retro()` adds `now["by_approval"]`. `test_escapes_are_split_by_who_approved_the_landing` covers every class, including `autopilot` apart from `auto` and `person`, and an introducer history doesn't hold, which lands in `unrecorded`.
  - Rework by approval: `rework_splits()` counts each link under the reworked change's class. `test_rework_links_are_split_by_the_reworked_change_s_approval` pins it.
  - Rework by version: `_version_split()` is shared with `_version_rates()`, so the horizon and `shown`/`not_yet` rule exist once. `test_rework_links_by_version_follow_the_escape_horizon` pins a shown version and a `not_yet` one.
  - Report tables: `test_the_report_shows_the_approval_and_rework_splits` pins them.
- Existing keys don't change: the old `by_version` rows keep `escapes` and `rate`, and the rework links come out unchanged. This rests on the extracted `_declared_links()` and on the gate staying green over the existing tests. I read the extraction and it matches the old nested `link()`.
- The builder's three open decisions (D1 to D3) were each raised as a default with options, which is the right way to raise them.
- NIT: scripts/retro.py:2240: in `by_approval`, a link to a change older than the window counts as a link but not as a change. D1 already says so, but the report doesn't, so a reader could misread the per-change figure. A one-line caption under the table would help. {docs S low}
