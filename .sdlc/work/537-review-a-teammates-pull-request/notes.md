# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

`remote.<name>.followRemoteHEAD=never` on the tracker's fetch is said for a git that would write the
remote's `HEAD` there. git 2.50 doesn't, so no test here goes red without the flag.

- [x] A remote whose URL uses an SSH host alias (`git@github-work:o/r.git`) isn't known as GitHub's, → seed: 2026-12-23-7
      so `review-pr` refuses there with "no remote of this checkout points at o/r". Read from
      `_remote_of()`'s pattern, not tried on a real one.
