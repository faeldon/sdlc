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

## [2026-12-28-15] [idea] A builder's own check runs where it costs nothing

In 556-644 about 114 of builders' remote `factory.py check` runs never became a gate record (red,
or followed by an edit), about 57,000 runner-seconds, about $17.6 a window: more than test impact
selection would save. Run a builder's mid-round checks locally, or remotely only when the check is
the one the round's gate takes, so the remote's minutes go to records that count.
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

## [2026-12-28-21] [nit] `cmd_open_seed` should vouch before its move, as `record_session_start()` now does

Left undone by 654-session-starts-written-whole, filed as a nit when it landed: `cmd_open_seed` vouches after its move (factory.py, the intent's second open question): not this race, left as a later nit.
See .sdlc/work/654-session-starts-written-whole/notes.md in its commit.

Theme: correctness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 654-session-starts-written-whole
