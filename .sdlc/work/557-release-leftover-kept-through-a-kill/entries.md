# 557-release-leftover-kept-through-a-kill — entries

## [2026-12-25-1] [nit] Release's question names the leftover it replaces after a stopped proposal too

Left undone by 557-release-leftover-kept-through-a-kill, filed as a nit when it landed: `_release_question()` names a leftover commit it replaces ("in place of `abc1234`") only with no release record. A proposal stopped after its record and before its push, then asked again on another plan, replaces the leftover without the question naming it. Read in the code, not run; the same before 557.
See .sdlc/work/557-release-leftover-kept-through-a-kill/notes.md in its commit.

Theme: robustness
Paths: scripts/closing.py, tests/test_release_pull_request.py
Cost: S
Value: low
Raised by: 557-release-leftover-kept-through-a-kill
