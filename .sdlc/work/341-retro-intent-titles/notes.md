# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## The gate's one red test

The full run (`factory.py check 341`) passed 5505 tests and failed one,
`tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist`. It fails alone
too, at close's `Close` commit: `cannot run gpg`. The test runs the script on a PATH holding only
`git`, `uv` and `python3`, and this machine's global git config sets `commit.gpgsign = true`, so
git can't find `gpg` to sign. Nothing this change touches is on that path; it is the machine's
config meeting a test that doesn't isolate git's.

- [x] `test_adoption.py`'s narrowed-PATH tests could run git with `commit.gpgsign=false` (or → seed: 2026-12-12-10
  `GIT_CONFIG_GLOBAL` pointed at an empty file), so a signing setup on the machine can't fail
  them.
