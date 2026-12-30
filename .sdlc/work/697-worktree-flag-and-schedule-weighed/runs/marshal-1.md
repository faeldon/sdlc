I'm reordering the train so the two large changes go in order of size and risk, with the small docs change first.

- **697 goes first.** It's a small docs-only change (+30 -3) with nothing on the sensitive list, and both other changes overlap its paths. 729 also edits `plugins/factory/README.md`, and 741 also edits `docs/REFERENCE.md`. Putting it at the bottom means each larger change stacks on top of it.
- **741 goes second.** It's mid-sized (+390 -32) with no sensitive paths. It shares `scripts/board.py` with 729, so it should sit below 729.
- **729 goes last.** It's the largest change (+635 -68) and the only one that touches a sensitive path, `plugins/factory/scripts/autopilot.py`. If it needs a patch round, nothing in the train is waiting on top of it.

None of the three depends on another, so any order is allowed. There have been no earlier calls or failures, and no change has become ready since the train began, so there's nothing to add.

RULING: ORDER 697-worktree-flag-and-schedule-weighed, 741-a-deleted-conflict-resolves-and-the-board-says-what-it-read, 729-autopilot-keeps-to-its-budget-and-ends-cleanly
WHY: 697 is small, docs only, and both others overlap it, so it goes first; 729 is the largest and the only one with a sensitive path (autopilot.py), so it goes last, above 741, which shares scripts/board.py with it
