# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Noticed

- [x] `cmd_resolve()`'s conflict-marker refusal names `sdlc.py resolve <n> --continue` (and → seed: 2026-12-05-2
  `--abort`, for a ship by hand) as its way on, where its sibling refusals name `factory.py
  resolve <n> --continue, or eject <n>`: in a train, `sdlc.py`'s `--continue` finishes the rebase
  without the train's own record of the stack, so the factory's is the way on that works.
