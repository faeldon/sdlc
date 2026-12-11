VERDICT: PASS

## Notes

**Round-1 changes.** The rework made both, so I don't raise either again.
- **C1:** putting the `os.environ` spread back fails the tests at all three named places: `scripts/sdlc.py:6077` and `landing.py` lines 2184 and 3876.
- **C2:** these also fail the tests:
  - dropping `GIT_TERMINAL_PROMPT` from the notes fetch, the update check or the push;
  - dropping `GIT_LFS_SKIP_SMUDGE`;
  - `_go_on()` passing `git_env()` without its overrides.

In each of those eight mutations, one of the two static tests went red. I ran them on a scratch copy, so the worktree was never edited. The tests read the source, so a shell that already sets `GIT_EDITOR=true` can't hide a lost one.

**End-to-end path.** The rework changed no script. The real-hook test (`test_a_git_hook_finds_the_persons_python`) still passes: `new` and `close` run through `uv run --script`, and the hooks get the person's `python`. I didn't repeat round 1's wider nine-hook scratch run.

**Gate.** `build/round-2.gate.md` is green, with `Scope: round`.

**REFERENCE.md.** The new sentence says every git command the plugin runs gets this environment. The one exception is the GitHub tracker's `git remote -v`, which the spec exempts and which fires no hook, so I don't count it as a failure.

**checks.md.** The change folder has none, so there is no acceptance check to predict.

**Not run:** a real factory landing, `release`, `publish`, and anything on Windows. The spec's last Verification item, on a real host through the installed plugin, is the person's.

## Evidence

$ cd <path-to-clone>/.claude/worktrees/333-git-hooks-without-plugin-env && uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_adoption.py::test_a_git_hook_finds_the_persons_python
$ python3 <tmp>/tmp.8WRBmIqkhg/mut.py <tmp>/tmp.8WRBmIqkhg/copy
