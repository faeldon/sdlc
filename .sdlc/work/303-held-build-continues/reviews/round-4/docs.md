VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:61: "returns once none of those changes is open" leaves out that `hold <NNN> --wait` also returns after `HOLD_WAIT` (about 110 minutes) while the hold still waits, or when the record is gone or the change has moved on. The build skill and `hold_wait()`'s docstring both say so. {docs S low}
- NIT: plugins/factory/README.md:66: "the base branch's factory config or gate changed" is not quite what the digest covers. `run_digest()` hashes only the run's fields from `factory.toml`, plus `[commands] check` and `[review] sensitive`. So a changed `sensitive` list also stops the release, and a change to an unrelated factory key does not. {docs S low}
- NIT: docs/REFERENCE.md:873: "`starts its approved run, with no question`" is what `status` and the board print once nothing is open. The build still asks if a wait was dropped or the run changed. For a `spec` approval, only the spec-writer starts, though the waiting line says "builds on its approved run". A short qualifier here would save a reader from expecting too much. {docs S low}
- NIT: AGENTS.md:347: the factory paragraph could point to the approving hold as a yes that starts a run later (`release_state()`, `plugins/factory/README.md`). Nothing there is now false, and `notes.md` already records this as left open. {docs S low}
- NIT: plugins/factory/README.md:67: the text on spending the yes speaks only of "A released hold". Running `/sdlc-factory:build NNN` while the hold is still waiting also spends it, because `released.starts` is false then too. A few words would warn the person that they need to answer the hold again. {docs S low}

**Kept change from last round: done.**
- AGENTS.md now says "Eight" writes before a WAIT.
- The new sentence about `start --for build` sits before "Never a stash", worded as asked.
- The later cross-reference now says "the eight above".
- The sentence matches `cmd_start()` and `spend_hold()`: it adds `RELEASED:`, vouched before the write, only when the hold doesn't start, and never under autopilot.

**This round's code rework makes no doc false.** `SEEN:` now records only the waits whose `hold` is false. That matches the factory README's "the overlaps the yes was told the train absorbs".

**Done well:** the AGENTS.md addition states the limit that makes this exception safe (it only takes the earlier yes away) and names the two functions that enforce it.

**What I read:**
- The AGENTS.md, `docs/REFERENCE.md` and `plugins/factory/README.md` diffs.
- `decisions.md` and `build/round-4.md`.
- `release_state()`, `cmd_start()`, `spend_hold()`, `hold_release()` and `hold_wait()` in `factory.py`.
- A grep of the docs for leftover "seven" counts; the only hit is an unrelated "seven days".

I did not re-read `README.md` or `docs/CONTRIBUTING.md` this round. The rework touched neither, and earlier rounds passed them. I did not run the gate or any tests.
