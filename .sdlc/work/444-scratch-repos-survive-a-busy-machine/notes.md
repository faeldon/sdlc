# Notes

## The cause

git's own automatic maintenance, which 420 already turned off. Shared pytest temp folders are not
the cause.

**The four reds all ran on trees without 420's config.** 403 and 414 were built before 420
landed. 421's red was the first attempt of its round-2 gate. That attempt started at
2026-12-17T11:24:04Z, 35 seconds after `Close 420` (11:23:29Z), and it ran inside the same run,
where `fresh` (which moves a branch onto the base) only runs before a run starts. No gate
record committed since `Close 420` holds an exit 128 or git's "unable to create temporary file".
The intent's "even after 420" rests on 421's red, which ran on a pre-420 tree.

**The failing step is where git's detached repacks fire.** Two of the three architecture-test
reds name the step: 403 at `commit -m "ship 006-change-5"` and 421 at the `add -A` of
`src/m027.py`, which is also change 5. That test, run from a copy of the tree just before 420
(`git archive 6ec289c2^`) with `GIT_TRACE2_EVENT`, shows each commit starting
`git maintenance run --auto --quiet --detach`, 64 times in all. Between `ship 004-change-3` and
`ship 006-change-5`, those runs started four detached `git repack -d -l … --write-midx`
(three `--cruft`, one `--geometric=2`). `repack -d` packs the loose objects, then deletes them and
their now-empty `objects/xx/` folders. When it does that while the test's next `add` or `commit`
is creating `objects/xx/tmp_obj_*`, git reports "unable to create temporary file: No such file or
directory", then "failed to insert into database", and exits 128. On an idle machine the repack
finishes before the next command, and on a busy one it doesn't. So the red appears only under
load, at that step.

**420's config removes it.** On this tree the same test starts 314 git processes and none is gc,
maintenance, repack or prune. Across `tests/test_retro.py` and `tests/test_factory_seed.py`
together (471 tests, 32,519 git processes, traced), none is either. The test also takes 6 s
instead of 43 s.

## The suspect, ruled out

pytest 9.1's numbered folders (`_pytest/pathlib.py`, `make_numbered_dir_with_cleanup()`): each
session makes `pytest-of-<user>/pytest-N` and writes `pytest-N/.lock` straight away. It removes
the lock only as it exits, after its own cleanup. That cleanup (`cleanup_numbered_dir()`, run at
exit, never at start) removes folders numbered `max - keep` or lower, but skips any whose `.lock`
is less than three days old (`ensure_deletable()`). Under xdist only the controller numbers a
folder. Each worker's base is a `popen-gwN` under it, so a worker never cleans up. A live gate's
folder therefore can't be removed by another session's start or finish.
`tests/test_session_temp.py` pins this with a real session. With the lock deleted, the same test
fails: the cleanup then removes the live folder.

So no per-gate `--basetemp` or `TMPDIR` is added. It would isolate folders that are already safe,
and change `check.sh` for nothing.

## Left for later

- [x] The `.lock` files of killed sessions keep their folders for three days (two from → dropped: harmless disk use that pytest cleans up itself after three days, and no change here would alter it.
  2026-12-16, `pytest-1260` and `pytest-1284`, are under `pytest-of-<user>` now). That is harmless
  disk use, and pytest's own rule.
