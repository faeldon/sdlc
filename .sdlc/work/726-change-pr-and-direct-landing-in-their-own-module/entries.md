# 726-change-pr-and-direct-landing-in-their-own-module — entries

## [2026-12-30-71] [nit] widen GIT_PUSH to catch a push whose first `_git` argument is an attribute, with a planted case

Left undone by 726-change-pr-and-direct-landing-in-their-own-module, filed as a nit when it landed: pre-existing: tests/test_skills.py:896: `GIT_PUSH` only catches a push whose first argument to `_git` is a bare name (`\w+,`). A push written as `sdlc._git(c.main, "push", …)` or `_git(self.root, "push", …)` would get past the "only the named steps push" guard without a word. No current push is written that way, so nothing gets through today. The fix is to widen the first argument to `[\w.]+,` (or match any argument up to a top-level comma) and add a planted case written with an attribute argument. The builder found and noted this in `notes.md`. It is not this change's code.
See .sdlc/work/726-change-pr-and-direct-landing-in-their-own-module/notes.md in its commit.

Theme: tests
Paths: tests/test_skills.py
Cost: S
Value: low
Raised by: 726-change-pr-and-direct-landing-in-their-own-module
