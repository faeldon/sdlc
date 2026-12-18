DECISION: READY

**Why:** All three round-1 reviews are `VERDICT: PASS`, and the gate record shows `./check.sh` passing with exit 0. Every Outcome item has code and a test. That covers the `-c k=v` skip, `tag` list mode, `for-each-ref`, `grep` against a revision, the `_lookback()` rows, the pinned copy in `sdlc.py` and the counting test. It also covers nit 2026-12-18-7. The plan explains the one departure from the Approach, which is that the counting test sits in `tests/test_retro.py` instead of `tests/test_git_reads.py`. No Critical or High finding is open, and no reviewer and builder disagree.

**Open items**
- None. The two reviewer nits are minor and recorded in the reviews and `findings.md`. They are a `git grep pat file` call with no `--` that would be kept (code reviewer), and the missing pin-test name in the constants' comment (docs reviewer). Neither can stop a later run.

**Decisions to confirm**
- None. There is no `decisions.md`, so no blocking or default lines are open.

**For the person at ship**
- Look first at `_git_class()`, `_tag_lists()` and `_grep_names_a_revision()` in `plugins/factory/scripts/factory.py`, and at the pinned copy in `scripts/sdlc.py`. A wrong `keep` would serve a stale answer after a ref moves. The code reviewer says these fail closed, so an unknown flag becomes a write or a `pass`.
- Then look at `_lookback()` in `scripts/retro.py` and the two `suppress(OSError)` edits in `cmd_tell()` and `cmd_instruct()`.
- No published interface is touched.

- IMPACT: patch — a retrospective makes fewer git calls for the same figures (182 before, 145 after in the fixture), and nothing anyone receives changes otherwise.

**Undone items:** none, because `notes.md` does not exist for this change.
