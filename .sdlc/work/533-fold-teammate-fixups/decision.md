DECISION: READY

**Why**
- All five round 3 reviews pass, and the one change kept from round 2 (a fixup that replaces the work folder's parent) is in the code with a test the builder saw fail before the fix.
- R1–R16 have tests by the reviewers' account, R17 has a sound `checks.md` check, and the round 3 gate passed (`./check.sh --round`, so it isn't the full suite).
- The two person steps cover real GitHub behaviour and a paid run. Neither stands in for a test the repo could run, and I judged the rest as if both are done.

**Open items**
- None. There is no unresolved CHANGE.
- Two low-value test nits from the test reviewer are recorded in `findings.md` as minor (F7, F11). Neither would stop a later run.

**Decisions to confirm**
- None. There is no `decisions.md`, and no `notes.md`, so there are no undone items to dispose of.

**What the person should see at the landing**
- SHOWN: the second half of `test_a_commit_close_didn_t_push_is_never_overwritten` now uses a rewritten branch instead of a plain fixup — the intent said existing close tests pass unchanged, and the approved spec (*Contracts touched*) says why this one can't.

**For the person at ship**
- Look first at `scripts/closing.py`, which is on `[review] sensitive`: `_read_fixups()`, `_sort_fixups()`, `_overlaps()`, `_folded()`, and the lease in `_propose()`.
- **Changed promise:** `docs/REFERENCE.md` and `skills/close/pull-request.md` said a commit somebody else pushed is never overwritten. A yes that names the commit now lets close replace it on the remote, once its content is in the change's commit. You approved this in the spec's *Contracts touched*.
- **Other spellings of the work folder:** the refusal ignores case and nothing else. Older HFS+ volumes, which ignore zero-width characters, and Windows 8.3 short names are untested. The security reviewer rated both Info.
- **Ignored files (my inference, not tested):** `git reset --keep` can overwrite an ignored file in the change's worktree if a fixup adds a file at the same path. The question's preview lists each fixup's paths, so read them before saying yes.

- IMPACT: minor — on a pull-request landing, close can now fold a teammate's fixups into the change's commit after one yes, and nobody has to do anything differently.
