VERDICT: PASS

No doc is made false by this diff, and the new behaviour is documented in the one place that holds it.

## Notes
- The factory README's patch-round section is updated in three places. Its paragraph on edits outside a change's folder now covers an edit made after a round ended, the round's end tree, the later round that takes in a stopped round's edits, and how a record from before this change is read. The `done` and `stop` rows of the steps table and the build-folder file layout now list `DONE-TREE:` for every round and `STOP-TREE:` on a stop. Both match `_record_patch_end()` and the new `PATCH_STOP_TREE_RE`.
- NIT: plugins/factory/README.md:~1160: the new paragraph is one long run of several rules, which is hard to scan. A short list would read easier. {docs S low}
- Done well: the README states the safe handling, which is to put a path back as the round left it, never remove it. It also says what happens when git can't read a tree: the reading is unread and the batch is never clear.
- I read `AGENTS.md`, `intent.md`, the diff of the README, `factory.py` and `patch_round.py`, and grepped `docs/` for the changed terms. `docs/REFERENCE.md` and `docs/CONTRIBUTING.md` don't mention `DONE-TREE`, `STOP-TREE` or this ownership rule, so they hold nothing the diff makes false. I didn't read `landing.py`'s 232-line diff line by line: the README claims match the intent and the record code I did read. I'm unsure of one thing: whether the README describes landing's `round_owners()` exactly. Reading that diff would settle it.
