- KEPT: security: C1: scripts/sdlc.py:11281: a trailer value that continues onto a second line splits into a separate log row, so unpacking five fields raises `ValueError` and `retro_due()` fails for the whole repo
- KEPT: docs: C2: AGENTS.md:237: the *Retrospectives* paragraph still says the window is bounded by the newest `Retrospective` commit. In `land = "pr"` mode it starts at `Sdlc-Counted`, and the paragraph doesn't mention the pull-request proposal
- KEPT: docs: C3: docs/REFERENCE.md:2193: "everything since the last `Retrospective` commit" and the line 2689 boundary wording are false in pull-request mode, where the window starts at `Sdlc-Counted`. Both need a pointer to *A retrospective's window* (REFERENCE.md:474)

## Notes
- I reproduced C1 in a scratch repo: a commit with `Sdlc-Counted: abc` followed by an indented ` def` line makes `git log` print the continuation as its own line (`abc` and then `·def`). That line has one field after splitting on NUL, so the unpack at line 11287 would fail.
- I ran nothing else. I didn't run the gate or the tests.
