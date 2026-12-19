- DROPPED: behaviour: C1: scripts/board.html:736: `dur()` has no unit above hours — The person's R1 direction in `decisions.md` says to leave `dur()` and nit 2026-12-19-14 to 457 and not change `dur()` in this change. The builder followed it, so the unchanged `dur()` is intended. The stale `intent.md` Outcome line is the leftover. The `72h 0m ago` case is only a long-wait display, and 457 owns the fix.

## Notes
I ran no tests and only read files. I read the diff, `decisions.md` and `build/round-1.md`. The `intent.md` Outcome and Approach still describe the `dur()` work. A person may want to trim them at the landing, but that isn't a code defect.
