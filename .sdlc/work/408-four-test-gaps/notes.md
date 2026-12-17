# Notes

- [x] `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` → nit: 2026-12-17-6
  still flakes. With 408's `_git` it now says why: `git commit -q -m ship 006-change-5 exited
  128: fatal: could not parse HEAD` (seen once on 2026-12-17, while the machine was loaded; the
  test passes alone). A guess, not checked: git's detached background `gc --auto` repacks the
  scratch repo's refs while the next commit reads `HEAD`. If so, setting `gc.auto=0` in the
  helper `_repo()` would fix it. Out of this change's scope.
