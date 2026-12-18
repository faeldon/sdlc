VERDICT: PASS

The only doc line the diff made false is the AGENTS.md *Closing* sentence about the handoff and the lock. The diff already updates it.

- The old text said a handoff inherits the hold "through `LOCK_HELD_ENV`". The diff changes it to hold until the child's `Close` commit, with the parent asked via `LOCK_RELEASE_ENV` and letting go in `_hand_back()`. That matches the intent's outcome.
- `docs/CONTRIBUTING.md` (lines 68–74) only says close "has its own handoff". It says nothing about the lock, so it is still true.
- `README.md` and `docs/REFERENCE.md` don't mention the handoff's lock. The `REFERENCE.md` lock lines I checked (166, 755) concern the `pending` write and `inbox-commit`, which this change doesn't alter.

## Notes
- NIT: AGENTS.md:146-150: the *Closing* paragraph now reads a little heavy with two nested parentheticals. Splitting the sentence would help a reader. {docs S low}
- Done well: the AGENTS.md edit names the new env var and the function (`LOCK_RELEASE_ENV`, `_hand_back()`). It states the boundary ("until the child's `Close` commit") without repeating the code.
- Read: `AGENTS.md` (the diff), `intent.md`, `docs/CONTRIBUTING.md` (lines 55–80), and grep results over `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the lock and handoff terms.
- Not read: `spec.md`, `plan.md`, the `closing.py` diff and its docstrings. I judged from the intent and the AGENTS.md diff, so a docstring that still says the old thing would be outside what I checked.
