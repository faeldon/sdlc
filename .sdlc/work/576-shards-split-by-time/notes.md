# Notes

- [x] The kept times file never drops a file that was deleted or renamed: its old entry stays, → nit: 2026-12-25-24
      carried in every scratch commit and never read by `split()`, which weighs only the files the
      tree has. Harmless at today's size; prune to the tree's test files in `keep_times()` if it
      ever grows noticeably.
