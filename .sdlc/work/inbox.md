# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-28-37] [bug] A landing that can't reach GitHub closes changes without archiving them, and says nothing

When close starts and GitHub looks unavailable (`gh` not on PATH, or no github.com remote in
`git remote -v`), a base branch with `[archive] target = "github"` treats it as nowhere to archive:
close lands the change and writes a Close commit with no `Closes #N`. The issue stays open at its
first `stage:` label for good. The factory's train never reads close's `archive.kept_because`, so a
landing yes covers the skip unseen, and nothing later notices an open issue whose change has landed.
Fourteen did this between 2026-12-12 and 12-17 (#340–#407), and were closed by hand on 2026-12-28.
To see it: land a change with `gh` off PATH; its Close commit has no `Closes #N` and its issue stays open.

Severity: high
Paths: scripts/closing.py, plugins/factory/scripts/train.py
Theme: landing
