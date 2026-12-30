# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-30-5] [idea] A local landing reads the remote before its merge

Under `land = "local"` close never fetches, pushes last, and a push refused because the remote
moved leaves a diverged base that no command repairs. Close and release call the shared sync first:
a base that is behind is brought up and the change refused as behind, a diverged base is refused,
an unreadable remote is a note.
After: 2026-12-30-4
Theme: landing
Raised 2026-12-30.

## [2026-12-30-8] [idea] A factory train may land directly under land = "pr"

The owner of a mixed repo lands through factory trains, so a direct landing that only works by hand
leaves them on pull requests. A train takes the landing way at its yes, records it in its state and
passes it to each close. Only a person's chosen yes lands directly; a self-approved batch and
autopilot always propose.
After: 2026-12-30-6, 2026-12-30-7
Theme: landing
Raised 2026-12-30.
