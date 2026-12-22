VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:133: the list of "the commands `sdlc.py` runs itself", which run as `sh -c` from the repo root (with Git for Windows' `sh` on Windows), leaves out `commands.worktree_setup`. `sdlc.py checkout` now runs it that way itself (`_run_worktree_setup()`, `_sh()`, `cwd=home`). Add `commands.worktree_setup` under `sdlc.py checkout` to the parenthesised list, for example after `commands.land_deploy`.

## Notes

- NIT: docs/REFERENCE.md:379: it says status and the board show a proposed change as `waiting on review: …`. After `checkout` and before the first close on that machine, they say `its pull request was opened from another checkout: /sdlc:close NNN goes on with it`, which a half sentence could say. {docs S low}
- NIT: docs/REFERENCE.md:1633: "says so when that goes wrong" leaves out that `checkout` stops a `worktree_setup` after 15 minutes (`SETUP_TIMEOUT`), which a host with a slow setup would want to know. {docs S low}

**Done well:**
- The new REFERENCE section covers what the command does, what it refuses and its limits. It also explains why the local branch has no upstream.
- The `AGENTS.md` line "written by close alone" was corrected in the same change.
- The `worktree_setup` comment in the config example, the Numbering bullet, the `status` section list, the status skill and `FEATURES.md` all name `checkout`.

**Read:**
- `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `checks.md` and the diff of the tracked files. I did not open the new `tests/test_checkout.py`.
- The relevant parts of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, found by grep and read in ranges, not end to end.

**Commands:** only `git status`, `git diff`, `grep`, `sed` and `cat`. I did not run the gate or any test. D2 (whether `drop` refuses an unreadable pull request) is still open with its default and needs no doc edit from me.
