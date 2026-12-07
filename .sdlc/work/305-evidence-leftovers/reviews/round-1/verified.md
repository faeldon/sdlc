- KEPT: code: C1: plugins/factory/scripts/evidence.py:682: in a worktree session `_stayed()` counts a recorded `cd <path-to-clone>` (the main checkout) as staying home, so a run in the main checkout can satisfy a citation of `cd <worktree> && …`; give `_stayed()` only the session's own marked path, and test both call shapes in a real worktree
- KEPT: behaviour: C2: plugins/factory/scripts/factory.py:4364: the symlink fix does nothing in a real run, because the root comes from git already resolved, so `_linked_main()` returns `main` and a path through a link is still not marked `<path-to-clone>`; fix this in both copies and test with a resolved root

## Notes

I ran only `git status`, `git diff`, greps and file reads. I ran no tests and did not run the gate; I read the end of its record, which shows validation passing, and did not look up the test count.

- **C1:** I confirmed this by tracing the code. `_own_checkout()` puts the bare `<path-to-clone>` in `own`, and in a recorded call that mark means the main checkout. `_stayed()` therefore passes, and the stripped `pytest -q` matches the recorded run, either as part of the `&&` chain or as the later call. The existing worktree test covers neither shape. The bare mark should stay accepted on the citation side (`_home_cd()`), under 300's one-way rule.
- **C2:** `factory.py` sets `root = repo_root()`, which is `git rev-parse --show-toplevel`, and git returns the physical path. The new test passes a symlinked `root` directly, which I found no run that would do. This rests on git's usual behaviour and the reviewer's reported reproduction; I did not reproduce it myself. Whatever resolves paths found in the text should still match only whole paths, and the two copies must stay identical.
