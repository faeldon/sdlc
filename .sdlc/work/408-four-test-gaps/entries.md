# 408-four-test-gaps — entries

Retire 2026-12-08-36: taken in by 408-four-test-gaps
Retire 2026-12-13-18: taken in by 408-four-test-gaps
Retire 2026-12-16-16: taken in by 408-four-test-gaps

## [2026-12-17-6] [nit] set `gc.auto=0` in `_repo()` to stop the architecture-block test flaking on `could not parse HEAD`

Left undone by 408-four-test-gaps, filed as a nit when it landed: `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` still flakes. With 408's `_git` it now says why: `git commit -q -m ship 006-change-5 exited 128: fatal: could not parse HEAD` (seen once on 2026-12-17, while the machine was loaded; the test passes alone). A guess, not checked: git's detached background `gc --auto` repacks the scratch repo's refs while the next commit reads `HEAD`. If so, setting `gc.auto=0` in the helper `_repo()` would fix it. Out of this change's scope.
See .sdlc/work/408-four-test-gaps/notes.md in its commit.

Theme: tests
Paths: tests/test_retro.py
Cost: S
Value: med
Raised by: 408-four-test-gaps
