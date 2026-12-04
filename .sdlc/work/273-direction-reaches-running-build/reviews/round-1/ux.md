VERDICT: PASS

The change has almost no interface. The only thing a person sees is the board card's track, where a `direct` step now labels the rework segment `directed`. The person's own route in is the factory build skill, which asks them for the direction and writes the `(person, direction)` line.

## Notes

- **Read:** `intent.md`, the spec's R-lines on directions, both board screenshots (1280 and 390), and `scripts/board.py` around the track labels (lines 560–603). I did not read the prompt files, `SKILL.md` or the factory code in full.
- **Screenshots:** the fixture has no card in the `direct` state, so I couldn't see the `directed` label rendered. The board builds that label the same way as `fixing` and `mending builder`, and those render as readable pills. At phone width the track wraps and the task is still doable.
- **Words:** "directed" is short and matches the `direction` and `direct` wording in the spec. It sits in the same place as the existing step labels, so a card mid-direction keeps its track, as spec R-line 119 asks.
- **States I couldn't see:** a direction the supervisor refuses, for example because the change has already finished, and what the person is told when they give one. Those live in the build skill's prose and in the script, which I didn't read.
- **Done well:** the label reuses the existing track, so a card steered mid-run doesn't change shape or lose its place.
