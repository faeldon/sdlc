# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- The board's old pattern matched any host whose name ends in `github.com`, so
  `https://notgithub.com/o/r` linked to GitHub's `o/r`. Read by the tracker's rule, it links nothing.
- The throwaway-repo check 2026-12-23-3 names is in the Verification of 532's spec, in history: a
  pull request whose body quotes a reference is merged, and the issue should stay open.
- [x] A task list's box between the marker and the reference (`Fixes:\n- [ ] #12`) is still sent → nit: 2026-12-24-14
  unquoted: the intent names list markers alone. Not tried on GitHub either.
