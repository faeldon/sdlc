VERDICT: PASS

The diff touches only three test files: `tests/in_process.py`, `tests/test_deploy.py` and `tests/test_metrics.py`. It changes no command, key, path or behaviour that a doc names.

The one doc line that touches this area is `docs/CONTRIBUTING.md:121`. It says only that the landing tests run in-process through `tests/in_process.py`, and that is still true.

## Notes
- Done well: the `_GIT_MEMO` `EXEMPT` text now says why each script's memo is safe, and it reads clearly.
- Docs read: `AGENTS.md`, `docs/CONTRIBUTING.md` (the line above, found by grep), and the diff and `intent.md`. I did not read `README.md` or `docs/REFERENCE.md` in full. A grep of all four docs for `in_process` and `EXEMPT` found only that one `CONTRIBUTING.md` line. I ran no commands beyond `git` reads and that grep.
