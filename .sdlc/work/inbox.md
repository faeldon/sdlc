# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-28-13] [idea] Reviews run where they can catch something

In 556-644 the landing behaviour review fired once in 81 runs, ui and ux 0 in 38, patch reviews 0
in 41 and light-depth test 0 in 9. Run landing behaviour only where no full-depth behaviour review
ran or the rebase wasn't clean, no test review at light depth, a patch round's review only for the
roles its answers touch, and ui and ux as one reviewer run only when the screenshots show the change.
After: 2026-12-28-9
Theme: factory
Raised 2026-12-28.

## [2026-12-28-17] [idea] A round runs only the tests its changed files reach

A round's `--round` runs about 0.70 of the suite. Selecting, within it, only the tests whose
recorded files meet the change's paths, plus the shape tests and any test the map can't place,
on as many shards as the selected seconds need, takes it to about 0.60: about 1.6 min of wall a
round run (7.3 to 5.7) and $10-11 a window, with no measured escape beyond today's `--round`. The
map is rebuilt from the base branch at most daily; the landing tip keeps the full suite.
Theme: tests
Priority: low
Raised 2026-12-28.

## [2026-12-28-22] [bug] A read of a file outside the checkout waits for a machine slot

A read-only command an agent runs takes no machine slot (560), but only when every path it
names is inside the change's checkout: `slot_free()` judges paths by the acceptance checks'
read-only list, which refuses any outside it. So a builder's `cat /tmp/<log> | tail -5`,
peeking at its own check's output, takes a slot and waits behind CPU load ("cores reserved")
for minutes. A read should never wait for a slot, wherever the file is. Seen on 651's round 2.

Severity: low
Paths: plugins/factory/scripts/factory.py
Theme: factory
