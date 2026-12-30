I put 689 first, 720 second and 718 last. That moves 720 ahead of 718; 689 stays where it was.

- **689 goes first.** Both other changes overlap it: 718 through `docs/REFERENCE.md` and 720 through `scripts/sdlc.py`. 718 and 720 don't touch each other's paths, so 689 is the only shared base.
- **720 goes second.** It is small (+30 −4) and edits only `scripts/sdlc.py` and its own test file.
- **718 goes last.** At +173 −33 it is the largest change, so it stacks on top.

None of the three touches a sensitive path or depends on another, so this order breaks no dependency. No change has become ready since the train began, so there is nothing to add.

RULING: ORDER 689-paid-evals-in-setup-and-the-real-reply-rule, 720-hand-gate-says-it-waits-before-giving-up, 718-workflow-agents-are-counted-in-what-a-session-cost
WHY: 689 is the one both others overlap (718 on docs/REFERENCE.md, 720 on scripts/sdlc.py), so it goes first; 720 is small and next; 718 is the largest and goes last; no dependencies or sensitive paths constrain the order
