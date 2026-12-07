VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:61: "returns once none of those changes is open" leaves out that `hold <NNN> --wait` also returns after `HOLD_WAIT` (about 110 minutes) while the hold still waits, or when the record is gone or the change has moved on. The build skill and `hold_wait()`'s docstring both say so. {docs S low}
- NIT: plugins/factory/README.md:66: "the base branch's factory config or gate changed" is not quite what the digest covers. `run_digest()` hashes only the run's fields from `factory.toml`, plus `[commands] check` and `[review] sensitive`. So a changed `sensitive` list also stops the release, and a change to an unrelated factory key does not. {docs S low}
- NIT: docs/REFERENCE.md:873: "`starts its approved run, with no question`" is what `status` and the board print once nothing is open. The build still asks if a wait was dropped or the run changed. For a `spec` approval, only the spec-writer starts, though the waiting line says "builds on its approved run". A short qualifier here would save a reader from expecting too much. {docs S low}
- NIT: AGENTS.md:347: the factory paragraph could point to the approving hold as a yes that starts a run later (`release_state()`, `plugins/factory/README.md`). Nothing there is now false, and `notes.md` already records this as left open. {docs S low}

**For the person at the landing (not a docs finding):** D4's assumed default says the approving answer is offered only when the checkout's run fields equal the base branch's. From the diff, `_start_out()` and `cmd_seed_start()` offer it whenever there is a wait, with no such comparison. Check D4 against the code before confirming it. No doc claims the comparison happens.

**Done well**
- The `runs/held.md` row in the factory README now names `SEEN:` and says what it holds, which matches `cmd_hold()` and `release_state()`.
- The build skill now says the held run starts by itself only while the session stays open, and what to run otherwise. It also says to rerun the wait, with no new question, when the hold is only still waiting.
- The docstrings of `cmd_hold()`, `release_state()` and `hold_wait()` cover the reworked behaviour, including `released: null` for a removed folder.

**Kept changes:** none was a docs finding. The two code fixes and two UX edits are in the diff. For the eight test gaps, I confirmed the named tests or assertions are present, but did not judge whether each would fail on a broken build.

**What I read**
- `decisions.md`, `notes.md`, `build/round-2.md`, my round 1 review, and the spec's requirement lines.
- The diff of `docs/`, `plugins/factory/README.md`, the two skills and the scripts.
- `AGENTS.md`, from the copy in my context.
- `README.md`, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md` and `docs/PROCESS.md`, by searches for hold and held wording rather than end to end.
- I ran only `git status`, `git diff` and searches, not the gate or any tests.
