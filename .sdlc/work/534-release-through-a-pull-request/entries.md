# 534-release-through-a-pull-request — entries

## [2026-12-23-5] [idea] Release deletes the sdlc-release branch a closed pull request left behind

Left undone by 534-release-through-a-pull-request, carried forward when it landed: A release whose pull request was closed, then made locally with the key back at `local`, leaves `sdlc-release` on the remote. A later release through a pull request refuses it and names the command that removes it; release could delete it itself, with the lease.
See .sdlc/work/534-release-through-a-pull-request/notes.md in its commit.
Raised 2026-12-23.

## [2026-12-23-6] [nit] the new stray-file refusal also catches the release's own leftovers.

Raised by the code review of 534-release-through-a-pull-request, round 2: scripts/closing.py:446: the new stray-file refusal also catches the release's own leftovers. If `after_bump` creates and stages a new file, and it, `prepare` or the commit then fails, the file is put back as untracked. The next run refuses it as "here untracked before the release" until someone removes it by hand; `tests/test_release_pull_request.py:322` does exactly that. When putting the files back through a pull request, delete the files the command created (tracked changes now, neither in `HEAD` nor in the untracked set from before it ran), or have the failure message say to remove them.

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 534-release-through-a-pull-request (correctness)
