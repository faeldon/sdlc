Writing the review now: the diff updates most of the docs, and two sentences are left that it made inaccurate.

VERDICT: CHANGES

- CHANGE: [context] AGENTS.md:173: it says `close_cleanup` "is the one thing close deletes beyond the change's own folder, worktree and branch, only behind the question's yes". Close now also removes filed design notes in the main checkout (`_step_remove_notes()` in `scripts/closing.py`), for seeds or bugs the change named whose entries the register no longer holds. Edit it to: "and, with the filed design notes of the entries the change retired (`_step_remove_notes()`, 545), it is all close deletes beyond the change's own folder, worktree and branch; the cleanup runs only behind the question's yes."
- CHANGE: [context] docs/REFERENCE.md:832: under *Output checks* it says the intent has "no line of the intent template's `<…>` prompts left in it", and line 833 says "no template prompt line" for the spec. `_scaffold_left()` now skips lines inside a code fence, so a fenced line that quotes a prompt is no longer a gap. Edit line 832 to "no line of the intent template's `<…>` prompts left in it outside a code fence", and line 833 to "no template prompt line outside a fence".

## Notes

**Nits:** none.

**Done well:** the new *Design notes* block in `docs/REFERENCE.md` covers filing, retiring, taking, dropping and landing in one table, and matches the code paths I read. `docs/FEATURES.md`, `docs/PROCESS.md`, the factory README and the seed-path sentence in `AGENTS.md` were updated in the same change.

**What I read:**
- The change's `intent.md`, `spec.md` and `plan.md`.
- The non-test diff, from the saved output of `git diff -- . ':!tests'`.
- The relevant parts of `AGENTS.md` and `docs/REFERENCE.md`.
- `grep` searches over the docs.

**What didn't run:** several `git diff` and `grep` commands exited 75 because the machine's slots stayed short. I covered the diff and the two findings with the saved output and direct file reads. I searched `README.md` and `docs/CONTRIBUTING.md` for the affected terms but did not read them in full.
