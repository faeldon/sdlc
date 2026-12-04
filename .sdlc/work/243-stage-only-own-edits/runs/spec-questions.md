
**Resolved from the code:**

- **Does the factory's `resolve` need this?** No. `fresh` only starts and aborts `sdlc.py resolve` (`factory.py:6426`, `6440`). The train's `--continue` is `landing.py`'s own, which already refuses edits outside the conflicted files by name.
- **Close: refuse, wait, or commit only its own edits?** Commit only its own edits, from `HEAD`'s copy. Refusing at the commit step would let a `File` commit land between the change and its `Close`. Waiting would sit on the lock that `inbox-commit` needs.
- **Does `conflict.md`'s abort rule change?** No. The case that set it off no longer refuses, and the refusals that remain now name what's blocking. `conflict.md` only gains a paragraph about `outside`.

**Left for you:**

- **`resolve --continue` stages the extra edits instead of refusing.** This is the opposite of the factory's rule. The spec stages them and names them in `outside` and `conflicts.md` for the review. If you'd rather refuse and name them, swap R1–R2 for a refusal listing the files. A needed edit outside the list would then always mean aborting.
- **The other stray staged edits.** `_close_commit()` still commits whatever else is staged in the main checkout's index, not only the register. The intent doesn't cover that, so this spec leaves it out. It could be its own seed.
- **No nits taken in.** The intent names two bugs to fix (`fixes:`) and no nits, so there is no `Nits taken in:` line.
