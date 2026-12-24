# Notes

- [x] `_release_question()` names a leftover commit it replaces ("in place of `abc1234`") only with → nit: 2026-12-25-1
  no release record. A proposal stopped after its record and before its push, then asked again on
  another plan, replaces the leftover without the question naming it. Read in the code, not run;
  the same before 557.

- [x] pre-existing: scripts/closing.py:4333: `_release_question()` says "in place of `<sha>`, which an earlier release left there" only when there is no release record. A proposal stopped after its record and before its push, then asked again on another plan, replaces the leftover without the question naming it. The builder's `notes.md` records this too. I read it in the code and did not run it. → dropped: the same gap as the first item, which is filed as a nit
- [x] pre-existing: scripts/closing.py:4334: the release question names the leftover commit it replaces only when there is no release record, so a proposal stopped after its record and before its push, then asked again on another plan, replaces that commit without saying so. The builder's `notes.md` records it too. I read this in the code and did not run it. → dropped: the same gap as the first item, which is filed as a nit
