VERDICT: CHANGES

- CHANGE: [context] AGENTS.md:116: it says there are "Seven" writes before a WAIT, each a named exception to confirm-before-writing. The rework adds another: `start --for build` on an approving hold that doesn't start writes `RELEASED:` into the change's `runs/held.md` before the build question (`cmd_start()`, `spend_hold()`, D5). Change "Seven" to "Eight". Before "Never a stash" (line 130), add: "And the factory's `start --for build` on an approving hold that doesn't start, which adds `RELEASED:` to the change's `runs/held.md`, vouched, before the build question: it only takes the earlier yes away, and never under autopilot (`cmd_start()`, `spend_hold()`)." At line 257, change "outside the seven above" to "outside the eight above".

## Notes

- NIT: plugins/factory/README.md:61: "returns once none of those changes is open" leaves out that `hold <NNN> --wait` also returns after `HOLD_WAIT` (about 110 minutes) while the hold still waits, or when the record is gone or the change has moved on. The build skill and `hold_wait()`'s docstring both say so. {docs S low}
- NIT: plugins/factory/README.md:66: "the base branch's factory config or gate changed" is not quite what the digest covers. `run_digest()` hashes only the run's fields from `factory.toml`, plus `[commands] check` and `[review] sensitive`. So a changed `sensitive` list also stops the release, and a change to an unrelated factory key does not. {docs S low}
- NIT: docs/REFERENCE.md:873: "`starts its approved run, with no question`" is what `status` and the board print once nothing is open. The build still asks if a wait was dropped or the run changed. For a `spec` approval, only the spec-writer starts, though the waiting line says "builds on its approved run". A short qualifier here would save a reader from expecting too much. {docs S low}
- NIT: AGENTS.md:347: the factory paragraph could point to the approving hold as a yes that starts a run later (`release_state()`, `plugins/factory/README.md`). Nothing there is now false, and `notes.md` already records this as left open. {docs S low}
- NIT: plugins/factory/README.md:67: the text on spending the yes speaks only of "A released hold". Running `/sdlc-factory:build NNN` while the hold is still waiting also spends it, because `released.starts` is false then too. A few words would warn the person that they need to answer the hold again. {docs S low}

**Kept change:** the test change was made. `test_the_run_fields_are_the_run_start_names` now sets a gate and a sensitive list. It asserts that `hold` accepts `start`'s digest, then refuses it once the list changes. I read the test but did not run it.

**Done well**
- The factory README's paragraph and its `runs/held.md` row both say that `start` spends the yes before a stop's question, which matches `cmd_start()`.
- The build skill tells the person that this new answer is the one that counts, and that a no leaves nothing approved.

**What I read**
- `build/round-3.md`, `decision-1.md`, `decisions.md`, `notes.md`, `spec.md` and my round 2 review.
- The diff of the docs, the two skills and the changed scripts, and the new test.
- `AGENTS.md`, from the copy in my context and the lines cited above.
- `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, by searches for hold and WAIT wording rather than end to end.
- I ran only `git status`, `git diff` and searches, not the gate or any tests.
