VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:~1867-1880 (the `■ Pull requests no change owns` paragraph): It says a bot's and a fork's are "the person's, listed first", and that anyone else's reads `waits on its author` or `waits on review`. `_unowned_step()` doesn't do that.
  - A fork's pull request that conflicts, has changes requested or has failing checks gets `waits on its author`. It isn't the person's, and it isn't listed first. Only a bot's gets `fix or close it on GitHub`.
  - A member's pull request that is approved with auto-merge off gets `waits on its author to merge it`, which the paragraph doesn't list.
  - Edit: say that a stopped fork's waits on its author like a member's. Add `waits on its author to merge it` to the member steps.

## Notes
- NIT: docs/REFERENCE.md:~446-452: the reflowed paragraph leaves a short line (`keeps them in`) and a very long one. {docs S low}
- NIT: docs/REFERENCE.md:~1713: the `sdlc.py sync` sentence now sits on a long line after the new `pull_requests` sentence. {docs S low}
- Done well: CONTRIBUTING's tracker contract, FEATURES, the status and triage skills and the `intake` JSON description all match the code. They are consistent about what is counted and what is listed, and about the person-first ordering.
- I read the diff of the docs and skills and the `sdlc.py` hunks. I didn't read the tracker, board or pr_reading code in detail, and I ran no commands.
