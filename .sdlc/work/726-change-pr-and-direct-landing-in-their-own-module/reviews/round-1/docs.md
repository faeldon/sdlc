VERDICT: PASS

No doc says something false after this diff, and I found nothing that needs adding.

- **`AGENTS.md`:** The *Modules loaded by path*, *Closing*, *Landing through a pull request* and push-invariant paragraphs now name `land_change.py`. They put `_close_pr()`, `_propose()` and `_push_direct()` there, and they keep `_push()` and `_push_plan()` in `closing.py`.
- **`docs/CONTRIBUTING.md`:** The new module-table row for `land_change.py` follows the same pattern as the rows for `land_release.py` and `land_record.py`.
- **`README.md`, `docs/REFERENCE.md`:** I grepped both for the moved names (`_close_pr`, `_land_direct`, `_folded`, `_covered`, `_through_pr`, `_close_apart`, `_push_direct`, `cmd_pr_check`, `_direct_close`). Neither names any of them, so nothing there can be stale.
- **Stale lines:** The prompt named none.

## Notes
- NIT: `AGENTS.md:154`: the *Closing* paragraph names `_through_pr()` and `_undroppable()` without saying they now live in `land_change.py`. The later paragraphs do say it, so it costs a reader little. {docs S low}
- Done well: the module table and the AGENTS.md map were updated in the same change as the move. Each moved function is named in `AGENTS.md` with its new location.
- Read: `AGENTS.md`, `docs/CONTRIBUTING.md` (diff and the module table), `intent.md`, and the diff stat. I grepped `README.md`, `docs/REFERENCE.md` and the factory README.
- I did not read all of `scripts/land_change.py`. I only grepped `closing.py` for the moved names.
