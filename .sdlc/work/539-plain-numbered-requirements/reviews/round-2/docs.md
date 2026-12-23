VERDICT: PASS

The rework doesn't make any doc line false, and it adds nothing a doc needs to say. `docs/REFERENCE.md` and `plugins/factory/README.md` still correctly describe a spec "with no `R<n>` item" as one whose `1.`, `2.` items are read as `R<n>`. The narrower matching in `REQ_SHAPE_RE` and `_plain_words()` covers edge cases below the level those docs describe. Round 1 kept no docs changes, so none needed checking.

## Notes

Both round 1 nits are still true:

- NIT: docs/REFERENCE.md:2818: the new sentence sits before "It is the second fixed edit of an approved spec beside `move`", so "It" now seems to point at `rewrite` or the plain number; write "`amend` is the second…" {docs S low}
- NIT: docs/REFERENCE.md:2818: the edited line, and `plugins/factory/README.md:995`, run well past the wrap width of the lines around them; rewrap them {docs S low}

**Done well:** the docs for plain-numbered specs and for `instruct --clear` state the behaviour once in each place a reader would look, and they match the code in the diff.

**Read:**
- The full `git diff` and `git status`, including the reworked `factory.py` and `tests/test_factory_loop.py`.
- `intent.md`, `plan.md`, `decisions.md` and my round 1 review. This Tier 1 change has no `spec.md`.
- The relevant passages of the four named docs and the factory README, found by search rather than read end to end.

**Commands run:** `cat`, `ls`, `git status`, `git diff`, `grep` and `sed`. I ran no tests or gate.
