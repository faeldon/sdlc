# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: [correctness] scripts/factory_records.py:1854: a seed card also reads `waits` while its spec-writer is resumed for a revision or recheck, because the resumed id already has a cost row → dropped: the revision half is fixed in this change, since `seed_draft()` now calls `spec_running()`; the recheck half is the limit D1 asks you to accept
- [x] pre-existing: scripts/board.py:1009: an upgraded factory run at `stage: plan` (`STEP: spec`, paused build track) still says `next: /sdlc:spec`, which points the person to draft the spec by hand although the factory run is the one drafting it → bug: 2026-12-08-33
