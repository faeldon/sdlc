VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/landing.py:524: `run_probe()` picks the branch it checks out by calling `factory._base(worktree)`. That function reads `[git] base` from the `.sdlc/config.toml` on disk in the change's own worktree, not from the base branch. So a change can choose which tree its probe runs in, which breaks R3 and the intent's rule that a change can't edit its own probe. Exploit: the change sets `[git] base = "<a local branch>"` in its worktree's config. `fork` and `commit` then both come from `refs/heads/<that branch>`, and `_base_tree()` checks out that branch's code. A change that was ejected from a train keeps its own committed code on its branch, which is exactly the re-landing case in #361. If it names its own branch, the probe runs the change's own edited version of the script, which prints `SDLC-PROBE: pass`. The probe signal disappears, `clear` turns true, the landing's yes approves itself, and autopilot lands the change without anyone seeing it. The same trick also runs that branch's code from `land-check`, which runs with no prompt. `sdlc.py` doesn't have this hole: `_cases_report()` takes `trunk` from `load_config(home)`, where `home` is the main checkout. Fix: get the base from the main checkout (`factory._base(factory.main_checkout(worktree))`, or the trunk `cmd_land_check` already resolved from `root`), and use it for both `merge-base` and `rev-parse`. Add a test where the worktree's `.sdlc/config.toml` names the change's own branch as `[git] base` and the change edits the probe's script, and assert the base branch's answer still comes back.

- PREEXISTING: plugins/factory/scripts/factory.py:884: `_base_factory(root)` finds the base by calling `_base(root)`, which reads `[git] base` from the on-disk `.sdlc/config.toml` of whatever checkout `root` is. `_land_readiness()` passes the change's worktree as `root` (landing.py:1906). So during `land`, `[land]` is read from whichever branch the change names, not always from the base branch: `auto` and `batch` today, and now `probe` too, for `land --by auto`. The fix is the same: resolve the base from the main checkout.

## Notes

**Trust boundaries looked at:**
- **The probe command:** it comes from the base branch's `factory.toml` through `_land()`. In `land-check` this is trusted, apart from the pre-existing problem above.
- **What the command is filled with:** `{checkout}` is a path from `git worktree list`, and `{base}` is a hex SHA. Each goes through the quoting `_fill()` copy (`shlex.quote`, one pass for each name). I found no shell injection through a path with spaces or metacharacters.
- **The probe's output:** it is untrusted text that ends up in the question and the preview. `_their_words()` cuts it to 200 characters and JSON-quotes it, so a newline or a forged clause can't pose as the plugin's words. Stderr from a non-zero exit is quoted the same way.
- **Its environment:** `child_env()` with stdin set to `DEVNULL`, so neither loop marker nor the plugin's virtual environment reaches the probe. There is no `shell=True`; the command goes through `factory._sh()`.

**Cleanup and lifecycle:** every exit path leaves through the `_base_tree()` context manager:
- `OSError` while starting the probe;
- a timeout, which runs `_kill_group()` first;
- `BaseException`, which also kills the process group before the temporary tree is removed.

The process runs in a group of its own (`start_new_session` on POSIX, `CREATE_NEW_PROCESS_GROUP` on Windows), and `signal` is imported only inside the function that uses it.

**A failure is never a pass:**
- a probe that names no `{checkout}` starts nothing and gives the unread signal;
- no merge base, no commit and no tree each give the unread signal too;
- an empty or unmatched last line counts as unread;
- `PROBE_RE` requires a reason that isn't blank.

Autopilot holds a change with a `probe` signal rather than weighing it against its risk budget. `land --by auto` runs the probe again, so its self-approval can't get past a refusal.

**Medium:** the probe is handed the change's checkout as `{checkout}`. Whether a host's probe runs code from that checkout is the host's contract, as it already is for `[cases] scope`. The README and REFERENCE say "read-only and offline by your contract". It's worth one more clause saying that a probe which runs files under `{checkout}` runs the change's code with no prompt.

- NIT: plugins/factory/scripts/landing.py:527: when `refs/heads/<base>` is missing, the unread text says `no merge base with 'x'`, even when the real cause is that the branch name isn't a local branch. Naming that cause would help a host debug it {robustness S low}

**Good:** the copies of `sdlc.py`'s helpers are pinned by tests. The probe is read only on exit 0 and only from its last non-empty line. The entry has no `probe` key when there's no signal, so with the key unset the output is byte-for-byte the same (R2).

**What I checked and ran:**
- I read `intent.md` and `spec.md`. There is no `decisions.md` in the change folder.
- I read the full diff of `landing.py`, `factory.py`, `autopilot.py`, the land skill and the docs.
- I traced where `_base()`, `_base_factory()`, `load_config()`, `cmd_land_check()` and `_land_readiness()` read their base from, and compared `sdlc.py`'s `_cases_report()` and `_host_scope()`.
- The gate record `build/round-1.gate.md` is green (`./round-check.sh`, Scope: round).
- I ran `uv run --group dev pytest -q tests/test_land.py -k probe -n 1`: 35 passed.
