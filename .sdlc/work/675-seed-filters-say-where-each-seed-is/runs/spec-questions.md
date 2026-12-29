
**Resolved:**
- **When a seed leaves Not started:** once a seed draft holds it. The intent's own Outcome defines Not started as "no seed draft and no open change holds" the entry. The code already treats a draft as holding (`holds` in `next_up()`, 661), and `seed_command()` offers no command for a seed another draft holds. The other choice, leaving only once a change opens, would put back on the button a seed nobody can start. It's still your call; say so if you want the other reading.
- **Whether `status`'s `Ready to build` / `Needs a decision` groups change:** they stay, and `status` gets a separate `Not started · In progress` line in the board's words. The ranking is read by the status skill's step 10, `_groom_unranked()` and autopilot's `group`, and the intent's constraint keeps the ranking as it is. This differs from the notes, which proposed changing the groups (see the design notes below).
- **Whether `startable` stays:** it stays, unchanged. Nothing in `plugins/` reads it, but `status --json` documents it. Dropping it would remove a documented key for no gain, so the spec keeps it and adds `not_started` and `in_progress` next to it.
- **What the tag is called:** `unranked`, with the same rule groom's `unranked` already uses (a `decide` row with no `Priority:` line, `_groom_unranked()`), so the word means one thing in both places. One consequence: a `priority low` row isn't tagged, because it already shows `priority low`.
- **Whether the `Waiting` section stays:** it goes. Waiting rows sit in their theme's group, because Not started has to show them.

**Left for you:**
- **`■ Next up: N` keeps counting the ranked lines under it**, which can include rows a draft holds. So that header and the new `Not started` count can differ by the draft-held rows. The spec keeps the header as it is (see *Alternatives rejected*). Say if you'd rather it carried the not-started count.
- **Entries with no id:** R2 makes them rows of `status --all` and the drawer, where today they show only in the top ten. That changes `--all` a little for a register still holding pre-id entries. Without it, the count and the drawer could disagree.

**Design notes accounted for:**
- **The count covers every seed not started:** R1, R6.
- **The present filters confuse:** R7.
- **Three filters on one question:** R7–R9.
- **Ranking is a tag:** R10.
- **A draft takes a seed out of the count:** R1, resolved above.
- **`status` changes with the board:** partly taken. The count is R14 and `--all`'s waiting seeds are R15. Renaming its groups is not taken, as above, and is under *Alternatives rejected*. The intent leaves that question open rather than deciding it, so the notes and the intent don't conflict.
- **The notes' line numbers:** not used. `scripts/sdlc.py` moved while I read it, so the spec names functions only.

**Nits:** the prompt offered none and the intent names none, so none are taken in and the spec has no `Nits taken in:` line.

**Unread:** none. The notes name no image or file outside the repo.
