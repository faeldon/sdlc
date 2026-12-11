VERDICT: PASS

The diff changes only files under `tests/`, plus the change's own folder. It adds no command, flag, key, path, default or behaviour. It removes nothing a doc describes. The diff has no deleted or renamed paths, and the prompt lists no stale lines.

I grepped `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the eleven test files the diff touches. None of them is named, so nothing there can have gone stale. I also saw no new invariant that a doc reader would need.

## Notes
- NIT: none.
- Done well: the change stays inside `tests/`, and it leaves `tests/test_factory.py` alone as the person directed. Both keep the docs' claims true without edits.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` (grepped, not read in full), `intent.md`, `git status` and `git diff --stat`. I scanned the diff for removed or added definitions (the `MOVE` regex and the `layout` parameter); none touches a documented surface. I didn't read `spec.md` or `plan.md`, or open the gate record.
