VERDICT: CHANGES

- CHANGE: [correctness] scripts/sdlc.py:3421 (`_run_worktree_setup`): R17 says a setup that times out gets a `⚠` line with the command and the end of its output, but the `TimeoutExpired` branch says only `timed out after 900s` and drops what the command printed. `_communicate_whole()` already puts that output on the exception. Fix: use `except subprocess.TimeoutExpired as e:` and append the last 300 characters of `e.stdout`, joined on whitespace as the failure branch does, only when it is a `str` (it may be `None` or bytes if the last read gave up). In `test_a_setup_that_goes_wrong_leaves_the_worktree`, make the `times out` command `echo still-going; sleep 30`, raise the patched timeout enough for the echo to land (about 2s), and assert `still-going` is on the warned line.

## Notes

- NIT: scripts/sdlc.py:15034: `cli_status` calls `load_config(home)` for `remote_changes` and again two lines later; assign `cfg` first and pass it {refactor S low}
- NIT: scripts/sdlc.py:2982: `_add_worktree`'s `made` flag means "the branch already exists", and `made` also reads as the worktree being made; `exists` would say it {style S low}
- NIT: scripts/closing.py:2235: `adopt_proposal`'s docstring ends "why they weren't written, when they already are", which doesn't parse; say the first value puts the ref and entry back, and the second is why writing them failed {docs S low}
- NIT: scripts/sdlc.py:3598: for a hand-pushed branch under `land = "pr"`, the output warns that close refuses it and then prints `next: /sdlc:close NNN`; give a next step that agrees with the warning {robustness S med}
- NIT: scripts/sdlc.py:3459 (`remote_changes`): any remote branch shaped like `NNN-slug`, such as `2024-cleanup`, is listed as a change, and `checkout` then refuses it; this follows R23 as worded, and listing only refs that hold the change's folder or end in its `Close` would fix it {robustness M low}

**Optional**
- D2's default (refuse a drop when the pull request can't be read) doesn't cover an entry that `checkout` wrote while GitHub was unreadable. That entry has no `url` and no `number`, so `_undroppable()` lets an offline drop through. The later close still reads GitHub and refuses a merged change, so I found no data loss.
- R20's test compares only the key names of the `base` and `preflight` reports between the two machines, so it would miss a difference in their values.

**Done well**
- Writing the proposal record before the worktree, with an undo that restores any older ref and entry, covers the killed-run and failing-hook cases, and each has its own test.
- The tests run a real second clone against a bare remote through waiting, refreshing and finishing. Each refusal row checks that refs, the record, worktrees and files are unchanged.
- Recording the pull request's link but never its number keeps the first close on the new machine asking.

**What I ran**
I ran no tests: the finding rests on reading the code and the test, and the round gate (`./check.sh --round`) passed. I read the diff, `tests/test_checkout.py`, the change folder, and the related code in `sdlc.py`, `closing.py`, the GitHub tracker and `run_records.py`. One read command exited 75 for lack of a machine slot and ran on the retry. I didn't run any `checks.md` section.
