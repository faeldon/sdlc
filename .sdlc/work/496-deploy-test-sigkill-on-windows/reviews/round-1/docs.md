Test-only change; no docs affected.

VERDICT: PASS

## Notes
- Done well: the diff touches only `tests/test_deploy.py`, so it changes no command, flag, key, path or behaviour that a doc states.
- Read: the diff and `git status` in the worktree, plus `AGENTS.md`. I didn't read `intent.md`, `spec.md` or `plan.md`. I didn't open README.md, CONTRIBUTING.md or REFERENCE.md either, because a test-only diff can't make them false.
- Ran: my first `git status`/`git diff` call exited 75, because the machine's slots stayed short, so I ran it again and it worked.
