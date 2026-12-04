VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/README.md:752: the same "ready to ship" wording the diff replaced elsewhere remains here: "the changes ready to ship and their order (`ready`)". Edit it to "ready to land" so the README is consistent with the lines changed at 60 and 72.

## Notes
- Both changes kept last round are made: line 60 now says `"ready to land"`, and lines 72–73 say "ready to land" and "the order to land them".
- NIT: plugins/factory/skills/build/SKILL.md:107: the line "it escalates, and with it the change. The landing's question shows them all, and `/sdlc-factory:decide NNN`" runs over the ~100-column wrap the rest of the paragraph keeps; rewrap it {style S low}
- Done well: the README diff is narrow and touches only the wording it set out to change.
- I ran no tests and no commands beyond grep, sed and `git diff` (reads only).
