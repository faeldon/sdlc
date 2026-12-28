
Open questions resolved:
- **A change past its merge, rerun while GitHub is unreachable: refuse, or finish locally with the archive owed?** I went with refusing (R3), which is your leaning and the intent's own *Adds or removes* (`github` takes the refusal branch the other targets use, and that branch refuses past-merge reruns too). It doesn't fully fit the intent's constraint that such a close "must still be able to finish": it can finish only once GitHub is back. It leaves the state a failed archive step already leaves today. If you'd rather a landed change always finishes, the other choice is to finish local steps with a `kept_because` and an issue left open, which brings back a quieter form of this bug.
- **An `Sdlc-Archive: skipped` trailer for target `none`?** Not taken: the `Close` commit's own tree holds `target = "none"`, so history already says why. Rejected under Alternatives. Say if you want it anyway.

Left for you:
- **Should `status`, `retro` or triage's intake list an open `sdlc`-labelled issue whose change has a `Close` or `Drop` commit?** Out of this spec. It would be new code, and in `status` a GitHub read (cached like CI's) to catch misses from before this fix. Your fourteen known ones are already closed.
- **A train that stops here shows the train's generic way on, "fix what it says in NNN's worktree".** For this refusal the fix is the environment, not the worktree. Close's own words say so, so I left `train.py` alone, as the intent asks. Rewording it would be a small change in a `sensitive` file.

Design notes accounted for:
- **You decided to close the fourteen issues as completed, and to file this bug.** Both are done and need no requirement.
- **"Refuses at close or asks":** refusing is R1 to R5. Asking is rejected under Alternatives.
- **Train reports `kept_because`:** rejected under Alternatives, since nothing is skipped for `github` any more.
- **`Sdlc-Archive: skipped` trailer:** not taken (above).
- **`status`/`retro` sweep:** left open (above).
- **Notes and intent:** they don't disagree. The notes' "or asks" is an option the intent didn't take.
- **Unread files:** the notes name no image or file I couldn't read. The run transcripts they mention are on the other machine and were never named for me to read.

Nits:
- **2026-12-28-35** ("Carry the light listing in train tests that overwrite config.toml whole", M, theme tests, `tests/test_train.py`): left. It costs M, isn't about landing, and this design doesn't edit `tests/test_train.py`; R6's test goes in `tests/test_land.py`.
- No nits taken in, so the Requirements section has no `Nits taken in:` line.
