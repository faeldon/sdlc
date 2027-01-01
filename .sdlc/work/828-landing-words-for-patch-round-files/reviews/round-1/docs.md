VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:1195: the closing clause "as on a put-back" is terse, so a reader may not see it means the unread-records signal. {docs S low}
- Done well: the README paragraph (about lines 1177–1195) and `patch-round.md` both describe the new "there before the round opened" wording. Both also explain why the first landing and a put-back differ, and both match the `landing.py` diff (`BEFORE_SAID`, `BEFORE_WAY`, `ROUNDS_UNREAD` at a first landing). The new docstrings in `landing.py` also state the difference.
- I read the intent, the diff, and `plugins/factory/README.md` around the changed lines. I also grepped the docs for the old "remove each" advice. `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `AGENTS.md` and the root `README.md` don't cover this behaviour, and nothing in them went stale. I did not run any code or tests.
