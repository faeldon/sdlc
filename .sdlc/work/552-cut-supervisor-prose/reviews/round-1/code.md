VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/skills/build/seed.md:78: S4 no longer says to show the run before the seed's question. The base had "then the run, as Step 1 shows it for a change". `seed_preview()` puts the intent's Problem and Outcome and the spec's Requirements ahead of `build_preview()`'s lines, then cuts at 40 lines. On most Tier 2 seeds the gate, rounds, models and `max_runs` are therefore cut from the dialog and now appear nowhere else; the cut line even says "shown above". The person is asked to approve a run they weren't shown. Put the step back after "the draft and its questions", for example: "then the run, as `start`'s `preview` prints it (what the cut preview leaves out included)". Since the dialog preview is the cut text, have the sentence say to print `details` or the uncut run lines if `preview` itself ends in "… more lines".

## Notes

- NIT: plugins/factory/skills/build/SKILL.md:181: "the run, as `start`'s `preview` prints it" omits the permission mode and `[ui]`'s `serve` and `paths`, which the base showed before the question "since the dev server runs unasked". `build_preview()` prints neither. Both are only in `details`, which the person sees only on asking. One clause naming `mode` and `ui.serve` would keep the fact. The spec's "`details` and `preview` already print" allows the cut, so this is a judgment call. {robustness S med}
- NIT: plugins/factory/prompts/orienting.md:36: the file sends the reader to `factory.md`, which says "run nothing more" and "Never a change's folder". The base said the supervisor's reads and how-to-check commands override the report. Only the how-to-check case is still said, so a few words saying the four reads come on top would settle it. {docs S low}

What is done well:
- The guard and command tests were written as nets before the cut. They hold each guard in its own file and pin the exact command set.
- The build `SKILL.md` ceiling came down to the size reached.
- The README and `docs/FEATURES.md` now describe `orienting.md` as it stands.

What I checked:
- I read the full diff against the spec's tables and, for the facts that were cut, against `cmd_start()`, `build_preview()`, `seed_preview()`, `loop_state()` and `skills/status/`.
- I took the gate's result from `build/round-1.gate.md`: PASS, `./check.sh --round`, scope round. I ran no tests and no `checks.md` section.
- Some of my shell reads exited 75 because the machine's slots stayed short. I read those files another way, so nothing the verdict rests on is missing.
