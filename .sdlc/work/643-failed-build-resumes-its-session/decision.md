DECISION: READY

**Why:** The change does what the intent asks. The next `--task build` resumes a failed build session once a round and files only a clean resumed reply. The resume is recorded in a vouched ledger before the session runs, so a second failure falls back to a fresh session. All three round-1 reviews are `VERDICT: PASS`, the gate record is `GATE: PASS`, and the two findings are low-value nits that `findings.md` already marks minor. Two tests fail when the resume is removed or when the once-a-round check is removed.

**Open items**
- None. The two nits are minor and below the filing bar: a duplicated test setup and a stray `_s_` in a test name (code), and wording in the README that is correct (docs).

**Decisions to confirm**
- None. The change has no `decisions.md` and no `notes.md`, so no ledger line or default is open.

**What the person should see at the landing**
- SHOWN: A build that failed in a restart round is resumed once, not started fresh. `report_again` is checked before the restart branch in `_task_prompt`. — The behaviour reviewer read this in the code and didn't run it. It matches the intent's "resumes once a round", but it is a choice about restarts.
- SHOWN: If the resume's own failure can't be recorded, `mark_failed_build` raises `OSError` and the failure is reported, not ignored. — This is stricter than the fallback for the first failure, and it is deliberate.
- SHOWN: Both tests use the `_claude()` stand-in. No real `claude` build was run. — This is the same evidence the factory's other agent tests rest on.

**For the person at ship**
- Start with `plugins/factory/scripts/factory.py`: `cmd_agent()`'s resume choice, `report_again()`, `failed_build()` and `mark_failed_build()`. Then read `plugins/factory/prompts/build.md` and the factory README's failed-session paragraph.
- No published interface needs approval. The intent keeps "a failed session files no reply and is reported, never retried" true, because nothing retries on its own.

- IMPACT: patch — a failed factory build now costs less to recover from, and nothing anyone has to do changes.

No `- [ ]` items in `notes.md`, because the file doesn't exist, so there is no `- UNDONE:` line. No irreversible paths were named, so there is no `- RECOVER:` line.
