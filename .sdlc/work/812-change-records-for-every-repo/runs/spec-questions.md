
**Resolved from the code or the intent:**
- **GitHub issues' fix details (the intent's third question).** The file leaves them null and never asks GitHub. The intent's constraints say git is the only source and no query reaches anything else. On issues, the only local copy is the `Sdlc-Fixes` line itself. `REGISTER_CACHE` holds GitHub's state, not git's, and `entries_of()` needs the network. What this means: for such a bug, `/sdlc:retro`'s own escape figures (`fixed_bugs()`, which does ask GitHub) can name a severity or introducer where the file says null.
- **Whether the new tables need a new reader.** They don't: `closed_changes()` already gives `metrics`, `findings` and `fixes` per change, and `_record_paths()` already batch-reads `findings.md`.

**Left for you to settle:**
1. **Which rows other repos may show in this repo** (intent's first question). The spec is drafted on the recommendation, counts and fixed words alone (R6). The other choice is no host rows in the new tables, which drops R6 and the vocabulary part of the key, at the cost of "what got through" across repos.
2. **Changes closed before a line was recorded** (intent's second question). Drafted on the recommendation, null and never 0 (R1, R2, R4). The other choice, 0, would make old changes read as "found nothing" or "no stops".
3. **The survey reads the file only when it's current.** The intent says the survey reads the same file and pays only when something changed. To keep 676's promise that it writes nothing, it builds in memory when the file is stale, until `records` or `retro` refreshes it. If you'd rather the survey refresh the file, R11 changes and so does `test_survey_writes_nothing`.
4. **Two key parts beyond the intent's list.** I added a digest of the running `scripts/` code, because in this repo the version doesn't move with each edit, and the words host rows are scrubbed to. Both follow "when it can't tell, it rebuilds". Strike them if you want the key to be the intent's five parts only.

**The design notes, accounted for:**
- Every repo first: R5 and R6. The file earning its place: R8. The name stays: Design.
- Tables from what any close writes, with factory-only fields null: R1–R4.
- The file keeps what it was built from: R7, as a digest rather than the parts (see Alternatives). Each part with a test: R9.
- Retro and survey read the same file: R11, with item 3's limit.
- No refresh at close, no incremental build, no `retro.indicators`: all under Alternatives. The generic test: R5.
- Not taken: the notes' "Looked up" names `Sdlc-Totals` and `Sdlc-Rework`, but the Outcome doesn't ask for them, so they are under Alternatives.
- The notes and the intent don't disagree, and the notes name no image or file I couldn't read.

**Nits:** none were offered, and none are taken in.
