# Decisions

- [x] D1 (builder round 1, default): Fix the deploy drawer's bug in this change, or carry it forward? Going ahead with carrying it forward, the test a strict `xfail`, unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: carry it forward — keeps the intent's "`scripts/board.html`'s behaviour doesn't change"; the drawer stays broken until the next change
  - OPTION: fix it here — a one-word edit (`d-needs` to `d-yours`) and the `xfail` comes off; it changes product behaviour in a change scoped to tests
  - WHY: the intent's constraint rules out a behaviour change, and either choice is quick to reverse
  - REASON: scope
- [x] D2 (builder round 1, finding): Clicking a deploy card on the board opens nothing, and the board then misses a change. `paintDeploy()` in `scripts/board.html` writes to `#d-needs`, which 457 renamed `#d-yours`, so it throws. The next poll with a changed state then fails partway, and the one after says `live` over columns that never took the change. The old source-text test passed throughout. → decided: seen
- [x] D3 (behaviour round 1, finding): Several behaviour checks that were `portable` are now `needs_node` tests without that mark, so CI's Windows job no longer runs them (the render key, focus after a rebuild, the empty column, the subtitle, the deploy drawer among them). `.github/workflows/check.yml` is unchanged, as the intent asks, but Windows coverage of these behaviours is narrower than before. → decided: seen
