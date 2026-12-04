VERDICT: PASS

No doc this change touches now says something false. I read the diff for `approver.md`, `factory.py` (`RECOVER_RE`), `landing.py` and `tests/test_land.py`, then checked what the docs say about recovery.

## Notes
- The doc lines that mention `How to recover:` stay true. `docs/REFERENCE.md:135` says a commit carries it for each `irreversible` path. `plugins/factory/README.md:136` says an irreversible path with no proposed way back is left for `/sdlc:ship`. Neither describes the item's shape, so the change doesn't make them false. The new accepted shapes (brace list, glob with a note, steps indented under an item) are documented in `agents/approver.md`, where the approver reads them. A reader of the docs I checked doesn't need them said again.
- NIT: `plugins/factory/README.md:138`: it could add that an item whose subject covers no touched path also leaves the change for `/sdlc:ship`. This is the new refusal. `{docs S low}`
- Done well: the approver's instructions are updated in step with the script's new reading. `RECOVER_RE` gets a comment saying why the text after the colon is now optional.
- Read: `AGENTS.md`, `README.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `intent.md`, and the diff of the four changed files. I did not read `docs/CONTRIBUTING.md`. A grep for "recover" across the docs found nothing in it. I did not read the `landing.py` or test diffs in full.
