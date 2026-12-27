VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:360-364: The new text says `--eject` and `--stop` each name the `git -C <worktree> reset --keep <sha>` that puts the branch back by hand, and that `--eject` then names itself again. The code differs: `_left_way_on("eject")` ends "discard or change them in <tree>, then run train --eject <NNN> again" and has no reset. Only the patch-rounds eject refusal (`_rounds_way_on`) names the reset. Reword so the reset by hand belongs to the patch-rounds refusal and to `--stop`, and the left-edits eject refusal names only the edit-and-eject-again way on. The sentence further down that begins "the refusal names each path…" already says this correctly for the left edits.

## Notes
- NIT: plugins/factory/skills/land/resume.md:78: the "Every put-back keeps the landing's records…" line now runs past the wrap width of the paragraph around it. Re-wrap it. {docs S low}
- NIT: plugins/factory/README.md:362: "and `--eject` then itself again" is awkward. Say "and, for `--eject`, running it again". {docs S low}
- Done well: `resume.md` states the eject/stop split accurately and says plainly that `--stop` never points at an eject. The `train.py` docstrings name the 640 caller argument.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (grepped for put-back and eject/stop wording; nothing else is affected), the diff, and `intent.md` up to its Approach section. I did not run `--help` or any other command.
