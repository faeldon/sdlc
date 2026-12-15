VERDICT: PASS

## Notes

- NIT: docs/CONTRIBUTING.md:105: "with the caches a fresh process starts empty emptied and everything put back after" leaves out one exception. A step now also starts with no git memo, and the test process's memo comes back emptied, not as it was. The docstring of `_as_a_child()` in `tests/in_process.py` says so, so nobody is misled for long. If you want it here, add "(the git memo comes back emptied)" after "put back after" {docs S low}

**Done well**
- The rework is confined to tests, and it makes no doc false. No doc I was given or searched names `tests/test_git_reads.py` or describes its rules.
- The new rules state themselves where someone adding a call would see them fail. The comments and assertion messages in `test_every_child_process_empties_the_memo` say that a `Popen` child needs a forget after it, and that each `_stop()` and `time.sleep` needs one right after.
- The `_git_forget()` docstring already describes the rule the tests now enforce ("again once a `Popen` child has ended", "after every sleep") and points to `tests/test_git_reads.py`, so no doc needs new text.

**What I read**
- `spec.md`, `decisions.md`, `build/round-2.md` and my round 1 review.
- `tests/test_git_reads.py`, the diff of `tests/in_process.py`, and `git status` and `git diff --stat`. I didn't reread the script diffs, since the rework didn't change them.
- `docs/CONTRIBUTING.md:90-125`, and the `git_memo()`, `git_memo_off()` and `_git_forget()` docstrings in `factory.py`.
- `rg` for `memo`, `git_memo`, `test_git_reads` and "put back after" across `docs/`, `README.md`, `AGENTS.md` and `plugins/factory/README.md`.
