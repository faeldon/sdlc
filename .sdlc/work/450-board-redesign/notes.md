# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## The builder's look at the fixture

Screenshots of the fixture board (Chromium, 1440 px light and dark, collapsed, both drawers, and
390 px) taken during the build. The person's own look, which the spec's Verification asks for,
is still theirs to record here.

- Two layout faults showed and were fixed in `board.html`'s CSS: a collapsed card's pill shrank to
  one letter beside a long cost (the pill now keeps up to 60% of the line and the clock and cost
  are cut with an ellipsis), and the unshrinkable pill widened its grid column past the page
  (`.card-wrap` now has `min-width: 0`). In the change drawer a long note wrapped the file's name
  (`verified.m` / `d`); the note now drops to its own line instead.
- A collapsed card with no needs, live step, badge, clock or cost (a Planned card built by hand)
  shows an empty line under its title: R8's pill is "the first of these the card has", and it has
  none. Its top row and title say what it is.
