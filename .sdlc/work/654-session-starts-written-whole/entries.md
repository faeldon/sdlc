# 654-session-starts-written-whole — entries

## [2026-12-28-21] [nit] `cmd_open_seed` should vouch before its move, as `record_session_start()` now does

Left undone by 654-session-starts-written-whole, filed as a nit when it landed: `cmd_open_seed` vouches after its move (factory.py, the intent's second open question): not this race, left as a later nit.
See .sdlc/work/654-session-starts-written-whole/notes.md in its commit.

Theme: correctness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 654-session-starts-written-whole
