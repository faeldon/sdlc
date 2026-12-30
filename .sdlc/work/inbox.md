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

## [2026-12-30-6] [idea] A qualifying account may land directly under land = "pr"

A team wants owners to land directly while everyone else goes through pull requests, in one repo.
A new opt-in key on the base branch names the GitHub role that may also land directly. For such an
account, close's question keeps `yes` (propose) and adds `yes, land it directly`, which pushes the
built Close commit to the remote base before anything local moves. Everyone else is unchanged.
After: 2026-12-30-3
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

## [2026-12-30-11] [nit] `_config_at(main, trunk)` reads the bare branch name while the new check beside it reads `refs/heads/{trunk}`, so a tag with the base branch's name splits the two; read `refs/heads/{trunk}` in both

Raised by the security review of 679-broken-base-config-refuses-a-landing, round 1: scripts/closing.py:2239: `_config_at(main, trunk)` reads the bare branch name while the new check beside it reads `refs/heads/{trunk}`, so a tag with the base branch's name splits the two; read `refs/heads/{trunk}` in both

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 679-broken-base-config-refuses-a-landing (contract)
