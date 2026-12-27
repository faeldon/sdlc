# 621-setup-and-github-follow-ups — entries

## [2026-12-27-7] [nit] `view()` keeps the first notes comment, not the newest

Left undone by 621-setup-and-github-follow-ups, filed as a nit when it landed: `register_github.view()` keeps the *first* notes comment a member wrote for an entry (`setdefault`), so `entries --notes` on an issues register shows the oldest notes once newer ones are posted. 621's `post_notes()` reads every notes comment (`_notes_posted()`) so its rerun check isn't fooled by that, but the reader itself still shows the oldest.
See .sdlc/work/621-setup-and-github-follow-ups/notes.md in its commit.

Theme: correctness
Paths: scripts/register_github.py
Cost: S
Value: med
Raised by: 621-setup-and-github-follow-ups
