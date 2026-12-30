I made the one kept change: the sentence in `docs/REFERENCE.md` now says the title and summary are rewritten "except on an issue someone filed or one a change has taken". That matches `_Run.retitle()`, which leaves those issues alone.

I rewrapped the rest of that paragraph to keep its lines under 100 characters; the wording there is unchanged.

Only that one doc paragraph changed this round. No code, test or list changed, so no test applied and I didn't run the suite again; the round's gate runs on it. The work is still uncommitted.

- KEPT (docs, `docs/REFERENCE.md:1509-1511`): changed "but on an issue someone filed or a change has taken" to "except on an issue someone filed or one a change has taken".

## Evidence

`sed -n 1508,1516p docs/REFERENCE.md | awk '{print length($0) ": " $0}'`: the new wording is in place and every line in the paragraph is 98 characters or fewer. `git diff --stat`: only `docs/REFERENCE.md` changed since round 1 (19 lines changed, up from 13).
