VERDICT: PASS

## Notes
- The diff is internal. It changes `scripts/sdlc.py` and `scripts/board.py`, so helpers take values their caller already holds, such as `listed`, `found`, `entries` and `text`. It also changes the tests. It adds no command, flag, key or output, and `preflight` and `ship` print what they printed before.
- `work_ignored` was removed (replaced by `ignore_reading`). I grepped `AGENTS.md`, `README.md` and `docs/*.md` for it, and for `folder_ignores`, `_dirty_paths`, `_own_untracked`, `_status_entries` and `changed_paths`. No doc names any of them.
- The other helpers whose signatures changed are named in the docs, and each of those lines still holds:
  - `change_dirs()` still finds folders.
  - `analyze()` is cited only as the register's reader.
  - `_cases_report()` still takes `evals/` first.
  - `worktrees` is named in prose only.
- The intent says the change adds no cache and no rule, so there is nothing new for a doc to say. AGENTS.md's claim that `load_config()` resolves config once still holds.
- It was good that the change left the docs alone and kept the standalone commands' own reads and output.
- I read `AGENTS.md` and the diff stat. I did not read README, CONTRIBUTING or REFERENCE in full, only grepped them for the removed and renamed names. I ran no gate.
