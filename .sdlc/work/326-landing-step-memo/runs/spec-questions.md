
Questions resolved:

- **Is emptying the memo beside each direct write enough, or should the writes go through `_git_call()`?** Neither as asked. One runner in `landing.py`, `_git_run()`, empties the memo by `_git_class()`'s own rule and passes `input`, `env` and bytes through. R2's AST test holds every git call in `landing.py` to it. `_git_call()` isn't widened, because the writes need stderr, input and env that its `(code, stdout)` answer and memo key don't fit (Alternatives rejected).
- **Does `land --close` already empty the memo through `_sdlc()`, or does its own rebase need the same treatment?** `_sdlc()` forgets before `sdlc.py close` runs (factory.py:8252). But the train's `rebase -q --onto` at landing.py:2102 runs before that, through a direct `subprocess.run`. Today nothing reads git between that rebase and `_sdlc()` (only `write_train()`, a file write). Even so, it goes through `_git_run()` like every other write, so a read added there later can't go stale.
- **Something the intent didn't raise:** inside `gate --land`, the host's check and the slot wait are two more places where refs can move unseen. R4 empties the memo at both. The ledger needs nothing: it is read from disk, never through the memo.

Left for the person:

- **Whether the build round's gate, `resolve --onto` and `accept` should open a memo too.** This spec leaves them out to stay inside the intent's four steps. Taking them in would add more savings and more test surface in the same sensitive file. Leaving them keeps this change's review to the four steps the intent names.
- **The figure for `STEP_GIT_BOUND`.** It can only be measured from a build, so the builder sets it from the measured count with headroom, below the count without memos, and records both counts in `notes.md`. If you want a target in advance (for example, "under half the count without memos", as 310 set for the readings), say so and it becomes R6's bar.
