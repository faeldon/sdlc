VERDICT: PASS

The docs match the diff, and I found nothing to change.

- **`docs/REFERENCE.md`, A direct train (~line 626):** It states the new rule correctly. `yes, land directly` comes first for two or more changes. The plain `yes` comes first for one change, or on a base with no `[commands] check`. The `[git] pr_checks` clause matches `DIRECT_CHECKS_AFTER`. It also says the recommendation is never in the details, which matches the code, where `land_question()` only reorders the answers and `_recommended()` is called only from `land_short()`.
- **`plugins/factory/README.md` (~line 295):** It matches the diff.
- **`plugins/factory/skills/land/pr.md`:** The two dialog orders and the "quote `Recommended:` as given" instruction match `landing.py`. The "never on a clear batch" and `--way direct` guidance still holds.
- **`SKILL.md` and `AGENTS.md`:** Both still hold. The `SKILL.md` line on `--way direct` and `AGENTS.md`'s mention of a train's `yes, land directly` don't depend on answer order.

## Notes
- NIT: docs/REFERENCE.md:632: the edit left `On yes, land directly the train records … through sdlc.py close NNN` as one very long line, while the paragraph around it wraps at about 100 columns. Rewrapping it would keep the file consistent. {docs S low}
- Done well: the recommendation is described in the one place per doc where the rule lives. The README and `pr.md` point at the same behaviour without repeating the sentence texts, and the docs say the recommendation is no term of the approval.
- Read: `AGENTS.md`, `README.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `skills/land/pr.md`, `skills/land/SKILL.md`, `intent.md`, and the diff of `landing.py`. I didn't run any commands.
