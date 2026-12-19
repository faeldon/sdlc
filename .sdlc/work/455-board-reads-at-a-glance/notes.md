# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Seen while building

- [x] The page's `dur()` has no unit above hours, so a long wait reads `751h 12m` where `age()` → nit: 2026-12-19-14
  would say `31d`. A Waiting on others row counting from a hold or an `opened:` stamp can be
  days old: it could read through `age()` past a day, the way the `created:` case already does.
  Left as it is: `dur()` is shared with the gate queue and the cards, and changing it is beyond
  what R7 asks.
