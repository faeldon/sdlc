# 280-evidence-cleanup — entries

## [2026-12-05-5] [idea] Vouch the runs/unrecorded note so an agent can't delete a failed-write line

Left undone by 280-evidence-cleanup, carried forward when it landed: `runs/unrecorded` is not vouched: a later agent session could delete a line naming an earlier run's failed write, after which a reply whose earlier record is vouched is judged on that record. A record whose first run failed is missing either way and stays a stop. Vouching the note (or keeping it in the git common dir) would close the gap.
See .sdlc/work/280-evidence-cleanup/notes.md in its commit.
Raised 2026-12-05.

## [2026-12-05-6] [idea] Retire EXIT_RE and the behaviour-finding exit reader once no prompt asks for an echoed exit

Left undone by 280-evidence-cleanup, carried forward when it landed: `EXIT_RE` now serves only `session_calls()`'s echoed exit and `sdlc.py`'s behaviour-finding reader; once no prompt asks for an echoed exit, both could go.
See .sdlc/work/280-evidence-cleanup/notes.md in its commit.
Raised 2026-12-05.
