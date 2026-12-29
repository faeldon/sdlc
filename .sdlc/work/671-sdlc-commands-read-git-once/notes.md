# Notes

- [x] `_docs_applies()` lists every file in the change's checkout (`ls-files --cached --others`) once in each `preflight` and `ship`, beside the diff those commands now read once. It answers another question than the diff's, so 671 left it; a reading that holds both could fold it in. → seed: 2026-12-29-10
- [x] `_cases_report()`'s host branch still asks its own `merge-base` (the spec's *Alternatives*): one process, in a host with `[cases]` only. → dropped: the spec's Alternatives rejects it on purpose. It is one process, only in a host with `[cases]`, and a different reading when the diff fails while the merge base doesn't.
- [x] `cmd_new()` still lists the worktrees twice: once for its slug check before the lock (kept, per the spec), and once inside `next_id()` under the lock. → dropped: the spec keeps both on purpose. `next_id()` must count after `_main_lock()` is held, or two sessions take one id.
