VERDICT: PASS

The docs still tell the truth after this diff. Only `AGENTS.md` needed edits, and both edits match the new tests in `tests/test_modules.py`:
- The *Writes before a WAIT* paragraph no longer says a plain `git grep` prints the whole list. It now says the test compares the list both ways.
- The *Updates* paragraph's "writes with no WAIT" wording now says the same.

The other docs I read (`README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`) have nothing about these tests, so I found nothing stale in them. A grep for `git grep` near the write-before-WAIT wording turned up no other copy of the old claim. The diff touches tests only and changes no script, so no command, key or default changed.

## Notes
- NIT: AGENTS.md:~131: the phrase "a plain `git grep` misses some" gives no count, and the intent says four of the 19. {docs S low}
- Done well: both `AGENTS.md` edits are small and say the test compares both ways. The two paragraphs word it the same.
- Read: `intent.md`, the `AGENTS.md` diff, `git diff --stat`, and a grep of the named docs. I did not read the new test code in depth.
