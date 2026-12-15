VERDICT: PASS

## Notes

- NIT: docs/CONTRIBUTING.md:105: "with the caches a fresh process starts empty emptied and everything put back after" leaves out one exception. A step now also starts with no git memo, and the test process's memo comes back emptied, not as it was. The docstring of `_as_a_child()` in `tests/in_process.py` says so, so nobody is misled for long. If you want it here, add "(the git memo comes back emptied)" after "put back after" {docs S low}

**Done well**
- The new rule (empty the memo before every child process, after every wait and on each lock taken) is written where someone adding a call would look. It is in the docstrings of `git_memo()`, `_git_forget()` and `git_memo_off()`, and `tests/test_git_reads.py` enforces the call sites. That is why I ask for no new paragraph in `AGENTS.md`.
- The `_try_lock()` docstring records the one exception, the probe that does not empty the memo, and why.
- `AGENTS.md`'s statements about `main_root()`, the train run lock, the two long-running loops and `git_env()` on every git call still hold after the diff. I found no doc that names the removed `_MAIN_ROOTS`.

**What I read**
- The change folder's `spec.md`, `plan.md`, `decisions.md`, `notes.md` and `build/round-1.md`. I saw only a preview of `intent.md`.
- The diff of the scripts, `tests/in_process.py` and `tests/factory_helpers.py`, and the start of `tests/test_git_reads.py`. I did not read the diffs of the other test files.
- `git status` and `git diff --stat`.
- `AGENTS.md` as given in context, and `docs/CONTRIBUTING.md:96-135`. I searched `README.md`, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `AGENTS.md` and `plugins/factory/README.md` with `rg` for the changed names and behaviour, rather than reading them end to end.
