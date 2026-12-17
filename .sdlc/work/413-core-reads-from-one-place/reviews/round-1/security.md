VERDICT: PASS

## Notes

**Trust boundaries the diff touches**

1. **A change's own `.sdlc/config.toml` steering a command, the one real boundary here.** Before this change, `cmd_context()` read `[git] base` from the checkout it was given. Run from a change's worktree, the change could edit its own config to choose the ref ship's context pass diffs against. That is tampering, and it could hide a doc edit from the context review. The diff now reads `load_config(main_root(root))`, the same as 367's commands, which closes that path. `_context_report(root, base)` still diffs the worktree, which is right. An explicit `--base` still wins, and only the skill passes one. `test_context_takes_its_base_from_the_main_checkout` shows a worktree config naming `other` still gets `main`. I found nothing else in `cmd_context` that reads the worktree's config.
2. **Close's lock path (`closing.py`, on `[review] sensitive`).** `_lock_path()` now calls `sdlc.git_common_dir(home)`, which makes the same `rev-parse --path-format=absolute --git-common-dir` call and returns `Path(out)` or None. The result is the same: `<common>/sdlc.lock` inside git, and the unchanged `main_root(home)/.sdlc/lock` fallback outside it. The None answer is never memoised, so a folder that later becomes a repo isn't stuck on the fallback. The memo is keyed on `root.resolve()`, so every worktree still reaches the one shared lock file. No denial of service or race in the lock comes from this. The one difference is that a common dir which moves during a single process stays memoised, and the memo already accepts that for `main_root()`.
3. **The board's `_common_dir()`.** It delegates to the same reader, still returns None outside git, and still only reads the lock files. Nothing new is exposed.
4. **The test harness (`conftest.py`).** The global gitconfig now points `core.excludesFile` and `core.attributesFile` at empty temporary files. The paths come from `tmp_path_factory` and are written with `as_posix()`, so no backslash escaping reaches git's config parser. This only affects tests and makes them more isolated from the person's own files. No secrets, fixtures with personal data, or new dependencies are added.

**STRIDE summary:** The diff removes one tampering vector (item 1) and adds none. Spoofing, repudiation, information disclosure, denial of service and elevation of privilege don't apply to these reads.

**Medium/Low:** None.

- NIT: tests/test_suite_shape.py:133: `assert "set" in …check-attr…` passes on any output containing "set". Matching the full `y.txt: marked: set` line would make the check exact {tests S low}

**Done well:** Both modules now read the common dir through the single memoised reader. The new test checks that the worktree and the main checkout make only one git call between them, and that neither module still contains `--git-common-dir`. The global-ignore test first shows the stand-in files would hide the file once the config is removed, so it can't pass for the wrong reason.

**What I checked:** I read `intent.md`, `git status` and the full `git diff` (scripts and tests), `git_common_dir()` and `main_root()` in `scripts/sdlc.py`, and the gate record (`build/round-1.gate.md`: PASS, `./check.sh`, exit 0). I ran no tests. The two combined read commands I tried first were refused because the machine had no free slots, so I made the reads one at a time.
