I've addressed all three kept changes, and the full gate passes: 6641 passed, 76 skipped. Ruff, the format check and `claude plugin validate --strict` are all clean.

- KEPT (R11, the release push has no test): added `test_release_pushes_the_base_branch_then_each_tag` to `tests/test_release_units.py`, run against a bare remote in two cases:
  - **With `[git] push = ["release"]`:** one release of both units. The remote then holds the base branch's commit and both new tags, `reader/v1.0.1` and `writer/v2.3.1`.
  - **Without it:** the remote's branch and tags are unchanged, and `push` isn't in `done`.

  To check the test has teeth, I turned off `cmd_release`'s push loop (`if report["push"]["on"]:` → `if False:`) for one run. The push case failed, and I put `scripts/sdlc.py` back from its copy.
- KEPT (R17, `portable` marks): every new test that runs no host shell command is now marked `portable`, the new push test included. That's 27 of the file's 30 cases. The other three say in their docstrings why they aren't: `test_release_makes_every_unit_in_one_commit` (an `echo >>` as `after_bump`), `test_a_failed_unit_step_leaves_main_as_it_was` (an `exit 1` as `after_bump`) and `test_publish_pushes_each_unit` (an `echo >>` as `publish`), each run by the host's `sh`.
  - Marking them `portable` made `test_windows.py`'s check on portable tests' helpers fail. The fix: every write in the file now names `newline="\n"`, every `read_text` names its encoding, and the git helpers run with `encoding="utf-8"`.
  - The `portable` set (`-m portable`) passes on its own here (27 passed). CI's Windows job hasn't run it yet.
- KEPT (docs, REFERENCE.md config sample): the `[[release.unit]]` sample now comes after `due_after_changes` and `due_after_days`, ending the `[release]` sample just before `[retro]`. Those two keys read as `[release]`'s again.

`plan.md`'s test table now names the new test and the `portable` rule. No new decisions this round.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_release_units.py tests/test_windows.py tests/test_feature_map.py
$ uv run --group dev pytest -q -m portable tests/test_release_units.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 437
```
