# Notes

- [x] `factory.py`'s `_changed_paths()` reads `git ls-files --others` without `-z`, so a snapshot → dropped: fixed in this change at ship (finding F9)
  names a path with an odd character (a quote, a non-ASCII byte) C-quoted, while the landing's
  `_ship_args()` reads `git status -z` unquoted: such a file the build wrote would be left out of
  the landing's commit and named in `left`, never committed unseen. Reading the snapshot's paths
  with `-z` would close it.
