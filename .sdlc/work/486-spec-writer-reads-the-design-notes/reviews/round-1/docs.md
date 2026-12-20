VERDICT: PASS

No doc is false after this diff, and none needs an addition.

- AGENTS.md now describes the seed path with `notes.md`: it is never committed, `open-seed` moves it to `.sdlc/reports/notes.md`, and `open-seed` refuses changed notes. That matches the `factory.py` diff, where `CHANGE_NOTES` points at the worktree's ignored `.sdlc/reports/notes.md`.
- `plugins/factory/README.md` adds `notes.md` to the seed folder listing, with the same destination.
- `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and the root `README.md` don't describe the seed folder's file list, so nothing in them went stale. The only `notes.md` mention in REFERENCE.md (line 561) is a different file, the change's own `notes.md`.

## Notes
- NIT: AGENTS.md:128: the new text cites the change number in prose (`486`). This is a style point only. Other entries in this file cite line numbers the same way. {docs S low}
- Done well: the AGENTS.md edit keeps the existing eight-writes structure. It also names the refusal rule and the destination once, with a pointer to the code.
- I read AGENTS.md, `plugins/factory/README.md`, `docs/REFERENCE.md` and `docs/CONTRIBUTING.md` (by grep), the 486 `intent.md`, and the diff of `factory.py`, AGENTS.md and the README. I did not read the skill and prompt diffs in full. Nothing else in the prompt's doc list refers to what they changed, so I didn't check them against the docs.
