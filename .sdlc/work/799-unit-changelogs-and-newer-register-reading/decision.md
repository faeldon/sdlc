DECISION: READY

**Why:** Round 2 passed on all five reviewers' verdicts. The one kept item, a changelog path that is a folder, is fixed in `_add_section()` and pinned by `test_a_changelog_that_is_a_folder_is_refused`. The round gate is green. The intent's outcomes are met. `{name}` is filled per unit, a changelog that can't be written fails with a refusal and puts every file back, and the register keeps the newer reading. The folder's `findings.md` has no open Critical, High or Medium finding, and the lock is never held around a call to GitHub. There is no `decisions.md` and no `notes.md`, so no ledger line is open.

**Open items:** none. Each nit in `findings.md` (F2, F4 to F10) already carries a disposition of `minor`.

**Decisions to confirm:** none.

- SHOWN: a failed register reading that began before a newer successful one still saves `why` and `tried` over that newer copy (`scripts/register_github.py:256`). Until the next reading, `status` can say GitHub couldn't be reached. No entry drops out of view, so this is outside the intent's outcome, and the code reviewer rated it a low-value nit.
- SHOWN: one line in `docs/REFERENCE.md` (about line 2817) is about 133 columns, past the file's roughly 100-column wrap. Only the wrap is affected.
- SHOWN: a changelog path that is a tracked dangling symlink behaves as it did before this change. The write creates the link's target, and the put-back removes only the link. The security reviewer judged it not exploitable beyond what the host's own config allows.
- PERSON: none.

**For the person at ship:**
- Look first at `_resolve_units()` and `_add_section()` in `scripts/sdlc.py`. The `{name}` fill is a plain `str.replace`. The changelog step returns its reason after calling `_restore_release()`, and a folder path is refused before anything is written.
- Then look at `fresh()` in `scripts/register_github.py`. It stamps its reading before asking GitHub and leaves a copy alone when a newer whole copy is already saved.
- The intent names no published interface beyond `docs/REFERENCE.md`'s existing promise that a unit's `changelog` may hold `{name}`. The build now keeps that promise, so no new interface needs approval.

- IMPACT: patch — `{name}` in a release's `changelog` was documented but never filled. It now works, and a failed changelog write leaves a clean checkout. No key, command or step is added or removed.

`notes.md` does not exist, so there are no undone items to dispose of.
