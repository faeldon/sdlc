# 543-release-removes-a-closed-proposals-branch — entries

Retire 2026-12-23-6: taken in by 543-release-removes-a-closed-proposals-branch

## [2026-12-24-9] [idea] Keep a leftover commit known as release's own when a proposal is killed before its record is written

Left undone by 543-release-removes-a-closed-proposals-branch, carried forward when it landed: A proposal that replaces a leftover commit, killed between moving `refs/sdlc/proposed/sdlc-release` to its new commit and writing the record (`_make_release()` in `scripts/closing.py`), loses what said the leftover was release's own: the next run refuses it as a commit release didn't push, with the command that removes it. Nothing is lost or overwritten. Writing the record before moving the ref would close it, but a rerun that finds its commit already made would then have to set the ref too.
See .sdlc/work/543-release-removes-a-closed-proposals-branch/notes.md in its commit.
Raised 2026-12-24.

## [2026-12-24-10] [idea] A tracked name that isn't UTF-8 still raises in `_tracked_changes()` (`scripts/sdlc.py`), which reads `git diff --name-only -z` through `_git()`: an `after_bump` that stages such a file (`git add -A`) stops a release, local or through a pull request, with its files edited.

Left undone by 543-release-removes-a-closed-proposals-branch, carried forward when it landed: A tracked name that isn't UTF-8 still raises in `_tracked_changes()` (`scripts/sdlc.py`), which reads `git diff --name-only -z` through `_git()`: an `after_bump` that stages such a file (`git add -A`) stops a release, local or through a pull request, with its files edited. It was so before 543. Reading it with replacement characters isn't enough: the paths go back to git to be added and put back, so they have to round-trip.
See .sdlc/work/543-release-removes-a-closed-proposals-branch/notes.md in its commit.
Raised 2026-12-24.
