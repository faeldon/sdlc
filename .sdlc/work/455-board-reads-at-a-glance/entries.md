# 455-board-reads-at-a-glance — entries

## [2026-12-19-14] [nit] dur() has no unit above hours, so long waits read 751h 12m

Left undone by 455-board-reads-at-a-glance, filed as a nit when it landed: The page's `dur()` has no unit above hours, so a long wait reads `751h 12m` where `age()` would say `31d`. A Waiting on others row counting from a hold or an `opened:` stamp can be days old: it could read through `age()` past a day, the way the `created:` case already does. Left as it is: `dur()` is shared with the gate queue and the cards, and changing it is beyond what R7 asks.
See .sdlc/work/455-board-reads-at-a-glance/notes.md in its commit.

Theme: board
Paths: scripts/board.html
Cost: S
Value: low
Raised by: 455-board-reads-at-a-glance
