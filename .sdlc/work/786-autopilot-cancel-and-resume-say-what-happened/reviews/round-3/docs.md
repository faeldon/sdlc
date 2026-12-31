VERDICT: PASS

Both kept changes were made in `plugins/factory/README.md`.

- **Misplaced sentence (~2037):** "A busy file no process holds stops nothing." now follows "...and a later tick carries on." again. The new sentences come after it, and the paragraph is rewrapped at the file's width.
- **Cancel text (~2182):** the long lines are rewrapped. The text now says that a loop which reads the cancel and ends the run within `CANCEL_WAIT` leaves the cancel saying the run is cancelled (`CANCEL_DONE`). It says "nothing cancelled" only of a run that ended for another reason. That covers the point asked for last round.

## Notes
- The README says `--cancel` "answers `cancelling` only while a loop still holds the run". An earlier round showed the code can break that promise, but you settled it, so I don't raise it again.
- Done well: the new `--resume` and `--run` paragraph says the state is read again under the lock, and it covers the Windows breakaway fallback and the cancel-file precedence.
- I read the diff of `plugins/factory/README.md` only. I did not re-read AGENTS.md, README.md, docs/CONTRIBUTING.md or docs/REFERENCE.md this round. The change touches only the factory README, and the prompt lists no stale lines.
