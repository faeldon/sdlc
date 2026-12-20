VERDICT: PASS

The kept change is made. `skills/status/SKILL.md:60` now says `stalled at <step> for <n> minutes: /sdlc-factory:build NNN`, which is the wording you asked for. The old `since HH:MM UTC` wording no longer appears in the skill. The only `since HH:MM` left is in `docs/REFERENCE.md:1044`, and that is about a different line, the `stopped: mending ...` message.

The skill's wording matches what the printer builds. `scripts/sdlc.py:14224` prints `stalled at {step} for {idle_for(...)}: `, and `board.py:796` prints the same words. `idle_for()` returns `25 minutes`, `2 hours` or `3 days`, and `an unknown time` when it can't read the stamps. So the skill's `<n> minutes` is only an example of the shape. The skill also says to quote the line as it is, so the model won't be misled.

I did not run the printer against a stalled change. This verdict rests on reading the skill and the code.

## Notes
- No `checks.md` exists in the change folder, so there is nothing to read or expect.
- I did not run the gate. Its record is `build/round-N.gate.md`.
- The spec names no end-to-end path. The closest check is that the skill text and the printer agree, which I did by reading both.

## Evidence
```
$ git grep -n -i "stalled" -- skills/status/SKILL.md; git grep -n "since HH:MM"
$ git grep -n "stalled at" -- scripts plugins | head
$ sed -n 55,66p skills/status/SKILL.md; git grep -n "for {.*} minutes\|minutes: " scripts/sdlc.py | head; grep -n "stalled" tests/*.py | head -20
```
