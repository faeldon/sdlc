VERDICT: PASS

This round only changes a test: `test_a_reason_changes_no_stop_hold_or_signal` now compares the verdicts readings without `head`. No doc names that test or the `head` field, so nothing a doc says is false.

I also read the whole diff for docs, as you asked. The `docs/REFERENCE.md` and `plugins/factory/README.md` additions match the code and the new `by_role`, `by_round` and `by_reason` figures, and no stale line shows. I didn't run the code to confirm those claims, and I didn't look for more reason-related doc lines beyond these two files.

## Notes
- Done well: the reasons are documented once in the factory README, which says plainly that a reason decides nothing. REFERENCE.md covers only the retro figures.
- Docs read: `docs/REFERENCE.md` and `plugins/factory/README.md` (their diffs), and `build/land-2.md`. I ran no commands beyond `git diff`.
