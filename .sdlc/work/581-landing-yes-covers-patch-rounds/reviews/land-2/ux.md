VERDICT: PASS

The change is mostly prose and scripts for the landing train. The only screen it touches is the board, so I judged it from the board's labels and the land skill's wording.

## Notes
- **Read:** the 1280px screenshot (the 390px one I did not open), `intent.md`, `plugins/factory/skills/land/SKILL.md`, and the patch-related parts of `scripts/board.py`. I could not run `git diff` (no shell), so I judged the rest of the changed paths from the intent and the skill text.
- **Not seen:** the screenshot is the shared fixture board, which has no landing-train patch round on it. I judged the new `patch` state from the code. It has its own label, `patching`. A stopped landing shows its hover text, "The landing stopped, and patch round N is running to fix it: wait for it." The card says "patch round N is fixing it, wait." Both say what is happening and what to do.
- **Landing report:** the land skill tells the person the next step for each outcome. It says what happened, and names `/sdlc-factory:build <NNN>` then `/sdlc-factory:land <NNN>` where a stop needs them. It also states the cap: up to 3 rounds per change, and a fourth round, a loop or changed terms stop the train.
- **Small point:** in the board code and the skill, "patch" means three things: the train's patch round, the `patch` impact value, and the person's `/sdlc-factory:build` patch round. The skill's context separates them. The `patching` label and the "patch round" wording are consistent.
- **Done well:** the train's patch round shows on the board as its own labelled state, `patching`, beside the stopped-landing state. The landing question's wording carries the cap, so the person sees what the one yes covers.
