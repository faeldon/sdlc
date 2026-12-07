VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:61: "returns once none of those changes is open" leaves out that `hold <NNN> --wait` also returns after `HOLD_WAIT` (about 110 minutes) while the hold still waits, or when the record is gone or the change has moved on. The build skill and `hold_wait()`'s docstring both say so. {docs S low}
- NIT: plugins/factory/README.md:66: "the base branch's factory config or gate changed" is not quite what the digest covers. `run_digest()` hashes only the run's fields from `factory.toml`, plus `[commands] check` and `[review] sensitive`. So a changed `sensitive` list also stops the release, and a change to an unrelated factory key does not. {docs S low}
- NIT: docs/REFERENCE.md:873: "`starts its approved run, with no question`" is what `status` and the board print once nothing is open. The build still asks if a wait was dropped or the run changed. For a `spec` approval, only the spec-writer starts, though the waiting line says "builds on its approved run". A short qualifier here would save a reader from expecting too much. {docs S low}
- NIT: AGENTS.md:347: the factory paragraph could point to the approving hold as a yes that starts a run later (`release_state()`, `plugins/factory/README.md`). Nothing there is now false, and `notes.md` already records this as left open. {docs S low}

**Done well**
- The factory README's hold paragraph and its `runs/held.md` row match the code: the `APPROVES:`, `RUN:` and `RELEASED:` lines, the ledger vouching, the plain typed hold, and `released` from `land --close` and `train --run`.
- The two quoted next-step strings in `docs/REFERENCE.md` match `held_step()` word for word.
- The `cmd_hold()`, `held_question()` and `held_step()` docstrings and the `hold` command's help text were updated along with the behaviour.

**What I read**
- `intent.md`, `spec.md`, `plan.md`, `decisions.md` and `notes.md`. D1–D3 are open builder defaults, and none changes what a doc should say.
- The diff of `docs/`, `plugins/factory/README.md`, the two skills and the scripts. I did not read the test diffs.
- `AGENTS.md`, from the copy in my context.
- `README.md`, `docs/REFERENCE.md` and `docs/CONTRIBUTING.md`, by targeted searches and excerpts rather than end to end. I searched for hold, held, approval and ledger wording and found no line this change makes false.
- `docs/PROCESS.md` and `docs/FEATURES.md`, searched for "hold".
- I ran only `git status`, `git diff` and searches, not the gate or any tests.
