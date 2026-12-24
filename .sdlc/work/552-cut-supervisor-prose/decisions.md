# Decisions

- [x] D1 (builder round 1, default): Compare the two diff-based checks with `"$SDLC_BASE"` instead of the `git diff --merge-base main` the spec's Verification names? Going ahead with `"$SDLC_BASE"` unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: `"$SDLC_BASE"` — stays correct when a landing train stacks this change on another; `$` is off the read-only list, so `precheck` holds the checks and the landing runs them
  - OPTION: `git diff --merge-base main` — `precheck` can run that comparison unattended, though the other checks would need rewriting without `$` too; it can fail as stacked, because it takes in the change below
  - WHY: `docs/REFERENCE.md` says a check that compares with where the change began names `"$SDLC_BASE"`, and a false failure in a train costs more than a held check
  - REASON: spec
- [x] D2 (behaviour round 1, finding): Step 1 no longer tells the supervisor to show the permission mode or `[ui]`'s `serve` and `paths`, and `start`'s `preview` (`build_preview()`) prints neither. They now appear only in `details`, which the person sees on choosing `show the details`, so a yes can approve starting the dev server without it having been on screen. The spec's Design allows this cut because `details` carries these terms, but the person may want to know before landing. → decided: seen at landing
