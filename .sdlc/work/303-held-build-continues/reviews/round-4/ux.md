VERDICT: PASS

## Notes

**Kept change and rework**
- The kept `AGENTS.md` change is made. It now says "Eight" writes before a WAIT, describes the `start --for build` write that spends a hold's yes, and says "outside the eight above".
- The `factory.py` rework records as `SEEN:` only the overlaps that don't hold. A change in the same code that opens while the dialog is up now blocks the release, and the person is shown its name and why before being asked again. This matches what the question told them.

**Read**
- Both screenshots, at 1280×800 and 390×844.
- `intent.md`, `spec.md`, `decisions.md`, my round 3 review, `build/round-4.md` and `build/round-4.gate.md`.
- In `factory.py`: `held_question()`, `release_state()`, `cmd_start()` and `cmd_hold()`.
- The build skill's hold and release text (by search) and `held_step()` in `sdlc.py`.
- The gate passed on its first attempt. The tail it recorded shows no test count.

**States the screenshots don't show**
- Neither screenshot has a held card, so I judged the waiting, released and plain-hold wording from `held_step()`.
- I judged the dialog, refusals and wait from the script and skill text. I ran nothing.

**Smaller findings**

These carry over from round 3. Their files weren't in this rework, and I didn't reread the README or the landing text this round.
1. Running `/sdlc-factory:build NNN` only to check on a hold that is still waiting also uses up the yes. The person learns this after it is gone, though they can approve again.
2. `plugins/factory/README.md` doesn't mention that still-waiting case.
3. If a landing can't read the released holds, the train's exit can look like nothing was released.
4. The land skill's report could say to run `/sdlc-factory:build NNN` only if the waiting session has ended.

**Done well**
When a held run can't start on its own, the person gets the reason in words, naming the change, and then a fresh question. An earlier yes never starts a run past something they didn't weigh in the same code.
