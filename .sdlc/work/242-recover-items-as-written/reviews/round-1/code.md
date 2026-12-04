VERDICT: PASS

I read the diff, the plan and the gate record. I ran no tests myself. The gate record shows green: `./check.sh` exited 0.

Each outcome in the intent has code and a test that would fail without it:
- **Steps under an item (2026-12-04-3):** `read_recover()` carries the indented lines into `recover`, the preview and the commit's `How to recover:`. `test_a_recover_item_keeps_the_steps_under_it` pins all three.
- **Brace lists and globs with a note (2026-11-23-1):** `recover_subjects()` splits on commas outside `{…}` and `(…)`, expands braces and drops a trailing note. The brace and glob cases are pinned in `test_a_recover_subject_covers_the_paths_its_brace_list_or_glob_names`.
- **Refusals:** a `- RECOVER:` line that doesn't read, and a subject that covers nothing, are each quoted. The refusal lists every uncovered path (the builder's D1 default). `test_a_recover_item_the_script_cant_read_is_quoted` pins this.
- **Approver doc:** `agents/approver.md` names the shapes the script reads.

I found nothing that needs rework. The widened `RECOVER_RE` leaves existing one-line items reading as before. `read_recover()` stops at the next `- RECOVER:`, `- UNDONE:` or non-indented line. Nothing else in the plugin reads `RECOVER_RE`.

## Notes
- NIT: plugins/factory/scripts/landing.py:325: `recover_unread()` re-reads and re-parses `decision.md` on every call, and `land_signals()` already parses it once for `read_proposals()`. Calling `read_recover()` once there would do both {refactor S low}
- Done well: one `recover_item()` words the item for the question, the preview and the commit, so those three can't drift apart. The tests cover the blank-line, nested-indent and unbalanced-brace edge cases.
- Open decision D1 (the builder's default: the refusal lists every uncovered path, not just five) is reasonable and I left it.
- Ran: no tests of my own; read `round-1.gate.md`.
