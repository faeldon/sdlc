# 685-local-landing-reads-the-remote-first — entries

## [2026-12-30-13] [nit] `_remote_tip()` should take the `ls-remote` line whose refname is exactly `refs/heads/<branch>`

Left undone by 685-local-landing-reads-the-remote-first, filed as a nit when it landed: pre-existing: scripts/closing.py:2421: `_remote_tip()` takes the first line of a tail-matched `ls-remote` rather than the line whose refname is exactly `refs/heads/<branch>`
See .sdlc/work/685-local-landing-reads-the-remote-first/notes.md in its commit.

Theme: correctness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 685-local-landing-reads-the-remote-first
