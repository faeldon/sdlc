VERDICT: PASS

All three kept changes were made, and so was the nit handed to the builder.

- **`seed.md` S4:** the run is shown before the seed's question again. When the cut preview ends in "… more lines", it says to show `details` whole and each role's model from `models_at`. `start` does return `models_at` and `mode`.
- **`checks.md`, *Orienting keeps its reads and its pointer*:** the lines are now joined before the grep, so a rewrap can't fail it.
- **Factory README, *Built on current code*:** it now matches Step 1 of the build skill. It says what moved and the undo, or how far behind a held run is.
- **`SKILL.md` Step 1:** it now names what `preview` leaves out: `mode`, and `ui`'s `serve` and `paths`.

## Notes

- NIT: plugins/factory/prompts/orienting.md:36: the file sends the reader to `factory.md`, which says "run nothing more" and "Never a change's folder". The base said the supervisor's reads and how-to-check commands override the report. Only the how-to-check case is still said, so a few words saying the four reads come on top would settle it. {docs S low}

**Done well:** the `seed.md` fix allows for `start` returning a seed's preview already cut, and says where to get the models, which `details` doesn't list.

**What I ran:**
- I ran no tests. I read the round 2 gate record, which is a PASS with `Scope: round`.
- Most of my shell commands exited 75 because memory stayed short, and only one `grep` of `factory.py` ran.
- I therefore reviewed the reworked parts as the files stand, using `Read`. I did not see `git diff` or `git status`, so I haven't confirmed that only the four named paths changed.
