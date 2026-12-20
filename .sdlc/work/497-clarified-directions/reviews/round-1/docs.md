Line 909 omits the new clarified-from line that status prints.

VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:909: The *Your instructions* paragraph says status prints each line's id, rank, words, names, condition and its how-to-check words. After this diff, `instruction_line()` also prints a `clarified from: <their words>` line before the how-to-check line, for a clarified instruction. Edit: add "a clarified line's `clarified from:` words" before "and its how-to-check words". Lines ~2517 of the same file already say the text prints `clarified from:`, so a pointer would be enough.
- CHANGE: [context] docs/REFERENCE.md:2478: The *Directions* bullet opens with "The person's words … are a direction, `- [x] R<n> (person, direction): <words>`". The same bullet now documents `--clarified`, but this opening still says the line holds only the person's words. Edit: say the line holds their words, or, with `--clarified`, a text they approved as shown. The sentences below already say the rest, so only this lead needs qualifying.

## Notes
- NIT: plugins/factory/README.md:~870: the paragraph wraps oddly. "…its session hasn't been" is followed by a short line, "session hasn't been", and then a line starting "sent". Reflow it. {docs S low}
- Done well: README.md, the FEATURES.md entries and orienting.md all describe `--clarified`, the `CLARIFIED FROM:` line and the refusal rules consistently. The explanation that only `tell` and the supervisor's `Edit` write the line is clear.
- I read the diff for docs/, the factory README and sdlc.py, plus `intent.md`. I also grepped README.md, AGENTS.md and CONTRIBUTING.md for stale wording about the person's words and `instruct`, and found none. I didn't read the factory skill or the prompt diffs in full. I didn't run the gate, as instructed.
