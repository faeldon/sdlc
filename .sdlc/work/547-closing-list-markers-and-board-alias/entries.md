# 547-closing-list-markers-and-board-alias — entries

Retire 2026-12-23-3: taken in by 547-closing-list-markers-and-board-alias
Retire 2026-12-23-22: taken in by 547-closing-list-markers-and-board-alias

## [2026-12-24-14] [nit] Quote a reference after a closing keyword and a task-list box

Left undone by 547-closing-list-markers-and-board-alias, filed as a nit when it landed: A task list's box between the marker and the reference (`Fixes:\n- [ ] #12`) is still sent unquoted: the intent names list markers alone. Not tried on GitHub either.
See .sdlc/work/547-closing-list-markers-and-board-alias/notes.md in its commit.

Theme: robustness
Paths: scripts/trackers/github.py
Cost: S
Value: med
Raised by: 547-closing-list-markers-and-board-alias

## [2026-12-24-15] [nit] a task-list box between the marker and the reference (`Fixes:\n- [ ] #12`) is still sent unquoted (I ran it).

Raised by the code review of 547-closing-list-markers-and-board-alias, round 1: scripts/trackers/github.py:64: a task-list box between the marker and the reference (`Fixes:\n- [ ] #12`) is still sent unquoted (I ran it). The class takes `[` but not `]`, and the pattern is meant to err towards a match. Allow `\[[ xX]\]` after a list marker and add a case. `notes.md` already records this, and I haven't checked whether GitHub closes on this shape

Theme: robustness
Paths: scripts/trackers/github.py
Cost: S
Value: med
Raised by: 547-closing-list-markers-and-board-alias (correctness)

## [2026-12-24-16] [nit] a task-list box after a list marker (`Fixes:\n- [ ] #12`, `- [x] #12`) is still sent unquoted; let `LIST_MARKERS` take an optional `\[[ xX]\]` after the marker, with a test for each

Raised by the security review of 547-closing-list-markers-and-board-alias, round 1: scripts/trackers/github.py:59: a task-list box after a list marker (`Fixes:\n- [ ] #12`, `- [x] #12`) is still sent unquoted; let `LIST_MARKERS` take an optional `\[[ xX]\]` after the marker, with a test for each

Theme: robustness
Paths: scripts/trackers/github.py
Cost: S
Value: med
Raised by: 547-closing-list-markers-and-board-alias (contract)
