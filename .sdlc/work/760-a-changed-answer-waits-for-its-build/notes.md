# Notes

- [x] `built_after_raise()` (factory.py) and `_built_after_raise()` (run_records.py) now apply only → seed: 2026-12-31-26
  to blocking lines, because a builder's changed default no longer clears on its own round's
  `BUILT` line (760) and a kept builder default never reached them. Their `(supersedes D<n>)`
  handling reads a default's raise, so it can no longer change an outcome. That parsing could be
  dropped from both copies in a change of its own.
