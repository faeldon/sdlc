I fixed both test gaps the round-1 review kept and added the REFERENCE.md sentence it asked for. I've rerun every cited command on its own, unpiped, and all of them pass. I didn't rerun the full suite: the gate runs again on this rework. Everything is still uncommitted.

- **KEPT C1 (the `os.environ` spread could come back unnoticed):** fixed. I added `test_each_git_call_keeps_its_overrides` to `tests/test_modules.py`. It pins, as written, every dict that sets a `GIT_*` variable, by the function it sits in. It also fails if any function that hands overrides to a git wrapper (`_go_on`, `_git_env`, `_git_run`, `_rebase_settling`) reads `os.environ`. I put `{**os.environ, "GIT_EDITOR": "true"}` back at each of the three places named: `sdlc.py`'s `cmd_resolve`, and `landing.py`'s `_land_close_step` and `cmd_resolve`. The tests went red each time, and the script restored the file after each run.
- **KEPT C2 (losing an override went unseen):** fixed in the same test. It also pins every `git_env(...)` call that is given an argument. Four more mutations also went red, with files restored after each run:
  - the notes fetch losing `GIT_TERMINAL_PROMPT`;
  - the update check's `ls-remote` losing it;
  - `_base_tree()` losing `GIT_LFS_SKIP_SMUDGE`;
  - `_go_on()` passing `git_env()` instead of `git_env(over)`.

  The test reads the code, not the environment, so a shell that already has `GIT_EDITOR=true` set can't hide a lost one. Each mutation is checked against both static tests, `test_each_git_call_keeps_its_overrides` and `test_every_git_call_gets_git_env`. The `git diff --stat` afterwards shows only this change's 13 files, so nothing was left mutated.
- **Nit, `docs/REFERENCE.md`:** in *The environment a host's command gets*, one sentence now says every git command gets the same environment, so a hook git fires finds the person's `python`.
- **`plan.md`:** now lists the new test under R4 and the REFERENCE.md edit under the files changed.

Nothing was added to `notes.md`, and I raised no decisions.

- UNTESTABLE: none

## Evidence

$ python3 /tmp/333-mut.py
$ git diff --stat
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --group dev pytest -q tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_nothing_local.py tests/test_feature_map.py
