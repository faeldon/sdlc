
**Open questions I resolved**

- **Who removes a retired seed's notes?** `inbox-commit`, after its commit succeeds (R4). It already knows which entries it retired, and the skills need no `rm` rule.
- **One shared file, or notes for each seed?** Notes for each seed, repeating what they share, as your notes say. The join drops a text it already holds whole.
- **Does `seed` copy the filed notes, or does the supervisor rewrite them?** `seed` copies them (R10). The filed ones stay until `open-seed`, so a `no` at the build question loses nothing.
- **Does `/sdlc:intent` move the notes itself?** No, it runs a new command, `take-notes <NNN>` (R6). That works from any checkout and reads the seeds from the written intent.
- **What happens when the change is dropped?** The notes go back to each seed before the drop is recorded (R8). A group's seeds each get the whole text.

**For you to decide**

- **Close removing leftover notes (R9).** Autopilot builds from the entry alone, so its seeds' notes would otherwise stay in the main checkout for good. Fixing that touches `scripts/closing.py`, which gets the deep review. Without R9 the change is smaller, and those ignored files pile up unread.
- **`/sdlc:spec` reading the notes (R21).** The intent's file list leaves this skill out, but its Outcome says the spec runs read the notes, and today the hand one doesn't. Without R21, notes moved by `/sdlc:intent` reach only a factory spec run.
- **Editing an existing entry.** Discussing a filed seed again and editing it writes no notes, since the intent says "each new entry". If you want edits covered, that is one more requirement.

**Nits**

- Taken: 2026-12-23-16, cost S, in `scripts/sdlc.py`, which this change edits (R24). It has nothing to do with seed notes, so say so if you'd rather keep it out.
- Left: none.

**Design notes**

- The one part not taken is the grilling row of the table, which is seed 2026-12-23-13. Every other decision is a requirement or under Alternatives rejected.
- The notes and the intent don't disagree. The notes say close removes the notes with the worktree, which is true only of notes that moved there; R9 covers the rest.
- They name no image or file I couldn't read.
