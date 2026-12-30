# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-30-8] [idea] A factory train may land directly under land = "pr"

The owner of a mixed repo lands through factory trains, so a direct landing that only works by hand
leaves them on pull requests. A train takes the landing way at its yes, records it in its state and
passes it to each close. Only a person's chosen yes lands directly; a self-approved batch and
autopilot always propose.
After: 2026-12-30-6, 2026-12-30-7
Theme: landing
Raised 2026-12-30.

## [2026-12-30-13] [nit] `_remote_tip()` should take the `ls-remote` line whose refname is exactly `refs/heads/<branch>`

Left undone by 685-local-landing-reads-the-remote-first, filed as a nit when it landed: pre-existing: scripts/closing.py:2421: `_remote_tip()` takes the first line of a tail-matched `ls-remote` rather than the line whose refname is exactly `refs/heads/<branch>`
See .sdlc/work/685-local-landing-reads-the-remote-first/notes.md in its commit.

Theme: correctness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 685-local-landing-reads-the-remote-first
