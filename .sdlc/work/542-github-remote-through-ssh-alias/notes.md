# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- `unavailable()` keeps its literal `github.com` search as the first reading and asks `ssh` only
  when that finds nothing, rather than replacing it as the Approach words it. The Outcome says
  nothing is refused that wasn't before, and a remote with a path that names github.com counted.
- [x] The board builds its issue links from the remote's URL by its own pattern (`GITHUB_RE` in → nit: 2026-12-23-22
  `scripts/board.py`, `_issue_base()`), so a repo reached through an SSH alias shows no issue
  links. Read from the code, not tried.
