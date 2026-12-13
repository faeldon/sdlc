VERDICT: PASS

## Notes

No nits. None of the four docs says how a `#` comment affects a call's parts, so the diff doesn't make any of them false.

- **Pointers still hold:** `AGENTS.md` (around lines 413–417) and `plugins/factory/README.md` (around lines 447–458) both send the reader to `plugins/factory/scripts/evidence.py`'s docstring for the citation rules. The diff updates that docstring in both places, the module's *Parts of a call* paragraph and `command_parts()`, so no further doc edit is needed.
- **Done well:** the updated docstring says that a comment's text is no part and that a line holding only a comment adds none. It also keeps the statements about heredocs and what keeps a call whole next to that rule. Both match the code in the diff and the new tests' expectations, which I read but didn't run.

**What I read:**
- the change's `intent.md`, `decisions.md`, `notes.md` and build report, and the round's gate record (round check, PASS); this Tier 1 change has no `spec.md` or `plan.md`
- `git status` and `git diff`
- `AGENTS.md`, from the session context
- the relevant sections of `plugins/factory/README.md` and the `evidence.py` docstring
- `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, searched for evidence, heredoc, chain and comment wording, not read end to end
