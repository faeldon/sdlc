# Findings

> What `/sdlc:ship`'s review found, one `## ` section a finding, written after every review and
> committed with the change.

## F1. [important] [correctness] Reopening a draft deletes it

`reopen()` takes the draft out of `DRAFTS` with `pop`, so a reopened draft drops out of `titles()`
and a second `reopen()` of the same title returns `None`. The intent's constraint is that saving
and listing behave as before; the tests reopen each title once, so neither shows it.

Evidence: drafts.py:11
Class: a read that mutates what it reads; nothing else in the store reads with `pop`.
Disposition: open
