# 416-train-tests-build-each-setup-once — entries

## [2026-12-17-14] [idea] Look into the intermittent `git add -A` exit 128 in `test_growth_reads_each_release_tag`

Left undone by 416-train-tests-build-each-setup-once, carried forward when it landed: `tests/test_surface.py::test_growth_reads_each_release_tag` failed once in round 1's gate: its first `git add -A` in its own scratch repo exited 128 (stderr not in the gate's tail). It passes by name, and the next full gate passed with nothing changed, so it reads as a flake under load, outside this change's file. Worth a look if it recurs.
See .sdlc/work/416-train-tests-build-each-setup-once/notes.md in its commit.
Raised 2026-12-17.
