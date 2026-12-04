
Resolved:
- **Wait for 243, or build alongside?** No need to wait: 243 is already in this branch. `scripts/sdlc.py` cites it ("243 R3" near line 5089, "243 R4" near line 5103), and so does `scripts/closing.py:664`. Close's and resolve's staging stay as 243 left them.
- **For -19: read backticked lines, refuse an ESCALATE whose reasons won't parse, or both?** Both. R9 to R11 read the two wrapped forms. R12 makes an ESCALATE with no readable reason a stop the approver mends once a round, so it never reaches `/sdlc-factory:decide` empty.
- **For -18: how ship tells "nothing in the change wrote this", and whether it refuses.** The change's own files are its folder, the `STATE_FILES`, and, in the factory, the newest build snapshot. Tracked edits are its diff, as today. A ship by hand refuses until every other untracked path is named with `--add` or `--leave`. The factory's landing leaves such a path out and names it in `left`.

Left for the person:
- **In a ship by hand, refuse (the draft) or leave the file out and name it.** Refusing means every new file in a ship by hand has to be named in Step 0, so `/sdlc:ship` shows a new list and its cases must be rerun. Leaving the file out needs no extra answer, but a new file the person forgot to name silently misses the commit, and the gate can't catch that.
- **A stray file the landing leaves in the worktree makes close's cleanup fail.** The draft keeps close untouched, as the intent's constraint asks: close reports `cleanup_failed`, and the person deletes the file and reruns close. The other choice is to have close remove what the landing listed as left, which would change close's cleanup.
- **The release impact.** I'd propose `patch`: the skill passes the new flag itself, so no host has to do anything differently. It is set at ship.
