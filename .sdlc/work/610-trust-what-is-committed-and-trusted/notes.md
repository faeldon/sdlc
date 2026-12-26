# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## 2026-12-26-31 was already done

`issue_drop()` has filtered its overflow comments by `register_github.TRUSTED` since 590's patch
round (its R1), with a test. Removing the filter turns that test red; nothing was built for it.

## `_post_once()`'s `there()` is kept

It is reachable: a verdict that lands and loses its answer stays `sending`, and nothing before
`_post_once()` reads GitHub fresh (unlike `_Run.once()`, behind `plan()`'s read). Under a lagging
listing `there()` can't see the post either, and the rerun posts it again: the record has no
`done` to stand in for it, as 587's test says of the one stopped write.

- [x] `there()` matches too much: `post_verdict()`'s is `number in verdicts(home)`, any verdict → seed: 2026-12-26-50
  on the issue, and `post_notes()`'s is `ident in seen["notes"]`, any notes for the entry. A run
  stopped after `sending` but before a *new* verdict (or new notes) was posted, on an issue that
  already holds an older one, reads the older as this one and never posts it. `there()` should
  compare the parsed verdict (or the notes' text) with what this call posts. Outside the named
  function, so left here.
