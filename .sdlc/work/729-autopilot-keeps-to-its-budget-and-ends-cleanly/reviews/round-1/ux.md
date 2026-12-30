VERDICT: PASS

This change has no page of its own. Its only visible surface is the board, and I judged the rest from the autopilot CLI text, the skill and the README.

- FINDING: The change gives the person two ways to end a left-over train, `/sdlc-factory:land` and `train --stop`. The `--cancel` output carries them only as a `train.ways_on` field. `summary()` doesn't include that field, so I found no sign it reaches `summary.md`. The skill step says `--cancel` "names any train it left", but it doesn't tell the model to repeat that to the person. I did not run anything, so I could not confirm what `--cancel` prints. If the person sees only the model's reply, the model should relay the line. That isn't a required change, but the skill's step after `--cancel` could say "tell the person which train was left and the two ways on".

## Notes

- **Read:**
  - The 1280×800 screenshot of the board. It shows no autopilot band, so it says nothing about the changed text. I did not open the 390×844 one.
  - `intent.md`.
  - The `autopilot.py` pieces `end_stopped()`, `TRAIN_WAYS_ON` and the `--preview` warning.
  - The skill's `--cancel` section.
  - The `autopilot` lines in `board.py`.
- **Not seen:** The board's autopilot band (the running figures behind `_autopilot_running()`) isn't in the screenshot. I judged it from its code and the intent: the board now counts landed changes' cost, and no text there changed.
- **Preview warning:** "a train of … is under way, begun by X: autopilot begins no train past it; /sdlc-factory:land finishes it, or train --stop puts it back". It says what is wrong and gives two ways on, in the person's terms. It shows while the person is still there to act.
- **Refusal text:** "an autopilot run is under way: --run resumes it, or --cancel ends it". Each option names its command.
- **Terminology:** "crash", "ended as cancelled" and "stopped" are used consistently across the skill and the code.
- **Done well:** A crashed run can now be ended. The change names the train it left instead of touching it. Both ways on are given, and `--cancel` still starts, stops and lands nothing itself.
