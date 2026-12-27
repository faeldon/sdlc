# Notes

- [x] `register_github.view()` keeps the *first* notes comment a member wrote for an entry → nit: 2026-12-27-7
  (`setdefault`), so `entries --notes` on an issues register shows the oldest notes once newer
  ones are posted. 621's `post_notes()` reads every notes comment (`_notes_posted()`) so its
  rerun check isn't fooled by that, but the reader itself still shows the oldest.
