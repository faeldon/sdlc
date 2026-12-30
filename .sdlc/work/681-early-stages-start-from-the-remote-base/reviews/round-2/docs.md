VERDICT: PASS

The kept change is done. `docs/REFERENCE.md:345-346` now says the base is also left where it is "in the plugin's own repo, a pull that would change code the running process loads, which it leaves to the printed hand command". A host reader can now see why `left` appears there. The wording follows the edit I proposed.

I did not re-run the code check behind that sentence. It rests on my round 1 reading of `closing.py`.

## Notes
- NIT: docs/CONTRIBUTING.md:0: not edited, and I found no mention of the pull and no stale line. A line under *When a change lands* would only be a pointer, so it is optional. {docs S low}
- NIT: plugins/factory/README.md:2076: "681:" is wedged mid-sentence, and the line is now very long. The sentence would read better with the number moved into parentheses or dropped. {docs S low}
- NIT: skills/ship/SKILL.md:71: The paragraph is dense. The new `pull` sentence is correct but hard to scan. {docs S low}
- Done well: the new paragraph says what the pull does and what it never does (forced, rebased or stashed). It lists each case that leaves the base alone, names the `pull` JSON fields, and says nothing is printed when the remote isn't there.
- Read: docs/REFERENCE.md around line 337, and `git diff --stat`. I did not re-read the other docs or the full diff this round, because the rework touched only REFERENCE.md.
