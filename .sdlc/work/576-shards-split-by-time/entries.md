# 576-shards-split-by-time — entries

## [2026-12-25-24] [nit] prune deleted files from the kept times in keep_times()

Left undone by 576-shards-split-by-time, filed as a nit when it landed: The kept times file never drops a file that was deleted or renamed: its old entry stays, carried in every scratch commit and never read by `split()`, which weighs only the files the tree has. Harmless at today's size; prune to the tree's test files in `keep_times()` if it ever grows noticeably.
See .sdlc/work/576-shards-split-by-time/notes.md in its commit.

Theme: robustness
Paths: tests/remote_gate.py
Cost: S
Value: low
Raised by: 576-shards-split-by-time
