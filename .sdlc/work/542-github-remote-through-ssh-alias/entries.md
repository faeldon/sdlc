# 542-github-remote-through-ssh-alias — entries

## [2026-12-23-22] [nit] The board shows no issue links for a remote reached through an SSH alias

Left undone by 542-github-remote-through-ssh-alias, filed as a nit when it landed: The board builds its issue links from the remote's URL by its own pattern (`GITHUB_RE` in `scripts/board.py`, `_issue_base()`), so a repo reached through an SSH alias shows no issue links. Read from the code, not tried.
See .sdlc/work/542-github-remote-through-ssh-alias/notes.md in its commit.

Theme: robustness
Paths: scripts/board.py
Cost: S
Value: low
Raised by: 542-github-remote-through-ssh-alias
