
**Resolved**

- **Does a re-rank or a close need its own question?** Yes. The intent's Outcome puts each behind its own yes. If you'd rather your typed command be enough for those two, say so and R5 loses two of its four questions. The cost of keeping them is one more tap each time.
- **Does the supervisor ask in place, or point you to the command?** It asks in place. Your notes say plain words must not need retyping, and the build skill already holds every tool it needs.
- **Should the board mark ranked lines apart?** It already does: `instructionsBand()` shows `#<rank>` on each ranked row, and ranked rows come first. Only the title and its screen-reader label change.

**Where the draft departs from the notes**

- The notes word the question as `Record this as S<n> …?`. The draft leaves the number out, because the script assigns it only when it writes the line and `--list` doesn't show closed lines. You see it right after the yes. Showing it earlier would need a change to `factory.py`, which the intent rules out.
- All the other decisions in the notes are in the spec, as requirements or under *Alternatives rejected*.

**Found while reading**

- `factory.py instruct` records any check or name file left over from an earlier run that stopped, without anyone seeing it. R6 covers this from the skill's side.
- `scripts/retro.py` also needs an entry for the new skill, which the intent's file list doesn't mention (R13).

**Left for you**

- **What should a typed command do when the words need a hold?** Outside a supervisor session, the draft names the step and stops until you say it's done or ask for the line alone. The alternative is to record the line straight away with a warning that it stops nothing. That is quicker, but you could end up with a "hold" that holds nothing.
- **Is one question per ledger line right?** Re-ranking three lines asks three times. One question for several lines would be faster, but a single yes would then cover several changes.

No nits were offered or named, so none is taken in. The notes name no image or file I couldn't read.
