# 537-review-a-teammates-pull-request — entries

## [2026-12-23-7] [idea] review-pr refuses a remote that uses an SSH host alias

Left undone by 537-review-a-teammates-pull-request, carried forward when it landed: A remote whose URL uses an SSH host alias (`git@github-work:o/r.git`) isn't known as GitHub's, so `review-pr` refuses there with "no remote of this checkout points at o/r". Read from `_remote_of()`'s pattern, not tried on a real one.
See .sdlc/work/537-review-a-teammates-pull-request/notes.md in its commit.
Raised 2026-12-23.
