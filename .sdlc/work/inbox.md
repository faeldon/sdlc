# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-30-4] [idea] Opening a change and ship's base start from the remote's base

`new`, `base` and `resolve` read only the local base branch, so a clone that hasn't fetched builds
and gates on a stale base and learns of it at landing. One shared step fetches the remote base and
fast-forwards the local one when it is only behind, never forced. It also covers the factory's
`fresh`, `open-seed` and a train's bring-up, which call those commands.
Theme: landing
Raised 2026-12-30.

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

## [2026-12-30-7] [idea] A train's begin syncs the base instead of asking for a hand pull

Under `land = "pr"` a train refuses to begin on a base that is behind and tells the person to run
`git pull --ff-only`; an autopilot run stops there. Give the shared sync a command of its own and
call it before the train reads its tip.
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

## [2026-12-30-9] [idea] Remove the remaining dead id-less register-entry guards in status and next_up

Left undone by 678-status-count-line-always-shows, carried forward when it landed: Other guards for an id-less register entry, outside `seed_command()` and `_next_themes()`, are as dead as the two this change removed, since `parse_entries()` makes an entry only from an `ENTRY_RE` heading: `_standings()`'s `if not e["id"]: continue`, `next_up()`'s `waits` (`ids[t] or f'"{t}"'`, 675 R3's quoted title), `cmd_status`'s `w['id'] if w["id"] else w['title']` for a waiting row under `--all`, and `tests/test_next_up.py`'s `_free_and_held()` keying by title. `rank`'s `if i["id"]` in `_next_themes()` is not one of them: a ranked `nits` line has no id.
See .sdlc/work/678-status-count-line-always-shows/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-11] [nit] `_config_at(main, trunk)` reads the bare branch name while the new check beside it reads `refs/heads/{trunk}`, so a tag with the base branch's name splits the two; read `refs/heads/{trunk}` in both

Raised by the security review of 679-broken-base-config-refuses-a-landing, round 1: scripts/closing.py:2239: `_config_at(main, trunk)` reads the bare branch name while the new check beside it reads `refs/heads/{trunk}`, so a tag with the base branch's name splits the two; read `refs/heads/{trunk}` in both

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 679-broken-base-config-refuses-a-landing (contract)

## [2026-12-30-12] [nit] /sdlc:survey refuses a bare path

`/sdlc:survey tests/test_train.py` fails with "unrecognized arguments": `sdlc.py survey` takes
a path only as `--paths <path>…`. The skill's hint says so, but the bare form is the natural
thing to type. Take bare paths as `--paths`.

Theme: skills
Paths: scripts/sdlc.py, skills/survey/SKILL.md
Cost: S
Value: low
Raised by: 676-survey-of-tests-and-structure (a session using the skill, 2026-12-30)
