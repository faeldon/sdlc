DECISION: READY

**Why:** All three faults have a fix, each with a test that failed on the old code. The builder broke each fix and watched its test go red. Every reviewer passed, the round gate passed, and no Critical or High finding is open. The README and docstrings were updated to match.

**Open items:**
- None blocking. The test reviewer left two nits, `_amended_in_head()` reading `REBASE_HEAD` and the lock case not checking the refusal text. Neither is in `notes.md`, so there is nothing to disposition.

**Decisions to confirm:**
- No blocking decision is open, and there are no open defaults.
- D1 is the security reviewer's finding, not a blocking line. The landing's question shows it, and the person's yes records it as seen.

**What the person should see at the landing:**
- SHOWN: D1 (security, Medium finding) — a person who drops a private file after a patch round stops, and before the next one opens, still has it committed as the stopped round's work. The fix narrows this window but doesn't close it. Closing it would mean a stopped round also leaves a snapshot of what it wrote.
- SHOWN: Beyond the Approach, `_amended_in_head()` reads `REBASE_HEAD` while a rebase is stopped on a conflict. `test_a_restack_conflict_after_a_pair_resolves_as_serial` failed without it. — it is a small extension of the spec, and the code review accepted it.
- SHOWN: A person's patch round already running when this lands may ask for its reviews once more. It never stops for lack of a build mark. — the intent's Constraints name this, so it isn't a surprise.

**For the person at ship:** Look first at `plugins/factory/scripts/landing.py`, `_patch_strays()` and `_patch_wrote()`. Then look at `patch_round.py`, `patch_unamended()` and `_amended_in_head()`. The change touches no published interface, and no destructive operation: a stray file is refused by name and left in place.

- IMPACT: patch — the landing's records now match what was committed, written and reviewed, and no one holding the previous release has to do anything differently.
