Both changes are real, and REFERENCE.md has no diff in the worktree. They fall outside `untouched`, since the diff changes the code the docs describe.

- KEPT: docs: C1: docs/REFERENCE.md:715-717: Needs-you stop list lacks the new `reask` ("rerun to ask an agent afresh") and `hand` ("ship it by hand") texts
- KEPT: docs: C2: docs/REFERENCE.md:698-701: `mending` is described only for a `mend` stop, but `MENDING_WAYS` now includes `reask`

## Notes
I read `scripts/sdlc.py` at `FACTORY_STOP_NEEDS` and `MENDING_WAYS`, and the docs lines the changes name. I ran nothing. The "Untouched" list in the prompt repeats the two changes' own text. I treated that as noise, not as a claim that they are untouched.
